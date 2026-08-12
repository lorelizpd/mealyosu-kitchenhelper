# MealYOSU Kitchen Helper

<p align="center"><img src="docs/social-preview.png" alt="MealYOSU Kitchen Helper · 食有数 · 厨房小助手" width="640"></p>

[English](README.en.md) · [中文](README.md)

一个可本地运行、无存储的膳食健康智能体 Skill + 工作流示例。它将用户本轮**明确确认**的饮食偏好、当餐食材和实际做饭条件，组织成有取舍的菜单与最终建议卡。

这不是 MealYOSU 托管版，不连接网站、外部 API、MCP、数据库或任何托管服务；不诊断、不保存用户信息，也不对食物作“可以吃/不能吃”的裁决。有待核对的食品安全或健康信息时，不生成卡。

## 选择一种使用方式

- **只想让有自定义指令的 chatbot 做菜单设计**：复制 [PROMPT-BUNDLE.md](PROMPT-BUNDLE.md)，按 [USAGE.md](USAGE.md) 的 Path A 操作；无需代码。
- **你的本地 Agent 支持多份 Skill**：安装 `SYSTEM_PROMPT.md` 和 Skills，按 [USAGE.md](USAGE.md) 的 Path B 操作。
- **还想生成可验证的本地 HTML 餐卡**：在可运行 Python 3.10+ 的环境按 [USAGE.md](USAGE.md) 的 Path C 操作。
- **还想让 Agent 参考本地菜谱做法/份量**：按 [USAGE.md](USAGE.md) 的 Path D 自行同步一个许可清楚的来源。

完整操作说明见 [USAGE.md](USAGE.md)。

## 零配置运行

需要 Python 3.10+，不需要安装依赖、账号或网络：

```bash
cd path/to/mealyosu-kitchenhelper
python3 -m mealyosu_kitchenhelper.demo \
  --fixture examples/lunch-light.json --out /tmp/kitchen-helper.html
# 打开卡片：macOS 用 open，Linux 用 xdg-open，Windows 用 start
open /tmp/kitchen-helper.html
python3 -m unittest discover -s tests -v
```

## 从本地 Agent 到卡片

有两个明确确认门：

1. 采访结束后，用户确认“本轮普通做饭偏好”；Agent 才用它们拟定菜单。
2. 用户确认“生成本餐备忘”；Agent 才输出 `kitchen_helper_v1` JSON。

让 Agent 产生一个**无 Markdown 围栏的 JSON 对象**；直接保存成一个本地文件，例如 `/tmp/confirmed-meal.json`，然后运行：

```bash
cd path/to/mealyosu-kitchenhelper
python3 -m mealyosu_kitchenhelper.demo \
  --input /tmp/confirmed-meal.json --out /tmp/kitchen-helper.html
# 打开卡片：macOS 用 open，Linux 用 xdg-open，Windows 用 start
open /tmp/kitchen-helper.html
```

`--input` 只接受 `confirmed_by_user: true` 的 `kitchen_helper_v1`；任何待核对、健康、食品裁决或额外字段都会被拒绝，且不会生成卡片。

## 浏览器演示（可选）

[`studio-demo/`](studio-demo/) 是一个纯前端的演示页（与本仓库渲染器行为一致），可以直接用浏览器打开或部署到任意静态空间：

```bash
open studio-demo/index.html          # macOS
xdg-open studio-demo/index.html      # Linux
start studio-demo/index.html         # Windows
```

在演示页里编辑或粘贴一个 `kitchen_helper_v1` JSON，点「渲染餐卡」即可看到本地渲染结果；校验器会拒绝未确认、含健康/食品裁决或未知字段的内容。设计风格与 MealYOSU 官网一致。

## 给本地 Agent 使用

把 `SYSTEM_PROMPT.md` 作为 Agent 的系统提示词，并把根目录 `SKILL.md`、`skills/preference-interview/SKILL.md`、`skills/menu-compose/SKILL.md`、`skills/recipe-retrieve/SKILL.md` 与可选的 `skills/selective-eating/SKILL.md` 放入同一 Agent 的 Skills 目录。完整顺序见 `WORKFLOW.md`：按需采访并确认本餐上下文；用户要求做法、份量、替代或依据时，先用已许可的菜谱源检索，再将来源事实和 MealYOSU 的餐桌判断分开表达；最后才确认菜单并输出 `kitchen_helper_v1` JSON。

本仓库不规定偏好如何跨会话保存：用户可完全不保存，也可让自己的本地 Agent 使用可编辑的 Markdown 或本地 memory。仓库自身不提供、读取或上传档案。

按平台无关的操作步骤部署，见 [QUICKSTART.md](QUICKSTART.md)。

## 运行机制

![MealYOSU Kitchen Helper 本地工作流](assets/workflow.svg)

这张图是开源包的**执行架构**，不是概念示意：绿色 Gate 是用户必须输入的确认动作；其余节点由已安装本包 Prompt/Skills 的本地 Agent 按工作流自动运行。可选菜谱检索只读取用户自行同步、许可清楚的本地来源；只有本餐确认后的普通菜单才会进入 JSON 和离线 HTML 卡。它不连接 Profile 服务、网站或托管存储。

```mermaid
flowchart LR
  subgraph U[用户：唯一的输入与确认方]
    U0[输入：人数、时间、器具、场景<br/>可选：食材、文化、目标]
    G1{Gate 1：确认/编辑<br/>本餐上下文}
    G2{Gate 2：选择并明确确认<br/>一个菜单}
    U1[保存 JSON；本地运行渲染命令]
  end
  subgraph A[用户自己的本地 Agent：自动执行]
    I[preference-interview<br/>只问缺失且会改变菜单的问题]
    R{用户需要做法、份量、替代<br/>或来源依据？}
    S[recipe-retrieve，可选<br/>检索用户同步的许可来源；<br/>先过滤已确认直接排除项]
    M[menu-compose<br/>生成 1–3 个菜单候选；<br/>分开 Source facts / MealYOSU reasoning]
    J[root SKILL.md<br/>输出无围栏的 kitchen_helper_v1 JSON]
    V[validate.py<br/>拒绝未确认、敏感或不安全 DTO]
    H[render.py<br/>确定性生成本地 HTML Meal Memo]
  end
  U0 --> I --> G1
  G1 --> R
  R -- 是 --> S --> M
  R -- 否 --> M
  M --> G2 --> J --> U1 --> V --> H
```

关键时序：Agent **不能**在 Gate 1 前把采访推断当作约束；不能在 Gate 2 前输出 JSON 或卡片。用户没有要求方法、份量、替代或来源依据时，`recipe-retrieve` 不运行；菜单编排直接使用已确认的当餐上下文。

| 阶段 | 用户需要给什么 | Agent 自动做什么 | 可得到什么 |
| --- | --- | --- | --- |
| 开始 | 人数、时间、器具、场景；已知食材或目标可选 | 判断缺少哪些会改变菜单的信息 | 最多 1–3 个简短采访问题 |
| Gate 1 | 确认、编辑或跳过本餐上下文 | 把已确认内容作为本餐约束 | 可用的菜单设计上下文 |
| 候选 | 如需做法/份量/依据，给本地菜谱目录或允许的来源 | 可选地检索本地来源、直接过滤已确认排除项、再编排 1–3 个菜单 | 菜单候选；**Source facts** 与 **MealYOSU reasoning** 分开 |
| Gate 2 | 明确选择/确认一个菜单 | 只在此时输出严格 DTO | 原始 `kitchen_helper_v1` JSON |
| 渲染 | 将 JSON 保存为本地文件并运行一条命令 | 校验后确定性渲染 | 本地 HTML Meal Memo |

三个合成可用性情景（法国花生/芝麻排除项、美国儿童选择性进食、墨西哥素食家庭）及其验证边界见 [examples/usability-scenario-matrix.md](examples/usability-scenario-matrix.md)。

三段新对话 task 的黑盒回放及本地交接验证见 [REAL-DIALOGUE-TEST-REPORT-20260812.md](REAL-DIALOGUE-TEST-REPORT-20260812.md)。

## 公开边界

- 允许：用户确认后的本餐菜单、全球化饮食语境、中式“平衡与留白”设计灵感、合成示例、确定性本地渲染。
- 拒绝：未确认/待核对事项进入餐卡、疾病或药物建议、食品裁决、把 RAG 当作个体化结论、网络/云端托管依赖。
- RAG 来源仅以 `rag/sources.yaml` 和 `rag/queries.md` 的可追溯模板形式提供；使用者应自行核对原始来源条款。

代码与自创样例采用 Apache-2.0；MealYOSU 名称和 Logo 的使用规则见 `TRADEMARK.md`。
