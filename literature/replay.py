"""Replay the text filters on a local bare, shallow snapshot of one repository."""
import csv
import re
import subprocess
import sys
from pathlib import Path
import fitz

HERE = Path(__file__).resolve().parent
PRIMARY = re.compile('(?is)(?:loewner|l.wner|l\\\\.{1,4}wner|hadamard|pole at infinity|exterior of (?:a |an )?convex|positive Green.{0,10}function|exterior (?:clamped|domain)).{0,230}?(?:biharmonic|clamped plate|bilaplacian|bi.harmonic)|(?:bi.?harmonic|clamped plate|bilaplacian).{0,230}?(?:loewner|l.wner|l\\\\.{1,4}wner|exterior of (?:a |an )?convex|pole at infinity|Hadamard|exterior domain)|1953.3.417|1953/3-2/pjm-v3-n2-p11|uniform (?:hydrostatic|biaxial|equi.?biaxial) tension.{0,110}?(?:convex|nonnegativ|positiv)|勒夫纳.{0,110}双调和|双调和.{0,110}凸曲线')
PREFILTER = re.compile(br"(?i)bi.?harmonic|clamped.?plate|bilaplacian|1953.3.417|1953/3-2/pjm-v3-n2-p11|biaxial|hydrostatic|" + "双调和".encode())
SECONDARY = re.compile('(?i)\\b(?:m|bi|poly|2)[- ]?harmonic\\s+(?:capacit|Robin)|2611\\.39554|(?:poly|bi)[- ]?harmonic[^\\n]{0,125}?(?:exterior|convex body|convex curve|capacitary|capacities)|(?:convex curve|convex body|exterior|capacitary)[^\\n]{0,125}?(?:poly|bi)[- ]?harmonic|(?:Loewner|L.wner)[^\\n]{0,100}?(?:Green.s? function|clamped|bilaplacian)|(?:bilaplacian|clamped|Green.s? function)[^\\n]{0,100}?(?:loewner|l.wner)')
KEYS = (b"harmonic", b"2611.39554", "löwner".encode(), b"loewner")


def rows(name):
    with (HERE / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check(repo, folder):
    command = ["git", "-C", str(Path(folder).resolve())]
    branches = {r["branch"]: r["tip"] for r in rows("branches.tsv") if r["repository"] == repo}
    if not branches:
        raise ValueError("No content scan for " + repo)
    heads = subprocess.check_output(command + ["for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads"])
    if branches != dict(s.split(" ", 1) for s in heads.decode().splitlines()):
        raise ValueError("Branch names or tips differ from the recorded snapshot")
    matches = set()
    total = 0
    with subprocess.Popen(command + ["cat-file", "--batch-all-objects", "--batch", "--unordered"],
                          stdout=subprocess.PIPE) as proc:
        while header := proc.stdout.readline():
            oid, kind, size = header.split()
            n = int(size)
            if kind != b"blob" or n > 30_000_000:
                if kind == b"blob":
                    total += 1
                while n:
                    block = proc.stdout.read(min(n, 65536))
                    if not block:
                        raise EOFError
                    n -= len(block)
                if proc.stdout.read(1) != b"\n":
                    raise ValueError("Unexpected record separator")
                continue
            total += 1
            data = proc.stdout.read(n)
            if len(data) != n or proc.stdout.read(1) != b"\n":
                raise EOFError
            if data.startswith(b"%PDF"):
                with fitz.open(stream=data, filetype="pdf") as doc:
                    text = "\n".join(p.get_text() for p in doc)
            elif b"\0" not in data[:8000]:
                text = data.decode("utf8","ignore")
            else:
                continue
            if PREFILTER.search(text.encode()) and PRIMARY.search(text):
                matches.add(("primary", oid.decode()))
            lower = data.lower() if not data.startswith(b"%PDF") else text.encode().lower()
            if any(key in lower for key in KEYS) and SECONDARY.search(text):
                matches.add(("secondary", oid.decode()))
        if proc.wait():
            raise RuntimeError("git cat-file failed")
    expected = {(r["pass"],r["blob"]) for r in rows("matches.tsv") if r["repository"] == repo}
    n = int(next(r["blobs"] for r in rows("coverage.tsv") if r["repository"] == repo))
    if total != n or matches != expected:
        raise ValueError((total, n, matches ^ expected))
    print(repo, len(branches), "branches,", total, "blobs,", len(matches), "matches")


if __name__ == "__main__":
    check(sys.argv[1], sys.argv[2])
