# skills

三个可以单独使用的个人工程技能。每个技能帮助做一个决定。

| 问题 | 技能 | 交付内容 |
| --- | --- | --- |
| 这项工作能派了吗？ | [task-design](skills/task-design/SKILL.md) | 可交接的任务、外部约束、并行依赖和联调责任 |
| 这个方案值得现在合入吗？ | [design-review](skills/design-review/SKILL.md) | 独立的设计判断、必要的复杂度、调整代价和时机 |
| 能确认它已生效吗？ | [verify-work](skills/verify-work/SKILL.md) | 真实入口、版本归属、最终状态和证据缺口 |

## 使用示例

- **派工**　“用 task-design 审查这三个并行任务。共享事件谁来定义？谁先上线？由谁从哪个入口验收？” 如果字段名冲突，应确定一份定义和维护角色。旧消费者严格拒绝未知字段时，先让消费者能接收新事件。
- **设计**　“用 design-review 评审这个 MR，说明有没有更简单的做法。” 订单页展示当前用户名时先核实现有接口。若要复印历史寄件凭证，当前姓名无法替代当时的收件人。明确区分阻断、建议和未核实项。
- **交付**　“用 verify-work 核对部署和批处理记录，给出可以告诉用户的结论。” 先确认哪些实例确实运行目标制品，按条目区分已生效、失败和等待同步。重复的项目操作可留在[项目指南](skills/verify-work/references/project-guide.md)。

## 搭配 Matt Pocock 的技能

可选用 [mattpocock/skills](https://github.com/mattpocock/skills) 中的能力。两个仓库相互独立。

- **任务拆分**　先澄清目标，按需参考 [to-tickets](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets) 拆出可独立验收的工作，再用 task-design 审查草稿。to-tickets 和 [to-spec](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec) 可能直接发布工单，先检查目标配置和授权。只需草稿时直接用 task-design。写正式规格时区分已确认的外部契约和内部设计建议。
- **代码评审**　[code-review](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) 检查 Standards 和 Spec，design-review 另问需求指定的做法是否合理。需要独立判断时，让评审者在不同上下文使用相同基线与材料，再汇总去重。同一会话顺序执行时不要声称独立盲审。
- **验证**　定位问题可参考 [diagnosing-bugs](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs)，用 verify-work 核对修复后实际能证明什么。

## 本地安装与更新

在 macOS 或 Linux 上把仓库放在稳定的本地目录。在仓库根目录执行下列命令，按需只保留使用的客户端。已有同名目录或链接会跳过，迁移旧副本前请先比较并备份。

```sh
(
  set -e
  for dest in "${CODEX_HOME:-$HOME/.codex}/skills" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"; do
    mkdir -p "$dest"
    for name in task-design design-review verify-work; do
      test -f "$PWD/skills/$name/SKILL.md"
      if [ -e "$dest/$name" ] || [ -L "$dest/$name" ]; then
        echo "已存在，跳过 $dest/$name"
        continue
      fi
      ln -s "$PWD/skills/$name" "$dest/$name"
    done
  done
)
```

链接直接指向本地检出。切换分支和编辑文件会影响下一次加载，更新后在新会话中确认。团队项目保留自己的测试、发布与验收约定。无需将个人规则放进业务仓库。

## 评测与来源

[九个对照场景](evals/README.md)用于检查技能变更，覆盖契约冲突、生产装配、运行版本和异步结果等问题。灵感来自 [Cursor pstack](https://github.com/cursor/plugins/tree/main/pstack) 与 [Matt Pocock 的技能集](https://github.com/mattpocock/skills)。
