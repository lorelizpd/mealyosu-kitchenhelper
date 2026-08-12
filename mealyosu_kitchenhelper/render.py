"""Deterministic HTML rendering for an explicitly confirmed local meal note."""
from __future__ import annotations

import html
from typing import Any

def render_card(memo: dict[str, Any]) -> str:
    """Render an already validated, local Kitchen Helper payload."""
    locale = memo.get("locale")
    localized = {
        "en": {
            "lang": "en", "title": "MealYOSU · Meal memo", "heading": "Meal memo",
            "subtitle": "Keep the confirmed plan for this meal.", "confirmed": "Confirmed · this meal only",
            "section": "Meal plan", "empty": "There is not enough confirmed everyday context yet.",
            "footer": "Synthetic example · local only · for everyday meal conversation, not professional advice.",
        },
        "fr": {
            "lang": "fr", "title": "MealYOSU · Mémo du repas", "heading": "Mémo du repas",
            "subtitle": "Conservez le plan confirmé pour ce repas.", "confirmed": "Confirmé · pour ce repas",
            "section": "Menu", "empty": "Le contexte quotidien confirmé est encore insuffisant.",
            "footer": "Exemple synthétique · local uniquement · pour les échanges quotidiens, sans remplacer un avis professionnel.",
        },
        "zh": {
            "lang": "zh-CN", "title": "食有数 · 本餐备忘", "heading": "本餐备忘",
            "subtitle": "把已经确认的话，留给这一餐。", "confirmed": "已确认 · 本轮有效",
            "section": "膳食推荐", "empty": "目前可用的日常信息还不够。",
            "footer": "<span class=\"stamp\">合成示例</span>无存储，仅供日常做饭沟通参考，不替代专业意见。",
        },
    }
    copy = localized[locale]
    recommendation_items = "".join(
        f"<li>{html.escape(item)}</li>" for item in memo["meal_suggestions"]
    ) or f"<li>{copy['empty']}</li>"
    return "\n".join(
        (
            f"<!doctype html><html lang=\"{copy['lang']}\"><head><meta charset=\"utf-8\">",
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
            f"<title>{copy['title']}</title><style>",
            ":root{--paper:#FDF8F0;--card:#FFFFFF;--surface:#FAF1E6;--border:#E8DDD0;--primary:#C73E1D;--ink:#B5391F;--text:#2D2A26;--muted:#756B63;--success:#496B5B}",
            "*{box-sizing:border-box}body{margin:0;min-height:100vh;background:var(--paper);color:var(--text);font:16px/1.7 -apple-system,BlinkMacSystemFont,'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif}",
            ".page{width:min(100% - 32px,560px);margin:0 auto;padding:28px 0 40px}.brand{display:flex;align-items:center;gap:9px;margin:0 0 14px;color:var(--ink);font-weight:700;letter-spacing:.04em}.brand-mark{width:9px;height:9px;border-radius:50%;background:var(--primary);box-shadow:13px 0 0 #E8DDD0}",
            "main{overflow:hidden;background:var(--card);border:1px solid var(--border);border-radius:20px;box-shadow:0 12px 30px rgb(95 64 38 / 9%)}.head{padding:24px 24px 20px;background:linear-gradient(135deg,#FAF1E6,#FFF)}.eyebrow{margin:0 0 5px;color:var(--primary);font-size:12px;font-weight:700;letter-spacing:.12em}.head h1{margin:0;font-family:'Noto Serif SC','Songti SC',serif;font-size:28px;line-height:1.25}.head p{margin:7px 0 0;color:var(--muted);font-size:14px}",
            "section{padding:22px 24px;border-top:1px solid var(--border)}h2{margin:0 0 13px;font-size:16px;color:var(--ink)}h2::before{content:' ';display:inline-block;width:4px;height:17px;margin-right:9px;vertical-align:-3px;border-radius:3px;background:var(--primary)}ul{display:grid;gap:10px;margin:0;padding:0;list-style:none}li{position:relative;padding:12px 14px 12px 30px;border:1px solid #F0E7DD;border-radius:12px;background:#FFFDFC}li::before{content:'·';position:absolute;left:13px;color:var(--primary);font-size:24px;line-height:20px}.confirmed{display:inline-block;margin-top:13px;padding:4px 9px;border:1px solid #BFD0C5;border-radius:999px;background:#F2F7F3;color:var(--success);font-size:12px;font-weight:700}",
            ".foot{margin:0;padding:15px 24px;background:#FAF8F5;border-top:1px solid var(--border);color:var(--muted);font-size:12px}.stamp{display:inline-block;margin-right:7px;padding:1px 6px;border:1px solid #D9C4B8;border-radius:4px;color:var(--ink);font-size:11px;letter-spacing:.05em}@media (max-width:380px){.page{width:min(100% - 24px,560px);padding-top:18px}.head,section{padding-left:18px;padding-right:18px}.head h1{font-size:25px}.foot{padding-left:18px;padding-right:18px}}</style></head>",
            "<body><div class=\"page\"><p class=\"brand\"><span class=\"brand-mark\"></span>食有数 <span aria-hidden=\"true\">/</span> MealYOSU <span aria-hidden=\"true\">·</span> Kitchen Helper</p><main>",
            f"<header class=\"head\"><p class=\"eyebrow\">MEAL NOTE · LOCAL ONLY</p><h1>{copy['heading']}</h1><p>{copy['subtitle']}</p><span class=\"confirmed\">{copy['confirmed']}</span></header>",
            f"<section><h2>{copy['section']}</h2><ul>" + recommendation_items + "</ul></section>",
            f"<p class=\"foot\">{copy['footer']}</p></main></div></body></html>",
        )
    )
