# Created and owned by Shoukhin.
import unittest,tempfile
from unittest.mock import patch
import core
class Tests(unittest.TestCase):
    def test_memory(self):
        r=core.parse_linux_memory("MemTotal: 100 kB\nMemAvailable: 25 kB\n")
        self.assertEqual(r,{"supported":True,"total_bytes":102400,"available_bytes":25600})
    def test_missing(self):
        with self.assertRaises(ValueError):core.parse_linux_memory("MemTotal: 1 kB\n")
    def test_invalid(self):
        with self.assertRaises(ValueError):core.parse_linux_memory("MemTotal: 1 kB\nMemAvailable: 2 kB")
    def test_duplicate(self):
        with self.assertRaises(ValueError):core.parse_linux_memory("MemTotal: 10 kB\nMemTotal: 10 kB\nMemAvailable: 2 kB")
    def test_unsupported(self):
        with patch("core.platform.system",return_value="Other"):self.assertFalse(core.memory_status()["supported"])
    def test_cpu(self):
        r=core.cpu_status();self.assertIn("logical_cpu_count",r);self.assertNotIn("hostname",r)
    def test_volume(self):
        with tempfile.TemporaryDirectory() as d:
            r=core.volume_status(d);self.assertGreater(r["total_bytes"],0);self.assertGreaterEqual(r["free_bytes"],0);self.assertNotIn("path",r)
    def test_live_memory(self):
        r=core.memory_status();self.assertIs(type(r["supported"]),bool)
        if r["supported"]:self.assertLessEqual(r["available_bytes"],r["total_bytes"])
