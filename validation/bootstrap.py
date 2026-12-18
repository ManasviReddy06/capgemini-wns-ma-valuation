"""Recreate omitted simulation caches without overwriting published inputs."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    from src import risk
    from src import stress
    from src.retrospective import verify

    base = risk.O
    stress_dir = stress.O
    hashes = json.loads(Path("data/post/freeze.json").read_text())
    with TemporaryDirectory() as work:
        try:
            risk.O = Path(work) / "risk"
            stress.O = Path(work) / "stress"
            stress.O.mkdir()
            if any(not (base / key).exists() for key in ("draws.parquet", "risk.html")):
                risk.run(100000)
                for key in ("draws.parquet", "risk.html"):
                    target = base / key
                    content = (risk.O / key).read_bytes()
                    if hashlib.sha256(content).hexdigest() != hashes[target.as_posix()]:
                        raise ValueError(f"{key} differs from original freeze. Check Python, OS and dependency pins.")
                    if not target.exists():
                        target.write_bytes(content)
            npv = stress_dir / "npv.csv"
            if not npv.exists():
                stress.mc()
                npv.write_bytes((stress.O / "npv.csv").read_bytes())
        finally:
            risk.O = base
            stress.O = stress_dir
    print(f"Validated {verify()} original and amended file entries.")


if __name__ == "__main__":
    main()
