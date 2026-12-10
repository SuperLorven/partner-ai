# 任务：建立并验证协同规则骨架

状态：待审计

## 目标

让所有支持的 AI 从统一入口读取同一套规则、当前状态和任务记录，并用自动测试防止入口、模板或安全忽略规则缺失。

## 怎么算做完

- [x] `RULES.md`、`STATE.md`、三个入口文件、任务模板和当前任务文件存在。
- [x] 三个入口文件内容一致，都指向规则、状态和当前任务。
- [x] 任务模板包含目标、验收、开发记录、审计意见和范围外发现。
- [x] `.gitignore` 排除 Obsidian 本地界面状态、环境变量和常见密钥文件，同时保留 `.env.example`。
- [x] 运行 `python -m unittest discover -s tests -v`，全部测试通过。

## 不要碰的东西（可选）

- 不修改 `Dockerfile`、`docker-compose.yml`、`docs/SPEC.md` 和 `vault/events.jsonl`。
- 不实现业务功能，不填写真实密钥，不修改原始数据。

## 开发记录（开发 AI 填）

改了哪些文件：

- 新增 `RULES.md`、`STATE.md`、`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`。
- 填写 `.gitignore`，保护 Obsidian 本地状态、环境变量和常见密钥文件。
- 新增 `decisions/0001-use-git-for-collaboration.md`。
- 新增 `tasks/_模板.md`、本任务文件和 `tests/test_collaboration.py`。

怎么验证的：

- 2026-12-10 运行 `python -m unittest discover -s tests -v`：首次 6 项测试通过；勾选验收项后的复验发现测试只识别未完成勾选，已修正为同时识别 `- [ ]` 和 `- [x]`；最终复验 6 项测试全部通过，结果为 `OK`。
- 使用 `git check-ignore` 验证环境变量、Obsidian 界面状态和常见密钥文件会被忽略，`.env.example` 不会被忽略。
- 扫描常见私钥和令牌格式，未发现匹配内容。
- 逐字节比较确认 `Dockerfile`、`docker-compose.yml`、`docs/SPEC.md`、`vault/events.jsonl`、`requirements.txt`、`.env.example` 与原件一致。

还剩什么：

- 另一个 AI 按 `RULES.md` 和本任务验收条件做只读审计；自动测试不能替代独立模型审计。

## 审计意见（审计 AI 填，只读，不改代码）

问题：

- 待另一个 AI 审计；自动测试不能冒充独立模型审计。

结论：待审计

## 发现（范围外的问题，先记着）

- 仓库原先只有空文件和空目录，业务规格尚未填写；本任务不擅自补写。
