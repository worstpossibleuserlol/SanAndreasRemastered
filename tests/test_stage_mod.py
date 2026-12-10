from __future__ import annotations

import importlib.util
import stat
import tempfile
import unittest
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("stage_mod", ROOT / "scripts" / "stage-mod.py")
assert SPEC and SPEC.loader
stage_mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(stage_mod)


class StageModTests(unittest.TestCase):
    def test_rejects_parent_path(self):
        with self.assertRaises(stage_mod.StageError):
            stage_mod.safe_path("../../outside.dff")

    def test_rejects_absolute_path(self):
        with self.assertRaises(stage_mod.StageError):
            stage_mod.safe_path("/absolute/file.dff")

    def test_allows_expected_asset_extension(self):
        stage_mod.validate_file(PurePosixPath("models/car.dff"))

    def test_rejects_native_library(self):
        with self.assertRaises(stage_mod.StageError):
            stage_mod.validate_file(PurePosixPath("lib/injected.so"))

    def test_stages_valid_zip(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            archive_path = root / "valid.zip"
            output = root / "output"
            output.mkdir()
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("models/car.dff", b"DFF")
                archive.writestr("data/roads.ipl", b"IPL")
            count, size = stage_mod.extract_zip(archive_path, output)
            self.assertEqual(count, 2)
            self.assertEqual(size, 6)
            self.assertEqual((output / "models/car.dff").read_bytes(), b"DFF")

    def test_rejects_zip_path_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            archive_path = root / "bad.zip"
            output = root / "output"
            output.mkdir()
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("../escape.dff", b"bad")
            with self.assertRaises(stage_mod.StageError):
                stage_mod.extract_zip(archive_path, output)

    def test_rejects_zip_symlink(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            archive_path = root / "link.zip"
            output = root / "output"
            output.mkdir()
            info = zipfile.ZipInfo("linked.dff")
            info.create_system = 3
            info.external_attr = (stat.S_IFLNK | 0o777) << 16
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr(info, "../outside.dff")
            with self.assertRaises(stage_mod.StageError):
                stage_mod.extract_zip(archive_path, output)


if __name__ == "__main__":
    unittest.main()
