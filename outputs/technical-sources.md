# 第三、第四章：来源与核对记录

本记录对应本地文章的技术章节补全。版本区分、机制与数值优先依据原始论文和官方资料；具体商业战略仍属于前文的作者分析。本次保留前两章的既有正文。

## 章节与证据

| 正文位置 | 主要证据 | 核对重点 |
| --- | --- | --- |
| 版本口径 | [DeepSeek 官方更新记录](https://api-docs.deepseek.com/updates/)的 2026-07-31 条目 | 0731 保持 V4 Preview 架构与规模，主要重新后训练；本文涉及的 CED、CSA2 和 Engram 配置对应后续 V4.1，依据下列 V4.1 报告章节 |
| 3.1 | [V3 报告](https://arxiv.org/html/2412.19437v2) §2、§3、§5.2；[V4 报告](https://arxiv.org/html/2606.19348v1) §1–3 | 前期训练与架构效率、后续长上下文与服务效率的重心概括；四类成本为本文分析框架 |
| 3.2.1 | [DeepSeekMoE](https://arxiv.org/html/2401.06066v1) §3–4；[Engram](https://arxiv.org/html/2601.07372v1) §2；V4 §4.2.1；V4.1 §2.4.2 | 细粒度与共享专家的同预算实验；V4 Flash 与 Pro 配置区分；Engram 属于训练参数记忆 |
| 3.2.2 | V3 §3.3；V4 §5.2.1；V4.1 §2.4.4 | FP8 混合训练；FP4 专家权重和索引器 QK；FP4 主 KV 与 FP8 SWA；训练模拟量化与推理的不同路径 |
| 3.3.1 | [V2 报告](https://arxiv.org/html/2405.04434v5) §2.1；[V3.2 报告](https://arxiv.org/html/2512.02556v1) §2 | 潜在 KV、位置编码与矩阵吸收；2048 是选择数量，主缓存与索引状态仍存在 |
| 3.3.2 | V4 §2.3、§4.2.1；V4.1 §2.3；[官方 Attention 实现](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py) | V4 Flash 的压缩率与 Top-K；Full/Reindex/Reuse 的职责；局部状态仍按层计算；候选池与最终选择区分 |
| 3.3.3 | V4 §3.5；V4.1 §3.2.1–3.2.2、§6 | 持久化与短期缓存分工；encoder 回放复用已有全局 KV；状态恢复具有近似误差 |
| 3.4.1 | V4.1 §2.2、§3.2.2 | 20+20 层、decoder 全局 KV 的来源、局部回放；新 token 仍经过两部分；8B/16B 是激活量 |
| 3.4.2 | [DFlash](https://arxiv.org/html/2602.06036v1)；[DSpark](https://arxiv.org/html/2607.05147v1) §2–3、§5；V4 §2.1；V4.1 §2.4.3 | 并行草稿与顺序修正；连续前缀验证；调度对分布保持的条件；训练阶段按版本分开 |
| 3.5.1 | [mHC](https://arxiv.org/html/2512.24880v1) §3–4；V4.1 §2.4.1；[DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) | 表达与稳定性目标、宽残差的额外成本、Single-Pass 的系数错位与融合；不把 mHC 本身视作零成本加速 |
| 3.5.2 | [负载均衡论文](https://arxiv.org/abs/2408.15664)；V3 §3.2；V4 §3.1；[DeepEP](https://github.com/deepseek-ai/DeepEP) | 训练流水线与推理服务分开；通信重叠取决于实际计算/通信关系；吞吐与延迟一起评估 |
| 4.1 | V4.1 §3.2.1、§5.3.2 表 3、§6；DSpark §5.4 | 全局缓存约 1/4、持久缓存约 1/8 的不同口径；60%–85% 对应 V4 Flash、MTP-1 与匹配吞吐；Agents’ Last Exam 25.2% 与 31.8% 属于整体模型结果 |
| 4.2 | V4.1 §6；上述机制的成本与误差分析 | 稀疏选择和近似回放的边界；未来竞争为分析与展望，未假定收益必然持续 |

## V4.1 报告的文件核对

- [官方报告入口](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。
- 完整报告为 51 页、1,809,802 字节。
- 官方文件页面公布的 SHA256：`ba68e2e40408125ae6d2f63a9a241b61c73910691c74ec1a2a7023c851eac08d`。
- 官方域名直接下载超时后，读取了镜像文件，并确认其完整 SHA256 与官方公布值一致；PDF 与提取文本留在不入库的工作目录中。
- 重点读过 §2.2–2.4、§3.2、§4.2.1、§5.3.2 和 §6，特别核对了有界回放的近似性以及两种缓存缩减口径。

## 原有外部链接的使用范围

- [用户提供的 Attention 演进解读](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)已读取，其中将 V3.2 的 DSA 与 NSA 混称；正文使用原论文的 DSA 命名，具体机制以原始报告为准。
- 原有两条 Bilibili 视频链接保留为扩展阅读，本次没有将未核读的视频内容作为技术结论依据。
- 4096-token 缓存表是基于公开压缩率构造的简化例子，忽略尾部、索引状态与元数据；它不表示整个模型的实际显存占用。
- 本文没有重新训练模型或复现生产吞吐实验，所有报告数值均标注来源与比较范围。

- 官方参考代码用于核对结构与缓存来源；生产精度、回放与调度的说明以报告为准，不将最小实现中的默认配置当作发布模型或生产系统的完整配置。

## v0.23 技术详解补充核对

- MoE 细粒度与共享专家：原论文 §3、§4.4；“8 选 2 → 32 选 8”为固定激活宽度的教学例子，忽略路由和通信开销，不作为发布配置。
- MLA 矩阵吸收和解耦 RoPE：V2 §2.1；正文采用单头内容项的简写推导，位置分量另外说明。
- DSA 训练：V3.2 §2.1.1，稠密 warm-up 冻结骨干；稀疏阶段索引器输入 detach，索引器 KL 损失与骨干语言建模损失分开。
- V3 FP8：§3.3，激活 1×128、权重 128×128 分组；V4.1 §2.4.4，主 KV E2M1 + 每 16 通道一个 E4M3 scale。4.5 bit/value 是数据与缩放的算术示例，不含分配对齐等开销。
- CSA 重叠压缩与 HCA 非重叠压缩：V4 §2.3–2.4；CSA2 压缩器简化、三种层模式及层级候选池：V4.1 §2.3。Full → Reindex → Reuse 是职责示意，不是整网层排列。
- CED 和近似回放：V4.1 §2.2、§3.2.2；32768 输入、128 窗口的 token-layer 计数为教学估算，忽略额外投影及不同层计算成本，不能作为实测加速倍数。
- Engram：原论文 §2；V4.1 §2.4.2 确认去掉短因果卷积、模块位置及 N-gram/哈希头配置。记忆表为训练参数，推理对话不实时写入。
- MTP：V3 §2.2；DSpark §2、§3.1–3.2，因果草稿分布、低秩 Markov 转移及前缀存活概率。0.9/0.8/0.5 是教学概率，1.98 是预期接受草稿数，不含修正或额外 token。
- mHC：原论文 §3；Single-Pass 的系数错位及访存计数：V4.1 §2.4.1。只约束残差混合矩阵的非扩张性，不将其推广到整个含非线性子层的网络。
- 负载均衡：原论文及 V4.1 §2.1.1（图像、文本分别维护偏置）；DualPipe：V3 §3.2；细粒度专家流水：V4 §3.1。教学流水示例未声称代表真实运行时性能。

## v0.24 Flash 增量核对

- V3 §4.2：61 层、7168 隐藏宽度、前 3 层 Dense、256 路由 + 1 共享、专家中间宽度 2048、Top-8、最多 4 目标节点。
- V4 §2.1 与 §4.2.1：Flash 43 层、4096 隐藏宽度、前 3 层 Hash MoE、专家数量及中间宽度沿用、Top-6；评分变为 sqrt(softplus)，取消目标节点限制。R1 对照限定完整尺寸主干，未混用蒸馏模型。
- V4 §4.2.3：Anticipatory Routing 与 SwiGLU clamping；明确前者为 loss spike 后临时启用的训练措施，后者用于 Flash 和 Pro 训练。未声称这些带来实测推理加速。
- 旧原理移至 technical-background.md；正文继续保留 FP4、CSA/HCA、CSA2、CED、DSpark、mHC 等 Flash 主线的机制详解。

## v0.25 V4.1 Flash 版本补齐

- 核对官方 config.json 和 inference/model.py：40/5120、384+1 专家、Top-6、2304 中间宽度、sqrtsoftplus、阈值 10；Gate 对全部专家打分取 Top-K，各主干块使用学习路由。公开参考实现不证明生产系统的节点放置，表格保留该边界。
- 报告 §4.2.1、配置 kv_source_layer_ids=[2,8,14,20]：encoder 压缩率 2，三组 Full+5Reuse；decoder 压缩率 1，一组 Full+3Reuse、四组 Reindex+3Reuse。局部 SWA 按层独立。
- 量化表区分路由专家 FP4、主 KV FP4、局部 SWA FP8、Engram FP8；不把公开参考代码当作完整生产量化内存布局。
- V4.1 §3.1.1–3.1.2 补充多模态负载与 CSA2 跨流水阶段共享状态管理。
- CED token-layer 例子明确采用同为40层的假设基线；DSpark 60%–85% 保留 V4 Flash 实测范围。

## v0.31 Attention 计算路径

- 重新完整读取用户提供的 ForceInjection GitHub 解读，参考其“成本—计算路径—工程实现”讲法。该文中的 DSA/NSA 混称、将条目缩减比直接等同计算加速、HCA 不遗漏语义等说法不沿用。机制仍以 V2 §2.1、V3 §2.1.1/4.2、V3.2 §2.1.1、V4 §2.3 和 V4.1 §2.3 为依据。
- 增补 MLA 矩阵吸收推演、512+64维的 BF16 示意内存计算；4.5 MiB 仅为4096位置单层逻辑缓存示例。
- 增补 DSA 独立索引和主KV、CSA 压缩/筛选/局部读取、HCA 全部压缩记录加权、CSA2 缓存/索引共享职责。
- V4 原报告 §2.3.1–2.3.3 确认共享 K/V、输出逆 RoPE 和分组输出投影；V4.1 官方参考 Attention 保留对应运算。
- 单通道加权示例 [2,4,6,8] 与 [0.1,0.2,0.3,0.4] 仅解释聚合；不作为真实压缩器配置或可逆重建过程。

## v0.37 收益算账口径

- MLA：V3展开维度128×(128+64+128)=40960，对照潜在512+64=576；4096位置BF16单层320 MiB→4.5 MiB。仅比较逻辑展开/压缩数据量，不能视为实际kernel读取量或FLOPs加速。
- DSA：固定其余维度，只比较N→2048的位置数，主注意力读取和逐位置运算分别为2倍/16倍缩减；索引成本另计。
- CSA/HCA：固定条目宽度和精度，4096→1024/32；局部SWA额外128条。两类层混合加总，不乘收益。
- CSA2共享：保持V4.1自身压缩率精度，18×2048+20×4096=118784→3×2048+4096=10240，缩小11.6倍。是假设不共享的反事实对照。
- 实际模型全球KV：V4.1报告Figure1(b)字节数×4096/2^20 =187.765625、13.7265625、3.4765625 MiB，保留统计范围。

## v0.39 原始机制配图

截图从对应版本 PDF 直接渲染并裁去无关页边，未重绘原图。没有独立架构图的部分使用原文截图并在正文图注说明。

| 本地素材 | 原始位置 | 说明 |
| --- | --- | --- |
| [图片](article-assets/08-v4-architecture.png) | [V4 报告 Figure 2，第 6 页](https://arxiv.org/pdf/2606.19348v1#page=6) | 展示 MoE 与注意力在主干中的位置；这是 V4 系列架构图，V4.1 的改动见下表。 |
| [图片](article-assets/09-fp4-qat.png) | [V4 报告 §5.2.1，第 33 页](https://arxiv.org/pdf/2606.19348v1#page=33) | 原文截图：专家权重与索引器的 FP4 QAT，非独立架构图。 |
| [图片](article-assets/10-fp4-kv.png) | [V4.1 报告 §2.4.4，第 14 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=14) | 原文截图：主 KV 的格式、量化位置与 SWA 精度选择。 |
| [图片](article-assets/11-mla.png) | [V2 报告 Figure 3，第 7 页](https://arxiv.org/pdf/2405.04434v5#page=7) | 阴影标出推理时缓存的表示。 |
| [图片](article-assets/12-dsa.png) | [V3.2 报告 Figure 2，第 4 页](https://arxiv.org/pdf/2512.02556v1#page=4) | 绿色部分是索引器与 Top-K 选择，主注意力读取选中的 KV。 |
| [图片](article-assets/13-csa.png) | [V4 报告 Figure 3，第 9 页](https://arxiv.org/pdf/2606.19348v1#page=9) | CSA：压缩、索引选择与局部窗口共同参与。 |
| [图片](article-assets/14-hca.png) | [V4 报告 Figure 4，第 11 页](https://arxiv.org/pdf/2606.19348v1#page=11) | HCA：重度压缩后全读；与上图 CSA 在不同层混合使用。 |
| [图片](article-assets/15-csa2.png) | [V4.1 报告 Figure 4，第 10 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=10) | 绿色为当前层计算，黄色为复用状态，红色为复用选择。 |
| [图片](article-assets/16-hierarchical-index.png) | [V4.1 报告 Figure 5，第 11 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=11) | decoder 的首个 Full 层构建候选池，后续索引层在池内重选。 |
| [图片](article-assets/17-kv-layout.png) | [V4 报告 Figure 6，第 22 页](https://arxiv.org/pdf/2606.19348v1#page=22) | 区分全局 KV 与局部 SWA、未压缩尾部状态。 |
| [图片](article-assets/18-swa-replay.png) | [V4.1 报告 §3.2.2，第 20 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=20) | 原文截图：有界回放与 encoder 状态恢复。 |
| [图片](article-assets/19-ced.png) | [V4.1 报告 Figure 3，第 7 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=7) | 左侧 causal encoder、右侧 decoder，展示 CED 与 CSA2、Engram 的组合。 |
| [图片](article-assets/20-mtp.png) | [V3 报告 Figure 3，第 10 页](https://arxiv.org/pdf/2412.19437v2#page=10) | 作为演进起点；V4.1 骨干预训练不再采用 MTP。 |
| [图片](article-assets/21-dflash.png) | [DFlash 论文 Figure 2，第 4 页](https://arxiv.org/pdf/2602.06036v1#page=4) | 并行草稿网络使用目标模型特征。 |
| [图片](article-assets/22-dspark.png) | [DSpark 论文 Figure 1，第 5 页](https://arxiv.org/pdf/2607.05147v1#page=5) | 展示并行草稿、顺序修正、置信度调度和目标模型验证。 |
| [图片](article-assets/23-mhc.png) | [mHC 论文 Figure 1，第 1 页](https://arxiv.org/pdf/2512.24880v1#page=1) | 对比普通残差、HC 和受约束的 mHC。 |
| [图片](article-assets/24-single-pass.png) | [V4.1 报告 §2.4.1，第 13 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=13) | 原文公式与实现说明截图：输入混合系数错开一块。 |
| [图片](article-assets/25-expert-parallel.png) | [V4 报告 Figure 5，第 15 页](https://arxiv.org/pdf/2606.19348v1#page=15) | 细粒度专家并行重叠；图内为理论调度对照，不代表整模型实测加速。 |
