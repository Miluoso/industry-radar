# Industry Radar

一个研究用的 Agent Skill。它从公开的零散信号里找出行业在往哪走、哪些问题反复
出现、哪些机会是真需求哪些只是热闹。慢，证据优先，专门用来证伪。

这里只有 **Skill 层**：研究方法和任务编排。采集引擎和可视化平台是另外的东西，
不在这个仓库里。想先看清它凭什么有效、和现成工具差在哪，直接跳到下面两节。

## 它凭什么有效

不是靠"AI 更聪明"，是靠几条有实证支撑的规矩。完整论述在
[`references/scientific-foundations.md`](references/scientific-foundations.md)，
这里只列要害：

| 规矩 | 依据 |
|---|---|
| 先写失败条件，再找证据 | Popper 的可证伪标准；预注册研究把假阳性从远超 5% 拉回可控范围（Simmons et al. 2011） |
| AI 不出最终裁决 | 探索和验证是两件事。 exploratory 结果当 confirmatory 用，会系统性扭曲证据（Wagenmakers et al. 2012；COS 预注册标准） |
| 真金白银的信号排在意见前面 | 77 项研究、4.6 万次观测的元分析：假设性付费意愿平均比真实支付高 21%；联合分析测特色品高约 40%（Schmidt & Bijmolt 2020, JAMS） |
| 测试门槛提前写死 | 边看边停会把假阳性率从 5% 抬到约 26%（Evan Miller 2010） |
| 同时报漏报和误报 | 信号检测论：一个方法的辨别力 d′ 是固定的，调阈值改不了它，只能换更好的证据 |
| 先写参照类基础比率 | 1/1000 患病率、5% 假阳性的检测，60 名哈佛医学院师生平均答 56%，正确答案是约 2%（Casscells et al. 1978） |

这套系统要抓的那个错误——"没有真实需求"——恰好是创业失败复盘里出现最多的
一条：CB Insights 早期 101 篇复盘里占 42%，2023 年后 431 家关停公司里，产品市场
匹配差占 43%。数字是回顾性的，不是失败概率，但方向够清楚了。

## 和现成工具比，差在哪

查了一圈，价格都是 2026 年 12 月的公开口径，会变，用之前自己核。完整调研在
[`references/competitive-landscape.md`](references/competitive-landscape.md)。

先说个前提：这些东西其实不在同一个赛道。Exploding Topics 是找"什么在起量"，
CB Insights 是告诉你"谁在里面、拿了多少钱"，Deep Research 是几分钟给你一篇带
引用的报告。它们都不负责回答"这个机会到底成不成立"。

几个绕不开的对照：

- **Exploding Topics**，$39 / $99 / $249 每月，按年付。API 只有 Business 档能买，
  最便宜的 1000 次请求要 $1000，是入门订阅的 25 倍多。它有张话题卡显示 +146%，
  第三方实测美国区月度搜索量其实同比 −33%。搜索全球口径，不分国家；中文覆盖很弱。
- **CB Insights**，不公开报价，Vendr 上中位合约约每年 $46,984。卖的是分析师立场
  和"什么会让我们改变看法"，这个我们买不到也不打算做。
- **GummySearch**，做 Reddit 痛点语料的，$29–$199 每月。2025 年 11 月停售，
  2026 年 12 月 1 日全站关停删数据。原因创始人写得很直白：和 Reddit 的 Data API
  谈不拢商业许可。把身家压在一个平台的接口上，就是这种下场。
- **各类 Deep Research**。第三方抽检里，引用失败率从 7% 到 30% 不等。引用是个
  指针，不是证据——点过去发现那句话根本没被支持，是常事。
- **开源那一堆**，Firecrawl、STORM、GPT Researcher、TrendRadar 等等。便宜，
  但脆弱：抓取看平台脸色，引用不保证对，维护常常就一个人。

那么差别在哪。说具体点：

**AI 停的地方不一样。** 它给你候选、证据链、一份写好了通过线和放弃线的验证
剧本，然后停住。结论由人签。CB Insights 卖分析师判断，Deep Research 直接给你
一篇结论。这里不签字的判断，不算数。

**门槛写在看结果之前。** 看过一轮同类产品，没找到一家在产品里把"测试前冻结
阈值"当成硬步骤的。这是从实验科学借来的，不是什么新发明，但搬到市场研究里
就够了。写死了就不能改，改了这次测试作废。

**证据按付出了什么代价排。** 赞美 < 留邮箱 < 点击 < 一次真对话 < 意向书 <
定金 < 第二次付费。讨论量、Star、融资额在这里是不同权重的信号，不是一锅粥。
1504 条评论压不过一条付款记录。

**证伪是必经步骤。** 每张机会卡都得写反面证据和"什么会推翻这个判断"，写在
报告末尾而不是附赠。

**不把平台原文搬进仓库。** 只留链接、ID、时间、必要摘要和结构化结果。
GummySearch 的教训摆在那儿。

**成本结构。** Agent Skills 开放规范 + 官方 API + GitHub Actions，没有强制付费
服务。但别把"开源"理解成"不要钱"——模型调用和你的时间照样要算。

**输出。** 证据链、证伪记录、带签字栏的验证剧本。没有 3D 地图，没有账户体系，
没有自动创业建议。v0.1 就是不做这些。

一句话：这不是一个更好的趋势雷达。它是夹在"便宜地发现"和"昂贵地投入"之间的
一道闸门，让交接这件事变得明确。

## Install

Agent Skills 是开放标准（agentskills.io）。格式统一，但各家客户端扫自己的目录。
留一份源，用软链分发：

```bash
bash install.sh          # 链到 .agents/、.claude/、.github/、.cursor/ 和用户目录
bash install.sh --uninstall
```

- `.agents/skills/` 是事实上的跨客户端目录（Codex、Cursor、Copilot、Gemini CLI 等）。
- Claude Code 只读 `.claude/skills/`，所以要软链。
- Copilot 读 `.github/skills/`、`.claude/skills/`、`.agents/skills/`。
- 客户端不支持软链就复制文件夹，但每次改动后都要重跑脚本——副本会漂移，软链不会。

装完用 `/skills` 确认能发现。可以显式调用（`/industry-radar`），也可以靠描述里
的触发词自动触发。

## Use

直接问研究问题，比如：

> 研究 AI 编程助手里反复出现的痛点。它们真实、持续吗？存在没被满足的需求吗？
> 给出证据等级，以及什么会推翻这个判断。

它会这样走：把问题写成可证伪的假设 → 确认范围 → 选合规来源 → 增量采集 →
归一化去重 → 分类聚类 → 持续性分析 → 供给映射 → 找反证 → 生成预注册验证剧本 →
出带证据卡的报告。最后一步它不替你签字。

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
│   ├── DECISIONS.md / DECISION-FINAL.md  # 裁决记录
├── templates/
│   ├── industry-report.md
│   └── opportunity-card.md           # 含预注册剧本必填段 + 签字栏
├── scripts/
│   ├── collect_github.py             # 限流 + ETag + 增量采集骨架
│   └── evidence_grade.py             # 证据分级
├── demo/                             # 用真实 GitHub issue 跑通的样例
├── install.sh
└── README.md
```

设计取舍：

- `SKILL.md` 保持精简，长材料放 `references/`，按流程步骤按需加载。
- 脚本只做确定性工作（限流、缓存、算术）；语义判断留给 Agent。
- 只用开放标准的 frontmatter 字段，不碰客户端专有字段，换客户端能直接用。

## Configuration

- `GH_COLLECT_TOKEN`：只读权限的 fine-grained GitHub PAT，放环境变量或 Actions
  secret。别提交，别丢给浏览器。
- 接新来源前先查条款。拿不准就停下来问，别默认自己有批量抓取权。
- 原始评论语料不进仓库，只留链接和结构化结果。

## License

MIT
