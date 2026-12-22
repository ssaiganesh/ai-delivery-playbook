import unittest
from playbook.generator import generate_plan

class TestGenerator(unittest.TestCase):
    def test_plan_contains_sections(self):
        plan = generate_plan("Support Copilot", team=4, weeks=8)
        for section in ["Milestones", "Success metrics", "risk register", "RACI"]:
            self.assertIn(section, plan)
        self.assertIn("Support Copilot", plan)
    def test_short_timeline(self):
        plan = generate_plan("Tiny", team=2, weeks=4)
        self.assertIn("Tiny", plan)

if __name__ == "__main__":
    unittest.main()
