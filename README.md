# Industry Radar

面向市场机会研究的 Agent Skill。从公开信号中识别行业走向、反复出现的痛点，以及真实需求与表面热度之间的差异。方法以证据分级和证伪为核心，输出可追溯的研究结论。

仓库包含一个可运行的 Agent 运行时（研究方法、任务编排、证据账本与端到端 pipeline）与 Skill 定义。采集引擎与可视化平台不包含在内。方法依据与同类工具差异见下两节。

## 方法依据

方法的效力来自可复核的约束，而非模型能力。完整论述见 [`references/scientific-foundations.md`](references/scientific-foundations.md)。核心依据如下：

| 规矩 | 依据 |
|---|---|
| 预先设定失败条件，再检索证据 | Popper 的可证伪标准；预注册研究可将假阳性率控制在预设水平（Simmons et al. 2011） |
| 公开信号与付费意愿之间存在证据缺口 | 讨论量、搜索量、GitHub issue 无法给出付费意愿；用探索性结果充当验证性证据会系统性扭曲结论（Wagenmakers et al. 2012；COS 预注册标准）。这一缺口只能由付费、采购、续费等行为证据填补 |
| 付费行为信号优先于意见表达 | 77 项研究、4.6 万次观测的元分析：假设性付费意愿平均比真实支付高 21%；联合分析测特色品高约 40%（Schmidt & Bijmolt 2020, JAMS） |
| 阈值在观测结果前冻结 | 边看边停会将假阳性率从 5% 抬至约 26%（Evan Miller 2010） |
| 同时报告漏报与误报 | 信号检测论：方法的辨别力 d′ 固定，调整阈值无法改变，需换用更优证据 |
| 预设参照类基础比率 | 1/1000 患病率、5% 假阳性的检测，60 名哈佛医学院师生平均答 56%，正确答案为约 2%（Casscells et al. 1978） |

该方法针对的主要失误是「没有真实需求」。CB Insights 早期 101 篇失败复盘中，这一原因占 42%；2023 年后 431 家关停公司中，产品市场匹配不足占 43%。这些比例来自回顾性分析，表示失败案例中的成因分布，不代表创业失败概率。

## 与同类工具的差异

下列价格采用 2026 年 12 月公开信息，可能变动，使用前请复核。完整调研见 [`references/competitive-landscape.md`](references/competitive-landscape.md)。

上述工具分属不同用途：Exploding Topics 用于识别增长中的话题，CB Insights 用于呈现参与者及融资状况，Deep Research 用于快速生成带引用的报告。机会是否成立不在其判定范围内。

主要对照如下：

- **Exploding Topics**，$39 / $99 / $249 每月，按年付。API 仅 Business 档提供，最低档 1000 次请求 $1000，约为入门订阅的 25 倍。其话题卡显示 +146%，第三方实测美国区月度搜索量同比 −33%。搜索数据采用全球口径，未按国家区分，中文覆盖较弱。
- **CB Insights**，不公开报价，Vendr 记录的中位合约约每年 $46,984。产品提供分析师立场及「什么会让我们改变看法」，本仓库不提供也不计划提供该能力。
- **GummySearch**，提供 Reddit 痛点语料，定价 $29–$199 每月。2025 年 11 月停止销售，2026 年 12 月 1 日关停并删除数据。创始人给出的原因是与 Reddit Data API 的商业许可谈判未能达成。依赖单一平台接口的服务面临此类中断风险。
- **各类 Deep Research**，第三方抽检的引用失败率在 7% 至 30% 之间。引用链接与证据支持并不等价，抽检中常出现引用来源未支撑对应结论的情况。
- **开源项目**，Firecrawl、STORM、GPT Researcher、TrendRadar 等，成本低，但采集受平台接口约束，引用准确性无保证，维护通常依赖个人。

差异具体体现在以下方面：

**职责边界。** 本 Skill 输出候选方向、证据链，以及预设通过线与放弃线的验证剧本，随后终止。公开信号到付费意愿之间存在证据缺口，系统无法跨越；验证需要人工访谈、预售或采购记录。CB Insights 提供分析师判断，Deep Research 提供成文结论，两者同样无法仅凭公开数据确认付费意愿。

**阈值前置。** 测试开始前冻结通过线与放弃线。同类产品中未发现将该步骤作为强制流程的实现。该方法取自实验科学，用于限制结果解释的事后调整。阈值一经设定不得修改，修改后本次测试无效。

**证据按获取成本分级。** 赞美 < 留邮箱 < 点击 < 一次真实对话 < 意向书 < 定金 < 第二次付费。讨论量、Star 数、融资额按较低权重计入，不与付费行为等同。1504 条评论的证据强度低于一条付款记录。

**证伪为必经步骤。** 每张机会卡须包含反面证据及推翻条件，列于报告正文，而非附属材料。

**原始语料不入仓库。** 仅保留链接、ID、时间、必要摘要与结构化结果。参考 GummySearch 的关停案例。

**成本结构。** 采用 Agent Skills 开放规范、官方 API 与 GitHub Actions，无强制付费依赖。开源不等于零成本，模型调用与人工投入仍需计入。

**输出范围。** 证据链、证伪记录、带签字栏的验证剧本。v0.1 不含 3D 地图、账户体系与自动创业建议。

## Install

Agent Skills 为开放标准（agentskills.io），格式统一，各客户端的发现目录不同。仓库保留单一源文件，通过软链分发：

```bash
bash install.sh          # 链到 .agents/、.claude/、.github/、.cursor/ 和用户目录
bash install.sh --uninstall
```

- `.agents/skills/` 为跨客户端通用目录（Codex、Cursor、Copilot、Gemini CLI 等）。
- Claude Code 仅读取 `.claude/skills/`，需建立软链。
- Copilot 读取 `.github/skills/`、`.claude/skills/`、`.agents/skills/`。
- 客户端不支持软链时改用复制，但每次修改后须重新运行脚本，避免副本与源文件不一致。

安装后通过 `/skills` 确认发现结果。支持显式调用（`/industry-radar`）与描述中触发词的自动调用。

## Use

示例提问：

> 研究 AI 编程助手里反复出现的痛点。它们真实、持续吗？存在没被满足的需求吗？
> 给出证据等级，以及什么会推翻这个判断。

执行流程：可证伪假设 → 范围确认 → 合规来源选择 → 增量采集 → 归一化去重 → 分类聚类 → 持续性分析 → 供给映射 → 反证检索 → 预注册验证剧本 → 带证据卡的报告。最终判断由人签署。

## Structure

```
industry-radar/
├── SKILL.md                          # 入口：铁律、10 项能力、6 种模式、11 步流程
├── references/
│   ├── scientific-foundations.md     # 为什么这套方法成立：论文与实证
│   ├── competitive-landscape.md      # 竞品调研与差异点
│   ├── evidence-standards.md         # A–D 证据分级（按付出代价排序）、结论分级
│   ├── research-methods.md           # JTBD、可证伪假设、证伪、迁移、回测
│   ├── data-sources.md               # 来源分层、API 限额、合规、采集状态字段
│   ├── taxonomy.md                   # 行业 / 痛点 / 意图 / 证据分类与版本
│   ├── crowding-metrics.md           # CR5、HHI、进入率、同质化、价格带、workaround
│   ├── validation-playbook.md        # 7 个人工实验、成本/周期/通过线、预注册
│   ├── operations-and-quality.md     # 八维度、P0/P1/P2、四层数据、12 字段、质量与风险
│   ├── DECISIONS.md / DECISION-FINAL.md  # 裁决记录
├── templates/
│   ├── industry-report.md
│   └── opportunity-card.md           # 含预注册剧本必填段 + 证据缺口栏
├── server/                           # 多 Agent 运行时（零第三方依赖）
│   ├── contracts.py                  # Signal / EvidenceCard / Playbook / OpportunityCard
│   ├── supervisor.py                 # 编排：步数上限 + 重复保护 + 固定决策门
│   ├── evidence_bus.py               # SQLite 幂等证据账本（只存索引，不存原文）
│   └── agents/                       # normalize / cluster / grade / skeptic / crowding
├── pipeline/
│   └── run.py                        # 端到端：raw JSONL → 机会卡 → 报告
├── scripts/
│   ├── collect_github.py             # 限流 + ETag + 增量采集骨架
│   ├── evidence_grade.py             # 证据分级
│   ├── verify_readme.py              # 数字陈旧检查（README ↔ 源文件）
│   └── check_consistency.py          # 规则 ↔ 代码 ↔ 测试 ↔ 文档一致性
├── tests/                            # 36 条离线测试
├── .github/workflows/ci.yml          # 跨平台 CI：测试 + 冒烟 + 数字 + 一致性
├── demo/                             # 用真实 GitHub issue 跑通的样例
├── install.sh
└── README.md
```

设计取舍：

- `SKILL.md` 保持精简，长材料置于 `references/`，按流程步骤按需加载。
- 确定性步骤（去重、聚类、分级、拥挤度、决策门）走脚本，不调用模型；语义步骤留给 Agent。
- 决策门的阈值在构造时冻结，看到结果后无法调整，否则测试失去意义。
- 证据账本只写索引（来源、等级、计数），不存评论原文。
- 仅使用开放标准的 frontmatter 字段，不含客户端专有字段，跨客户端可直接加载。

## Pipeline

端到端跑一遍（零依赖，用 demo 数据）：

```bash
python pipeline/run.py --input data/raw/issues.jsonl \
  --out data/analysis/latest.json --report data/analysis/latest.md --no-persist
```

输出为机会卡集合：每张卡带证据等级、反证、拥挤度、证据缺口与预注册验证剧本。pipeline 不生成"该不该做"的结论。

本地验证与 CI 一致：

```bash
python -m unittest discover -s tests -t .   # 36 条测试
python scripts/verify_readme.py             # 数字是否陈旧
python scripts/check_consistency.py         # 文档与代码是否脱节
```

CI 在每次 push、PR 触发，另设每周定时任务复查公开数字。

## Configuration

- `GH_COLLECT_TOKEN`：只读权限的 fine-grained GitHub PAT，存放于环境变量或 Actions secret。不得提交，不得传入浏览器。
- 接入新来源前须核查服务条款。授权状态不明时暂停并确认，不预设批量抓取权限。
- 原始评论语料不入仓库，仅保留链接与结构化结果。

## License

MIT
