# -*- coding: utf-8 -*-
"""verify_gates.py — S1-BRAND-018 品牌信息屋交付门禁。

对照投标承诺与验收标准逐门禁断言，全部通过打印 PASS 并退出码 0。
运行：python verify_gates.py（与本文件同目录下需存在交付文件）
门禁口径：
- 字数 = 中文字符计数，去除标点与空白（roof<=25，supporting<=30）
- 主动语态比 = 不含被动标记（被/受/由…所/遭到/得到）的句子占比 >= 80%
"""
import csv
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

BASE = Path(__file__).resolve().parent
RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))
    print(("PASS" if cond else "FAIL") + f" | {name}" + (f" | {detail}" if detail else ""))


def zh_chars(s):
    """字数口径：去除标点、空白后的字符数（中英文字符均计）。"""
    return len(re.sub(r"[\s，。、；：——\-·（）()\[\]\"'“”‘’,.:;!?]", "", s))


house = json.loads((BASE / "message_house.json").read_text(encoding="utf-8"))
roof, pillars, foundation = house["roof"], house["pillars"], house["foundation"]
supporting = [m for p in pillars for m in p["supporting"]]
proof_rows = list(csv.DictReader((BASE / "proof_points.csv").open(encoding="utf-8")))
aud_rows = list(csv.DictReader((BASE / "audience_emphasis.csv").open(encoding="utf-8")))

# ---- G1 结构清单（验收标准 1） ----
pillar_count = len(pillars)
per_pillar = [len(p["supporting"]) for p in pillars]
roof_count = 1 if roof.get("node_id") == "roof" else 0
check("G1 结构 roof_count==1", roof_count == 1)
check("G1 pillar_count==3", pillar_count == 3, f"pillars={[p['name'] for p in pillars]}")
check("G1 supporting_per_pillar==3（每支柱）", all(n == 3 for n in per_pillar), f"per_pillar={per_pillar}")
check("G1 PASS 1/3/3", roof_count == 1 and pillar_count == 3 and all(n == 3 for n in per_pillar), "PASS 1/3/3")

# ---- G2 证明点引用解析（验收标准 3） ----
evidence_ids = {r["evidence_id"] for r in proof_rows}
refs = [rid for m in supporting for rid in m["proof_ref"]]
orphans = [rid for rid in refs if rid not in evidence_ids]
check("G2 orphan_proof_refs==0", len(orphans) == 0, f"refs={len(refs)}, orphans={orphans}")
check("G2 证明点清单行数>=9", len(proof_rows) >= 9, f"rows={len(proof_rows)}")
check("G2 PASS 0 orphans", len(orphans) == 0, f"PASS 0 orphans, {len(proof_rows)} rows")
check("G2 每条支撑信息至少引用 1 个证明点", all(len(m["proof_ref"]) >= 1 for m in supporting))
check("G2 evidence_id 无重复", len(evidence_ids) == len(proof_rows), f"unique={len(evidence_ids)}")
draft_refs = [rid for rid in refs if next(r for r in proof_rows if r["evidence_id"] == rid)["status"] != "active"]
check("G5 fail-closed 被引用证明点全部 status=active", len(draft_refs) == 0, f"draft_refs={draft_refs}")

# ---- G3 字数与语态门禁 ----
roof_n = zh_chars(roof["text"])
check("G3 roof 字数<=25", roof_n <= 25, f"roof_chars={roof_n}")
long_msgs = [(m["msg_id"], zh_chars(m["text"])) for m in supporting if zh_chars(m["text"]) > 30]
check("G3 支撑信息字数<=30（每条）", not long_msgs,
      f"counts={[(m['msg_id'], zh_chars(m['text'])) for m in supporting]}")
sentences = [roof["text"]] + [m["text"] for m in supporting] + \
            [v["statement"] for v in foundation["values"]]
passive_pat = re.compile(r"被|受|遭到|由.{0,6}所|得到")
passive_hits = [s for s in sentences if passive_pat.search(s)]
voice_ratio = (len(sentences) - len(passive_hits)) / len(sentences) * 100
check("G3 主动语态比>=80%", voice_ratio >= 80, f"ratio={voice_ratio:.0f}%, passive={len(passive_hits)}")

# ---- G4 保密与虚构声明 ----
BRAND_DENYLIST = ["WeWork", "wework", "优客工场", "氪空间", "梦想加", "纳什空间",
                  "Regus", "雷格斯", "SOHO3Q", "创富港", "Beeplus", "优客"]
files = ["message_house.md", "message_house.json", "proof_points.csv",
         "audience_emphasis.md", "audience_emphasis.csv", "message_house_diagram.svg"]
hits = []
for fn in files:
    text = (BASE / fn).read_text(encoding="utf-8")
    for brand in BRAND_DENYLIST:
        if brand in text:
            hits.append(f"{fn}:{brand}")
check("G4 真实品牌名/客户名扫描=0 命中", not hits, f"hits={hits}")
LEAK_PAT = re.compile(r"C:\\Users|C:/Users|Administrator|sk-[A-Za-z0-9]{16,}|cph_[A-Za-z0-9]{10,}|ghp_[A-Za-z0-9]{16,}|gho_[A-Za-z0-9]{16,}")
leaks = []
for fn in files:
    text = (BASE / fn).read_text(encoding="utf-8")
    for m_ in LEAK_PAT.finditer(text):
        leaks.append(f"{fn}:{m_.group()[:12]}...")
check("G4 本机路径/用户名/密钥形态扫描=0 命中", not leaks, f"leaks={leaks}")
md_text = (BASE / "message_house.md").read_text(encoding="utf-8")
check("G4 虚构口径声明在位", "虚构" in md_text and "不出现客户名称" in md_text)
svg_text = (BASE / "message_house_diagram.svg").read_text(encoding="utf-8")
check("G4 图源含虚构口径声明", "虚构测试口径" in svg_text)

# ---- G6 受众侧重（验收标准 2） ----
check("G6 audience_count==3", len(aud_rows) == 3, f"rows={len(aud_rows)}")
pillar_ids = {p["node_id"] for p in pillars}
check("G6 priority_pillar_id 均为合法支柱",
      all(r["priority_pillar_id"] in pillar_ids for r in aud_rows))
check("G6 次讲支柱均合法且不与优先支柱相同",
      all(r["second_pillar_id"] in pillar_ids and r["second_pillar_id"] != r["priority_pillar_id"]
          for r in aud_rows))
aud_names = {r["audience_id"] for r in aud_rows}
aud_md = (BASE / "audience_emphasis.md").read_text(encoding="utf-8")
check("G6 三类受众齐备（潜在会员/现有会员/合作伙伴）",
      {"A1", "A2", "A3"} <= aud_names and
      all(t in aud_md for t in ["潜在会员", "现有会员", "合作伙伴"]))
check("G6 排序规则成文（无并列优先）",
      "不设两根并列支柱" in (BASE / "audience_emphasis.md").read_text(encoding="utf-8"))
check("G6 三受众优先支柱互不完全相同（防止千篇一律）",
      len({r["priority_pillar_id"] for r in aud_rows}) == 3)

# ---- G7 图完整性（交付物：信息屋图） ----
check("G7 图含屋顶主张全文", roof["text"] in svg_text)
for p in pillars:
    check(f"G7 图含支柱[{p['name']}]", p["name"] in svg_text)
for m in supporting:
    check(f"G7 图含支撑信息 {m['msg_id']}", m["msg_id"] in svg_text)
for rid in sorted({rid for m in supporting for rid in m["proof_ref"]}):
    check(f"G7 图含证明点引用 {rid}", rid in svg_text)
for v in foundation["values"]:
    check(f"G7 图含价值观[{v['name']}]", v["name"] in svg_text)
check("G7 PDF 已生成（%PDF 头）", (BASE / "message_house_diagram.pdf").read_bytes()[:5] == b"%PDF-",
      f"size={(BASE / 'message_house_diagram.pdf').stat().st_size} bytes")
check("G7 SVG 源文件在位", (BASE / "message_house_diagram.svg").exists())

# ---- G8 md/json/csv 同源一致性 ----
md_msgs = set(re.findall(r"MSG-\d{3}", md_text))
json_msgs = {m["msg_id"] for m in supporting}
check("G8 md 与 JSON 支撑信息编号一致", md_msgs == json_msgs,
      f"md_only={md_msgs - json_msgs}, json_only={json_msgs - md_msgs}")
csv_refs = {r["evidence_id"] for r in proof_rows}
md_refs = set(re.findall(r"E-\d{3}", md_text))
check("G8 md 引用的证明点均在清单中", md_refs <= csv_refs,
      f"md_refs={sorted(md_refs)}, missing={sorted(md_refs - csv_refs)}")

passed = sum(1 for _, ok, _ in RESULTS if ok)
total = len(RESULTS)
print(f"\nSUMMARY: {passed}/{total} checks passed")
sys.exit(0 if passed == total else 1)
