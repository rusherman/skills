# skills

我的个人工程技能集。我用它们把需求写清楚、判断方案是否合适，再验证用户实际得到的结果。三个技能都能独立使用，项目约定留在项目中。

| 技能 | 什么时候用 | 主要产出 |
| --- | --- | --- |
| [task-design](skills/task-design/SKILL.md) | 给开发者或 AI 派工前、改写已有工单 | 本轮交付范围、验收条件、依赖顺序和联调责任 |
| [design-review](skills/design-review/SKILL.md) | 需求讨论、方案定稿前、PR 或 MR 评审 | 独立的 Design 结论、替代方案、改动代价和建议时机 |
| [verify-work](skills/verify-work/SKILL.md) | 复现缺陷、验证修复、核对发布和验收证据 | 实测结果、适用版本、未覆盖条件和下一步 |

## 推荐搭配 Matt Pocock 的技能

### 派工前

如果需求还不明确，先用 Matt 的 [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) 澄清影响范围的决定。再用 task-design 写出可交接的草稿。需要正式发布时，可按需用 Matt 的 [to-spec](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec) 整理规格，或 [to-tickets](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets) 拆成有关联的工单。两者都可能写入项目的任务系统。只想讨论草稿时，单独调用 task-design 即可。

例如，用户想在刷新后看出导出是否完成，草稿却只写了“新增状态字段”。如果已有接口能区分处理中的任务和可下载的文件，可以这样派工。

> **刷新后仍能找到导出结果**
>
> 用户提交导出后重新打开任务列表，能判断哪份文件可以下载。
>
> - 文件尚未生成时，重新打开列表能看到处理中的任务，不会误以为可以下载。
> - 文件生成后，重新打开列表可下载该次导出的文件，内容与提交时选择的范围一致。

这样能验出“界面显示完成但文件无法下载”的问题，同时让开发者自行选择如何获取状态。

### 代码评审与验证

做完整代码评审时，我推荐搭配 [mattpocock/skills](https://github.com/mattpocock/skills)。它的 [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) 提供两个评审维度。这里的 design-review 补上第三个问题。

| 维度 | 由谁检查 | 要回答的问题 |
| --- | --- | --- |
| Standards | Matt 的 code-review | 代码是否符合项目规范？ |
| Spec | Matt 的 code-review | 实现是否满足原始需求？ |
| Design | 本仓库的 design-review | 即使前两项都通过，需求规定的做法是否合理？有没有代价更低、同样满足约束的方案？ |

例如，需求指定把用户姓名复制到每张订单。若页面只展示当前用户名，现有接口已提供这个值，复制会多出一套同步逻辑。若订单必须保留下单时的收件人，实时用户名就无法还原历史。两种情况下，代码都可能完全符合说明，设计结论却不同。

在已安装两套技能的 Codex 中，可以显式组合调用。请按项目替换基线和需求路径。

> 用 $code-review 和 $design-review 评审 origin/main 到 HEAD 的改动，需求见 docs/export.md。使用相同的比较范围，分别输出 Standards、Spec、Design。设计轴先独立检查生产调用路径，再评估需求指定的做法，写明调整代价和时机。

仅安装本仓库不会自动调用 Matt 的技能。遇到模块边界问题，可用 [codebase-design](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) 讨论接口。改动完成后，再用 verify-work 单独验证实际行为。

## 单独使用

- `$task-design 把工单改成可以直接交给开发者的任务。保留已签约的外部格式，内部做法作为建议。`
- `$task-design 检查这两项并行任务是否有重叠，明确共享契约的合入顺序，以及谁负责哪条联调验收。`
- `$design-review 评审这份需求草稿，指出哪些条款提前限定了实现，给出可以验收的改写。`
- `$design-review 看这个 MR 是否需要新增接口，沿实际调用路径检查已有数据能否复用。`
- `$verify-work 验证导出失败时原文件是否保留，分别记录退出码和文件内容。`
- `$verify-work 只读核对线上运行的是否为候选版本，把这次走通的检查步骤整理到项目指南。`

验证时区分观察和结论。任务已受理时继续追踪终态。当前实例与候选制品摘要不同，就不能将该实例的结果归给候选版本。只有修复后用例通过时，原缺陷是否能复现仍需单独说明。

[验证路径参考](skills/verify-work/references/paths.md) · [项目指南示例](skills/verify-work/references/project-guide.md)

## 安装

在 macOS 或 Linux 上，从 GitHub 克隆后将选定技能复制到 Codex 个人目录。在下面的循环中保留需要的技能名即可。已有同名目录会跳过，更新前请自行对比本地修改。

```sh
(
  set -e
  git clone https://github.com/rusherman/skills.git personal-skills
  cd personal-skills
  dest="${CODEX_HOME:-$HOME/.codex}/skills"
  mkdir -p "$dest"
  for skill in task-design design-review verify-work; do
    if [ -e "$dest/$skill" ] || [ -L "$dest/$skill" ]; then
      echo "已存在，跳过 $skill"
      continue
    fi
    mkdir "$dest/$skill"
    cp -R "skills/$skill/." "$dest/$skill/"
  done
)
```

在新会话中使用。其他支持 SKILL.md 的工具可以按各自约定加载对应的技能目录。Matt 的技能按其[仓库说明](https://github.com/mattpocock/skills#installation-30-second-setup)另行安装。

## 灵感来源

[Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack) 对真实入口和验证方法维护的重视，以及 [Matt Pocock 的技能集](https://github.com/mattpocock/skills) 的模块化思路。这里的技能独立编写，无需安装它们。
