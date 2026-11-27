# 验证记录（真实运行输出）

- 运行时间：2026-11-27 23:52 (UTC+8)，修复独立审查 2 项 MAJOR + 4 项 MINOR 后复跑
- 环境：Windows Server（win32），Python 3.13.14（纯标准库）
- 命令：`python verify_gates.py`（退出码 0）
- 泄漏扫描反向核对：C-Users 路径探针命中=True，sk- 探针命中=True，干净文本=False（模式与交付脚本同源）
- 图生成命令：`msedge --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=message_house_diagram.pdf file:///<dir>/_print.html`（_print.html 内嵌 message_house_diagram.svg，用后即删）

```
PASS | G1 结构 roof_count==1
PASS | G1 pillar_count==3 | pillars=['找到彼此', '建立信任', '促成合作']
PASS | G1 supporting_per_pillar==3（每支柱） | per_pillar=[3, 3, 3]
PASS | G1 PASS 1/3/3 | PASS 1/3/3
PASS | G2 orphan_proof_refs==0 | refs=9, orphans=[]
PASS | G2 证明点清单行数>=9 | rows=10
PASS | G2 PASS 0 orphans | PASS 0 orphans, 10 rows
PASS | G2 每条支撑信息至少引用 1 个证明点
PASS | G2 evidence_id 无重复 | unique=10
PASS | G5 fail-closed 被引用证明点全部 status=active | draft_refs=[]
PASS | G3 roof 字数<=25 | roof_chars=20
PASS | G3 支撑信息字数<=30（每条） | counts=[('MSG-101', 23), ('MSG-102', 25), ('MSG-103', 16), ('MSG-201', 19), ('MSG-202', 23), ('MSG-203', 21), ('MSG-301', 17), ('MSG-302', 15), ('MSG-303', 18)]
PASS | G3 主动语态比>=80% | ratio=100%, passive=0
PASS | G4 真实品牌名/客户名扫描=0 命中 | hits=[]
PASS | G4 本机路径/用户名/密钥形态扫描=0 命中 | leaks=[]
PASS | G4 虚构口径声明在位
PASS | G4 图源含虚构口径声明
PASS | G6 audience_count==3 | rows=3
PASS | G6 priority_pillar_id 均为合法支柱
PASS | G6 次讲支柱均合法且不与优先支柱相同
PASS | G6 三类受众齐备（潜在会员/现有会员/合作伙伴）
PASS | G6 排序规则成文（无并列优先）
PASS | G6 三受众优先支柱互不完全相同（防止千篇一律）
PASS | G7 图含屋顶主张全文
PASS | G7 图含支柱[找到彼此]
PASS | G7 图含支柱[建立信任]
PASS | G7 图含支柱[促成合作]
PASS | G7 图含支撑信息 MSG-101
PASS | G7 图含支撑信息 MSG-102
PASS | G7 图含支撑信息 MSG-103
PASS | G7 图含支撑信息 MSG-201
PASS | G7 图含支撑信息 MSG-202
PASS | G7 图含支撑信息 MSG-203
PASS | G7 图含支撑信息 MSG-301
PASS | G7 图含支撑信息 MSG-302
PASS | G7 图含支撑信息 MSG-303
PASS | G7 图含证明点引用 E-001
PASS | G7 图含证明点引用 E-002
PASS | G7 图含证明点引用 E-003
PASS | G7 图含证明点引用 E-004
PASS | G7 图含证明点引用 E-005
PASS | G7 图含证明点引用 E-006
PASS | G7 图含证明点引用 E-007
PASS | G7 图含证明点引用 E-008
PASS | G7 图含证明点引用 E-009
PASS | G7 图含价值观[数据主权至上]
PASS | G7 图含价值观[真实透明]
PASS | G7 图含价值观[长期陪伴]
PASS | G7 图含价值观[开放共赢]
PASS | G7 PDF 已生成（%PDF 头） | size=144948 bytes
PASS | G7 SVG 源文件在位
PASS | G8 md 与 JSON 支撑信息编号一致 | md_only=set(), json_only=set()
PASS | G8 md 引用的证明点均在清单中 | md_refs=['E-001', 'E-002', 'E-003', 'E-004', 'E-005', 'E-006', 'E-007', 'E-008', 'E-009'], missing=[]

SUMMARY: 53/53 checks passed
```
