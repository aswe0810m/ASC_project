#!/usr/bin/env python3
"""db/records/*.yml 을 검사하고 db/views/patterns.md 를 만든다.

사용법 (저장소 루트에서):
    python3 db/tools/build.py
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

DB = Path(__file__).resolve().parent.parent
TAX = yaml.safe_load((DB / "taxonomy.yml").read_text(encoding="utf-8"))
LIBS = TAX["libraries"]

REQUIRED = [
    "cve", "library", "component", "function", "function_also", "root_cause",
    "root_cause_also", "effect", "vuln_function", "vuln_file", "entry", "trigger",
    "precondition", "patch_commit", "evidence", "source", "doc", "doc_verified_by",
    "record_by", "reviewed_by", "note",
]
VOCAB = {
    "library": set(LIBS),
    "component": set(TAX["components"]),
    "function": set(TAX["functions"]),
    "root_cause": set(TAX["root_causes"]),
    "effect": set(TAX["effects"]),
    "evidence": set(TAX["evidence"]),
    "source": set(TAX["sources"]),
}


def load():
    records, errors = [], []
    for path in sorted((DB / "records").glob("*.yml")):
        rec = yaml.safe_load(path.read_text(encoding="utf-8"))
        for key in REQUIRED:
            if key not in rec:
                errors.append(f"{path.name}: '{key}' 필드 없음")
        for key, allowed in VOCAB.items():
            if rec.get(key) not in allowed:
                errors.append(f"{path.name}: {key}={rec.get(key)!r} 는 taxonomy.yml 에 없음")
        for value in rec.get("function_also") or []:
            if value not in VOCAB["function"]:
                errors.append(f"{path.name}: function_also={value!r} 는 taxonomy.yml 에 없음")
        for value in rec.get("root_cause_also") or []:
            if value not in VOCAB["root_cause"]:
                errors.append(f"{path.name}: root_cause_also={value!r} 는 taxonomy.yml 에 없음")
        if rec.get("cve") != path.stem:
            errors.append(f"{path.name}: cve 값이 파일명과 다름")
        records.append(rec)
    return records, errors


def tag(rec):
    """표에 넣을 짧은 표기. 핵심 코드가 아니면 꼬리표를 붙인다."""
    short = rec["cve"].replace("CVE-", "")
    mark = {"core": "", "aux-format": " (보조)", "tool": " (도구)"}[rec["component"]]
    weak = "" if rec["evidence"] in ("reproduced", "partial") else " ?"
    if rec["evidence"] == "unverified":
        weak = " ??"
    return f"{short}{mark}{weak}"


def matrix(records, key, also_key, names):
    cells = defaultdict(lambda: defaultdict(list))
    for rec in records:
        cells[rec[key]][rec["library"]].append(tag(rec))
        for extra in rec.get(also_key) or []:
            cells[extra][rec["library"]].append(tag(rec) + " [부]")
    lines = ["| " + " | ".join(["구분"] + LIBS + ["라이브러리 수"]) + " |",
             "|" + "---|" * (len(LIBS) + 2)]
    for name in names:
        row = cells.get(name, {})
        primary_libs = [lib for lib in LIBS if any("[부]" not in t for t in row.get(lib, []))]
        cols = ["<br>".join(row.get(lib, [])) or "-" for lib in LIBS]
        lines.append(f"| `{name}` | " + " | ".join(cols) + f" | {len(primary_libs)} |")
    return lines, cells


def main():
    records, errors = load()
    if errors:
        print("\n".join(errors))
        sys.exit(1)

    out = []
    out.append("# 패턴 표 (자동 생성)")
    out.append("")
    out.append("`python3 db/tools/build.py` 가 `db/records/` 에서 만든 파일이다. 직접 고치지 않는다.")
    out.append("")
    out.append(f"기록 {len(records)}건. 표기: `(보조)` 보조 포맷 입출력, `(도구)` 도구 로직, "
               "`?` 직접 재현하지 않은 기록, `??` NVD 설명만 보고 만든 미검증 기록, `[부]` 부차 분류.")
    out.append("")

    out.append("## 1. 기능 × 라이브러리")
    out.append("")
    fn_lines, _ = matrix(records, "function", "function_also", list(TAX["functions"]))
    out += fn_lines
    out.append("")

    out.append("## 2. 원인 패턴 × 라이브러리")
    out.append("")
    rc_lines, rc_cells = matrix(records, "root_cause", "root_cause_also", list(TAX["root_causes"]))
    out += rc_lines
    out.append("")

    out.append("## 2-1. 라이브러리 안에서의 비율 (도구 제외)")
    out.append("")
    out.append("기록 수가 라이브러리마다 크게 달라서, 건수 대신 \"그 라이브러리 기록 중 몇 %인가\"로 본다. "
               "도구(`component: tool`) 기록과 `unknown`·`other` 는 뺐다. "
               "분모가 작은 라이브러리는 1건이 몇 %씩 움직이므로 건수를 함께 본다.")
    out.append("")
    core = [r for r in records if r["component"] != "tool"]
    for title, key, names, drop in (
            ("기능", "function", list(TAX["functions"]), ("unknown", "tool-logic")),
            ("원인 패턴", "root_cause", list(TAX["root_causes"]), ("unknown", "other"))):
        rows = [r for r in core if r[key] not in drop]
        total = {lib: sum(1 for r in rows if r["library"] == lib) for lib in LIBS}
        out.append(f"**{title}** (분모: " + ", ".join(f"{lib} {total[lib]}건" for lib in LIBS) + ")")
        out.append("")
        out.append("| 구분 | " + " | ".join(LIBS) + " | 라이브러리 수 |")
        out.append("|" + "---|" * (len(LIBS) + 2))
        table = []
        for name in names:
            if name in drop:
                continue
            cnt = {lib: sum(1 for r in rows if r["library"] == lib and r[key] == name) for lib in LIBS}
            if not any(cnt.values()):
                continue
            share = {lib: (100.0 * cnt[lib] / total[lib] if total[lib] else 0.0) for lib in LIBS}
            table.append((max(share.values()), name, cnt, share))
        for _, name, cnt, share in sorted(table, key=lambda t: -t[0]):
            cols = [f"{share[lib]:.0f}% ({cnt[lib]})" if cnt[lib] else "-" for lib in LIBS]
            out.append(f"| `{name}` | " + " | ".join(cols) + f" | {sum(1 for lib in LIBS if cnt[lib])} |")
        out.append("")

    out.append("## 3. 다음에 볼 후보")
    out.append("")
    out.append("두 라이브러리 이상에 사례가 있는 원인 패턴과, 아직 사례가 없는 라이브러리. "
               "빈칸은 '없다'가 아니라 '이 DB에 아직 없다'는 뜻이다.")
    out.append("")
    out.append("| 원인 패턴 | 설명 | 사례가 있는 곳 | 사례가 없는 곳 | 사례가 나온 기능 |")
    out.append("|---|---|---|---|---|")
    any_row = False
    for name, desc in TAX["root_causes"].items():
        if name == "unknown":
            continue
        recs = [r for r in records if r["root_cause"] == name]
        libs = [lib for lib in LIBS if any(r["library"] == lib for r in recs)]
        if len(libs) < 2:
            continue
        any_row = True
        missing = [lib for lib in LIBS if lib not in libs]
        fns = sorted({r["function"] for r in recs})
        out.append(f"| `{name}` | {desc} | {', '.join(libs)} | {', '.join(missing) or '-'} | "
                   f"{', '.join(fns)} |")
    if not any_row:
        out.append("| - | - | - | - | - |")
    out.append("")

    out.append("## 4. 기록 현황")
    out.append("")
    for title, key in (("라이브러리", "library"), ("구성 요소", "component"),
                       ("근거 수준", "evidence"), ("출처", "source")):
        counts = Counter(r[key] for r in records)
        out.append(f"- **{title}**: " + ", ".join(f"{k} {v}" for k, v in counts.most_common()))
    reviewed = sum(1 for r in records if r["reviewed_by"])
    out.append(f"- **사람이 검토한 기록**: {reviewed} / {len(records)}")
    out.append("")

    out.append("## 5. 전체 기록")
    out.append("")
    out.append("| CVE | 라이브러리 | 구성 | 기능 | 원인 패턴 | 결과 | 근거 | 취약 함수 |")
    out.append("|---|---|---|---|---|---|---|---|")
    for r in records:
        out.append(f"| {r['cve']} | {r['library']} | {r['component']} | {r['function']} | "
                   f"{r['root_cause']} | {r['effect']} | {r['evidence']} | `{r['vuln_function']}` |")
    out.append("")

    views = DB / "views"
    views.mkdir(exist_ok=True)
    (views / "patterns.md").write_text("\n".join(out), encoding="utf-8")
    print(f"기록 {len(records)}건 검사 통과 -> {views / 'patterns.md'}")


if __name__ == "__main__":
    main()
