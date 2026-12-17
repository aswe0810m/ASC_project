#!/usr/bin/env python3
"""NVD 목록에서 아직 DB에 없는 CVE를 찾고, 패치 커밋을 로컬 저장소에서 확인한다.

준비: NVD API 응답을 한 폴더에 받아 둔다 (파일 이름이 라이브러리 이름으로 시작해야 한다).

    curl -o nvd/libtiff.json "https://services.nvd.nist.gov/rest/json/cves/2.0?virtualMatchString=cpe:2.3:a:libtiff:libtiff&resultsPerPage=2000"
    curl -o nvd/libpng.json "https://services.nvd.nist.gov/rest/json/cves/2.0?virtualMatchString=cpe:2.3:a:libpng:libpng&resultsPerPage=2000"
    curl -o nvd/libjpeg-turbo.json "https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=libjpeg-turbo&resultsPerPage=2000"

사용법:
    python3 db/tools/nvd_candidates.py list nvd/            # 후보 목록과 개수
    python3 db/tools/nvd_candidates.py show nvd/ CVE-...    # NVD 설명 + 커밋 메시지 + diff

라이브러리 저장소는 이 저장소 옆의 imageLib/ 아래에 있다고 본다.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

DB = Path(__file__).resolve().parent.parent
REPOS = DB.parent.parent / "imageLib"
LIBS = ["libtiff", "libpng", "libjpeg-turbo"]
HEX = re.compile(r"/(?:-/)?commit/([0-9a-f]{7,40})")
SRC = (".c", ".h", ".cc", ".asm", ".S", ".inc")
NONCORE_JPEG = ("rd", "wr", "cjpeg", "djpeg", "jpegtran", "tjbench", "cdjpeg", "tjexample",
                "example", "tjunittest")


def git(lib, *args):
    r = subprocess.run(["git", "-C", str(REPOS / lib), *args], capture_output=True, text=True,
                       errors="replace")
    return r.stdout if r.returncode == 0 else ""


def kind(lib, files):
    """커밋이 건드린 파일로 핵심 코드 수정인지 본다."""
    src = [f for f in files if f.endswith(SRC)]
    if not src:
        return "none"

    def core(f):
        if lib == "libtiff":
            return f.startswith("libtiff/")
        if lib == "libpng":
            return "/" not in f or f.split("/")[0] in ("arm", "intel", "mips", "powerpc", "loongarch", "riscv")
        return not f.split("/")[-1].startswith(NONCORE_JPEG)

    return "core" if any(core(f) for f in src) else "noncore"


def candidates(nvd_dir):
    have = {p.stem for p in (DB / "records").glob("*.yml")}
    out, seen = [], set()
    for path in sorted(Path(nvd_dir).glob("*.json")):
        lib = next((l for l in sorted(LIBS, key=len, reverse=True) if path.name.startswith(l)), None)
        if lib is None:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for item in data.get("vulnerabilities", []):
            cve = item["cve"]
            cid = cve["id"]
            desc = next((d["value"] for d in cve.get("descriptions", []) if d["lang"] == "en"), "")
            if cid in seen or cid in have or desc.startswith("Rejected"):
                continue
            if lib == "libjpeg-turbo" and "libjpeg-turbo" not in desc.lower():
                continue
            seen.add(cid)
            hashes = []
            for ref in cve.get("references", []):
                m = HEX.search(ref["url"])
                if m and m.group(1) not in hashes:
                    hashes.append(m.group(1))
            hashes += git(lib, "log", "--all", "--format=%H", "-i", f"--grep={cid}").split()
            commits = []
            for h in hashes:
                full = git(lib, "rev-parse", "--verify", "--quiet", h + "^{commit}").strip()
                if full and full not in commits:
                    commits.append(full)
            kinds = [kind(lib, git(lib, "show", "--format=", "--name-only", h).split()) for h in commits]
            cwes = sorted({d["value"] for w in cve.get("weaknesses", []) for d in w["description"]})
            out.append(dict(cve=cid, lib=lib, published=cve.get("published", "")[:10], desc=desc,
                            cwe=cwes, commits=commits, kinds=kinds))
    return out


def cmd_list(nvd_dir):
    rows = candidates(nvd_dir)
    for lib in LIBS:
        mine = [r for r in rows if r["lib"] == lib]
        with_commit = [r for r in mine if any(k != "none" for k in r["kinds"])]
        core = [r for r in with_commit if "core" in r["kinds"]]
        print(f"# {lib}: DB에 없는 CVE {len(mine)}건, 소스 수정 커밋 확인 {len(with_commit)}건, 그중 핵심 코드 {len(core)}건")
        for r in sorted(with_commit, key=lambda r: r["cve"]):
            h = next(c for c, k in zip(r["commits"], r["kinds"]) if k != "none")
            subj = git(lib, "show", "-s", "--format=%s", h).strip()[:70]
            print(f"{r['cve']} {'/'.join(sorted(set(r['kinds']) - {'none'}))} {h[:9]} [{subj}]")


def cmd_show(nvd_dir, ids, max_diff=40):
    rows = {r["cve"]: r for r in candidates(nvd_dir)}
    for cid in ids:
        r = rows.get(cid)
        if r is None:
            print(f"########## {cid}: 후보에 없음 (이미 DB에 있거나 NVD 목록에 없음)")
            continue
        print("#" * 10, cid, r["lib"], r["published"], "CWE=" + ",".join(r["cwe"]))
        print("DESC:", r["desc"])
        for h, k in zip(r["commits"], r["kinds"]):
            if k == "none":
                continue
            msg = git(r["lib"], "show", "-s", "--format=%h %ad %s%n%b", "--date=short", h).strip()
            print("COMMIT:", " | ".join(l[:160] for l in msg.splitlines() if l.strip())[:900])
            diff = git(r["lib"], "show", "--format=", "-U1", h, "--", "*.c", "*.h").splitlines()
            diff = [l for l in diff if not l.startswith(("index ", "diff --git", "--- a/"))]
            print("\n".join(l[:160] for l in diff[:max_diff]))
            if len(diff) > max_diff:
                print(f"... ({len(diff) - max_diff}줄 더 있음)")
            break


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "list":
        cmd_list(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == "show":
        cmd_show(sys.argv[2], sys.argv[3:])
    else:
        print(__doc__)
        sys.exit(2)
