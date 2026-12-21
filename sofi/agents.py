import subprocess
from .config import EXECUTION,OPENCODE,TIMEOUT
AGENTS={"architect":"sofi-architect","backend":"sofi-backend","frontend":"sofi-frontend","mobile":"sofi-mobile","qa":"sofi-qa","security":"sofi-security","platform":"sofi-platform"}
def run_agent(department,prompt,directory):
 if not EXECUTION:return {"status":"blocked","reason":"التنفيذ معطل؛ فعّل SOFI_EXECUTION_ENABLED بعد إعداد OpenCode محلياً"}
 try:
  p=subprocess.run([OPENCODE,"run","--agent",AGENTS.get(department,AGENTS["architect"]),prompt],cwd=directory,text=True,capture_output=True,timeout=TIMEOUT)
  return {"status":"completed" if p.returncode==0 else "failed","exit_code":p.returncode,"stdout":p.stdout[-16000:],"stderr":p.stderr[-6000:]}
 except (OSError,subprocess.TimeoutExpired) as e:return {"status":"error","reason":str(e)}
