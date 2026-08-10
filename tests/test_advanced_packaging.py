import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "skills/image-to-editable-ppt/cli/editppt/runtime"
SKILL_ROOT = ROOT / "skills/image-to-editable-ppt"
sys.path.insert(0, str(RUNTIME))

from validate_pptx import quality_contract_violations  # noqa: E402


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "editppt.cli", *[str(arg) for arg in args]],
        cwd=RUNTIME.parent.parent,
        text=True,
        capture_output=True,
    )


class AdvancedPackagingProfileTest(unittest.TestCase):
    def test_prepare_selects_strict_builtin_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            source = tmp_path / "package.png"
            Image.new("RGB", (320, 180), "white").save(source)
            result = run_cli(
                "prepare",
                source,
                "--out-root",
                tmp_path / "runs",
                "--profile",
                "advanced-packaging",
                "--no-text-hints",
            )
            self.assertEqual(0, result.returncode, result.stderr)
            deck_path = Path(next(line for line in result.stdout.splitlines() if line.endswith("deck_manifest.json")))
            deck = json.loads(deck_path.read_text(encoding="utf-8"))
            self.assertEqual("advanced-packaging", deck["reconstruction_profile"])
            self.assertEqual(2, deck["max_concurrent_pages"])
            backend = deck["image_backend"]
            self.assertEqual("builtin-imagegen", backend["backend_id"])
            self.assertEqual([], backend["fallback_order"])
            self.assertEqual("stop-page", backend["fallback_policy"]["action"])
            self.assertIsNone(backend["fallback_command"])
            request = json.loads((deck_path.parent / "pages/page_001/page_request.json").read_text(encoding="utf-8"))
            self.assertEqual("advanced-packaging", request["reconstruction_profile"])

            prompt_path = deck_path.parent / "pages/page_001/worker-prompt.md"
            prompt = subprocess.run(
                [
                    sys.executable,
                    SKILL_ROOT / "scripts/build-page-worker-prompt.py",
                    deck_path.parent,
                    "--page",
                    "page_001",
                    "--out",
                    prompt_path,
                ],
                cwd=ROOT,
                text=True,
                capture_output=True,
            )
            self.assertEqual(0, prompt.returncode, prompt.stderr)
            prompt_text = prompt_path.read_text(encoding="utf-8")
            self.assertIn("advanced-packaging.md", prompt_text)
            self.assertIn("never call editppt image", prompt_text)
            self.assertNotIn("Every non-text foreground visual object must be separated", prompt_text)

    def test_advanced_profile_rejects_cli_backend(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "package.png"
            Image.new("RGB", (320, 180), "white").save(source)
            result = run_cli(
                "prepare",
                source,
                "--out-root",
                Path(tmp) / "runs",
                "--profile",
                "advanced-packaging",
                "--image-backend",
                "editppt-image-cli",
                "--no-text-hints",
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("requires the strict builtin-imagegen backend", result.stderr)

    def test_source_preserved_sem_raster_is_allowed_with_approval(self):
        manifest = {
            "visual_inventory": [
                {
                    "id": "sem",
                    "description": "SEM micrograph, source-preserving raster evidence",
                    "decision": "keep source-preserving raster",
                    "path": "assets/sem.png",
                }
            ],
            "asset_provenance": [
                {
                    "path": "assets/sem.png",
                    "source_type": "user-approved-rasterization",
                    "source": "source.png",
                    "provenance_note": "source-preserving raster; measured SEM texture and defects should not be redrawn",
                    "approval_note": "Preserve the supplied SEM evidence for visual fidelity.",
                }
            ],
            "background_strategy": {"mode": "native-or-script", "comparison_note": "checked"},
            "quality_checks": {
                "font_size_calibrated": True,
                "visual_inventory_matched": True,
                "background_strategy_checked": True,
                "shape_corner_geometry_checked": True,
            },
            "shapes": [],
        }
        self.assertEqual([], quality_contract_violations(manifest))

    def test_strict_builtin_contract_rejects_cli_fallback_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            page_dir = Path(tmp) / "page_001"
            page_dir.mkdir()
            (page_dir / "imagegen-jobs.json").write_text('{"schema_version": 1, "jobs": []}\n', encoding="utf-8")
            (page_dir / "page_request.json").write_text(
                json.dumps(
                    {
                        "reconstruction_profile": "advanced-packaging",
                        "image_backend": {
                            "backend_id": "builtin-imagegen",
                            "fallback_order": [],
                            "fallback_policy": {"on": [], "action": "stop-page"},
                        },
                    }
                ),
                encoding="utf-8",
            )
            source = Path(tmp) / "generated.png"
            Image.new("RGB", (12, 12), "red").save(source)
            result = run_cli(
                "image",
                "import",
                page_dir,
                "--job-id",
                "fallback",
                "--source-image",
                source,
                "--dest",
                "assets/fallback.png",
                "--backend",
                "codex-oauth",
                "--fallback-reason",
                "tool-error",
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("not permitted", result.stderr)


if __name__ == "__main__":
    unittest.main()
