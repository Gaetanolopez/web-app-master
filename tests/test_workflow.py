import json
import unittest
from scripts.validate import validate, ROOT
class WorkflowTests(unittest.TestCase):
    def test_ready_dependencies(self):
        roadmap = json.loads((ROOT/'roadmap.json').read_text())
        states = json.loads((ROOT/'progress.json').read_text())['tasks']
        expected = [t['id'] for t in roadmap['tasks'] if states[t['id']]['status']=='pending' and all(states[d]['status']=='done' for d in t['dependencies'])]
        self.assertEqual(validate(), expected)
    def test_starter_exists(self): self.assertIn('Web App Starter', (ROOT/'starter/index.html').read_text())
