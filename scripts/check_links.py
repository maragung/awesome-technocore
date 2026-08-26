#!/usr/bin/env python3
"""Check that every external link in README.md resolves.

Stdlib only. Domains in SKIP_DOMAINS are ignored by default (bot-blocked
sites like X produce false negatives); pass --all to check them anyway.
"""

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
SKIP_DOMAINS = {"x.com", "twitter.com", "dev.to"}
TIMEOUT = 15


def extract_links(text: str) -> list[str]:
    raw = re.findall(r"https?://[^\s)\]>\"']+", text)
    seen: dict[str, None] = {}
    for link in raw:
        link = link.rstrip(".,;")
        seen.setdefault(link)
    return list(seen)


def check(url: str) -> int:
    request = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "awesome-technocore-link-checker/1.0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            return response.status
    except urllib.error.HTTPError as error:
        if error.code in (403, 405, 501):
            get_request = urllib.request.Request(
                url,
                headers={"User-Agent": "awesome-technocore-link-checker/1.0"},
            )
            try:
                with urllib.request.urlopen(get_request, timeout=TIMEOUT) as response:
                    return response.status
            except urllib.error.HTTPError as get_error:
                return get_error.code
        return error.code


def main() -> int:
    check_all = "--all" in sys.argv
    links = extract_links(README.read_text(encoding="utf-8"))
    failures: list[tuple[str, int | str]] = []
    skipped = 0
    for link in links:
        domain = link.split("/")[2] if "://" in link else ""
        if not check_all and any(domain == s or domain.endswith("." + s) for s in SKIP_DOMAINS):
            skipped += 1
            continue
        status: int | str
        try:
            status = check(link)
        except Exception as error:  # noqa: BLE001
            status = str(error)[:60]
        ok = isinstance(status, int) and 200 <= status < 400
        print(f"{'PASS' if ok else 'FAIL'} {status!s:>4}  {link}")
        if not ok:
            failures.append((link, status))
    print(f"\nchecked={len(links) - skipped} skipped={skipped} failures={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
