"""Real alphanumeric student IDs must obey the same roster and lock rules as numeric IDs."""

from pathlib import Path
import subprocess
import tempfile
import unittest

from labkit.git_gate import check_after_lock, check_member_reports, team_members


class AlphanumericMssvTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)

    def roster(self, ids):
        lines = ['## Thành viên', '', '| MSSV | Họ và tên | Mã vai | Phần việc |',
                 '| --- | --- | --- | --- |']
        lines.extend(f'| {ident} | Student {i} | P{i} | QC |' for i, ident in enumerate(ids, 1))
        (self.root / 'TEAM.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')

    def report(self, ident, name='Student'):
        relative = f'report/team/{ident}_{name}.md'
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('Individual report\n', encoding='utf-8')
        return relative

    def git(self, *args):
        return subprocess.run(['git', '-C', str(self.root), *args],
                              check=True, capture_output=True, text=True)

    def lock(self):
        self.git('init', '-q')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('add', 'TEAM.md')
        self.git('commit', '-qm', 'Locked roster')
        self.git('tag', 'lock-d25')

    def test_real_alphanumeric_ids_and_numeric_ids_match_their_reports(self):
        ids = ['2A202603183', '2A202603192', '101']
        self.roster(ids)
        reports = {self.report(ident) for ident in ids}
        self.assertEqual(team_members(self.root), set(ids))
        check_member_reports(self.root, reports)
        with self.assertRaisesRegex(ValueError, '2A202603192'):
            check_member_reports(self.root, reports - {'report/team/2A202603192_Student.md'})

    def test_alphanumeric_reports_are_allowed_after_lock(self):
        self.roster(['2A202603183'])
        self.lock()
        report = self.report('2A202603183')
        self.git('add', report)
        self.git('commit', '-qm', 'Add individual report')
        check_after_lock(self.root, 'HEAD')
        check_member_reports(self.root, {report})

    def test_duplicate_alphanumeric_reports_are_rejected(self):
        self.roster(['2A202603183'])
        reports = {self.report('2A202603183', 'First'), self.report('2A202603183', 'Second')}
        with self.assertRaisesRegex(ValueError, 'nhiều báo cáo'):
            check_member_reports(self.root, reports)

    def test_invalid_student_ids_are_rejected(self):
        for ident in ['abc', '../123', '2A/123', '2A 123', '2A-123']:
            with self.subTest(ident=ident):
                self.roster([ident])
                with self.assertRaises(ValueError):
                    team_members(self.root)

    def test_alphanumeric_support_does_not_allow_locked_roster_changes(self):
        self.roster(['2A202603183'])
        self.lock()
        self.roster(['2A202603192'])
        self.git('add', 'TEAM.md')
        self.git('commit', '-qm', 'Change locked roster')
        with self.assertRaisesRegex(ValueError, 'TEAM.md'):
            check_after_lock(self.root, 'HEAD')


if __name__ == '__main__':
    unittest.main()
