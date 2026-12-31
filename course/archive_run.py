"""Never reuse a run directory. Persist inputs and results before the next action."""
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parent


def dump(path, obj):
    with path.open("x", encoding="utf8") as stream:
        json.dump(obj, stream, ensure_ascii=False, indent=2)


def start(base, config):
    now = datetime.now(timezone.utc)
    out = Path(base) / (now.strftime("%Y%m%dT%H%M%SZ-")+uuid4().hex[:8])
    out.mkdir(parents=True, exist_ok=False)
    source = out / "source"
    source.mkdir()
    names = ("agent.py","archive_run.py","research.py","sources.json",
                 "patents.json","requirements.txt","test_research.py","patent_search.py",
                 "semantic.py","requirements-semantic.txt","test_evidence.py","benchmark.json",
                 "desk.py","desk.html","checked.json","survey.py","llm_agent.py","local_llm.py",
                 "prior_art.json","test_llm.py","prior_compare.py","screening.py","findings.py","crosscheck.py")
    if config.get("mode")=="recent":
        names=("agent.py","annual.py","annual.json","archive_run.py","research.py","llm_agent.py",
               "local_llm.py","screening.py","crosscheck.py","requirements.txt","test_annual.py")
    for name in names:
        if (ROOT/name).is_file():
            shutil.copyfile(ROOT/name, source/name)
    git = {}
    for name, args in [("head",["rev-parse","HEAD"]),("changes",["diff","--name-only","HEAD","--","course"])]:
        try:
            git[name] = subprocess.check_output(["git",*args],cwd=ROOT,stderr=subprocess.DEVNULL,
                                                timeout=5,encoding="utf8").strip()
        except (OSError,subprocess.SubprocessError):
            git[name] = None
    dump(out/"session.json",dict(utc=now.isoformat(),git=git,**config))
    print("Run:",out,flush=True)
    return out
