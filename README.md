# 源码导师 · Source Code Tutor

一个用真实项目教你读源码的 Codex Skill。从一次请求、一条消息或一个函数调用开始，沿着代码找到结果，学会自己定位问题、解释分支和验证改动。

## 安装

```sh
npx skills add Xylitol415/source-code-tutor --skill source-code-tutor -a codex -g
```

也可以手动安装。把仓库克隆到个人技能目录，确保目标目录尚不存在。

```sh
git clone https://github.com/Xylitol415/source-code-tutor.git "${CODEX_HOME:-$HOME/.codex}/skills/source-code-tutor"
```

## 开始第一课

在 Codex 中打开想学习的项目，输入下面这句话。

```text
$source-code-tutor 带我学习当前项目，从一个真实功能开始。每次只问我一个问题。
```

例如，读一个借书服务时，导师会先带你找到借书入口，再问你“最后一本书已经借出，同一位读者又点了一次借书，会发生什么？”等你回答后，再一起看代码先查借阅记录还是先查库存，最后换一个读者验证你的理解。

| 想做什么 | 可以这样问 |
| --- | --- |
| 看懂全局 | `$source-code-tutor 画一张项目架构图，标出入口和相关测试，先不出题。` |
| 跟读调用链 | `$source-code-tutor 跟踪一条消息从收到到处理完成的过程，标出文件和函数。` |
| 理解设计 | `$source-code-tutor 如果删掉这一层，哪些调用方要承担它的工作？` |
| 练习维护 | `$source-code-tutor 给我一个小需求和验收例子，先让我自己找改动点。` |
| 复习 | `$source-code-tutor 继续上次的课，先考我上次没弄懂的地方。` |

## 进度与文件

系统学习时，导师会把学习目标、未答的问题和复习要点保存在项目外的个人目录，默认路径为 `${CODEX_HOME:-$HOME/.codex}/source-code-tutor/`。不同项目路径分别记录。进度脚本使用 Python 3.8+ 标准库，可选用 Git 记录当前版本。想只在对话中学习，可以说“这次不保存进度”。

- [教学指令](SKILL.md)
- [专题与练习](references/practice.md)
- [续课与复习](references/progress.md)
- [本地进度脚本](scripts/notebook.py)
