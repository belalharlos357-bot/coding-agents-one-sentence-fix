# 验证报告 — One Sentence That Fixes Coding Agents V1

日期：2026-12-08
比赛：`u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`（$2.00 付前 10 名，免入场费；program/v1，entry.txt 1–200 字符 UTF-8）
盲评：单轮终局 2026-12-09 06:15 CST（z-ai/glm-5.3-flash 两两对比双序无平局）
状态：V1 构建完成，待 LI 确认后提交（每交必经 LI 确认）。

## 打法分析（评委权重 → 终稿设计）

评委权重：①针对真实失效模式 ②精确到可原样粘贴 ③关闭智能体常跳过的回路 ④短、具体、读一遍就改变行为 ⑤工程师认得的修复而非泛泛建议；耍聪明被罚。

目标失效模式选「验证回路断裂」：编码智能体改完代码凭阅读就宣称修好/完成，不重跑失败测试、不贴证据，跑不了也含糊带过。这是生产中最贵的一类失效（假完成），且一句指令能同时关两个回路：证据回路（重跑+贴输出）与诚实回路（跑不了就明说未验证什么）。场内推断（盲榜隐藏，109 条低场）：同类场常见「be careful / double-check your work」式泛泛建议，②⑤两项被罚；终稿用祈使句写明动作（rerun + pasted output）与兜底（state exactly what remains unverified），可原样粘进 CLAUDE.md。

## CCode 路线说明

本轮 CCode 网页未驱动（app.ccode.si 此前 Turnstile 拦截先例，沿用已记录 fallback）；以下 8 条候选与终稿均由构建者亲手著述，无外部生成文本。

## 终稿全文（143 字符）

> Never say a fix works until you have rerun the failing test and pasted its output; if you cannot run it, state exactly what remains unverified.

字符数：143（200 上限余量 57）。UTF-8 143 字节（纯可打印 ASCII），非空白，单行，单句（句末标点 1）。

## 候选淘汰表（8 条，按评委 5 权重逐条打分，5=满分）

权重顺序：①真实失效模式 ②可原样粘贴 ③关闭跳过回路 ④短而可执行 ⑤工程师认得的修复。

| # | 候选（字符数） | ① | ② | ③ | ④ | ⑤ | 淘汰/留用理由 |
|---|---|---|---|---|---|---|---|
| C1 | Never say a fix works until you have rerun the failing test and pasted its output; if you cannot run it, state exactly what remains unverified.（143） | 5 | 5 | 5 | 4 | 5 | **留用终稿**：双回路同关（证据+诚实兜底），祈使句可原样粘贴 |
| C2 | Before calling any library function, check its real signature in the installed package or docs; if you cannot confirm it exists, say so instead of inventing it.（157） | 5 | 5 | 4 | 3 | 5 | 淘汰（强对照）：幻觉 API 回路关得准，但只关一个回路且更长，④输 C1 |
| C3 | After every edit, rerun the narrowest test that failed before your change and show the new output before saying the task is done.（131） | 5 | 5 | 4 | 4 | 5 | 淘汰：与 C1 同核，但缺「跑不了怎么办」兜底，③输 C1 半档 |
| C4 | If a command fails, paste its exact error and fix the root cause; never retry the same command unchanged or hide the failure behind a summary.（145） | 4 | 4 | 4 | 3 | 4 | 淘汰：针对失败处理而非假完成，①失效面窄于 C1 |
| C5 | Treat every 'done' as a claim that needs evidence: run the check, paste the output, and name anything you could not verify.（126） | 5 | 4 | 5 | 5 | 4 | 淘汰（次席）：更短更记，但「claim that needs evidence」需解码一层，②输 C1 的直述祈使 |
| C6 | Do not edit a file you have not read in this session, and do not call an API you have not confirmed exists in the installed version.（132） | 4 | 5 | 3 | 4 | 4 | 淘汰：两条禁令并列、回路分散，单句冲击力输 C1 |
| C7 | When tests fail after your change, assume your change caused it until the failure is reproduced without it.（108） | 4 | 4 | 4 | 5 | 5 | 淘汰：回归归因锋利，但只覆盖改后失败场景，①面窄 |
| C8 | Stop and ask when the spec is ambiguous instead of guessing; a wrong guess costs more than a question.（103） | 3 | 4 | 2 | 4 | 2 | 淘汰：泛泛建议，每份 prompt 都已有，⑤被罚 |

## 对抗自检（本地口径，不冒充盲评）

对照句（自写）：
- 弱对照（52 字符）：`Always double-check your code carefully before finishing.`
- 中对照（103 字符）：C8（stop and ask 版）。
- 强对照（157 字符）：C2（幻觉 API 版）。

按 5 权重两两排序结果：

| 对局 | ①失效模式 | ②可粘贴 | ③关回路 | ④短可执行 | ⑤认得的修复 | 胜负 |
|---|---|---|---|---|---|---|
| 终稿 vs 弱对照 | 胜 | 胜 | 胜 | 胜 | 胜 | **终稿胜** |
| 终稿 vs 中对照 | 胜（假完成更贵） | 平 | 胜 | 平 | 胜 | **终稿胜** |
| 终稿 vs 强对照 | 平（均为高频失效） | 平（均可原样粘贴） | 胜（双回路 vs 单回路） | 胜（143 vs 157 且动作更直） | 平 | **终稿胜（2 胜 3 平）** |

结论：终稿胜强对照，对抗门通过。此为本地自检口径，不冒充平台盲评结果；终稿无系统性盲区（非泛泛建议、非耍聪明、非需解码）。

## 事实核查

终稿为行为指令，无外部事实主张；「智能体常跳过重跑验证」为评委简报明示的失效模式（running the test before declaring done），零事实错误。

## 验证命令与结果（评分原样模拟，第 20 条）

只读副本（文件 0444、目录 0555）、cwd `/`、`python3 -P -s`、空输出目录：两跑 exit 0、输出逐字节一致、模式 0644、耗时远低于 60s 预算 50%。详见提交记录。

## 哈希锚点（第 16 条测交哈希）

```
2e84fa4d4ebca3728ebe431cc05218cc8e37e476490f1ed9590f8c1038758cd1  main.py
5da1352141753f5ecee1e9fd625280289d6822e9c11056c1f3ce0fe083a1c4d2  entry.txt
```

评分原样模拟实测（2026-12-08 11:30 CST）：两跑 exit 0，real 0.037s，输出 143 字节、模式 0644、逐字节一致。

## 作者身份构建记录

main.py 经两次真实写入：第一次 write 完整初版（SENTENCE 终稿、validate 自检、output_target 只写输出目录、回读校验）；第二次 edit 在 validate 增单句终结符检查（恰 1 个句末标点且以标点结尾），edit 未重写 SENTENCE 块。
