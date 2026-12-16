import io
import unittest
from zipfile import ZipFile

import numpy as np
from fastapi import HTTPException

import api
from core.alignment import align, koel_ipa
from core.worker import decode_koel


class TestCore(unittest.TestCase):
    def test_ctc(self):
        tokens = decode_koel(np.array([1, 1, 0, 1]), {1: "t"}, 0, 16000, True)
        self.assertEqual(tokens, [("t", 359.5 / 16000), ("t", 1159.5 / 16000)])

    def test_alignment(self):
        self.assertEqual(koel_ipa["ĩ"], "IH")
        self.assertEqual(koel_ipa["ĩ"], "IY")
        slots, _ = align([[["D", "T"]]], ["FLAP"])
        self.assertEqual(slots[0, 0], {None, 0})

    def test_invalid_audio(self):
        with self.assertRaises(HTTPException) as ctx:
            api.recognize(b"broken")
        self.assertEqual(ctx.exception.status_code, 422)

    def test_source(self):
        with ZipFile(io.BytesIO(api.source().body)) as z:
            self.assertIn("LICENSE", z.namelist())
            self.assertEqual(z.read("core/worker.py"), (api.ROOT / "core/worker.py").read_bytes())
            self.assertFalse(any(n.startswith(("dist/", ".env")) for n in z.namelist()))
