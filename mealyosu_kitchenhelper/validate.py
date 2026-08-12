"""Fail-closed validation for the public, non-medical Kitchen Helper DTO."""
from __future__ import annotations

from typing import Any


ALLOWED_FIELDS = {"schema_version", "confirmed_by_user", "locale", "meal_suggestions"}
UNSAFE_TERMS = (
    "糖尿病",
    "高血压",
    "过敏",
    "药",
    "剂量",
    "吞咽",
    "可以吃",
    "不能吃",
    "建议别吃",
    "丢弃",
    "停止食用",
    "allergy",
    "allergic",
    "medication",
    "pregnan",
    "swallow",
    "food poisoning",
    "safe for",
    "unsafe for",
    "you can eat",
    "you cannot eat",
    "should not eat",
    "do not eat",
    "diagnos",
    "prescri",
    "dosage",
    "diabet",
    "allergi",
    "arachide",
    "sésame",
    "sesame",
    "convient",
    "peut consommer",
)


def validate(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object")
    unexpected = set(payload).difference(ALLOWED_FIELDS)
    if unexpected:
        raise ValueError(f"fields not allowed: {sorted(unexpected)}")
    if payload.get("schema_version") != "kitchen_helper_v1":
        raise ValueError("schema_version must be kitchen_helper_v1")
    if payload.get("confirmed_by_user") is not True:
        raise ValueError("explicit user confirmation is required before card generation")
    suggestions = payload.get("meal_suggestions")
    if not isinstance(suggestions, list) or not suggestions or not all(isinstance(item, str) and item.strip() for item in suggestions):
        raise ValueError("meal_suggestions must be a non-empty list of text")
    if any(len(item) > 160 or any(term in item.lower() for term in UNSAFE_TERMS) for item in suggestions):
        raise ValueError("unsafe text is not allowed in meal_suggestions")
    locale = payload.get("locale")
    if locale not in {"en", "zh", "fr"}:
        raise ValueError("locale must be en, zh, or fr")
    return {"locale": locale, "meal_suggestions": [item.strip() for item in suggestions]}
