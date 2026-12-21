# Opportunity card: 面向 AI Coding Agent 重度用户的独立额度计量与对账工具

> 一张卡一个假设。本卡对应主痛点聚类 `PAIN-USAGE-METERING-01`。

- Created: 2026-12-21 | Analyst: industry-radar (demo) | Taxonomy version: v0.1
- Industry / segment / scenario: AI Coding → 订阅制编码 Agent → 长时 agentic 会话的额度消耗与对账

## Hypothesis（七要素，缺一不可）

"订阅制 AI Coding Agent 的**重度付费用户**（Max/Pro 计划、每周使用 >10 小时），在**长时 agentic 会话中额度消耗不透明、无法对账**的场景下，因为**官方只给百分比不给分母、且无法审计历史窗口**，愿意付**每月 10–20 美元**，通过**浏览器插件 / CLI 工具**，**实时看到每笔消耗归因并在被误计时生成可申诉报告**。"

## Falsifiable prediction

若假设成立，访谈 20 名目标用户时，应观察到 ≥8 人（40%）在过去 3 个月主动做过手工对账或愿意付费试用；若不成立（<3 人），放弃工具方向，转为内容/资讯。窗口：4 周。

## Evidence card

| Claim | Evidence tier | Source + URL | Published | Collected | Metric definition | Confidence |
|---|---|---|---|---|---|---|
| 用户抱怨额度消耗异常 | C | [#16157](https://github.com/anthropics/claude-code/issues/16157) | 2026-01-03 | 2026-12-21 | 评论数 1504 / +1 698 | 中 |
| 跨时间持续、跨渠道 | C | [#38335](https://github.com/anthropics/claude-code/issues/38335) | 2026-03-24 | 2026-12-21 | 评论 888，提及 Reddit | 中 |
| 限额不透明 | C | [#28848](https://github.com/anthropics/claude-code/issues/28848) | 2026-02-26 | 2026-12-21 | "no denominator" 原话 | 中 |
| 真实付款行为（额外额度） | A | [#116716](https://github.com/anthropics/claude-code/issues/116716) | 2026-12-12 | 2026-12-21 | 自述已花 $53 | 低（单点自述） |
| 付款 + 退款失败 | A | [#5088](https://github.com/anthropics/claude-code/issues/5088) | 2025-08-04 | 2026-12-21 | 付款后账号被禁用 | 低（1 来源，需核实） |

- Highest evidence tier present: **A**（但仅单点、自述、未独立核实）
- Independent sources: 5（issue 层面）／真正独立可信的付款证据：**1**
- Direction consistent across sources: 部分一致（抱怨方向一致，但含 `invalid`/`duplicate` 标注，存在虚高可能）

## Demand dimensions

- Demand reality（行为而非嘴上）：用户手工用 session 日志对账（#118259、#113339）——真实行为，但样本小。
- Persistence：跨 16 个月反复出现 → 通过。
- Impact：工作中断、被迫买额外额度（$53/$155）→ 中高。
- Willingness to pay：**未知**。有"为 AI 付费"的行为，但没有"为第三方对账工具付费"的证据。这正是最大缺口。

## Supply & competition

- Existing solutions / workarounds：官方 `/usage`、codexbar、模型路由工具、版本回滚。
- Coverage gap and why users remain unsatisfied：能看"用了多少"，不能看"为什么这么快/能不能申诉"；support 无法升级人工。
- Competition crowding and differentiation space：第三方工具少，但用户对第三方工具有抵触（路由工具评论被踩 -22）。
- Replacement cost users face：切换模型/平台成本高，但"装个插件看消耗"成本低 → 替换门槛低既是机会也是风险（易被厂商抄）。

## Assumptions（先验证会改变计划的那一个）

| Assumption | State | Cheapest test | Result |
|---|---|---|---|
| Customer | 可观测（GitHub 付费用户可定位） | 从 issue 作者中筛 Max/Pro 用户 | 待做 |
| Problem | 已验证（多来源、持续） | issue 聚类 + 引文 | 通过（C 级） |
| Solution | 可测试（原型可 1 周做出） | 做一个只读 CLI 原型 | 待做 |
| Payment | **未验证（最关键）** | 20 人访谈 + 预付意向 | **必做** |

## Counter-evidence（必填）

- 反证：部分用户认为"5 小时窗口不保证 5 小时用量"（#38335），不视为痛点。
- 反证：路由工具推荐被踩（+12/-22），社区对第三方方案信任度低。
- 失败条件：厂商公布明确限额 + 提供对账 → 机会关闭。
- Unknowns：沉默的多数满意用户未被采样；Reddit 渠道未纳入；付费意愿完全未知。
- Red-team 一句话："这可能只是官方的一个计费 bug，会被下个版本修掉，而不是一个持久市场。"

## Test plan（运行前写死）

20 名重度付费用户 / 半结构化访谈 + 原型试用 / 4 周 / 报价 $15/月意向 / **最低成功：≥8 人愿意付费** / **停止条件：<3 人愿意付费则放弃**。失败的其他解释：报价过高、信任门槛、痛点是 bug 非长期需求。

## Verdict

- Conclusion tier: **worth deeper research**（C→需访谈跨越到 B/A）
- Confidence: **中**
- What would raise confidence: 独立核实的付款对账证据 + 20 人访谈的付费意向数据
- Next verification step: 4 周内完成 20 人访谈，专测 Payment 假设——这是唯一会改变计划的关键假设。
