"""Offline intake checks. Full accounting validation belongs to later phases."""
from datetime import date
from decimal import Decimal

CUTOFF = date(2025, 7, 7)


def check(row, dataset, sources):
    layer = row["layer"]
    day = date.fromisoformat(row["published"])
    if dataset != {"standalone":"original", "deal":"original", "post":"post"}.get(layer):
        raise ValueError("wrong dataset")
    if (day > CUTOFF) != (layer == "post") or (day == CUTOFF and layer == "standalone"):
        raise ValueError("information leakage")
    if row["status"] == "missing":
        if row["value"] != "":
            raise ValueError("missing value populated")
        return
    if row["status"] != "present" or not row["value"] or not Decimal(row["value"]).is_finite():
        raise ValueError("invalid observation")
    if row["kind"] == "calculated":
        if not row["parents"] or not row["rule"]:
            raise ValueError("missing lineage")
    elif row["kind"] in {"reported", "management_forecast", "analyst_assumption"}:
        if row["source_id"] not in sources or not row["locator"].strip():
            raise ValueError("missing citation")
    else:
        raise ValueError("unknown kind")
