# MiMo CareerLens

面向大学生求职场景的实习岗位智能洞察工具。项目用 MiMo API 对岗位 JD 进行结构化理解，再结合本地数据分析生成可视化报表，帮助学生判断哪些实习更值得投递、简历应该突出什么、面试前要准备哪些案例。

![岗位洞察总览](reports/overview_dashboard.jpg)

![岗位推荐卡片](reports/recommendation_cards.jpg)

## 项目亮点

- **AI 驱动 JD 理解**：调用 MiMo 对岗位描述进行总结，提炼核心技能、成长价值、简历切入点和面试重点。
- **离线可运行**：没有 API Key 时自动使用本地规则兜底，方便 GitHub 评审和演示。
- **报表可复现**：样例数据、分析逻辑和报表图片都在仓库中，运行脚本即可重新生成。
- **真实应用场景**：聚焦大学生找实习，不是泛泛的聊天 Demo，而是能用于投递决策和简历优化的工作流。

## 适合解决的问题

很多同学找实习时只看薪资和距离，忽略岗位是否能沉淀可写进简历的能力。CareerLens 会把 JD 拆解成更容易判断的维度：

- 岗位要求的高频技能是什么？
- 哪些岗位更容易形成量化项目成果？
- 简历应该突出哪类关键词？
- 面试前应该准备哪些案例？

## 快速开始

```bash
pip install -r requirements.txt
python src/reporting.py
```

运行后会生成：

- `reports/overview_dashboard.jpg`：实习岗位能力分布总览
- `reports/recommendation_cards.jpg`：高含金量岗位推荐卡片
- `reports/mimo_insights.json`：MiMo / 离线分析得到的结构化洞察

## 接入 MiMo API

复制 `.env.example` 并填入自己的 Key：

```bash
MIMO_API_KEY=your_api_key_here
MIMO_BASE_URL=https://your-mimo-openai-compatible-endpoint/v1
MIMO_MODEL=mimo-v2.5
```

请以 MiMo 开放平台控制台 / 文档里展示的实际 Base URL 和模型名称为准；只需要修改环境变量，不需要改代码。

## 数据格式

样例数据位于 `data/internship_jobs.csv`，字段如下：

| 字段 | 含义 |
| --- | --- |
| company | 公司 |
| role | 岗位名称 |
| city | 城市 |
| industry | 行业 |
| salary_per_day | 日薪 |
| remote | 是否可远程 |
| degree | 学历要求 |
| jd | 岗位描述 |

你可以把自己的岗位数据追加到 CSV 中，再重新运行脚本生成新的报表。

## 项目结构

```text
mimo-careerlens/
  data/internship_jobs.csv       # 样例岗位数据
  src/mimo_client.py             # MiMo API 调用与离线兜底
  src/reporting.py               # 数据分析与报表图片生成
  reports/                       # 自动生成的报表图和洞察 JSON
  docs/application_statement.md  # 激励计划申请说明草稿
```

## 后续计划

- 增加简历文本解析，自动匹配岗位 JD 与个人经历。
- 支持更多图表维度，例如城市薪资、行业热度、技能缺口。
- 增加 Web UI，让同学上传 JD 后直接生成申请策略。
- 对接更多校园招聘渠道，形成可持续更新的岗位池。

## 免责声明

本项目用于学习、求职辅助和 AI 应用展示。岗位样例数据为演示数据，实际投递前请以企业官网、学校就业平台或官方招聘渠道为准。
