from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse
from pathlib import Path
import json
from .config import HOST,PORT,STATE,EXECUTION
from .db import Registry
from .orchestrator import CEO
STATE.mkdir(parents=True,exist_ok=True); db=Registry(STATE/"registry.sqlite3"); ceo=CEO(db)
DASHBOARD=Path(__file__).resolve().parents[1]/"dashboard"/"index.html"
class Handler(BaseHTTPRequestHandler):
 def reply(self,code,data):
  b=json.dumps(data,ensure_ascii=False).encode(); self.send_response(code); self.send_header("Content-Type","application/json; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
 def do_GET(self):
  p=urlparse(self.path).path
  if p=="/" or p=="/dashboard":
   if not DASHBOARD.is_file():return self.reply(404,{"error":"واجهة المراقبة غير موجودة"})
   b=DASHBOARD.read_bytes(); self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b); return
  if p=="/health":return self.reply(200,{"status":"ok","service":"SOFI Gateway","execution_enabled":EXECUTION})
  if p=="/api/tasks":return self.reply(200,{"tasks":db.tasks()})
  if p=="/api/events":return self.reply(200,{"events":db.events()})
  if p=="/api/learnings":return self.reply(200,{"learnings":db.learnings()})
  return self.reply(404,{"error":"غير موجود"})
 def do_POST(self):
  try:d=json.loads(self.rfile.read(int(self.headers.get("Content-Length","0"))))
  except Exception:return self.reply(400,{"error":"JSON غير صالح"})
  p=urlparse(self.path).path
  if p=="/api/intake":
   request=str(d.get("request","")).strip()
   if not request:return self.reply(422,{"error":"اكتب طلبك"})
   return self.reply(201,{"message":"استلمت المؤسسة طلبك وأسنده الرئيس التنفيذي للقسم المختص.","task":ceo.intake(request,d.get("project_path"))})
  if p.startswith("/api/tasks/") and p.endswith("/execute"):
   try:return self.reply(200,ceo.execute(p.split("/")[-2]))
   except KeyError:return self.reply(404,{"error":"المهمة غير موجودة"})
  return self.reply(404,{"error":"غير موجود"})
 def log_message(self,*args):pass
def serve():ThreadingHTTPServer((HOST,PORT),Handler).serve_forever()
