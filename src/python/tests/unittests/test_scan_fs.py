import json
import subprocess
import sys
from pathlib import Path


def test_scan_fs_excludes_synology_metadata_at_every_level(tmp_path):
    (tmp_path / "@eaDir").mkdir()
    (tmp_path / "@eaDir" / "thumbnail").write_text("metadata")
    release = tmp_path / "release"
    release.mkdir()
    (release / "@eaDir").mkdir()
    (release / "@eaDir" / "episode.mkv").write_text("metadata")
    (release / "episode.mkv").write_text("video")
    script = Path(__file__).resolve().parents[2] / "scan_fs.py"
    result = subprocess.run([sys.executable, str(script), str(tmp_path)],
                            check=True, capture_output=True, text=True)
    roots = json.loads(result.stdout)
    assert [entry["name"] for entry in roots] == ["release"]
    assert [entry["name"] for entry in roots[0]["children"]] == ["episode.mkv"]
