"""Static package and synchronization checks; not live model evaluations."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'project-intern'

class PackageTests(unittest.TestCase):
    def test_manifest(self):
        text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\n'))
        front = text.split('---\n', 2)[1]
        fields = dict(re.findall(r'^([a-z-]+): (.+)$', front, re.M))
        self.assertEqual(fields['name'], SKILL.name)
        self.assertRegex(fields['name'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
        self.assertLessEqual(len(fields['name']), 64)
        self.assertTrue(0 < len(fields['description']) <= 1024)
        self.assertLessEqual(len(fields['compatibility']), 500)
        self.assertEqual(fields['license'], 'MIT')
        self.assertIn('version: "1.0.0"', front)
        self.assertLess(len(text.splitlines()), 500)

    def test_reference_and_asset_coverage(self):
        main = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
        refs = set(re.findall(r'\]\((references/[^)]+\.md)\)', main))
        actual = {p.relative_to(SKILL).as_posix() for p in (SKILL/'references').glob('*.md')}
        self.assertEqual(refs, actual)
        self.assertEqual(len(actual), 22)
        all_text = '\n'.join(p.read_text(encoding='utf-8') for p in SKILL.rglob('*.md'))
        for asset in (SKILL/'assets').glob('*.md'):
            self.assertIn(asset.name, all_text.replace(asset.read_text(encoding='utf-8'), ''))

    def test_relative_markdown_links(self):
        for p in ROOT.rglob('*.md'):
            # This project uses simple Markdown links; ignore examples inside code fences.
            prose = re.sub(r'```.*?```', '', p.read_text(encoding='utf-8'), flags=re.S)
            for link in re.findall(r'\]\(([^)]+)\)', prose):
                if link.startswith(('https://', 'http://', '#', 'mailto:')):
                    continue
                dest = link.split('#', 1)[0]
                with self.subTest(file=p.relative_to(ROOT), link=link):
                    self.assertTrue((p.parent / dest).exists())

    def test_single_entry_point_and_no_symlinks(self):
        self.assertEqual(list(ROOT.rglob('SKILL.md')), [SKILL/'SKILL.md'])
        self.assertFalse(any(p.is_symlink() for p in ROOT.rglob('*')))
        self.assertEqual((ROOT/'LICENSE').read_bytes(), (SKILL/'LICENSE').read_bytes())
        self.assertIn((ROOT/'LICENSE').read_text(encoding='utf-8').strip(), (ROOT/'CHATBOT_SKILL.md').read_text(encoding='utf-8'))

    def test_handover_matches_template(self):
        def block(p):
            return re.search(r'```text\n(PROJECT-INTERN HANDOVER v1.*?END PROJECT-INTERN HANDOVER)\n```', p.read_text(encoding='utf-8'), re.S).group(1)
        self.assertEqual(block(SKILL/'references/implementation-planning.md'), block(SKILL/'assets/handover-template.md'))
        self.assertEqual(block(ROOT/'CHATBOT_SKILL.md'), block(SKILL/'assets/handover-template.md'))

    def test_chatbot_generated_file(self):
        result = subprocess.run([sys.executable, str(ROOT/'tools/build_chatbot.py'), '--check'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_state_and_execution_boundaries(self):
        text = (SKILL/'SKILL.md').read_text(encoding='utf-8')
        for term in ('PHASE.md', 'COMPLETED_FEATURES.md', 'explicit approval', '.gitkeep', 'Critical failures', 'standing', 'No automatic progression'):
            self.assertIn(term, text)
        chat = (ROOT/'CHATBOT_SKILL.md').read_text(encoding='utf-8')
        for term in ('planning only', 'Do not create', 'not execution authorization', '1.0.0', 'backend first'):
            self.assertIn(term, chat)
        self.assertNotRegex(chat, r'\]\((?:\.\./)?(?:references|assets)/')

    def test_docs_and_scenarios(self):
        for path in ('README.md', 'LICENSE', 'CHANGELOG.md', 'CONTRIBUTING.md', 'docs/installation.md', 'docs/usage-examples.md', 'docs/architecture.md', 'docs/compatibility.md', 'docs/sources.md'):
            self.assertTrue((ROOT/path).is_file(), path)
        cases = list((ROOT/'tests').glob('*-tests.md'))
        self.assertEqual(len(cases), 8)
        for p in cases:
            self.assertIn('Expected', p.read_text(encoding='utf-8'))

if __name__ == '__main__':
    unittest.main()
