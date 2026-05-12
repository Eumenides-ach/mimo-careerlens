"""Minimal MiMo/OpenAI-compatible chat client with an offline fallback."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request


DEFAULT_BASE_URL = "https://your-mimo-openai-compatible-endpoint/v1"
DEFAULT_MODEL = "mimo-v2.5"


def _keyword_summary(text: str) -> str:
    keywords = [
        "SQL",
        "Python",
        "Excel",
        "React",
        "数据分析",
        "用户访谈",
        "竞品分析",
        "产品需求",
        "跨团队沟通",
        "文档能力",
        "运营活动",
        "A/B实验",
        "提示词",
        "多模态",
    ]
    hits = [kw for kw in keywords if kw.lower() in text.lower()]
    if not hits:
        hits = ["结构化表达", "主动沟通", "复盘意识"]
    return "、".join(dict.fromkeys(hits[:6]))


def summarize_job_with_mimo(jd: str, role: str) -> dict:
    """Return JD insights.

    If MIMO_API_KEY is not set or the request fails, this returns a deterministic
    offline summary so the project remains runnable in public demos.
    """

    api_key = os.getenv("MIMO_API_KEY")
    if not api_key:
        return offline_summary(jd, role)

    base_url = os.getenv("MIMO_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    if "your-mimo-openai-compatible-endpoint" in base_url:
        return offline_summary(jd, role)
    model = os.getenv("MIMO_MODEL", DEFAULT_MODEL)
    url = f"{base_url}/chat/completions"
    prompt = (
        "你是校园求职顾问。请基于下面实习JD输出JSON，字段为"
        "core_skills, growth_value, resume_angle, interview_focus。"
        f"\n岗位：{role}\nJD：{jd}"
    )
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "只输出JSON，不要输出Markdown。"},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.3,
    }
    request = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=35) as response:
            body = json.loads(response.read().decode("utf-8"))
        content = body["choices"][0]["message"]["content"]
        return json.loads(content)
    except (urllib.error.URLError, KeyError, json.JSONDecodeError, TimeoutError):
        return offline_summary(jd, role)


def offline_summary(jd: str, role: str) -> dict:
    skills = _keyword_summary(jd)
    return {
        "core_skills": skills,
        "growth_value": f"{role}适合用于沉淀可量化项目经历，重点关注业务理解、协作推进和复盘产出。",
        "resume_angle": f"围绕“问题-动作-结果”描述经历，把{skills.split('、')[0]}相关产出写成数据化成果。",
        "interview_focus": "准备1个项目复盘、1个冲突沟通案例、1个主动优化案例。",
    }
