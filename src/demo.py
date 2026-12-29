import sys,json;from src.agents import run_pipeline
r=run_pipeline(sys.argv[1] if len(sys.argv)>1 else "AI automation")
print(r["draft"]);print(json.dumps({"score":r["score"],"trace":r["trace"]},indent=2))
