class Memory:
 def __init__(self):self.data={};self.trace=[]
 def set(self,k,v,agent):self.data[k]=v;self.trace.append({"agent":agent,"key":k})
class Planner:
 def run(self,task,mem):mem.set("plan",[f"Research {task}",f"Draft brief on {task}","Review quality"],"planner")
class Researcher:
 def run(self,task,mem):mem.set("findings",[f"{task}: automate repetitive intake first",f"{task}: measure time saved weekly"],"researcher")
class Writer:
 def run(self,task,mem):
  rev=mem.data.get("revision",0);body="\n".join("- "+f for f in mem.data["findings"])
  mem.set("draft",f"# {task}\n\n{body}\n\nNext step: pilot one workflow, measure, then scale."+(" (revised)" if rev else ""),"writer")
class Critic:
 def run(self,task,mem):
  d=mem.data["draft"];score=sum([len(d)>80,"Next step" in d,task.split()[0] in d])/3;mem.set("score",round(score,2),"critic");return score
def run_pipeline(task):
 mem=Memory();Planner().run(task,mem);Researcher().run(task,mem);Writer().run(task,mem)
 if Critic().run(task,mem)<0.99:mem.data["revision"]=1;Writer().run(task,mem);Critic().run(task,mem)
 return {"draft":mem.data["draft"],"score":mem.data["score"],"trace":mem.trace}
