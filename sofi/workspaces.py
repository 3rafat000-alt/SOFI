import subprocess,re
from pathlib import Path
class WorkspaceManager:
 def __init__(self,root):self.root=Path(root).expanduser().resolve();self.root.mkdir(parents=True,exist_ok=True)
 def create(self,project,task_id):
  if not re.fullmatch(r"[A-Za-z0-9._-]{1,80}",project):raise ValueError("Invalid project name")
  repo=(self.root/project).resolve()
  if self.root not in repo.parents or not (repo/".git").exists():raise ValueError("Project must be a Git checkout inside projects root")
  branch="sofi/task-"+task_id.replace("-","")[:12]; path=repo.parent/(repo.name+"-wt-"+task_id[:8])
  subprocess.run(["git","worktree","add","-b",branch,str(path),"HEAD"],cwd=repo,check=True,capture_output=True,text=True)
  return {"path":str(path),"branch":branch}
 def remove(self,project,path):
  repo=(self.root/project).resolve(); target=Path(path).resolve()
  if repo not in target.parents:raise ValueError("Worktree is outside project root")
  subprocess.run(["git","worktree","remove",str(target)],cwd=repo,check=True)
