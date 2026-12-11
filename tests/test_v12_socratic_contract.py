"""Check the written Socratic contract and its compatibility with v1 journeys."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(os.environ.get('TEACH_ME_SKILL', Path(__file__).resolve().parents[1] / 'teach-me'))
REFERENCE = 'references/socratic-practice.md'


class SocraticInstructions(unittest.TestCase):
    def setUp(self):
        self.skill = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        self.guide = (SKILL / REFERENCE).read_text(encoding='utf-8')

    def test_explicit_quizzes_route_to_the_guide_and_start_with_one_turn(self):
        header = self.skill.split('---', 2)[1]
        self.assertIn('quiz me', header)
        self.assertIn('tutor me Socratically', header)
        self.assertIn('quick factual questions', header)
        self.assertIn(f'[Socratic practice]({REFERENCE})', self.skill)

        response = self.skill.split('## Response contract', 1)[1]
        first_paragraph = response.strip().split('\n\n', 1)[0]
        self.assertRegex(first_paragraph, r'one useful diagnostic question and end the turn')
        self.assertIn('as they become relevant', first_paragraph)
        self.assertIn(f'[Socratic practice]({REFERENCE})', (SKILL / 'README.md').read_text(encoding='utf-8'))

    def test_short_quizzes_and_followup_feedback_respect_learner_requests(self):
        self.assertRegex(self.guide, r'Quiz me once.{0,8}needs one prompt and feedback')
        self.assertIn('Ask them in separate turns', self.guide)
        self.assertIn('End the turn there.', self.guide)
        self.assertIn('Give the learner time to answer before revealing a cue.', self.guide)
        self.assertIn('Count any hint or worked step as assistance', self.guide)
        self.assertIn('“Just tell me” gets the answer and reasoning immediately.', self.guide)
        self.assertIn('“Harder” or “easier” changes the next case.', self.guide)

    def test_levels_require_evidence_before_claiming_independence(self):
        rows = dict(re.findall(r'^\| ([0-5]) \| (.*) \|$', self.guide, flags=re.MULTILINE))
        self.assertEqual(set(rows), set('012345'))
        self.assertIn('self-reported', rows['0'])
        self.assertIn('with a cue or other help', rows['3'])
        self.assertIn('independently', rows['4'])
        self.assertIn('unfamiliar edge case independently', rows['5'])
        self.assertIn('**untested** wherever evidence is missing', self.guide)
        self.assertRegex(self.guide, r'at least two separate independent checks, including one retrieval attempt without a method cue')
        self.assertIn('Keep confidence separate.', self.guide)

    def test_review_preserves_prior_evidence_and_finishes_with_transfer(self):
        review = self.guide.split('## Review, finish and resume', 1)[1]
        self.assertIn('Keep the earlier evidence and its date.', review)
        self.assertIn('fresh mixed assessment covering each agreed subskill', review)
        self.assertIn('choosing and combining them', review)
        self.assertIn('Deliver one prompt at a time.', review)
        self.assertIn('later retention or transfer check', review)
        self.assertIn('treat them as learner-supplied context', review)
        self.assertIn('use a fresh check for uncertain placements', review)

    def test_attribution_pins_the_source_and_includes_the_mit_notice(self):
        self.assertIn('Adapted from Jane Street Group’s Socratic Tutor.', self.guide)
        self.assertIn(
            'https://github.com/janestreet/agent_skills/blob/'
            '45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor/SKILL.md',
            self.guide,
        )
        self.assertIn('[License](../LICENSE)', self.guide)
        license_text = (SKILL / 'LICENSE').read_text(encoding='utf-8')
        self.assertTrue(license_text.startswith('MIT License\n'))
        self.assertIn('Copyright (c) 2026 teach-me contributors', license_text)
        self.assertIn('Copyright (c) 2026 Jane Street Group, LLC <opensource-contacts@janestreet.com>', license_text)


class SocraticJourney(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='teach-me-v12-')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.journey = self.root / 'learning' / 'joins'

    def cli(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, '-B', str(SKILL / 'scripts/journey.py'), *map(str, args)],
            capture_output=True, text=True, timeout=15,
        )
        self.assertEqual(result.returncode, status, result.stderr + result.stdout)
        return json.loads(result.stdout) if status == 0 else result.stderr

    def test_resume_links_the_markdown_map_to_v1_evidence_and_preserves_help_used(self):
        guide = (SKILL / REFERENCE).read_text(encoding='utf-8')
        self.assertIn('map in the existing journey’s `plan.md`', guide)
        self.assertIn('link actual assessment/evidence IDs from `progress.json`', guide)
        self.assertIn('`practice.md` can record help used', guide)
        self.assertIn('[state contract](state.md)', guide)

        self.cli('init', '--root', self.root, '--id', 'joins',
                 '--topic', 'SQL joins', '--goal', 'Reason about join cardinality')
        before = self.cli('show', '--journey', self.journey)
        plan = self.journey / 'plan.md'
        practice = self.journey / 'practice.md'
        plan.write_text('## Practice map\nJoin cardinality: level 3, target 4 (a1 / e1).\n', encoding='utf-8')
        practice.write_text('a1: one cue. Next: count matches in a fresh case without help.\n', encoding='utf-8')
        plan_and_practice = (plan.read_bytes(), practice.read_bytes())
        proposed = dict(
            before['progress'],
            evidence=[dict(id='e1', kind='observed', summary='Counted matching pairs after one cue',
                           recorded_at='2026-12-02T12:00:00Z')],
            assessments=[dict(id='a1', task='Count rows for a duplicate join key', result='needs_review',
                              evidence_ids=['e1'], feedback='Try a changed case without a method cue.')],
            next_action='Predict and explain the result when an input key has no match.',
        )
        candidate = self.root / 'proposed.json'
        candidate.write_text(json.dumps(proposed), encoding='utf-8')
        self.cli('save', '--journey', self.journey, '--input', candidate,
                 '--expected-sha256', before['sha256'])

        resumed = self.cli('show', '--journey', self.journey)
        self.assertEqual(resumed['progress'], proposed)
        self.assertEqual((plan.read_bytes(), practice.read_bytes()), plan_and_practice)

        candidate.write_text(json.dumps(dict(proposed, socratic_levels={'joins': 3})), encoding='utf-8')
        self.cli('save', '--journey', self.journey, '--input', candidate,
                 '--expected-sha256', resumed['sha256'], status=2)
        self.assertEqual(self.cli('show', '--journey', self.journey), resumed)
