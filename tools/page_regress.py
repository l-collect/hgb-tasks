#!/usr/bin/env python3
"""页面回归表：每个页面的 is，在全部真机样本上判一遍，看样本还认不认得自己的页面、有没有被别的页面也认中。

    python3 tools/page_regress.py check                   # CI 跑这个：页面 is 改过却没重判就提醒（PAGE_REGRESS_STRICT=1 时拦）
    python3 tools/page_regress.py update 结果.json         # 用控制台「页面判定」的结果更新 checks/pages.json
    python3 tools/page_regress.py update 结果.json --partial # 只判了几个页面（请求里带 pages）：只更新这几个页面，其他页面和指纹不动
    python3 tools/page_regress.py update 结果.json --accept  # 结果比上次差（回归）也照样写入，可和 --partial 一起用

回归表 checks/pages.json：
- "页面"：每个带 is 的界面库页面的指纹（is 和它用到的元素写法）。改了 is 或元素，指纹对不上，要重判。
- "样本"：每张样本（名字「页面·画面说明」）判下来的结果。「本页」= 自己页面认到 / 没认到 / 判不了（要比模板等服务端判不了的）；
  「也认成」= 别的页面也认中了它（脚本等这一页时可能把它当成那一页）。
update 会和上一次比：样本原来认得自己的页面现在认不得了、或者多认成了别的页面，算回归，默认不写入。
"""
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "games/onmyoji/game.json"
LEDGER = ROOT / "checks/pages.json"


def ui_pages():
    return json.loads(GAME.read_text(encoding="utf-8"))["target"]["library"].get("ui", {}).get("pages", {})


def element_name(page, entry):
    """is 里的一项（可带「没 」前缀、可写成 页面.元素）对应的元素全名。"""
    name = entry[1:].strip() if entry.startswith("没") and entry[1:2] in (" ", "　") else entry.strip()
    return name if "." in name else f"{page}.{name}"


def fingerprints():
    pages = ui_pages()
    elements = {f"{p}.{e}": v for p, page in pages.items() for e, v in page.get("elements", {}).items()}
    out = {}
    for p, page in pages.items():
        if not page.get("is"):
            continue
        used = {n: {k: v for k, v in elements.get(n, {}).items() if k != "note"} for n in (element_name(p, x) for x in page["is"])}
        text = json.dumps({"is": page["is"], "elements": used}, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        out[p] = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    return out


def load():
    if LEDGER.is_file():
        return json.loads(LEDGER.read_text(encoding="utf-8"))
    return None


def check():
    ledger = load()
    current = fingerprints()
    if ledger is None:
        print(f"还没有 {LEDGER.relative_to(ROOT)}：{len(current)} 个页面没做过样本回归（只提醒）")
        return
    old = ledger.get("页面", {})
    stale = sorted(p for p, fp in current.items() if old.get(p) != fp)
    samples = ledger.get("样本", {})
    misses = sorted(n for n, v in samples.items() if v.get("本页") == "没认到")
    mixed = sorted(n for n, v in samples.items() if v.get("也认成"))
    print(f"页面回归表：{len(current)} 个页面、{len(samples)} 张样本；没认出自己页面的样本 {len(misses)} 张，被别的页面也认中的 {len(mixed)} 张")
    if stale:
        print("下面这些页面的 is 或它用到的元素改过（或新加），要在控制台重跑「页面判定」并用 tools/page_regress.py update 更新 checks/pages.json：")
        for p in stale:
            print("  ✗", p, "（新页面）" if p not in old else "")
        # 2026-12-20：全量判一次约 35 分钟、会拖慢线上调度，先只提醒；设 PAGE_REGRESS_STRICT=1 才拦。
        if os.environ.get("PAGE_REGRESS_STRICT") == "1":
            sys.exit(1)


def cells_by_name(result):
    """{样本名: {页面: 判定}}；名字重复的样本在名字后带 id 前 8 位。"""
    rows = result["rows"]
    counts = {}
    for r in rows:
        counts[r["sampleName"]] = counts.get(r["sampleName"], 0) + 1
    return {r["sampleName"] if counts[r["sampleName"]] == 1 else f"{r['sampleName']}（{r['sample'][:8]}）":
            {c["page"]: c for c in r["results"]} for r in rows}


def own_page(name):
    """样本名「页面·画面说明」里的页面；没写说明又重名的，去掉后面带的 id。"""
    return name.split("·")[0].split("（")[0].strip()


def summarize(result, pages):
    """控制台判定表 -> {样本名: {本页, 也认成, 原因}}。"""
    out = {}
    for name, cells in cells_by_name(result).items():
        own = own_page(name)
        entry = {}
        if own in pages and own in cells:
            c = cells[own]
            entry["本页"] = "认到" if c.get("holds") else ("判不了" if c.get("unknown") else "没认到")
            if not c.get("holds") and c.get("why"):
                entry["原因"] = c["why"][:120]
        also = sorted(p for p, c in cells.items() if c.get("holds") and p != own)
        if also:
            entry["也认成"] = also
        out[name] = entry
    return dict(sorted(out.items()))


def regressions(old, new):
    found = []
    for name, now in new.items():
        before = old.get(name)
        if before is None:
            continue
        if before.get("本页") == "认到" and now.get("本页") == "没认到":
            found.append(f"{name}：原来认得「{name.split('·')[0]}」，现在认不得（{now.get('原因', '')}）")
        extra = sorted(set(now.get("也认成", [])) - set(before.get("也认成", [])))
        if extra:
            found.append(f"{name}：新被认成 {'、'.join(extra)}")
    return found


def merge(old, rows, new):
    """只判了几个页面：判过的格子换成新结果，没判和判不了的留旧的。上次表里没有的样本不加，它们还没判过其他页面。"""
    out = {name: dict(entry) for name, entry in old.items()}
    known = {}
    for name, cells in rows.items():
        known[name] = {p for p, c in cells.items() if not c.get("unknown")}
    for name, now in new.items():
        if name not in out:
            continue
        entry = out[name]
        if own_page(name) in known[name]:
            for k in ("本页", "原因"):
                entry.pop(k, None)
                if k in now:
                    entry[k] = now[k]
        also = sorted((set(entry.pop("也认成", [])) - known[name]) | set(now.get("也认成", [])))
        if also:
            entry["也认成"] = also
    skipped = sorted(set(new) - set(old))
    if skipped:
        print(f"有 {len(skipped)} 张样本上次没判过全部页面，这次没加进来")
    return out


def update(result_path, accept, partial=False):
    result = json.loads(Path(result_path).read_text(encoding="utf-8"))
    current = fingerprints()
    judged = {c["page"] for r in result["rows"] for c in r["results"]}
    missing = sorted(set(current) - judged)
    ledger = load() or {}
    if missing and not partial:
        print("结果里缺这些页面，请判全部页面（请求里不要带 pages），或加 --partial 只更新判过的：", "、".join(missing[:10]))
        sys.exit(1)
    new = summarize(result, current)
    old = ledger.get("样本", {})
    if partial:
        new = merge(old, cells_by_name(result), new)
        before = ledger.get("页面", {})
        current = {p: fp if p in judged else before[p] for p, fp in current.items() if p in judged or p in before}
    found = regressions(old, new)
    if found:
        print(f"比上次差的 {len(found)} 处：")
        for f in found:
            print("  ✗", f)
        if not accept:
            print("没写入。确认是样本或预期本身变了，再加 --accept。")
            sys.exit(1)
    LEDGER.parent.mkdir(exist_ok=True)
    LEDGER.write_text(json.dumps({"页面": dict(sorted(current.items())), "样本": new}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tally = {}
    for v in new.values():
        k = v.get("本页", "不属于带 is 的页面")
        tally[k] = tally.get(k, 0) + 1
    mixed = sum(1 for v in new.values() if v.get("也认成"))
    print(f"已更新 {LEDGER.relative_to(ROOT)}：样本 {len(new)} 张，" + "，".join(f"{k} {n}" for k, n in sorted(tally.items()))
          + f"；被别的页面也认中 {mixed} 张")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
    elif len(sys.argv) >= 3 and sys.argv[1] == "update" and set(sys.argv[3:]) <= {"--accept", "--partial"}:
        update(sys.argv[2], "--accept" in sys.argv, "--partial" in sys.argv)
    else:
        print(__doc__)
        sys.exit(2)
