import sys;sys.path.insert(0,'src')
from agents import run_incident
r=run_incident('site down 12%')
assert r['severity']=='P1' and not r['approved'] and r['tools_left']<10
print('ok')