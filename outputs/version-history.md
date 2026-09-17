# DeepSeek分享：版本记录

正文文件：[deepseek-strategy.original.md](deepseek-strategy.original.md)。

前三个历史快照由已保存的本地正文备份重建，提交时间为建库时间；后续版本按实际修改逐次提交。

| 标签 | 内容 |
| --- | --- |
| `v0.1-original` | 飞书版本 1511 的正文导出，保留三章结构、3 张原始配图和 9 条论文记录。 |
| `v0.2-0731-chart` | 补入 7 月 31 日官方同期图、Luna 降价背景及来源记录。 |
| `v0.3-outline` | 按已确认的四章大纲迁入已有正文；尚未讨论的章节保留标题并留空。 |
| `v0.4-intro-flow` | 理顺第一节的叙述顺序：引入斩杀线、0731 同期竞争、9 月格局变化、两条战线与手机类比。 |
| `v0.5-impact-rationale` | 在第一节补充作者判断：领先能力逐步被追近的经验预期，以及低成本普及对应用和开发者选择的影响。 |
| `v0.6-section-closing` | 将性价比路线影响的解释移到“手机战争”图及图注之后，作为 1.1 节总结。 |
| `v0.7-strategy-constraints` | 重写 2.1 节：资金与算力的投入约束、高价值客户的心智与信任、团队规模与组织带宽的取舍。 |
| `v0.8-metadata-sidecar` | 将正文开头的来源元数据移到独立 YAML 文件，避免占用正文阅读区域。 |
| `v0.9-paper-links` | 从飞书原表恢复 2.2 节全部 9 篇论文的原始超链接；此前用户对组织带宽段落的修改已单独保存为提交 `6519e9a`。 |
| `v0.10-chapter-two-flow` | 交换第二章后两节：2.2 为 Agent 时代的成本需求，2.3 为长期效率积累，衔接第三章；论文表与原链接完整保留。 |
| `v0.11-efficiency-lineage` | 在 2.3 节补充效率路线的连续性、效率与能力扩展的关系，以及架构和系统协同的积累；保留原论文表及其链接。 |
| `v0.12-efficiency-intro` | 将 2.3 节收束为简短背景与过渡，移除具体机制和参数说明，保留论文表及 9 个原始链接，并消除第三章重复引子。 |
| `v0.13-agent-intro` | 在 2.2 节补入简短判断：满足任务质量要求后，效率影响应用规模和开发者的默认选择。 |
| `v0.14-agent-demand` | 简要扩充 2.2 节：由反复调用带来的成本与延迟约束，推到应用可行性、服务规模和开发者选择。 |
| `v0.15-scan-first-writing` | 2.2 节采用段首加粗要点与简短解释；新增可复用写作技能及项目引用，记录已确认的行文偏好。 |
| `v0.16-format-style` | 修复全文加粗渲染与段落边界，精简过长的加粗结论及反复主观开场；写作技能增加格式渲染与措辞检查规则。 |
| `v0.17-direct-phrasing` | 按用户反馈更新写作技能：避免“不是……而是……”等刻意对照句和重复收尾；本轮讨论稿删去末段。 |
| `v0.18-chapters-complete` | 补全第三、第四章，覆盖参数与精度、Attention/KV、CED/DSpark、系统实现和效果展望；新增原始来源核对记录，保留前两章与全部原素材。 |
| `v0.19-strategy-execution-intro` | 重写第三章引入，串联战略、目标拆解和技术执行；版本说明保留在来源记录中。 |
| `v0.20-reading-flow` | 3.1 按优化方向、阶段重点与持续主线重排；简化全文同类抽象表述，先解释算子融合再讲实现，并更新写作技能。 |
| `v0.21-optimization-timeline` | 3.1 四类优化方向补齐代表性历史动作、日期与原始来源；区分论文提交日和模型发布日期。 |
| `v0.22-agent-efficiency-focus` | 精简 V4 前后优化重心变化的概括，补明 Agent 需求动因，并消除后续段落的重复解释。 |
| `v0.23-technical-depth` | 保留用户确认的 3.1；深化 3.2—3.5，补充 MoE/Engram、低精度、Attention/KV、CED/DSpark、mHC/多卡执行的机制与演进，更新来源记录及写作技能。 |
| `v0.24-flash-focus` | 3.2.1 改为 V3/R1 与 V4 Flash 配置和机制对比，补齐路由、Hash MoE、稳定性变化；压缩旧 FP8/MLA/DSA/MTP 与路由背景，另存补充阅读，保留 Flash 新机制详解。 |
| `v0.25-v41-comparison` | 补齐 V4.1 Flash 的 MoE 对照列、量化对照、真实 CSA2 布局、输入输出路径和分布式系统变化；区分版本实测与示意基线。 |
| `v0.26-moe-evolution` | 3.2.1 从逐行复述改为三条迭代主线；实现细节保留在补充阅读，写作技能明确表格与正文分工。 |
| `v0.27-scanable-points` | 3.2.1 改为直接列点、加粗主旨后接解释；Engram 归入第三点，写作技能同步此规则。 |
| `v0.28-engram-figure` | 3.2.1 插入 Engram 原论文 v1 第 3 页 Figure 1 截图，保留用户精简，补充来源及 Conv 版本说明。 |
| `v0.29-consistent-lists` | 检查 3.2.2 至文末，统一加粗主旨列表，保留技术深度及引用；验证内嵌表格、流程与步骤的渲染，同步写作技能。 |
| `v0.30-attention-narrative` | 3.3 补齐名词定义，按遗留瓶颈串联改进动机；完整讲解之后再汇总六条技术路径，同步写作规则。 |
| `v0.31-attention-mechanisms` | 3.3 补齐从输入、缓存、打分到输出的机制说明，使用4096-token示例贯穿各代；保持Flash主线及末尾比较，核对原论文边界。 |
| `v0.32-attention-overview-image` | 生成并插入 Attention 演进总览图，覆盖 MLA、DSA、CSA/HCA、CSA2；图注区分示意层序与实际配置。 |
| `v0.33-attention-image-style` | 优化 Attention 演进图配色与画风，统一字体、线条和留白，保留原有技术内容与结构。 |
| `v0.34-attention-problem-clarity` | 修正 Attention 图第03阶段的问题及做法说明，区分 DSA 少读与 CSA/HCA 少存、减少候选的作用，保持既有画风。 |
| `v0.35-attention-focused-explanation` | 精简3.3为沿图讲解，调整两节标题，补入V4.1报告Figure 1(b)；详细推导及原引用保留在补充阅读。 |
| `v0.36-hybrid-attention` | 合并 CSA/HCA 的背景、做法和收益，明确混合发生在不同层之间，修正相邻 CSA2 动机表述并同步技能。 |
| `v0.37-attention-cost-accounting` | 补齐各动作的量化收益及4096-token例子，区分理论局部对照、实际版本全局缓存与端到端性能。 |
| `v0.38-section-level-accounting` | 将读取/计算与存储收益分别集中在对应小节末，各保留一张统一计算表，技术要点恢复简短收益说明。 |
| `v0.39-original-figures` | 补入18张原始机制图或原文截图，覆盖MoE主干、FP4、MLA、DSA、CSA/HCA、CSA2、缓存、CED、MTP/DFlash/DSpark、mHC及专家并行；保留已有Engram图。 |
| `v0.40-remove-text-screenshots` | 删除FP4 QAT、FP4 KV、SWA恢复、Single-Pass的原文段落截图及素材引用；保留论文图，同步配图规则。 |
| `v0.41-attention-version-boundaries` | 标明3.3.1的历史范围、V4/V4.1共享KV的MQA方式与DSA筛选延续；区分NSA/DSA，保留用户V3.2说明。 |
| `v0.42-inference-evolution` | 3.4.1 改为MTP到DSpark，3.4.2改为CED；同步引言、表格顺序与来源编号，补入推理加速演进图。 |
| `v0.43-later-chapters-review` | 3.4—4全面返稿：先机制后比较、统一列表与背景/做法/收益、小节集中算账；压缩重复、保留原图和引用，合并并同步写作skill。 |
| `v0.44-drafter-html` | 从用户分享会话恢复原对比HTML，适配独立打开并接入3.4.1结尾；保留本地删改，清理已删除小节的悬空引用。 |
| `v0.45-feishu-sync` | 保留用户最新删改并同步原飞书文档；使用XML修复Markdown导入丢段，逐文、逐链接、逐表回读核对，保留21图、2附件及HTML5对比块。 |
| `v0.46-sync-pipeline` | 固化XML同步、素材哈希缓存、无变更零调用、普通块增量替换、冲突/失败停止及回读核验；仅做本地与模拟测试，未再次写飞书。 |
| `v0.47-latest-feishu-sync` | 同步最新正文，复用素材，保留在线列宽调整；支持多HTML回读与本地入口转换，修复导入字符异常后核验全部内容。 |
| `v0.48-citation-links` | Link numbered citations in Feishu and Markdown; verify all references and fix UTF-8 streaming in the sync converter. |
| `v0.49-taller-html` | Increase both embedded HTML content areas to a 1400px minimum with automatic height; preserve content and interactions. |
| `v0.50-html-grid-spacing` | Fix stretched grid rows in the 3.4.1 HTML; use natural content height and top alignment. Local rendering and Feishu HTML readback verified. |

## 查看历史正文

```bash
git log --oneline --decorate
git show v0.1-original:outputs/deepseek-strategy.original.md
```

## 对照当前正文与旧版本

```bash
git diff v0.1-original HEAD -- outputs/deepseek-strategy.original.md
```

## 恢复正文

把命令中的标签替换成需要恢复的版本；恢复会覆盖当前正文，请先提交希望保留的修改。

```bash
git restore --source=v0.1-original -- outputs/deepseek-strategy.original.md
git add outputs/deepseek-strategy.original.md
git commit -m "恢复正文到 v0.1-original"
```
