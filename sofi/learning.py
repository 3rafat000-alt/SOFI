class LearningEngine:
 def __init__(self,registry):self.db=registry
 def propose(self,category,observation,evidence,confidence):
  if not evidence or not 0<=confidence<=1:raise ValueError("Evidence required; confidence must be 0..1")
  return self.db.learn(category,observation,evidence,confidence)
 def approved_context(self):return [x for x in self.db.learnings() if x["approved"]]
