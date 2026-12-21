from .routing import classify
from .agents import run_agent
class CEO:
 def __init__(self,registry):self.db=registry
 def intake(self,request,project_path=None):
  dept=classify(request); task=self.db.create(request,dept,project_path); self.db.event(task["id"],"ceo.assigned",{"department":dept}); return task
 def execute(self,tid):
  task=self.db.task(tid)
  if not task:raise KeyError(tid)
  if not task["project_path"]:return {"status":"blocked","reason":"اربط المهمة بمجلد مشروع محلي أولاً"}
  self.db.update(tid,status="running"); result=run_agent(task["department"],task["request"],task["project_path"]); self.db.update(tid,status=result["status"],result=str(result)); self.db.event(tid,"agent.finished",result); return result
