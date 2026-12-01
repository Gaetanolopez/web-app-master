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

    def test_mvp_gate(self):
        config = json.loads((ROOT/'config.json').read_text())
        tasks = {t['id']: t for t in json.loads((ROOT/'roadmap.json').read_text())['tasks']}
        self.assertEqual(config['workflow']['mode'], 'private_mvp')
        self.assertFalse(config['approvals']['production_preparation'])
        self.assertFalse(config['approvals']['public_launch'])
        self.assertEqual(config['budget']['approved_incremental_monthly'], 0)
        self.assertIn('T01', tasks['V01']['dependencies'])
        self.assertIn('V01', tasks['S01']['dependencies'])
        self.assertIn('S01', tasks['R01']['dependencies'])
