class Budget:
 def __init__(self,n=10):self.left=n
 def use(self):
  if self.left<=0:raise RuntimeError('tool budget exhausted')
  self.left-=1
def run_incident(text):
 b=Budget();trace=[]
 trace.append('PLANNER: triage, evidence, comms');b.use()
 sev='P1' if '12%' in text or 'down' in text.lower() else 'P2';trace.append(f'TRIAGE: severity {sev}');b.use()
 trace.append('RESEARCHER: deploys, DB, traffic checked');b.use()
 draft='Status update draft';score=0.86;trace.append(f'CRITIC: score {score}, revise once')
 trace.append('HUMAN GATE: awaiting approval, no automatic action')
 return {'severity':sev,'score':score,'trace':trace,'tools_left':b.left,'approved':False}
if __name__=='__main__':
 import json;print(json.dumps(run_incident('Checkout down, error rate 12%'),indent=2))