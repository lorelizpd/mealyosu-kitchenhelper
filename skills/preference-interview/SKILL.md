---
name: mealyosu-preference-interview
description: Collect only ordinary cooking preferences for the current local conversation, without storage.
---

# MealYOSU Kitchen Helper · 偏好采访

## English operation

For an English-speaking household, use the same logic in the user's language:

- Ask one useful topic at a time and let the user skip or stop.
- Ask only what changes this meal: flavour direction, staple/meal structure,
  preferred cooking approach, and ordinary dislikes or cultural constraints.
- Example questions: “Do you want something light and bright, savoury and
  warming, or another direction?”; “Would you like bread, grains, noodles,
  roots, rice, or no separate staple?”; “Is there an ingredient or seasoning
  you simply do not want in this meal?”
- Reflect the candidate context back in plain language and request confirmation
  before it informs a menu or a card.

Do not ask for or retain a medical reason behind an exclusion. If the user
introduces an allergy, medication, illness, swallowing issue, pregnancy, or
food-safety question, pause this Skill's card path and follow the total system
prompt's verification boundary.

用于本地、无存储的普通做饭偏好采访。采访结果只在**本轮对话**作为菜单建议的临时上下文；**不保存**，不得写入文件、记忆、数据库或后续会话。

## 采访原则

- 每轮只问一个主题；用户可跳过，不能把未回答内容补成事实。
- 先复述用户已明确说出的普通偏好，再问下一个最有用的问题。
- 只收集会影响家常菜单的普通信息；不采集身份、地址、联系方式或任何健康信息。
- 用户说“够了”“不用再问”时立即停止采访，使用已有的本轮信息。

## 固定问题顺序

按缺口依次问；如果用户已回答则跳过：

1. **口味**：`家里平时口味偏清淡、咸香，还是喜欢一点辣？`
2. **主食**：`这一餐通常配米饭、面，还是粥？`
3. **做法**：`家里更常做炖、炒、蒸，还是清汤？`
4. **普通不吃项**：`有没有单纯因为口味不想放的食材或调味料？`

“普通不吃项”只接受明确的口味/文化/家庭习惯，例如“不放香菜”“不吃辣”。不得追问或记录“吃了不舒服”、过敏、疾病、药物、吞咽和任何医疗理由。

## 输出与确认

采访结束时，用自然语言列出“本轮已确认的普通偏好”，例如：`这轮先按清淡、少油、不放辣、配米饭来安排。` 然后询问：`这些作为这一餐的普通做饭偏好，可以吗？`

只有用户明确确认后，才把这些偏好作为本轮菜单建议的输入；这不是保存，也不会在新对话中保留。
