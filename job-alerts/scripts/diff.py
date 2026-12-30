"""Compare two complete exports of one saved query. No network or delivery."""
import json
import sys
from pathlib import Path


def compare(old, new):
    for page in (old, new):
        if page.get("complete") is not True or page.get("next_cursor"):
            raise ValueError("Finish the search before comparing.")
        if not page.get("filters") or not page.get("country") or not page.get("mode"):
            raise ValueError("Missing search metadata.")
        if page.get("mode") == "sample" and len({str(j["id"]) for j in page["jobs"]}) != page["sample"]["matched"]:
            raise ValueError("Incomplete sample.")
    if any(old[k] != new[k] for k in ("country", "mode", "filters")):
        raise ValueError("Use the same market, mode and filters.")
    seen = {str(j["id"]) for j in old["jobs"]}
    added = []
    for job in new["jobs"]:
        key = str(job["id"])
        if key not in seen:
            seen.add(key)
            added.append({k: job.get(k) for k in ("id", "title", "organization", "url")})
    return {"mode": new["mode"], "new_to_snapshot": added}


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 scripts/diff.py previous.json current.json")
    print(json.dumps(compare(*(json.loads(Path(f).read_text()) for f in sys.argv[1:])), indent=2))
