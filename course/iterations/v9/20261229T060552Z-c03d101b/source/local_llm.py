"""Pinned Windows x64 CPU inference. The server is private and short-lived."""
import hashlib
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import time
import zipfile
from contextlib import contextmanager

import requests

CACHE = Path("output/llm")
MODEL = "qwen2.5-1.5b-instruct-q4_k_m.gguf"
ALIAS = "Qwen2.5-1.5B-Instruct-Q4_K_M"
REV = "91cad51170dc346986eccefdc2dd33a9da36ead9"
BUILD = "b13792"
FILES = {
    MODEL: ("https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/"+REV+"/"+MODEL,
            "6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e"),
    "runtime.zip": ("https://github.com/ggml-org/llama.cpp/releases/download/b13792/llama-b13792-bin-win-cpu-x64.zip",
                    "1e39b545b983fac538987761af0f28989606d8886d16d9f82e7e79c3afeec4eb"),
}


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()


def prepare(download):
    CACHE.mkdir(exist_ok=True, parents=True)
    for name,(url,expected) in FILES.items():
        path = CACHE/name
        if path.is_file() and digest(path)==expected:
            continue
        if not download:
            raise RuntimeError("Missing or incorrect "+name+". Run with --download-llm.")
        tmp = CACHE/(name+".download")
        with requests.get(url,stream=True,timeout=(15,120)) as response:
            response.raise_for_status()
            with tmp.open("wb") as f:
                for block in response.iter_content(1048576):
                    f.write(block)
        if digest(tmp)!=expected:
            raise RuntimeError("Unexpected artifact checksum: "+name)
        tmp.replace(path)
    # Extract only executables and libraries from the verified release.
    with zipfile.ZipFile(CACHE/"runtime.zip") as z:
        for info in z.infolist():
            if Path(info.filename).suffix.lower() in (".exe",".dll"):
                z.extract(info,CACHE/"bin")


@contextmanager
def server(download=False):
    prepare(download)
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0))
        port = sock.getsockname()[1]
    endpoint = f"http://127.0.0.1:{port}"
    key = secrets.token_hex(20)
    args = [str(CACHE/"bin/llama-server.exe"),"-m",str(CACHE/MODEL),"--alias",ALIAS,
            "--host","127.0.0.1","--port",str(port),"--ctx-size","4096","--threads","6",
            "--parallel","1","--api-key",key,"--no-webui","--n-gpu-layers","0"]
    session = requests.Session()
    session.trust_env = False
    session.headers["Authorization"]="Bearer "+key
    with (CACHE/"server.log").open("w",encoding="utf8") as log:
        process = subprocess.Popen(args,stdout=log,stderr=log,
                                   creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        try:
            for _ in range(120):
                if process.poll() is not None:
                    raise RuntimeError("Local model stopped. Check output/llm/server.log")
                try:
                    if session.get(endpoint+"/health",timeout=1,allow_redirects=False).ok:
                        break
                except requests.RequestException:
                    pass
                time.sleep(.5)
            else:
                raise RuntimeError("Local model startup timed out")
            yield session,endpoint+"/v1/chat/completions"
        finally:
            session.close()
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=6)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


def generate(client, messages, fields, tokens=175):
    session,endpoint = client
    schema = dict(type="object",properties={k:({"type":"string","enum":v} if v else {"type":"string"})
                                          for k,v in fields.items()},
                  required=list(fields),additionalProperties=False)
    payload = dict(model=ALIAS,messages=messages,temperature=0,seed=42,max_tokens=tokens,
                   response_format={"type":"json_schema","json_schema":{"name":"answer","schema":schema}})
    response = session.post(endpoint,json=payload,timeout=(4,180),allow_redirects=False)
    response.raise_for_status()
    result=response.json()
    choice=result["choices"][0]
    return dict(content=choice["message"]["content"],model=result["model"],
                finish=choice["finish_reason"],usage=result["usage"])
