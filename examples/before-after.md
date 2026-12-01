# Before & After Examples

## Example 1: Vague Feature Ask → Brainstorm Spec

**Raw input**
> 帮我做一个微信项目看板，把群聊里的事情整理出来，顺便能看每天更新

**Audit receipt**
```text
PROMPT-CRAFT
mode:    Brainstorm Spec
raw:     "帮我做一个微信项目看板，把群聊里的事情整理出来，顺便能看每天更新"
refined: "Local-only WeChat group tracker that refreshes daily into SQLite + interactive HTML board with source evidence"
fixed:   #1 deliverable, #4 acceptance criteria, #8 hidden constraints, #13 fused tasks
locks:   privacy=local-only, language=zh-CN
```

**Refined prompt**
```markdown
目标：基于本机已解密的微信群快照，搭建一个个人项目追踪看板，帮助用户每天快速发现群里的风险、截止时间和待办事项。
交付物：
1. `tracker.py`（支持 `refresh` 与 `status` 子命令，增量写入 `project.db` 并生成单文件 `board.html`）
2. 脱敏配置模板 `projects.example.json`
约束：
- 全程本机处理，不上传聊天内容或密钥，输出文件权限限制为 `0600`
- 保留每条事项的发言人、发送时间与源库编号，方便回到微信核对
- 不自动向微信发送消息，不做云端同步
验收标准：
- 重复执行 `refresh` 时新增条数为 0（幂等去重）
- WAL 回退或同步失败时在页面顶部明确提示降级状态，不覆盖上次可用记录
```

---

## Example 2: Blurry Bug Report → Actionable Debug Prompt

**Raw input**
> 导出脚本跑得太慢了，而且有些语音打不开，帮我优化一下

**Audit receipt**
```text
PROMPT-CRAFT
mode:    Quick Refine
raw:     "导出脚本跑得太慢了，而且有些语音打不开，帮我优化一下"
refined: "Profile export_wechat.py bottlenecks and handle both SILK and OPUS_RAW_V1 voice payloads with per-item failure reporting"
fixed:   #4 acceptance criteria, #6 unfocused improve, #23 missing repro steps
locks:   verification=run-tests
```

**Refined prompt**
```markdown
现象：`scripts/export_wechat.py` 导出单月会话耗时偏长，且部分语音文件在浏览器无法播放。
排查范围：只检查 `scripts/export_wechat.py` 及其音频解码路径，不修改源数据库。
要求：
1. 定位主要耗时环节（音频解码 / 查询 / 文件复制），给出前后耗时对比。
2. 显式区分 SILK 与 `OPUS_RAW_V1` 两种语音编码；无法解码时保留原文件并在统计中列出原因，不要静默跳过。
验收标准：
- 在合成测试夹具上覆盖 SILK、Opus、缺失音频三类场景并通过测试。
- 真实快照复测导出耗时可控，且导出消息条数与源库计数一致。
```

---

## Example 3: Open-Ended Research → Decision-Ready Comparison

**Raw input**
> 帮我看看市面上有哪些能同步微信给 Agent 的开源项目和商业产品，你怎么看

**Refined prompt**
```markdown
决策问题：选出一个最适合每天把个人授权微信群聊同步给本地 AI Agent 的技术路线。
对比对象：开源采集/MCP 项目 + 商业同步产品（覆盖 macOS / Windows 微信 4.x 现状）。
对比维度：GitHub Stars 与近期活跃度、真实 Issue 高频故障、获取密钥门槛、商用许可限制、自动化同步稳定性。
输出格式：先给结论与选型表，再展开 Top 3 候选项目的落地风险与最小验证步骤。
```
