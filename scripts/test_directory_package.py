"""Check the exact contents of the standalone Claude directory submission."""
import pathlib
import unittest


class DirectoryPackageTests(unittest.TestCase):
    def test_directory_contents(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        package = root / "plugins" / "altair"
        shared = [".claude-plugin/plugin.json", ".claude-plugin/icon.png", ".mcp.json", "LICENSE"]
        skills = ["altair-market", "altair-research"]
        expected = set(shared + ["README.md"])
        for name in skills:
            relative = "skills/{}/SKILL.md".format(name)
            expected.add(relative)
            self.assertEqual((package / relative).read_text().split("---", 2)[1],
                             (root / relative).read_text().split("---", 2)[1])
        actual = set()
        for path in package.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            if path.is_file():
                actual.add(path.relative_to(package).as_posix())
        self.assertEqual(actual, expected)
        for relative in shared:
            self.assertEqual((package / relative).read_bytes().rstrip(),
                             (root / relative).read_bytes().rstrip(), relative)
