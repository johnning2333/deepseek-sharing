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
