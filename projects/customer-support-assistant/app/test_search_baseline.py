import importlib.util
import sys
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).with_name("search_baseline.py")
SPEC = importlib.util.spec_from_file_location("search_baseline", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class SearchBaselineTest(unittest.TestCase):
    def assert_top_result(self, query: str, expected_filename: str) -> None:
        results = MODULE.search(query)
        self.assertTrue(results, f"No result for {query!r}")
        self.assertEqual(expected_filename, results[0].path.name)

    def test_invite_member(self):
        self.assert_top_result("如何邀请团队成员", "invite-members.md")

    def test_reset_password(self):
        self.assert_top_result("忘记密码怎么办", "reset-password.md")

    def test_refund(self):
        self.assert_top_result("退款多久到账", "refund-policy.md")

    def test_unknown_question_returns_no_result(self):
        self.assertEqual([], MODULE.search("火星基地怎么部署"))


if __name__ == "__main__":
    unittest.main()
