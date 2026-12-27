# Skills: Paper Craft

[English](./README.md).

面向 Agent 辅助写 ICML / NeurIPS / ICLR 风格论文的全链路 skill：指令层、取自获奖论文的范例库、正文 lint、配图统一样式模块。

## 仓库结构

两个 skill 包：`paper-craft/`（见下方说明）和 [`scientific-figure-design/`](#scientific-figure-design)。

- `SKILL.md`：路由文件。核心原则（平实且连贯，既不堆砌辞藻也不碎成事实罗列）和任务对照表。
- `reference/`：`prose.md`（六步写作操作，带前后对比示例）、`moves.md`（每种修辞功能的写法，如摘要、研究缺口、发现、相关工作、局限性、图表说明）、`story.md`（叙事结构、主张与证据对照表）、`revise.md`（先诊断再最小改动的润色/去AI味流程）、`figures.md`（主张到图形的对照表、画图检查流程）、`review.md`（自查清单）、`state.md`（论文状态记忆文件的用法）。
- `library/`：13 篇获奖或 Oral 论文（2025–2026）的范例和 20 张参考图。`passages/<CODE>.md` 是按修辞功能分类的逐字引用段落，每份都核对过原文，开头有索引；`papers.md` 是论文列表；`corpus-stats.md` 是语料的句长等统计；`figures/` 是参考图。来源说明见下方和 `library/README.md`。
- `scripts/`：`prose_lint.py`（标出套话式 AI 用词，含 Claude Code 的 hook 版本）、`paperfig.py`（统一的画图样式和锁定配色）、`skim.py`、`term_check.py`、`session_context.py`、`build_library.py`（从原始抽取文件重建 `library/passages/`，并逐字核对原文）。
- `templates/PAPER_STATE.md`：单篇论文的记忆模板（科学问题、主张、术语表、主张与证据对照表、配色表、决定事项）。
- `voice.md`：跨论文沉淀的作者长期偏好。
- `examples/`：一个配图示例。

典型用途：

- 起草或修改引言、方法、实验、相关工作、局限性、结论
- 修正读起来像事实罗列或像 AI 腔的文字
- 画图并在全文保持统一配色
- 写图表说明
- 投稿前自查

## scientific-figure-design

`scientific-figure-design/` 用于画论文图、修改论文图和检查论文图，特点是先看真实论文的图再动手。它收录了 67 篇有影响力或获奖的安全、系统和 AI 论文（2020–2026）中 212 张动机图、机制图和结果图的索引，写明来源、颜色和值得学习的地方。

仓库里只有索引和说明，图片需要在自己的电脑上生成一次：

```bash
cd scientific-figure-design
pip install pymupdf pillow matplotlib
python scripts/harvest_figures.py fetch --gallery gallery --work /tmp/figure-papers
```

这个命令会从公开网页下载约 280 MB 的论文，并裁剪出列出的图。图片版权归论文作者所有，只供自己学习使用。需要渲染 SVG 图时，再到 `scripts/` 里运行 `npm install`，并安装 Chrome 或 Edge。

安装方法和下方的 `paper-craft` 相同，把文件夹名换成 `scientific-figure-design` 即可。Antigravity 读取 `~/.gemini/config/skills/`，而且不识别指向整个 skill 文件夹的链接，请直接复制过去。

## 来源说明

`library/` 里的引用段落和参考图取自 13 篇已发表论文（ICML、ICLR、NeurIPS，2025–2026），用于校准 Agent 的行文语感和配图选择。`library/papers.md` 列出了每篇论文的编号、标题和会议。这些引用段落和图片版权归原作者所有，使用方式见 `LICENSE` 和 `library/README.md` 里的说明（读两三段校准语感，不可逐字搬进论文）。

## 安装

假设当前目录是仓库根目录。

### Claude Code

全局安装：

```bash
mkdir -p "$HOME/.claude/skills"
cp -R paper-craft "$HOME/.claude/skills/"
```

项目级安装则放进 `.claude/skills/`。Claude Code 会根据描述自动识别（写、改、去AI味、画图相关的论文任务）。完整效果（自动路由、`.tex` 编辑后自动 lint、会话开始时的提示）另见 `paper-craft/reference/state.md` 里描述的规则和 hook 片段。

### Codex、Antigravity 等读取 `~/.agents/skills` 的 Agent

```bash
mkdir -p "$HOME/.agents/skills"
cp -R paper-craft "$HOME/.agents/skills/"
```

Codex 也会直接读取 `~/.codex/skills/`，如果 `~/.agents/skills` 没生效就再复制一份到那里。

### Gemini

```bash
mkdir -p "$HOME/.gemini/skills"
cp -R paper-craft "$HOME/.gemini/skills/"
```

## 许可

本项目（指令、脚本、模板部分）使用 MIT License，见 [LICENSE](./LICENSE)；`library/` 来源素材的单独说明也在同一文件里。
