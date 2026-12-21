# Industry Radar

## 1. 定位

把公开信号压缩成带证据层级的少量机会候选，并为每个候选生成测试前冻结阈值的验证剧本。它针对的判断失误是「热度被当成需求、讨论被当成付费意愿」。当前最强结果：12 条真实 GitHub issue 跑出 6 张卡，1 张进入复核、5 张因证据不足被拒；d′ 尚未测量，因为仓库里没有带事后结果的历史卡。

## 2. 当前有效结果表

只列经验证、现在仍成立的数字。计数类不适用置信区间；引用类按原文是否报告填写，不自行补算。

| 数值 | 条件 / 数据集 | 95% CI | 类型 | 出处 |
|---|---|---|---|---|
| 12 条 | GitHub 公开 issue，`anthropics/claude-code`，采集于 2026-12-21 | 不适用（计数） | 自跑采集 | [`data/raw/issues.jsonl`](data/raw/issues.jsonl)（脱敏索引，不含评论正文） |
| 6 张卡：1 复核 / 5 拒 | 上述 12 条信号；pipeline `task=final` | 不适用（N=6，描述性） | 自跑 | `data/analysis/latest.json` |
| 1504 条评论 / 698 个赞 | issue #16157，2026-01-03；评论数定义是讨论热度 | 不适用（平台计数） | 自跑采集 | [`demo/DEMO-REPORT.md`](demo/DEMO-REPORT.md) |
| 888 条评论 / 477 个赞 | issue #38335，2026-03-24 | 不适用（平台计数） | 自跑采集 | [`demo/DEMO-REPORT.md`](demo/DEMO-REPORT.md) |
| 1 个独立付款来源 | issue #5088，付款加退款失败，用户自述 | 不适用（N=1） | 自跑采集 | [`demo/DEMO-OPPORTUNITY-CARD.md`](demo/DEMO-OPPORTUNITY-CARD.md) |
| 跨 16 个月 | 2025-08 至 2026-12；单一产品 GitHub issue | 不适用（时间跨度） | 自跑 | [`demo/DEMO-REPORT.md`](demo/DEMO-REPORT.md) |
| CR5=1.0 / HHI=1.0 | 每个聚类只有 1 个仓库；方法演示，无市场解释力 | 不适用 | 自跑 | `data/analysis/latest.md` |
| 42% | CB Insights 101 篇失败复盘中的「无市场需求」占比 | 原文未报告 | 引用 | [`references/scientific-foundations.md`](references/scientific-foundations.md) |
| 43% | CB Insights 385 家可分类关停中的产品市场匹配不足占比 | 原文未报告 | 引用 | 同上 |
| 21% | Schmidt & Bijmolt 2020 元分析，假设性付费意愿平均高估幅度 | 原文未报告 | 引用 | 同上 |
| 26% | Evan Miller 2010，边看边停造成的假阳性率 | 原文未报告 | 引用 | 同上 |
| 56% | Casscells et al. 1978，N=60，基础比率题的平均回答 | 原文未报告 | 引用 | 同上 |
| 7–30% | 2026 年第三方抽检的深度研究引用失败率区间 | 不适用（多来源区间） | 引用 | [`references/competitive-landscape.md`](references/competitive-landscape.md) |
| +146% / −33% | 同一话题卡显示 +146%，第三方实测美国区月度搜索量同比 −33% | 不适用 | 引用 | 同上 |
| $46,984/年 | Vendr 记录的 CB Insights 中位合约，2026-12 | 不适用 | 引用 | 同上 |
| 2026-12-01 | GummySearch 关停并删除数据日期 | 不适用 | 引用 | 同上 |

上表中「自跑采集」指本仓库脚本或连接器对公开数据执行后的计数；「引用」指来自论文、厂商页面或第三方抽检的数字，不归为本系统产出。

## 3. 方法与数据

流程：可证伪假设 → 来源合规核验 → 增量采集 → 归一化去重 → 分类聚类 → 持续性分析 → 供给映射 → 反证检索 → 预注册闸门 → 带证据卡的报告。去重、聚类、分级、拥挤度和预注册闸门由确定性脚本执行，语义判断留给 Agent。

数据来源为 GitHub 公开 issue，经只读连接器采集，窗口 2025-08 至 2026-12，样本 N=12，仅覆盖英语技术社区。引用数字来自 2026-12 查阅的论文与公开页面，均在参考文档中标注出处与查阅日期。

合规处理：使用官方连接器与公开 API，不做批量抓取，访问条款不明时停止。发布版本不保留原始语料，只保留 URL、ID、时间、必要摘要与结构化结果；本地 `data/` 不进入远端仓库。引用数字按论文、第三方抽检、厂商自报分级，厂商自报数据不写成独立验证结果。

## 4. 评估与证伪

- 证据按获取成本分级：赞美与讨论低于点击、访谈、定金和第二次付费。1504 条评论仍是 C 级，一条付款记录是 A 级但只有 1 个独立来源，因此结论停在「值得复核」。
- 拥挤度指标在 N=1 仓库时 CR5 与 HHI 恒为 1.0，没有市场解释力；当前只用于验证计算链路。
- 反证已记录：部分用户不认为 5 小时窗口是问题；路由工具推荐评论 +12/−22；多条 issue 带 `invalid` 或 `duplicate` 标注，讨论量可能虚高。
- 一次口径失误：早期把 1504 条评论当作强信号，后在证据分级中降为 C，原因是讨论量不推出付费意愿。3D 市场地图因三轴口径未冻结而降为 P2，未实现。
- d′ 尚未测量：带事后结果的历史卡为 0 张，`scripts/sdt_validate.py` 拒绝出数。这一项的状态是未测量，不是表现良好。方法与 β 约定见 [`references/sdt-validation.md`](references/sdt-validation.md)。

## 5. 复现与 demo

- [远端仓库](https://github.com/Miluoso/industry-radar)
- [演示报告](demo/DEMO-REPORT.md)（真实 GitHub issue 跑出的完整产出）
- [演示机会卡](demo/DEMO-OPPORTUNITY-CARD.md)
- [文档导航与状态总表](docs/INDEX.md)
- [详细历史与撤回记录](docs/HISTORY.md)

```bash
bash install.sh
python pipeline/run.py --input data/raw/issues.jsonl \
  --out data/analysis/latest.json --report data/analysis/latest.md --no-persist
python -m unittest discover -s tests -t .
python scripts/verify_readme.py
python scripts/check_consistency.py
python scripts/sdt_validate.py --input data/history/cards.jsonl --json
```

最后一条在缺少带结果的历史卡时返回退出码 2 且不输出任何 d′、β 或 C，这是预期行为。

description 取 189 字符，按 claude.ai 上传入口的 200 字符上限设计（Anthropic 规范允许 1024）。取舍是压缩触发词清单：只保留四个必需触发词，完整触发场景见 `SKILL.md` 正文的「When to use / when not to」。CI 与一致性检查都以 200 为门槛。

```
industry-radar/
├── SKILL.md                     # 入口：铁律、能力、模式、流程
├── README.md                    # 当前有效结果与复现
├── docs/                        # INDEX / HISTORY / 主结论 / 证伪 / 数据合规
├── references/                  # 方法、证据、竞品、SDT 校准等参考
├── templates/                   # 报告与机会卡模板
├── server/  pipeline/           # 多 Agent 运行时与端到端流水线
├── scripts/  tests/             # 闸门脚本与离线测试
├── demo/                        # 真实数据演示产出
└── .github/workflows/ci.yml     # 测试、冒烟、数字与一致性检查
```

## 6. 详细历史

完整过程、失败迭代与撤回记录见 [docs/HISTORY.md](docs/HISTORY.md)。
