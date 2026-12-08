# One Sentence That Fixes Coding Agents

[![make.fun · One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/belalharlos357-bot/coding-agents-one-sentence-fix/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/belalharlos357-bot/coding-agents-one-sentence-fix/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

比赛链接：https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

## 作品说明

一句可直接粘进 system prompt 的修复指令（143 字符），针对编码智能体最常见的失效模式——没跑验证就宣称修好：

> Never say a fix works until you have rerun the failing test and pasted its output; if you cannot run it, state exactly what remains unverified.

- 关闭被跳过的回路：改完必须重跑失败测试并贴出输出，「done」从断言变成证据
- 给出兜底行为：跑不了时明确说清什么未验证，而不是含糊带过
- 可原样粘贴：祈使句、无需改写、无需解码，读一遍下一轮就改变行为

终稿句由构建者亲手著述定版（8 条候选按评委权重淘汰后留用，见 VERIFICATION.md；CCode 网页应用此前有 Turnstile 拦截先例，本场沿用已记录 fallback 并如实写明）。

## 运行方式

评判入口（仅标准库，Python 3）：

```bash
python3 main.py   # 自检一句话后写入输出目录 entry.txt（MAKEFUN_OUTPUT_DIR 或 /output），写入后回读校验
```

输出为单行 UTF-8 文本（143 字符，无行尾换行），符合 1–200 字符门检；写入前程序会自检长度、单行、单句与 UTF-8 约束，写入后回读逐字节校验。

## 文件清单

- `main.py` — 评判入口：自检一句话后写入 entry.txt
- `README.md` — 本文件（live 徽章与比赛链接）
- `LICENSE` — MIT
- `VERIFICATION.md` — 本地验证记录与成品哈希
