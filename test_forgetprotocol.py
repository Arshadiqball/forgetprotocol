import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forgetprotocol

class ForgetProtocolTests(unittest.TestCase):
    def test_forget_removes_body_and_leaves_reason(self):
        store = forgetprotocol.fresh()
        forgetprotocol.remember(store, "city", "Lisbon", "ada")
        forgetprotocol.forget(store, "city", "no longer relevant", "ada")
        recalled = forgetprotocol.recall(store, "city")
        self.assertTrue(recalled["forgotten"])
        self.assertEqual(recalled["reason"], "no longer relevant")
        self.assertNotIn("body", recalled)
        self.assertNotIn("city", store["live"])

    def test_live_recall(self):
        store = forgetprotocol.fresh()
        forgetprotocol.remember(store, "city", "Lisbon", "ada")
        self.assertEqual(forgetprotocol.recall(store, "city")["body"], "Lisbon")

    def test_forget_missing_key(self):
        with self.assertRaises(KeyError):
            forgetprotocol.forget(forgetprotocol.fresh(), "missing", "because", "ada")

    def test_remember_after_forget_rejected(self):
        store = forgetprotocol.fresh()
        forgetprotocol.remember(store, "city", "Lisbon", "ada")
        forgetprotocol.forget(store, "city", "because", "ada")
        with self.assertRaises(RuntimeError):
            forgetprotocol.remember(store, "city", "Porto", "ada")

    def test_blank_reason_rejected(self):
        store = forgetprotocol.fresh()
        forgetprotocol.remember(store, "city", "Lisbon", "ada")
        with self.assertRaises(ValueError):
            forgetprotocol.forget(store, "city", "  ", "ada")

if __name__ == "__main__":
    unittest.main()
