#!/usr/bin/env python3
"""元素核对表：脚本引用的每个元素，都要在自己页面的真机样本上认到过。

    python3 tools/element_ledger.py check            # CI 跑这个：查 checks/elements.json 是否覆盖脚本引用的元素
    python3 tools/element_ledger.py update 结果.json  # 用控制台「元素核对」的结果更新核对表（缺样本一节保留）

核对表 checks/elements.json：
- "核对"：控制台接口 POST /api/dev/games/onmyoji/elements/check 的结果。每个元素记结果（ok 认到 / cut 模板裁自本页样本 /
  miss / elsewhere / none / unknown）、认到它的样本、元素写法的指纹。元素改了指纹就对不上，要重新核对。
- "缺样本"：手写。真机上暂时采不到的画面（只在特定状态出现的字，例如突破券 0/30）写明原因。以「待核对」开头的是
  2026-12-15 前就有、还没补齐样本的老元素，CI 只提醒不拦。
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / "games/onmyoji/game.json"
LEDGER = ROOT / "checks/elements.json"
PASS = {"ok", "cut"}


def pages():
    return json.loads(GAME.read_text(encoding="utf-8"))["target"]["library"].get("ui", {}).get("pages", {})


def elements():
    return {f"{p}.{e}": v for p, page in pages().items() for e, v in page.get("elements", {}).items()}


def fingerprint(element):
    text = json.dumps({k: v for k, v in element.items() if k != "note"}, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def referenced():
    """脚本（任务、片段）里写到的元素，加上各页面 is 里的元素：名字 -> 用到它的文件。"""
    known = elements()
    names = sorted(known, key=len, reverse=True)
    pattern = re.compile("|".join(re.escape(n) for n in names)) if names else None
    used = {}
    for folder in ("tasks", "snippets"):
        for f in sorted((ROOT / "games/onmyoji" / folder).glob("*.hgb")):
            for line in f.read_text(encoding="utf-8").split("\n"):
                code = re.sub(r'"[^"]*"', '""', line.split("#")[0])
                for m in pattern.finditer(code) if pattern else []:
                    used.setdefault(m.group(0), set()).add(f"{folder}/{f.stem}")
    for p, page in pages().items():
        for entry in page.get("is", []):
            name = entry[1:].strip() if entry.startswith("没") and entry[1:2] in (" ", "　") else entry.strip()
            name = name if "." in name else f"{p}.{name}"
            if name in known:
                used.setdefault(name, set()).add(f"界面库 {p} 的 is")
    return used, known


def load():
    if LEDGER.is_file():
        return json.loads(LEDGER.read_text(encoding="utf-8"))
    return {"核对": {}, "缺样本": {}}


def check():
    used, known = referenced()
    ledger = load()
    seen, missing = ledger.get("核对", {}), ledger.get("缺样本", {})
    bad, pending = [], []
    for name in sorted(used):
        entry = seen.get(name)
        if entry and entry.get("结果") in PASS and entry.get("指纹") == fingerprint(known[name]):
            continue
        reason = missing.get(name, "").strip()
        if reason:
            if reason.startswith("待核对"):
                pending.append(name)
            continue
        why = ("改过，要重新核对" if entry and entry.get("结果") in PASS else
               f"核对结果 {entry.get('结果')}" if entry else "没核对过")
        bad.append(f"{name}（{why}；用在 {'、'.join(sorted(used[name])[:3])}）")
    print(f"脚本引用 {len(used)} 个元素：{len(used) - len(bad) - len(pending)} 个已在本页样本上认到或写明缺样本，"
          f"{len(pending)} 个老元素待核对，{len(bad)} 个不合格")
    if bad:
        print("下面这些元素没在自己页面的样本上认到过：先采这一页的样本（控制台素材，命名「页面·画面说明」），"
              "在控制台跑「元素核对」并用 tools/element_ledger.py update 更新 checks/elements.json；"
              "真机暂时采不到的，在 checks/elements.json 的「缺样本」里写明原因。")
        for b in bad:
            print("  ✗", b)
        sys.exit(1)


def update(result_path):
    result = json.loads(Path(result_path).read_text(encoding="utf-8"))
    known = elements()
    ledger = load()
    seen = ledger.setdefault("核对", {})
    for item in result["elements"]:
        name = item["element"]
        if name not in known:
            continue
        seen[name] = {"结果": item["verdict"], "样本": (item.get("seenOn") or [""])[0], "指纹": fingerprint(known[name])}
        if item.get("why") and item["verdict"] not in PASS:
            seen[name]["原因"] = item["why"]
    # 删掉的元素不再记；认到了的就从缺样本里拿掉
    ledger["核对"] = {k: seen[k] for k in sorted(seen) if k in known}
    # 核对过但元素后来又改了（指纹对不上）的，缺样本原因要留着
    def current_pass(k):
        hit = ledger["核对"].get(k, {})
        return hit.get("结果") in PASS and hit.get("指纹") == fingerprint(known[k])
    ledger["缺样本"] = {k: v for k, v in sorted(ledger.get("缺样本", {}).items())
                     if k in known and not current_pass(k)}
    LEDGER.parent.mkdir(exist_ok=True)
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    counts = {}
    for v in ledger["核对"].values():
        counts[v["结果"]] = counts.get(v["结果"], 0) + 1
    print(f"已更新 {LEDGER.relative_to(ROOT)}：样本 {result.get('samples')} 张，" + "，".join(f"{k} {n}" for k, n in sorted(counts.items())))


def seed(reason):
    """把现在脚本引用、但还没认到的元素都记进「缺样本」，原因写 reason（只在开始用核对表时跑一次）。"""
    used, known = referenced()
    ledger = load()
    seen, missing = ledger.setdefault("核对", {}), ledger.setdefault("缺样本", {})
    added = 0
    for name in sorted(used):
        entry = seen.get(name)
        if entry and entry.get("结果") in PASS and entry.get("指纹") == fingerprint(known[name]):
            continue
        if not missing.get(name):
            missing[name] = reason
            added += 1
    ledger["缺样本"] = dict(sorted(missing.items()))
    LEDGER.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"记进缺样本 {added} 个")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
    elif len(sys.argv) == 3 and sys.argv[1] == "update":
        update(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "seed":
        seed(sys.argv[2])
    else:
        print(__doc__)
        sys.exit(2)
