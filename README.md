# skills

我的个人工程技能集。每个技能都可以独立使用，项目自己的约定留在项目中。

## [verify-work](skills/verify-work/SKILL.md)

验证一次软件改动是否解决了用户的问题。它从项目现有的说明、测试和实际入口出发，给出可复核的结论。小工具可以只跑一条命令。涉及发布时，再检查用户实际访问的版本。

### 安装

在 macOS 或 Linux 上，可以将单个技能复制到 Codex 的个人技能目录。下面的命令在独立终端中执行，已有同名目录时会停止。

```sh
git clone https://github.com/rusherman/skills.git personal-skills &&
cd personal-skills &&
dest="${CODEX_HOME:-$HOME/.codex}/skills" &&
mkdir -p "$dest" &&
mkdir "$dest/verify-work" &&
cp -R skills/verify-work/. "$dest/verify-work/"
```

在新会话中使用。其他支持 SKILL.md 的工具可以按各自约定加载整个 `skills/verify-work` 目录。技能本身没有运行时依赖，执行验证时使用项目需要的工具。

### 试试这样问

- `$verify-work 验证这个修复能否处理含换行的输入，特别检查失败时原文件是否保留。`
- `$verify-work 核对线上运行的是否为候选版本，只读检查，不做发布。`
- `$verify-work 根据这些记录判断转码是否按时完成，列出缺失证据。`
- `$verify-work 把刚刚走通的验证过程整理到项目已有的开发指南中。`

### 如何判断它有没有用

| 观察 | 应得出的结论 |
|---|---|
| 导出结果正确，输入损坏时原文件被清空 | 正常路径通过，失败保护不通过 |
| 发布成功，当前实例的制品摘要却不同 | 不能将该实例上的结果归给候选版本 |
| 任务已受理，仍在约定处理时间内 | 继续跟踪同一任务，暂不判断最终结果 |
| 修复后的用例通过，没有旧版本可重放 | 当前用例通过，原缺陷复现情况未知 |

[验证路径参考](skills/verify-work/references/paths.md) · [项目指南示例](skills/verify-work/references/project-guide.md)

## 灵感来源

[Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack) 对真实入口和持续维护验证方法的重视，以及 [Matt Pocock 的技能集](https://github.com/mattpocock/skills) 的模块化思路。这里的技能独立编写，无需安装它们。
