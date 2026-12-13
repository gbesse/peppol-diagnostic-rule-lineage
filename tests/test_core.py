import unittest
from peppol_diagnostic_rule_lineage import run
fixture = {'previous_rules': ['PEPPOL-EN16931-CL005', 'BR-CL-14', 'fixture-old'], 'current_rules': ['BR-CL-14'], 'equivalent_controls': {'PEPPOL-EN16931-CL005': 'BR-CL-14'}}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'new_rules': [], 'retained_checks': [{'retired': 'PEPPOL-EN16931-CL005', 'current': 'BR-CL-14'}], 'needs_review': ['fixture-old']})
    
    def test_equivalent_id_must_still_exist(self):
        result = run({"previous_rules":["A"],"current_rules":["B"],"equivalent_controls":{"A":"C"}})
        self.assertEqual(result["retained_checks"],[])
        self.assertEqual(result["needs_review"],["A"])
