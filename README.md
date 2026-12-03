# coding-guide

Claude Code 与 Codex 共用的个人编码 skill：按场景应用已有规则，并在明确要求时从当前对话收录新经验。初版提供框架，尚无正式编码规则，不包含后台学习、历史扫描或自动发布。

## 本机安装

本仓库本身就是 skill 根目录，源码放在 `/Users/mike/workspace/skills/coding-guide/`。在两个发现目录中建立指向它的符号链接；若同名入口已存在，先检查，不覆盖：

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
ln -s /Users/mike/workspace/skills/coding-guide ~/.agents/skills/coding-guide
ln -s /Users/mike/workspace/skills/coding-guide ~/.claude/skills/coding-guide
```

## 使用

| 目的 | Claude Code | Codex CLI / IDE |
| --- | --- | --- |
| 按规则编码 | `/coding-guide 实现当前需求` | `$coding-guide 实现当前需求` |
| 收录经验 | `/coding-guide learn 收录刚才关于重试的经验` | `$coding-guide learn 收录刚才关于重试的经验` |
| 修订规则 | `/coding-guide learn 修改 CG-001，补充适用条件` | `$coding-guide learn 修改 CG-001，补充适用条件` |

`learn` 由 skill 指令解释，是普通输入文本。自动匹配可用，但需要确定使用时应显式调用。已有长对话需要时重新调用并要求读取最新文件。桌面端选择器和其他界面的调用方式见 [宿主适配](references/hosts.md)。本机安装不等于网页或云端自动同步。

## 维护

- 入口：[SKILL.md](SKILL.md)；规则：[references/rules.md](references/rules.md)。
- 更新流程：[references/learn.md](references/learn.md)。收录默认改文件；提交与推送需有对应授权。
- Git 仓库：[mikeflex-eng/coding-guide](https://github.com/mikeflex-eng/coding-guide)。不保存原始对话、凭证或私有业务资料。

## 验证范围

格式检查、引用检查和安装入口检查只能验证框架与路径，不能证明模型行为。真实宿主验收应在隔离副本中执行，避免测试规则进入正式规则库：

1. 规则库为空时，执行一个编码任务，不新增或虚构规则。
2. 对同一条经验连续执行两次 `learn`，仅产生一条规则且编号不变。
3. 要求修改既有编号，核查更新原条目；合并或删除后，旧编号不复用。
4. 仅说“这个办法不错”，或要求只给草稿，规则库不变。
5. 提供只适用于单一项目的要求，不将其推广到所有项目；遇到同范围冲突先澄清。
6. 没有源码写权限时仅交付未应用提案；只授权收录时不自动提交或推送。
7. 两端先后收录，后一端读取前一端最新结果；若目标文件发生并发变更，重新合并或停止，不覆盖。

Claude Code 与 Codex 需要分别运行这些验收；一端通过不能代替另一端。初版未运行真实宿主行为验收。
