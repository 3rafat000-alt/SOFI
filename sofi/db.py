import sqlite3,json,uuid
from datetime import datetime,timezone
from pathlib import Path
def stamp(): return datetime.now(timezone.utc).isoformat()
class Registry:
 def __init__(self,path:Path):
  path.parent.mkdir(parents=True,exist_ok=True); self.db=sqlite3.connect(path,check_same_thread=False); self.db.row_factory=sqlite3.Row; self.db.execute("PRAGMA journal_mode=WAL")
  self.db.executescript("""CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY,request TEXT,status TEXT,department TEXT,project_path TEXT,branch TEXT,result TEXT,created_at TEXT,updated_at TEXT); CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY,task_id TEXT,kind TEXT,payload TEXT,created_at TEXT); CREATE TABLE IF NOT EXISTS learnings(id TEXT PRIMARY KEY,category TEXT,observation TEXT,evidence TEXT,confidence REAL,approved INTEGER DEFAULT 0,created_at TEXT);"""); self.db.commit()
 def event(self,tid,kind,payload): self.db.execute("INSERT INTO events(task_id,kind,payload,created_at) VALUES(?,?,?,?)",(tid,kind,json.dumps(payload,ensure_ascii=False),stamp())); self.db.commit()
 def create(self,request,department,project_path=None):
  tid=str(uuid.uuid4()); t=stamp(); self.db.execute("INSERT INTO tasks VALUES(?,?,?,?,?,?,?,?,?)",(tid,request,"queued",department,project_path,None,None,t,t)); self.event(tid,"task.created",{"department":department}); return self.task(tid)
 def task(self,tid):
  r=self.db.execute("SELECT * FROM tasks WHERE id=?",(tid,)).fetchone(); return dict(r) if r else None
 def tasks(self): return [dict(r) for r in self.db.execute("SELECT * FROM tasks ORDER BY created_at DESC LIMIT 100")]
 def update(self,tid,**kw):
  fields={k:v for k,v in kw.items() if k in {"status","result","branch","project_path"}}; fields["updated_at"]=stamp(); self.db.execute("UPDATE tasks SET "+",".join(k+"=?" for k in fields)+" WHERE id=?",(*fields.values(),tid)); self.db.commit()
 def events(self): return [dict(r)|{"payload":json.loads(r["payload"])} for r in self.db.execute("SELECT * FROM events ORDER BY id DESC LIMIT 200")]
 def learn(self,category,observation,evidence,confidence):
  lid=str(uuid.uuid4()); self.db.execute("INSERT INTO learnings VALUES(?,?,?,?,?,0,?)",(lid,category,observation,json.dumps(evidence),confidence,stamp())); self.db.commit(); return lid
 def learnings(self): return [dict(r)|{"evidence":json.loads(r["evidence"])} for r in self.db.execute("SELECT * FROM learnings ORDER BY created_at DESC")]
