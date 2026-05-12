# MiMo CareerLens

面向大学生求职场景的实习岗位智能洞察工具。项目用 MiMo API 对岗位 JD 进行结构化理解，再结合本地数据分析生成可视化报表，帮助学生判断哪些实习更值得投递、简历应该突出什么、面试前要准备哪些案例。

![岗位洞察总览](reports/overview_dashboard.jpg)

![岗位推荐卡片](reports/recommendation_cards.jpg)

## 项目亮点

- AI 驱动 JD 理解：调用 MiMo 对岗位描述进行总结，提炼核心技能、成长价值、简历切入点和面试重点。
- 离线可运行：没有 API Key 时自动使用本地规则兜底，方便 GitHub 评审和演示。
- 报表可复现：样例数据、分析逻辑和报表图片都在仓库中，运行脚本即可重新生成。
- 真实应用场景：聚焦大学生找实习，能用于投递决策和简历优化。

## 快速开始

```bash
pip install -r requirements.txt
python src/reporting.py
```

运行后会生成：

- `reports/overview_dashboard.jpg`
- `reports/recommendation_cards.jpg`
- `reports/mimo_insights.json`

## 接入 MiMo API

复制 `.env.example` 并填入自己的 Key：

```bash
MIMO_API_KEY=your_api_key_here
MIMO_BASE_URL=https://your-mimo-openai-compatible-endpoint/v1
MIMO_MODEL=mimo-v2.5
```

请以 MiMo 开放平台控制台 / 文档里展示的实际 Base URL 和模型名称为准。

## 项目结构

```text
mimo-careerlens/
  data/internship_jobs.csv
  src/mimo_client.py
  src/reporting.py
  reports/
  docs/application_statement.md
```

## 后续计划

- 增加简历文本解析，自动匹配岗位 JD 与个人经历。
- 支持城市薪资、行业热度、技能缺口等更多图表。
- 增加 Web UI，让同学上传 JD 后直接生成申请策略。
