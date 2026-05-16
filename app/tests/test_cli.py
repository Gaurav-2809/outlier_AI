import json
import subprocess
import sys


def test_cli_generates_summary(tmp_path):
    repo = tmp_path/"repo"
    repo.mkdir()

    source = repo/"main.py"
    source.write_text("print('hello')\n")

    output_dir = tmp_path / "out"

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "repo_metrics.cli",
            "--repo",
            str(repo),
            "--output",
            str(output_dir),
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0

    summary = output_dir /