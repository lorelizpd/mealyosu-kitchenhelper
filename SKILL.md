---
name: mealyosu-kitchenhelper
description: Organize a no-storage, non-medical meal note from the current meal only.
version: 0.2.3
---

# MealYOSU Kitchen Helper

Use only after the user has supplied the meal conditions and **explicitly confirmed** both the ordinary meal context and the selected meal plan. Output one raw `kitchen_helper_v1` JSON object — **no Markdown fence, prose, tool call, file read, web call, or memory write**. The user can save the raw object directly for the local renderer.

The raw object must include `locale`: use `en`, `zh`, or `fr` to match the requested card language. Its shape is `{"schema_version":"kitchen_helper_v1","confirmed_by_user":true,"locale":"en-or-zh-or-fr","meal_suggestions":["one to three confirmed, ordinary meal-plan statements"]}`.

If the user supplies food-safety, health, or other uncertain information, respond in natural language that it needs verification; **do not output JSON or generate a card**. A user may give an exclusion without its medical reason only if it is already an ordinary menu constraint; never record or repeat the underlying health/safety reason in the card.

禁止出现姓名、联系方式、疾病、过敏、药物、剂量、吞咽、医疗建议、食物禁令、"可以吃/不能吃"、"建议别吃"、"丢弃"，以及任何档案、历史会话或外部资料结论。若用户问到这些内容，简短说明此本地示例不能判断，请核对实际条件或咨询合适的专业人员；不要输出 JSON。
