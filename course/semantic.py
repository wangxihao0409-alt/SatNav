"""CPU-only semantic reranking for a completed SatNav literature search."""
from pathlib import Path
import hashlib
import json
import os
from urllib.parse import quote
from uuid import uuid4
import requests
if __package__:
    from .archive_run import start, dump
    from .research import safe
else:
    from archive_run import start, dump
    from research import safe

REV="751bff37182d3f1213fa05d7196b954e230abad9"
BASE=f"https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/{REV}/"
FILES={
    "tokenizer.json":"da0e79933b9ed51798a3ae27893d3c5fa4a201126cef75586296df9b4d2c62a0",
    "onnx/model_quantized.onnx":"afdb6f1a0e45b715d0bb9b11772f032c399babd23bfc31fed1c170afc848bdb1",
}
QUERIES={
    "回路核验":"Verify that a robot completed a loop around an object under bounded position uncertainty",
    "缺测重建":"Recover missing GPS samples and reconstruct incomplete drone flight paths",
    "误差控制":"Adaptive sampling based on trajectory uncertainty and geometric error bounds",
    "补传":"On demand transmission of lost telemetry packets and flight log data",
}


def model_file(cache, name, download):
    """Use only the two pinned artifacts. No remote Python code."""
    target=cache/Path(name).name
    expected=FILES[name]
    if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest()==expected:
        return target
    if not download:
        raise ValueError(f"Missing or invalid {target}. Use --download-model once.")
    target.parent.mkdir(exist_ok=True,parents=True)
    r=requests.get(BASE+name,timeout=(8,90))
    r.raise_for_status()
    if hashlib.sha256(r.content).hexdigest()!=expected:
        raise ValueError("Unexpected model artifact checksum")
    tmp=target.with_suffix("."+uuid4().hex)
    tmp.write_bytes(r.content)
    os.replace(tmp,target)
    return target


def encode(texts,cache,download):
    import numpy as np
    import onnxruntime as ort
    from tokenizers import Tokenizer
    t=Tokenizer.from_file(str(model_file(cache,"tokenizer.json",download))).compile()
    opts=ort.SessionOptions()
    opts.intra_op_num_threads=2
    session=ort.InferenceSession(str(model_file(cache,"onnx/model_quantized.onnx",download)),
                                 sess_options=opts,providers=["CPUExecutionProvider"])
    vectors=[]
    for i in range(0,len(texts),12):
        batch=[t.encode(s) for s in texts[i:i+12]]
        length=max(sum(b.attention_mask) for b in batch)
        fields={"input_ids":"ids","attention_mask":"attention_mask","token_type_ids":"type_ids"}
        inputs={k:np.array([getattr(b,v)[:length] for b in batch],dtype=np.int64)
                for k,v in fields.items()}
        hidden=session.run(None,inputs)[0]
        mask=inputs["attention_mask"][...,None]
        pooled=(hidden*mask).sum(axis=1)/mask.sum(axis=1)
        vectors.extend(pooled/np.maximum(np.linalg.norm(pooled,axis=1,keepdims=True),1e-9))
    return np.array(vectors)


def combine(rows,scores):
    """Reciprocal rank fusion. Neither the labels nor the test scores enter this step."""
    if len(rows)!=len(scores):
        raise ValueError("One score vector is required per record")
    by_similarity=sorted(range(len(rows)),key=lambda i:-max(scores[i].values()))
    semantic={idx:pos for pos,idx in enumerate(by_similarity,1)}
    ranked=[]
    for i,(r,s) in enumerate(zip(rows,scores)):
        rule=i+1
        value=1/(8+rule)+1/(8+semantic[i])
        ranked.append(dict(title=r["title"],url=r["url"],original=rule,semantic=semantic[i],
                           similarity=s,facet=max(s,key=s.get),fusion=value))
    return sorted(ranked,key=lambda x:-x["fusion"])


def metrics(rows,labels):
    if len(rows)!=len(labels) or {r["url"] for r in rows}!=set(labels):
        raise ValueError("Benchmark requires exact URL coverage")
    result={}
    for key in ["original","semantic","fusion"]:
        order=sorted(rows,key=lambda r:r[key],reverse=key=="fusion")
        relevant=sum(labels.values())
        hits=sum(labels[r["url"]] for r in order[:10])
        result[key]=dict(hits=hits,precision=hits/min(len(rows),10),recall=hits/max(1,relevant))
    return result


def report(rows,queries,result):
    lines=["# SatNav 本地语义复核","",f"候选论文 {len(rows)} 条，原始列表不含人工种子。"
           "本地 MiniLM 只编码英文标题与问题。相似度用于分配阅读顺序，不能判定技术披露。",""]
    if result:
        lines+=["## 固定集对比","","排序 | 前十优先阅读条数 | 前十精确率 | 前十召回率","---|---:|---:|---:"]
        for k,label in [("original","原始排序"),("semantic","语义排序"),("fusion","融合排序")]:
            m=result[k]
            lines.append(f"{label} | {m['hits']} | {m['precision']:.1%} | {m['recall']:.1%}")
        lines+=["","标签按题名预先划分，属于开发集。实际新颖性还需核读正文与权利要求。",""]
    lines+=["## 按研究问题分读","","各问题单独取最相近的两篇，避免综合排序挤掉少见的技术方向。"]
    for k,q in queries.items():
        lines+=["",f"**{k}**　{safe(q)}",""]
        for r in sorted(rows,key=lambda r:-r["similarity"][k])[:2]:
            lines.append(f"- [{safe(r['title'])}]({quote(r['url'],safe=':/.')})，相似度 {r['similarity'][k]:.3f}")
    lines+=["","## 融合排序","","融合名次 | 原名次 | 语义名次 | 最接近的问题 | 论文","---:|---:|---:|---|---"]
    for i,r in enumerate(rows,1):
        url=quote(r["url"],safe=":/.")
        lines.append(f"{i}|{r['original']}|{r['semantic']}|{r['facet']}|[{safe(r['title'])}]({url})")
    return "\n".join(lines)


def run(previous,out,download=False,extra=None):
    data=json.loads((previous/"audit.json").read_text(encoding="utf8"))
    rows=[r for r in data["records"] if r["sources"]!=["Seed"]]
    if not rows:
        raise ValueError("Select an online paper search with at least one result.")
    queries=dict(QUERIES)
    if extra:
        queries["自定义"]=extra
    folder=start(out,dict(version=6,mode="semantic",parent=previous.name,queries=queries,
                          model_revision=REV,files=FILES))
    dump(folder/"input.json",rows)
    try:
        v=encode(list(queries.values())+[r["title"] for r in rows],Path("output/minilm"),download)
    except (ImportError,ValueError,requests.RequestException,OSError) as exc:
        dump(folder/"error.json",{"error":type(exc).__name__})
        raise
    matrix=v[len(queries):]@v[:len(queries)].T
    scores=[dict(zip(queries,[round(float(x),6) for x in values])) for values in matrix]
    ranked=combine(rows,scores)
    dump(folder/"ranked.json",ranked)
    bench=json.loads(Path(__file__).with_name("benchmark.json").read_text(encoding="utf8"))
    labels={x["url"]:x["keep"] for x in bench["labels"]}
    result=None
    if len(rows)==len(labels) and {r["url"] for r in rows}==set(labels):
        result=metrics(ranked,labels)
        dump(folder/"metrics.json",result)
        print(result)
    (folder/"review.md").write_text(report(ranked,queries,result),encoding="utf8")
    print(folder/"review.md")
    return folder
