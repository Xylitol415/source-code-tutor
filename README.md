# 源码导师 · Source Code Tutor

在 **Codex、Claude Code 和 Google Antigravity** 里跟着真实项目读源码。从一个看得见结果的功能开始，沿调用链找到关键判断，先预测，再用代码和测试验证。默认用中文讲解，一次只问一个问题。

例如，最后一本书已经借出，同一位读者又点了一次借书按钮。系统会提示“库存不足”还是“已经借过”？导师会带你找到入口，等你预测后一起核对两个判断的执行顺序，再换一位读者试试。

## 安装与调用

三个客户端共用仓库根目录的 [SKILL.md](SKILL.md)。在本机按需选择安装位置。下表中的路径面向本地会话，远程工作环境需要单独提供技能和学习记录。

| 客户端 | 推荐个人安装位置 | 在想学习的项目中输入 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/source-code-tutor/` | `$source-code-tutor 带我从一个真实功能开始读源码` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/source-code-tutor/` | `/source-code-tutor 带我从一个真实功能开始读源码` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/source-code-tutor/` | App 和 CLI 可输入 `/source-code-tutor`。独立 IDE 可输入“使用 source-code-tutor 带我读源码” |

### 用 Git 安装

在 macOS 或 Linux 终端中设置仓库地址，再执行需要的安装行。Git 会创建缺少的父目录。已安装的客户端无需重复克隆。

```sh
repo=https://github.com/Xylitol415/source-code-tutor.git

# Codex
git clone "$repo" "$HOME/.agents/skills/source-code-tutor"

# Claude Code
git clone "$repo" "$HOME/.claude/skills/source-code-tutor"

# Google Antigravity App、CLI 或独立 IDE
git clone "$repo" "$HOME/.gemini/config/skills/source-code-tutor"
```

如果 Codex 已能从 `~/.codex/skills/source-code-tutor/` 加载旧版，在原处更新即可。Antigravity App 和 CLI 也会读取 `~/.agents/skills/`，已有可用副本时可直接复用。独立 IDE 可在侧栏的 Customizations 中查看技能。安装后在目标项目里新开会话。

用 Git 克隆的副本可在对应目录运行 `git pull --ff-only` 更新。分别克隆了多份时，每份都需要更新。Windows 用户可用 Git 将仓库克隆到表中对应的用户目录。

### 用 Skills CLI 安装

也可以选择 CLI。例如，同时为 Codex 和 Claude Code 安装到个人目录。

```sh
npx skills add Xylitol415/source-code-tutor --skill source-code-tutor -a codex claude-code -g
```

### 只给一个项目使用

将完整技能目录放入目标项目。Codex 和 Antigravity 使用 `.agents/skills/source-code-tutor/`，Claude Code 使用 `.claude/skills/source-code-tutor/`。保留 `scripts/` 和 `references/` 的相对位置。

## 学习示例

在技能名称后加上想学的内容，也可以直接用自然语言指定技能。

| 想做什么 | 示例 |
| --- | --- |
| 看懂全局 | 画一张架构图，标出启动入口、关键模块和测试，先不出题。 |
| 跟读调用链 | 跟踪一条消息从接收到处理完成的过程，标出文件、行号和函数。 |
| 理解设计 | 如果删掉这一层，哪些调用方要承担它的工作？ |
| 练习维护 | 给我一个小需求和验收例子，先让我自己找改动点。 |
| 接着学习 | 继续上次的课，先考我上次没弄懂的地方。 |

## 跨平台续课

在同一台电脑、同一用户下打开**同一个项目根目录**。例如，在 Codex 中学到一半，换到 Claude Code 后输入 `/source-code-tutor 继续上次的课`。导师会根据笔记重新核对当前代码。不同克隆或工作树的进度分开保存。

- 新记录默认放在 `~/.source-code-tutor/<项目名>-<路径摘要>/progress.md`，包含学习目标、未答的问题和复习要点。无需把笔记提交到项目仓库。
- 如果新位置没有记录，会尝试读取旧版的 `$CODEX_HOME/source-code-tutor/` 或 `~/.codex/source-code-tutor/`。下次保存时写入新位置，旧记录保留。自定义过 `CODEX_HOME` 时，首次续课请使用能访问该路径的客户端。
- 进度脚本只需 Python 3.8+ 标准库。没有 Python 时可直接维护 Markdown。若客户端无法访问笔记目录，会在对话中提供可复制的续课摘要。单次答疑或要求“这次不保存进度”时不写文件。

## 仓库结构

| 文件 | 作用 |
| --- | --- |
| [SKILL.md](SKILL.md) | 三个平台共用的教学入口 |
| [references/practice.md](references/practice.md) | 架构分析、调用链、模拟排障和练习 |
| [references/progress.md](references/progress.md) | 保存、续课、复习和无 Python 环境下的操作 |
| [scripts/notebook.py](scripts/notebook.py) | 按项目定位笔记、检查版本冲突并保存 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 界面显示名称和示例提示词 |
