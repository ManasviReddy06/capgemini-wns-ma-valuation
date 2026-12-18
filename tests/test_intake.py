import csv
from pathlib import Path
import pytest
from src.intake import check

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = dict(layer="standalone", published="2025-07-06", status="present",
              value="0", kind="reported", source_id="fixture", locator="test",
              parents="", rule="")


def test_headers():
    fields = "record_id entity metric start end published layer kind basis standard currency unit scale value status source_id locator parents rule scenario".split()
    for name in ("original", "post"):
        with (ROOT / "data" / name / "facts.csv").open(encoding="utf8") as f:
            assert next(csv.reader(f)) == fields


@pytest.mark.parametrize("changes", [
    dict(published="2025-07-07"), dict(layer="deal", published="2025-07-08"),
    dict(layer="post", published="2025-10-17"), dict(value="NaN"),
    dict(status="missing"), dict(source_id="unknown"), dict(locator=""),
    dict(kind="calculated"), dict(value="")
])
def test_reject(changes):
    with pytest.raises(ValueError):
        check(SAMPLE | changes, "original", {"fixture"})


def test_allowed():
    for changes in [{}, dict(status="missing", value=""),
                    dict(layer="deal", published="2025-07-07")]:
        check(SAMPLE | changes, "original", {"fixture"})
    check(SAMPLE | dict(layer="post", published="2025-10-17"), "post", {"fixture"})


def test_stack():
    import pandas, numpy, scipy, plotly, streamlit, xlsxwriter, openpyxl, docx, pptx
