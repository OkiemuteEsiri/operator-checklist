import copy
import json
from pathlib import Path
import unittest
from src.analysis import assess
from src.core import InputError

FIXTURE = Path(__file__).resolve().parents[1] / 'data' / 'synthetic.json'


class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding='utf-8'))

    def test_deterministic(self):
        self.assertEqual(assess(self.data), assess(copy.deepcopy(self.data)))

    def test_unknown_root_field_rejected(self):
        self.data['unexpected'] = True
        with self.assertRaises(InputError):
            assess(self.data)

    def test_wrong_root_type_rejected(self):
        with self.assertRaises(InputError):
            assess([])

    def test_fixture_requires_human_review(self):
        self.assertEqual(assess(self.data)['decision'], 'ready_for_human_review')

    def test_expiry_boundary_is_exclusive(self):
        self.data['evaluated_at'] = self.data['authorization']['valid_until']
        self.assertIn('authorization_inactive', assess(self.data)['blockers'])

    def test_stop_overrides_every_check(self):
        self.data['stop_active'] = True
        self.assertEqual(assess(self.data)['decision'], 'no_go')

    def test_out_of_scope_and_missing_check(self):
        self.data['requested'] = ['unapproved']
        self.data['checks'].pop()
        report = assess(self.data)
        self.assertIn('scenario_outside_scope', report['blockers'])
        self.assertIn('check_missing:rollback-reviewed', report['blockers'])

    def test_reused_evidence_rejected(self):
        self.data['checks'][1]['evidence_id'] = self.data['checks'][0]['evidence_id']
        with self.assertRaises(InputError):
            assess(self.data)
