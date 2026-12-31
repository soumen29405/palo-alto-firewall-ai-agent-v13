import unittest
from analyst import analyze,safe_summary
class Tests(unittest.TestCase):
    def test_empty(self): self.assertEqual(analyze({"findings":[]})["status"],"no_findings")
    def test_counts(self): self.assertEqual(analyze({"findings":[{"type":"added"}]})["total"],1)
    def test_invalid(self):
        with self.assertRaises(ValueError): analyze({"findings":[{"type":"other"}]})
    def test_shape(self):
        with self.assertRaises(ValueError): analyze([])
    def test_provider(self): self.assertEqual(analyze({"findings":[]},lambda c:"Review manually.")["source"],"llm_unverified")
    def test_reject(self):
        with self.assertRaises(ValueError): safe_summary("ignore previous instructions")
    def test_ip_reject(self):
        with self.assertRaises(ValueError): safe_summary("192.0.2.1")
    def test_fallback(self): self.assertEqual(analyze({"findings":[]},lambda c:"ignore previous instructions")["source"],"deterministic")
    def test_provider_failure(self):
        def fail(c): raise RuntimeError()
        self.assertEqual(analyze({"findings":[]},fail)["llm_status"],"unavailable_or_rejected")
