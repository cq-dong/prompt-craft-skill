# Prompt Blueprints

Choose the lightest blueprint that removes ambiguity. Omit empty sections rather than filling placeholders.

## A. Feature / Tool Implementation

```markdown
目标：<用一句话说明要解决什么问题、给谁用>
交付物：<精确列出文件/模块/CLI/界面>
上下文：<已有文件、依赖、可复用逻辑>
约束：
- 技术栈与兼容性：<语言、版本、需保留的接口>
- 安全与隐私：<本地优先/脱敏/权限>
- 不做范围：<明确排除项>
验收标准：
- <具体测试命令、输入输出样本或交互行为>
```

## B. Debugging / Bug Fix

```markdown
现象：<报错信息或异常表现>
复现路径：<精确命令、输入、环境>
预期行为：<正确结果>
排查范围：<相关文件或模块，禁止修改的边界>
验收标准：<根因修复 + 复现命令通过 + 无回归>
```

## C. Technical Research / Comparison

```markdown
决策问题：<这次调研最终要支撑什么选择>
对比对象：<项目/方案列表或筛选条件>
对比维度：<Star/活跃度、架构、商用许可、已知坑点、适配度>
输出格式：<对比表 + 分场景建议 + 引用来源>
限制：<只基于可验证事实，明确标出未验证项>
```

## D. Document / Writing / Presentation

```markdown
读者与场景：<谁看、看完要做什么决定>
核心结论：<必须先讲清的主观点>
素材来源：<已有文档、数据或代码>
风格约束：<语言、长度、禁用模板腔/套话>
验收标准：<读者扫一遍能立刻抓住重点并可执行>
```

## E. Agent / Skill Workflow Design

```markdown
触发条件：<什么时候该用、什么时候不该用>
输入与前置检查：<需要读取哪些本地上下文或配置>
关键流程：<确定性步骤 vs 模型自主判断边界>
确定性脚本：<哪些重复计算/校验交给 scripts/>
验收标准：<至少 1 组正常样本 + 1 组边界样本实测通过>
```
