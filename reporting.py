from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
from statistics import mean

from PIL import Image, ImageDraw, ImageFont

from mimo_client import summarize_job_with_mimo

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "internship_jobs.csv"
REPORT_DIR = ROOT / "reports"


def font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def load_jobs():
    with DATA.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def skill_counter(jobs):
    skill_map = {
        "SQL": ["sql"],
        "Python": ["python"],
        "Excel": ["excel"],
        "React": ["react"],
        "数据分析": ["数据分析", "指标", "漏斗", "看板"],
        "文档能力": ["文档", "报告", "需求"],
        "沟通协作": ["沟通", "跨团队", "推进"],
        "用户研究": ["访谈", "问卷", "用户"],
        "竞品分析": ["竞品"],
        "运营策划": ["运营", "活动", "触达"],
    }
    counter = Counter()
    for job in jobs:
        jd = job["jd"].lower()
        for skill, needles in skill_map.items():
            if any(n.lower() in jd for n in needles):
                counter[skill] += 1
    return counter


def header(draw, title, subtitle):
    draw.rectangle((0, 0, 1400, 160), fill="#143D35")
    draw.text((70, 44), title, fill="#FFFFFF", font=font(42, True))
    draw.text((72, 105), subtitle, fill="#BCE7C7", font=font(22))


def card(draw, box, title, value, color):
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=18, fill="#FFFFFF", outline="#DCE7E1", width=2)
    draw.text((x1 + 28, y1 + 24), title, fill="#5D6B66", font=font(22))
    draw.text((x1 + 28, y1 + 64), value, fill=color, font=font(42, True))


def overview(jobs, output):
    img = Image.new("RGB", (1400, 920), "#F6FBF7")
    draw = ImageDraw.Draw(img)
    header(draw, "MiMo CareerLens｜实习岗位智能洞察", "用 MiMo 总结 JD，用数据报表辅助大学生选择高含金量实习")
    salaries = [int(j["salary_per_day"]) for j in jobs]
    cities = Counter(j["city"] for j in jobs)
    industries = Counter(j["industry"] for j in jobs)
    skills = skill_counter(jobs).most_common(6)
    card(draw, (70, 205, 370, 340), "样例岗位", f"{len(jobs)} 个", "#1F7A4D")
    card(draw, (410, 205, 710, 340), "平均日薪", f"{round(mean(salaries))} 元", "#D46A2C")
    card(draw, (750, 205, 1050, 340), "覆盖城市", f"{len(cities)} 城", "#2878B5")
    card(draw, (1090, 205, 1330, 340), "行业方向", f"{len(industries)} 类", "#8B5FBF")
    draw.rounded_rectangle((70, 390, 1330, 850), radius=22, fill="#FFFFFF", outline="#DCE7E1", width=2)
    draw.text((110, 430), "岗位 JD 高频能力要求", fill="#143D35", font=font(30, True))
    draw.text((110, 474), "用于判断岗位是否能积累可写进简历的硬实力", fill="#6C7A75", font=font(20))
    max_v = max(v for _, v in skills) or 1
    for i, (label, value) in enumerate(skills):
        y = 535 + i * 52
        draw.text((120, y - 2), label, fill="#24433C", font=font(21, True))
        bw = int(610 * value / max_v)
        draw.rounded_rectangle((300, y, 300 + bw, y + 30), radius=10, fill="#62B46E")
        draw.text((318 + bw, y - 1), str(value), fill="#24433C", font=font(21, True))
    draw.text((1010, 520), "城市分布", fill="#143D35", font=font(28, True))
    colors = ["#62B46E", "#F0A65A", "#5CA9E6", "#A98CE5"]
    total = sum(cities.values())
    for i, (city, count) in enumerate(cities.most_common()):
        y = 570 + i * 50
        draw.rounded_rectangle((1010, y, 1050, y + 28), radius=8, fill=colors[i % len(colors)])
        draw.text((1070, y - 3), f"{city}  {count / total:.0%}", fill="#24433C", font=font(22, True))
    img.save(output, quality=95)


def recommendations(jobs, insights, output):
    img = Image.new("RGB", (1400, 980), "#FFF9F0")
    draw = ImageDraw.Draw(img)
    header(draw, "MiMo CareerLens｜岗位推荐与申请策略", "从岗位价值、技能匹配和转正机会三个维度输出申请建议")
    draw.rounded_rectangle((70, 205, 1330, 900), radius=22, fill="#FFFFFF", outline="#EADCC4", width=2)
    draw.text((115, 245), "TOP 5 高含金量岗位卡片", fill="#513A18", font=font(32, True))
    insight_map = {(i["company"], i["role"]): i for i in insights}
    for i, job in enumerate(sorted(jobs, key=lambda j: int(j["salary_per_day"]), reverse=True)[:5]):
        insight = insight_map[(job["company"], job["role"])]
        y = 315 + i * 108
        draw.rounded_rectangle((115, y, 1285, y + 82), radius=16, fill="#FFF6E8", outline="#F0C987")
        draw.text((145, y + 18), f"{i + 1}. {job['company']}｜{job['role']}", fill="#2D332F", font=font(24, True))
        draw.text((620, y + 18), f"{job['city']} · {job['salary_per_day']}元/天", fill="#C05C2A", font=font(22, True))
        draw.text((145, y + 50), f"简历切入：{insight['resume_angle'][:52]}", fill="#5A5F5C", font=font(18))
    draw.text((115, 835), "申请节奏建议：优先投递 AI 产品、数据分析、商业分析类岗位；每周复盘 JD 高频词，动态优化简历关键词。", fill="#513A18", font=font(22, True))
    img.save(output, quality=95)


def main():
    jobs = load_jobs()
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    insights = []
    for job in jobs:
        item = summarize_job_with_mimo(job["jd"], job["role"])
        item["company"] = job["company"]
        item["role"] = job["role"]
        insights.append(item)
    (REPORT_DIR / "mimo_insights.json").write_text(json.dumps(insights, ensure_ascii=False, indent=2), encoding="utf-8")
    overview(jobs, REPORT_DIR / "overview_dashboard.jpg")
    recommendations(jobs, insights, REPORT_DIR / "recommendation_cards.jpg")
    print("Generated reports in", REPORT_DIR)


if __name__ == "__main__":
    main()
