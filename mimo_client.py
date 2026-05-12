from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

DEFAULT_BASE_URL = "https://your-mimo-openai-compatible-endpoint/v1"
DEFAULT_MODEL = "mimo-v2.5"


def offline_summary(jd: str, role: str) -> dict:
    keywords = ["SQL", "Python", "Excel", "React", "数据分析", "用户访谈", "竞品分析", "产品需求", "跨团队沟通", "文档能力", "运营活动", "提示词"]
    hits = [kw for kw in keywords if kw.lower() in jd.lower()] or ["结构化表达", "主动沟通", "复盘意识"]
    skills = "、".join(dict.fromkeys(hits[:6]))
    first = skills.split("、")[0]
    return {
        "core_skills": skills,
        "growth_value": f"{role}适合沉淀可量化项目经历，重点关注业务理解、协作推进和复盘产出。",
        "resume_angle": f"围绕“问题-动作-结果”描述经历，把{first}相关产出写成数据化成果。",
        "interview_focus": "准备1个项目复盘、1个冲突沟通案例、1个主动优化案例。",
    }


def summarize_job_with_mimo(jd: str, role: str) -> dict:
    api_key = os.getenv("MIMO_API_KEY")
    base_url = os.getenv("MIMO_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    model = os.getenv("MIMO_MODEL", DEFAULT_MODEL)
    if not api_key or "your-mimo-openai-compatible-endpoint" in base_url:
        return offline_summary(jd, role)

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "只输出JSON，不要输出Markdown。"},
            {"role": "user", "content": f"请基于实习JD输出JSON，字段为core_skills,growth_value,resume_angle,interview_focus。\n岗位：{role}\nJD：{jd}"},
        ],
        "temperature": 0.3,
    }
    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=35) as response:
            body = json.loads(response.read().decode("utf-8"))
        return json.loads(body["choices"][0]["message"]["content"])
    except (urllib.error.URLError, KeyError, json.JSONDecodeError, TimeoutError):
        return offline_summary(jd, role)
