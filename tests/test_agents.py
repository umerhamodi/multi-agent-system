import unittest,sys;sys.path.insert(0,".");from src.agents import run_pipeline
class T(unittest.TestCase):
 def test_pipeline(self):
  r=run_pipeline("AI automation");self.assertGreaterEqual(r["score"],0.66);self.assertIn("Next step",r["draft"]);self.assertGreaterEqual(len(r["trace"]),4)
