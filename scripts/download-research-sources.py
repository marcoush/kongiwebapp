"""Download only the source URLs already recorded in the research manifest."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import hashlib
import json
import re
import argparse

ROOT = Path(__file__).resolve().parents[1]
DEST = (ROOT / "knowledge/sources").resolve()
MANIFEST = DEST / "manifest.json"
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
parser = argparse.ArgumentParser()
parser.add_argument("--ids", nargs="*")
selected = parser.parse_args().ids

def download(source):
    if selected is not None and source["id"] not in selected:
        return source
    existing = DEST / source.get("local_file", "__missing__")
    if existing.is_file() and source.get("sha256"):
        return source
    url = source.get("download_url", source["url"])
    if not url.startswith("https://"):
        source["download_status"] = "not_downloaded_non_https"
        return source
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=18) as response:
            body = response.read(12_000_001)
            final_url = response.geturl()
            mime = response.headers.get("Content-Type", "")
        if len(body) > 12_000_000:
            raise ValueError("Source exceeds 12MB safety limit")
        extension = ".pdf" if body.startswith(b"%PDF") else ".source.html"
        slug = re.sub(r"[^a-z0-9_-]", "-", source["id"].lower())
        path = (DEST / "archive" / (slug + extension)).resolve()
        if not path.is_relative_to(DEST):
            raise ValueError("Invalid destination")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)
        text = body.decode("utf-8", errors="ignore") if extension != ".pdf" else ""
        shell = len(body) < 20_000 and any(word in text.lower() for word in ["javascript is disabled", "javascript wurde deaktiviert", "bitte aktivieren sie javascript", "you need to enable javascript", "ohne javascript"])
        source.update({"local_file": path.relative_to(DEST).as_posix(), "sha256": hashlib.sha256(body).hexdigest(), "downloaded_at": "2026-11-23", "content_type": mime, "final_url": final_url, "download_status": "portal_shell_only" if shell else "downloaded_redirected_verify" if final_url != url else "downloaded"})
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as error:
        source["download_status"] = "failed"
        source["download_error"] = f"{type(error).__name__}: {error}"[:250]
    return source

with ThreadPoolExecutor(max_workers=8) as pool:
    manifest["sources"] = list(pool.map(download, manifest["sources"]))
MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
summary = {}
for source in manifest["sources"]:
    status = source.get("download_status", "unknown")
    summary[status] = summary.get(status, 0) + 1
print(json.dumps(summary))
