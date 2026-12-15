import hashlib
import tempfile
import unittest
from pathlib import Path

from checkpoint import load_verified_state


class CheckpointBoundaryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "fixture.bin"
        self.fixture = b"synthetic loader fixture; not model data"
        self.path.write_bytes(self.fixture)
        self.digest = hashlib.sha256(self.fixture).hexdigest()
        self.loaded = False

    def fake_loader(self, source, *, map_location, weights_only):
        self.loaded = True
        self.assertEqual(source.read(), self.fixture)
        self.assertEqual(map_location, "cpu")
        self.assertIs(weights_only, True)
        return {"model_state_dict": {"fixture": 1}}

    def test_missing_and_wrong_digests_never_invoke_the_loader(self):
        for digest in (None, "x" * 64, "0" * 64):
            with self.assertRaises(ValueError):
                load_verified_state(self.path, digest, self.fake_loader)
            self.assertFalse(self.loaded)

    def test_verified_bytes_reach_loader_with_tensor_only_mode(self):
        self.assertEqual(load_verified_state(self.path, self.digest, self.fake_loader), {"fixture": 1})
        self.assertTrue(self.loaded)


if __name__ == "__main__":
    unittest.main()
