import io
import unittest
from zipfile import ZipFile

import api
from scripts.package import SOURCES


class TestCore(unittest.TestCase):
    def test_source(self):
        with ZipFile(io.BytesIO(api.source().body)) as z:
            self.assertEqual(set(z.namelist()), set(SOURCES))
            for name in SOURCES:
                self.assertEqual(z.read(name), (api.ROOT / name).read_bytes())
            self.assertIn("core/german/worker.py", SOURCES)
            self.assertIn("runtimes/german/uv.lock", SOURCES)

    def test_schema(self):
        routes = api.app.openapi()["paths"]
        for path in ("/v1/de/phonemes", "/v1/phonemes"):
            self.assertIn("audio/wav", routes[path]["post"]["requestBody"]["content"])
        self.assertIn("/v1/languages", routes)

    def test_ctc_repeat_and_blank(self):
        import numpy as np
        from core.worker import decode_koel
        from core.alignment import koel_ipa
        for phone in koel_ipa:
            ids = np.ones(4, dtype=int)
            ids[-2] = 0
            decoded = decode_koel(ids, {1: phone}, 0, 16000, True)
            self.assertEqual([p for p, _ in decoded], [phone, phone])
            self.assertLess(decoded[0][1], decoded[1][1])

    def test_alignment_preserves_ambiguity(self):
        from core.alignment import align, koel_ipa
        for phone in set(koel_ipa.values()):
            slots, _ = align([[[phone, phone]]], [phone])
            self.assertEqual(slots[0, 0], {None, 0})

    def test_empty_audio(self):
        from fastapi import HTTPException
        with self.assertRaises(HTTPException) as ctx:
            api.recognize(bytes())
        self.assertEqual(ctx.exception.status_code, 422)
