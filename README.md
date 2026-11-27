# 会员空间平台 · 品牌信息屋（Message House）· 交付仓库

S1-BRAND-018 交付：品牌信息屋（屋顶主张 + 三支柱 × 3 支撑信息 + 证明点引用 + 地基价值观）与三类受众侧重说明。

## 文件清单

| 文件 | 说明 |
|---|---|
| `message_house.md` | 信息屋内容正源（Markdown）：屋顶、三支柱、每支柱 3 条支撑信息+证明点引用、地基价值观 |
| `message_house.json` | 结构化数据：level 1/2/3 节点（roof/pillars/supporting），含 proof_ref、字数门禁、status |
| `message_house_diagram.pdf` | 信息屋图（PDF，交付要求「Figma 或 PDF」之 PDF） |
| `message_house_diagram.svg` | 信息屋图源文件（可编辑矢量源） |
| `proof_points.csv` | 证明点清单：evidence_id / evidence_type / statement / source / status，10 行 |
| `audience_emphasis.md` / `.csv` | 三类受众侧重说明 + 机器可读侧重地图 + 排序规则 |
| `verify_gates.py` | 门禁验证脚本：结构 1/3/3、证明点引用解析、字数/语态门禁、保密扫描、图完整性、同源一致性 |
| `verification/verification_log.md` | 验证记录：真实命令与原始输出 |

## 运行与测试

```bash
python verify_gates.py
```

- 全部断言通过：打印各门禁 PASS 与 `SUMMARY: 39/39 checks passed`，退出码 0
- 环境要求：Python 3.11+（纯标准库，无第三方依赖）；PDF 由 `message_house_diagram.svg` 经 Edge headless 打印生成（`msedge --headless --no-pdf-header-footer --print-to-pdf=...`）

## 验收标准对照

1. **三根支柱各有 3 条支撑信息与证明点** — 支柱 pillar_1/2/3（找到彼此、建立信任、促成合作，采用工单示例词），每支柱 3 条支撑信息（MSG-x01..x03，各 ≤30 字），每条经 `proof_ref` 引用证明点清单；`verify_gates.py` 断言 `PASS 1/3/3` 与 `orphan_proof_refs==0`
2. **3 类受众各写明优先讲的支柱** — 潜在会员→pillar_1（发现期）、现有会员→pillar_2（信任与留存期）、合作伙伴→pillar_3（联合拓展期），每行含次讲支柱与理由，排序规则成文（无并列优先）
3. **证明点都能在证明点清单中找到** — 全部 9 处引用均解析到 `proof_points.csv` 的 evidence_id；证明点均为工单背景机制派生（会员数据中台、资源对接与商机流转、知识库与 SOP 工作台、小程序会员端等），`source=brief-derived`，无虚构统计数字；清单含 `status` 列（9 active + 1 draft 供核心团队评审启用）

## 与其他工单的对接点

- 本单为品牌文案与结构定义，不实现任何平台模块
- 后续物料工单（小程序文案、官网、合作伙伴手册）按 `message_house.md`「使用与引用约定」以 MSG 编号 + proof_ref 引用，禁止绕开清单自造证明点
- 图源 `message_house_diagram.svg` 可在客户侧二次编辑；如需 Figma 版，可由 SVG 直接导入

## 数据与保密声明

全部内容为品牌文案与虚构测试口径，不含真实个人信息或企业信息，不出现客户名称；`verify_gates.py` G4 门禁对真实联合办公品牌名做 denylist 扫描，零命中。
