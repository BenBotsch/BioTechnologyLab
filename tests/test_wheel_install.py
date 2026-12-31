"""The package must work as a wheel, without the source tree around it."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*command: str | Path, cwd: Path) -> str:
    """Run a command outside the project environment and return its output."""
    env = {k: v for k, v in os.environ.items() if k not in {"VIRTUAL_ENV", "PYTHONPATH"}}
    result = subprocess.run(
        [str(part) for part in command],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout.strip()


def test_wheel_install_smoke(tmp_path: Path) -> None:
    uv = shutil.which("uv")
    assert uv, "uv is required to build the wheel"
    dist = tmp_path / "dist"
    # Without build isolation the locked build backend of this environment is used.
    run(
        uv,
        "build",
        "--wheel",
        "--no-build-isolation",
        "--python",
        sys.executable,
        "--out-dir",
        dist,
        cwd=ROOT,
    )
    (wheel,) = dist.glob("*.whl")

    venv = tmp_path / "venv"
    run(uv, "venv", "--no-project", "--python", sys.executable, venv, cwd=tmp_path)
    python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    # Without an index, a dependency that is missing fails the installation.
    run(uv, "pip", "install", "--no-cache", "--no-index", "--python", python, wheel, cwd=tmp_path)

    code = "import biotechnologylab as b; print(b.__file__); print(b.__version__)"
    location, version = run(python, "-I", "-c", code, cwd=tmp_path).splitlines()
    assert Path(location).resolve().is_relative_to(venv.resolve())
    assert (Path(location).parent / "py.typed").is_file()
    assert wheel.name.startswith(f"biotechnologylab-{version}-")
