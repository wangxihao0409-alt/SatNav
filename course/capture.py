"""Run the demo and tests, then capture the rendered live log in Edge."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess
import sys
import html
import shutil
import json

dest=Path("course/results")
dest.mkdir(exist_ok=True)
def execute(*args):
    cp=subprocess.run([sys.executable,"-X","utf8",*args],stdout=subprocess.PIPE,
                      stderr=subprocess.STDOUT, encoding="utf8",check=True)
    return cp.stdout.replace(str(Path.cwd()),".").replace(str(Path.cwd()).replace("\\","/"),".")

def capture(page,name,log):
    print(log)
    (dest/(name+".txt")).write_text(log,encoding="utf8")
    page.set_content('<style>body{margin:0;background:#102337;color:#f1fafb;padding:30px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:20px/1.5 Consolas;margin:0}b{color:#60e2cf}</style><pre><b>SatNav / '+name+'</b>\n'+html.escape(log)+'</pre>')
    page.screenshot(path=str(dest/(name+".png")),full_page=True)

with sync_playwright() as pw:
    browser=pw.chromium.launch(channel="msedge",headless=True)
    page=browser.new_page(viewport={"width":1140,"height":100})
    log=execute("examples/reference_follower_example.py")
    assert "Example completed!" in log
    capture(page,"reference",log[log.index("Episode finished"):log.index("🎉")])
    for f in Path("output/examples/reference_follower").glob("*example.png"):
        shutil.copy(f,dest)
    result=execute("-m","course.experiment")
    shutil.copy("output/orbit.json",dest)
    capture(page,"experiment",result+"\n"+execute("-m","unittest","-v","course.test_course"))
    audit=json.loads(Path("course/evidence/audit.json").read_text(encoding="utf8"))
    capture(page,"search",audit["utc"]+"\n"+"\n".join(f"Round {i}  {s:12} +{n:2}  {q}" for i,w,q,s,n in audit["trace"])+f"\nUnique records: {len(audit['records'])}")
    browser.close()
