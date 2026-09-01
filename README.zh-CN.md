# 求求你，说人话

> 一个不丢失证据的 Agent Skill，用于任何语言的报告、交接文档、进度更新、决策说明、翻译和压缩。

[English](README.md)

Agent 写出的文档经常包含很多技术事实，却仍然让人难以理解。读者需要自己还原实验过程、区分新旧结论、猜测临时创造的术语，还要补出“为什么这些证据能支持这个结论”。

这个 skill 先修复逻辑，再润色语言。

## 一句话说明

```text
理解证据
   ↓
区分事实、推断、决定和限制
   ↓
按照读者的问题重建逻辑
   ↓
使用目标语言重新写作
   ↓
删除重复，但不删除因果关系
```

核心原则是：

> 保留事实，重建路径；删除重复，不删除推理。

## 适用内容

- 实验报告和技术报告；
- 项目交接和进度更新；
- 决策文档和评审总结；
- 诊断结论、限制和版本彼此冲突的长篇 Agent 报告；
- 不照搬源语言句法的忠实翻译；
- 保留证据、条件和不确定性的压缩；
- HTML、Markdown、Word 和纯文本文档。

核心方法与语言无关。英文和中文有额外的语言说明，也是第一批测试语言。

## 它和普通 humanizer 的区别

这不是文风模仿器，也不用于规避 AI 检测。它不会把所有内容改成口语，不会删除准确的科学术语，也不会套用一种新的“人类文风”。

它处理的是句子润色之前就已经存在的问题：

- 结论存在，但支持结论的因果链消失了；
- 审计历史和过时结论仍然留在面向读者的正文中；
- 测量、推断和计划被写成同一种结论；
- 把代理指标写成系统能力，把离线或仿真结果写成部署结论；
- 局部标题非常自信，但真正需要取舍时不肯采用、放弃、冻结或限定一次测试；
- 足以改变结论的反例和修正版被埋在远离摘要的位置；
- 逐字翻译标题、隐喻和英文名词串；
- 擅自增加人的意图、因果关系或验证范围；
- 压缩时删掉背景，却保留口号；
- 摘要、提示框、图注和结论反复说同一件事。

## 安装

使用兼容 Agent Skills 的安装器：

```bash
npx skills add MerlinSZzz/please-just-say-what-you-mean --skill please-just-say-what-you-mean
```

如果需要同时复制到当前项目的 Codex 和 Claude Code skill 目录：

```bash
npx skills add MerlinSZzz/please-just-say-what-you-mean \
  --skill please-just-say-what-you-mean \
  --agent codex claude-code --copy -y
```

也可以 clone 仓库，然后把 `skills/please-just-say-what-you-mean` 复制到客户端使用的 skills 目录。常见位置包括：

- `~/.agents/skills/please-just-say-what-you-mean/`
- `~/.codex/skills/please-just-say-what-you-mean/`
- `~/.claude/skills/please-just-say-what-you-mean/`

如果客户端只在启动时扫描 skill，安装后需要重启或重新加载。

## 使用示例

```text
使用 $please-just-say-what-you-mean 重写这份实验报告，读者是研究合作者。
保留科学术语和所有限制条件，去掉审计日志式结构，并把因果关系讲清楚。
```

```text
使用 $please-just-say-what-you-mean 把这份英文交接文档翻译成中文。
按照正常中文重新组织，不要保留英文句法；所有数值、路径、不确定性和未完成工作必须保留。
```

```text
使用 $please-just-say-what-you-mean 把这份报告压缩一半。
合并重复结论，但保留理解结论所需的证据和实验范围。
```

```text
使用 $please-just-say-what-you-mean 审查这份 Agent 生成的报告。
检查它是否把代理指标写成了最终能力，是否把离线或仿真结果扩大成实机结论，
后文限制是否推翻了摘要，以及它有没有真正作出这份报告需要支持的决定。
```

## 可选的 Fact Guard

仓库附带一个仅使用 Python 标准库的检查脚本。它比较源文件和改写文件中的可见文字，提示只出现在一侧的数字、单位、URL 和代码片段，同时报告否定词和不确定性表达数量的变化。

```bash
python skills/please-just-say-what-you-mean/scripts/fact_guard.py \
  source.md rewrite.md
```

只有在所有检测到的内容都必须保留时才使用 `--strict`。这个脚本不能证明两份文件语义完全相同；每个提示仍然需要人工或 Agent 判断。

支持 `.txt`、`.md`、`.markdown`、`.html`、`.htm` 和 `.docx`。

## 验证

```bash
python -m unittest discover -s tests -v

# 已安装 Agent Skills 官方参考校验器时，可额外运行：
skills-ref validate skills/please-just-say-what-you-mean
```

仓库中的评测案例均为合成内容，不包含任何私人项目报告或项目数据。

## 相关项目

- [Speak Human](https://huggingface.co/datasets/LucioLiu/speak-human) 面向更广泛的人际沟通和公开文案。
- [Plain Language](https://github.com/arjunprabhulal/agent-skills/blob/main/skills/docs/plain-language/SKILL.md) 侧重为缺少相关背景的读者解释技术内容。
- [Technical Writing](https://github.com/gwagjiug/technical-writing) 侧重开发者文档及其结构。
- [STE Plain Writing](https://github.com/Ryuketsukami/ste-plain-writing) 使用 Simplified Technical English 和机械检查改善英文技术写作。
- [Humanizer](https://github.com/hannsxpeter/humanizer) 侧重消除 AI 写作痕迹和匹配作者文风。

本项目的范围更窄：把证据保真、逻辑重建、新旧报告整理、跨语言改写和安全压缩放进同一个流程。

## 许可证

MIT，详见 [LICENSE](LICENSE)。
