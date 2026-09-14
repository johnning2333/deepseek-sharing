# DeepSeek V4 Flash - 读懂DeepSeek的战略性放弃

> 🥷 **个人暴论：DeepSeek-V4-Flash-0731 是2026年对大模型竞争格局影响最大的模型**

## 1. DeepSeek 的战略选择与竞争格局

### 1.1 Flash 模型带来的性价比竞争

最近常被提起的“DeepSeek 斩杀线”，把大模型竞争中的成本问题摆到了台前：相近的能力，完成同样任务的成本可以差多少。先把时间拉回到 2026 年 7 月 31 日，看看 DeepSeek-V4-Flash-0731 正式发布时的竞争格局。

![2026 年 7 月 31 日 Artificial Analysis 同期评测：上半图为能力排名，下半图为能力与任务成本；DeepSeek V4 Flash 0731 与 Luna max 均位于当时的帕累托前沿。](article-assets/04-aa-0731-official.jpg)

*图源：[Artificial Analysis 2026 年 7 月 31 日评测](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)，采用当时的 Intelligence Index v4.1 和 API 价格。*

**图里的 Luna max 已采用降价 80% 后的价格。** 按 OpenAI 官方公告的日期，就在 DeepSeek-V4-Flash-0731 正式发布的前一天——**2026 年 7 月 30 日**——OpenAI 一次性把 GPT-5.6 Luna 的 API 价格降低了 **80%**：每百万 token 的输入价格从 1 美元降到 0.20 美元，输出价格从 6 美元降到 1.20 美元。这次大降价把 Luna 的成本位置明显向左推，让它以更低的价格加入了这条性价比战线。[OpenAI 降价公告](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)

**0731 的任务成本仍比降价后的 Luna max 低约 60%。** AA 同期评测中，两者的能力指数只差 1 分：Luna max 为 51，0731 为 50。即使面对大幅降价后的 Luna，DeepSeek 仍在相近的能力水平上留出了明显的成本空间。[AA 同期比较](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)

再把时间推到 9 月 11 日，GLM-5.3-Flash 等后续模型已经改变了左上角的竞争格局。

![2026 年 9 月 11 日 Artificial Analysis 能力—任务成本图：展示从 646 个模型中选出的 26 个模型，GLM-5.3-Flash 位于左上角绿色区间的帕累托前沿。](article-assets/01-intelligence-cost.png)

*截图时间：2026 年 9 月 11 日。两图采用各自时点的评测与价格口径，期间 AA 指数从 v4.1 更新到 v4.3，分数变化不能直接解释为模型能力的升降。[AA 指数更新说明](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3)*

截至这张截图，GLM-5.3-Flash 已经站上了绿色区间的帕累托前沿。这片区域的领先者会变化，0731 的意义可以理解为把“相近能力下大幅降低成本”这条竞争路线推到了台前。

这与 Anthropic 围绕 Coding 形成竞争焦点有相似之处：DeepSeek 把效率与成本摆到了更醒目的位置。对应到公司的战略选择，就能看到两条战线：一条是右上角的高价区，争取领先智能带来的溢价；另一条是左上角的性价比区，紧跟前沿能力，把效率做上去，押注以较低的短期溢价换取更长期的应用生态位。

用一个不完全贴切的比喻来理解这种分野，就有点像苹果与安卓对长期生态位的争夺。

![图片以手机战争为喻，对比苹果和安卓路线。苹果路线强调单台赚得多，领先体验换取高溢价；安卓路线追求更多用户与开发者，追近体验降低门槛。两者均争夺长期生态位。图中苹果手机旁有“苹果路线”“单台赚得多”“领先体验，换取高溢价”字样，安卓手机旁有“安卓路线”“更多用户与开发者”“追近体验，降低门槛”字样，直观呈现两种路线的差异。](article-assets/02-apple-android.png)

一个手机战争的例子

**左上角的低成本普及，更可能改变竞争格局。** 过去几年反复出现的“领先—追赶—追平”，让我形成了一个预期：今天令人惊艳的能力，往往会在随后 6—12 个月里被更便宜的模型追近。随着算力投入、训练数据和反馈质量不断改善，右上角继续抬高能力上限，属于这一预期内的进步；而谁能更早把足够强的能力做到足够便宜，谁就更可能改变哪些应用值得做、能够服务多少用户，以及开发者把谁当作默认选择。

### 1.2 DeepSeek 与主流厂商的战略选择

> 🧑‍🦽 楚汉争霸时，刘邦退守汉中，不争一时之关中；暗度陈仓，再取三秦而争天下。

沿着这两条战线，可以对各家厂商的战略选择作出以下观察与解读：

![图片是一幅战略示意图，以山地地形为背景，标注了“高价值·沃野平原”和“性价比·险隘山谷”两条战线。图中分布着多个模型，如Anthropic Coding、OpenAI主力、OpenAI - Luna、Meta Muse Spark、DeepSeek、Z.AI GLM5.3 - Flash、MoonShot、MiniMax、Alibaba多尺寸路线、Seed隐身中等。箭头指向不同模型，显示其战略选择。该图与上下文紧密相关，直观呈现了各模型在两条战线上的战略部署，如DeepSeek完全放弃高价值区、All in性价比战线，Anthropic依旧保持All in Coding等战略选择。](article-assets/03-strategy-map.png)

幻想中的战略示意图

- **DeepSeek**：完全放弃高价值区（“**不要为了大一点的芝麻，放弃AGI的西瓜**”），All in性价比战线；
- **Anthropic**：依旧保持之前All in Coding的战略聚焦，目前更关注高价值战线；
- **OpenAI**：继去年同时押注C端、视频生成、生图，OAI吃到了不聚焦的战术失利之后；OAI再次秉持着“我全都要”风格，使用Luna分兵来参与性价比区的战争；
- **Z.AI**：继去年尝到了All in Coding的战略胜利之后，推出 GLM5.3-Flash 开始学OpenAI选择双线作战；
- **MoonShot**：All in Kimi-K3，在高价值战线拿到了一张生存的船票；
- **Meta**：直接放弃了高价值区，Muse Spark 1.2-1.3直接去性价比战线和DeepSeek近身肉搏；
- **Google**：发了多版Flash模型，本轮战术性放弃了高价值区的战斗，加入了对性价比战线；
- **MiniMax**：努力活在随便哪个区；
- **Seed**：隐身中；
- **Alibaba**：继续维持之前多尺寸路线，再次我全都要；

## 2. 效率优先的战略动因与竞争优势

> 🧑‍🦽 **幻想时刻**：假如你是梁文锋，你为什么会这么做......

### 2.1 资源约束与竞争起点

**资金与算力需要兼顾训练、迭代和线上服务。** 面对资源更充足的国际大厂，DeepSeek 更需要算清有限资源的投入顺序。资金和算力既要支撑基础模型训练，也要支撑后训练实验、持续迭代和线上推理，不能只算“训出一个模型”的账。让同样的预算做更多实验、服务更多请求，比单纯追求投入规模更有战略价值。

**高价值客户的信任，是后来者需要跨过的门槛。** OpenAI 和 Anthropic 已经优先占据了一批高价值、低容错用户的心智，Coding、金融、医疗和专业研究都属于值得观察的场景。这些用户一次出错的损失，可能远高于模型调用费用，因此更愿意为自己信任的能力支付溢价。即使后来者在部分评测中追近，甚至价格明显更低，也未必能让他们立即迁移。这种先发位置既带来高支付意愿的需求，也让领先厂商更有机会接触复杂的真实任务与专业反馈。

**组织带宽有限，需要对产品线作出取舍。** 基础模型、多模态、消费产品、企业服务和开发者平台，需要不同的人才与执行体系，不能只靠增加资金就同时做好。真正稀缺的还包括关键人才的精力、管理者的注意力和跨团队协同能力。把有限人力集中在能够反复复用的模型与系统能力上，让开发者和合作伙伴承接更多应用，是一种深思熟虑后的取舍。

### 2.2 Agent 时代的成本需求与规模优势

**反复调用会放大成本与延迟的影响。** Agent 完成一次资料研究或业务分析，可能需要多轮检索、工具调用和检查。规模扩大后，单次调用中不显眼的费用和等待时间，就会成为持续运行的实际约束。

**效率会影响应用覆盖范围和开发者的默认选择。** 在满足任务质量要求的前提下，降低运行开销，能让更多应用从少量试用走向日常使用。对 DeepSeek 而言，这让效率优势有机会转化为更大的服务规模，并积累更多开发者的使用习惯。

### 2.3 长期积累的效率路线

**效率是 DeepSeek 历代工作中持续出现的主线。** 模型能力不断向前推进，训练和使用这些能力的成本也始终是它关注的问题。

| 模型 | 论文完整名称 | 论文日期 |
| --- | --- | --- |
| DeepSeek LLM | [DeepSeek LLM: Scaling Open-Source Language Models with Longtermism](https://arxiv.org/abs/2401.02954) | 2024/1/5 |
| DeepSeekMoE | [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066) | 2024/1/11 |
| DeepSeek-V2 | [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434) | 2024/5/7 |
| DeepSeek-V3 | [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) | 2024/12/27 |
| DeepSeek-R1／R1-Zero | [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) | 2025/1/22 |
| DeepSeek-V3.2-Exp | [DeepSeek-V3.2-Exp: Boosting Long-Context Efficiency with DeepSeek Sparse Attention](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf) | 2025-09-29* |
| DeepSeek-V3.2／Speciale | [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/abs/2512.02556) | 2025/12/2 |
| DeepSeek-V4 | [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348) | 2026/4/26 |
| DeepSeek-V4.1-Flash | [DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf) | 2026-09-10* |

**Flash 的性价比体现了长期效率投入的积累。** 对 DeepSeek 而言，效率既是资源约束下的选择，也逐渐成为一条能够持续积累的研发路线。接下来，就要把视角从战略选择转向具体执行，看看“效率优先”如何被拆解成模型、训练和推理服务中的一个个技术问题。

## 3. 从效率战略到技术执行

**效率战略需要拆成具体的优化目标，再落实到技术选择与工程执行。** 沿着第二章的分析，接下来可以从降低训练成本、支撑更长上下文、提高生成速度等目标出发，逐一找到计算、缓存和通信中的主要瓶颈，再看 DeepSeek 如何选择优化环节，将架构设计、训练方法与服务系统配合起来，最终把局部改进转化为整体效率。

### 3.1 效率优化的方向与重点变化

**效率优化可以从四处入手：少算、少存、少搬数据、少等通信。** 先看模型训练和推理中有哪些开销，再看 DeepSeek 在不同时期把力气花在哪里。

| 优化方向 | 主要开销 | 希望达到的效果 | DeepSeek 对应动作与时间 |
| --- | --- | --- | --- |
| 少算：减少计算 | 激活参数、Attention、草稿生成与验证 | 完成同样任务，需要的运算更少 | **2024-01-11**：[DeepSeekMoE](https://arxiv.org/abs/2401.06066)，细分专家、设置共享专家，提高稀疏计算效率。<br>**2024-02-05**：[GRPO](https://arxiv.org/abs/2402.03300)，省去独立 Critic 的训练和计算。<br>**2025-09-29***：[DSA（V3.2-Exp）](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp)，只对选中的历史位置做主注意力计算。<br>**2026-07-06**：[DSpark](https://arxiv.org/abs/2607.05147)，用草稿与验证减少大模型串行生成轮数。<br>**2026-09-10***：[CED（V4.1）](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)，减少长输入经过 decoder 的计算。 |
| 少存：节省存储 | 权重、KV Cache、临时缓冲 | 同样的显存能容纳更长上下文、更多请求 | **2024-05-07**：[MLA（V2）](https://arxiv.org/abs/2405.04434)，把 KV 压缩成潜在向量。<br>**2024-12-27**：[FP8 混合精度（V3）](https://arxiv.org/abs/2412.19437)，降低部分训练状态的存储开销。<br>**2026-04-26**：[CSA/HCA、FP4 专家权重（V4）](https://arxiv.org/abs/2606.19348)，压缩历史条目和权重体积。<br>**2026-09-10***：[CSA2、FP4 KV、SWA 状态恢复（V4.1）](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)，跨层共用缓存，并减少长期保存的局部状态。 |
| 少搬数据：减少访存 | 权重、缓存和中间结果的读写 | 减少读写量，让计算单元少等数据 | **2024-05-07**：[MLA（V2）](https://arxiv.org/abs/2405.04434)，缩小每次读取的 KV 数据。<br>**2025-09-29***：[DSA（V3.2-Exp）](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp)，减少主注意力读取的历史位置。<br>**2026-04-26**：[FP4 专家权重（V4）](https://arxiv.org/abs/2606.19348)，减少权重加载量。<br>**2026-09-10***：[Single-Pass／Mega-mHC（V4.1）](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)，融合相邻计算，减少中间结果的重复读写。 |
| 少等通信：优化多卡协作 | 专家分发、结果聚合、设备间传输 | 减少传输等待，让通信与计算同时进行 | **2024-08-28**：[无辅助损失负载均衡](https://arxiv.org/abs/2408.15664)，改善专家负载分布，减少忙闲不均。<br>**2024-12-27**：[DualPipe（V3）](https://arxiv.org/abs/2412.19437)，在训练中重叠计算与通信。<br>**2026-04-26**：[细粒度专家并行流水（V4）](https://arxiv.org/abs/2606.19348)，让专家分发、计算和结果聚合交错执行。 |

日期说明：采用论文首次提交日期；带星号的条目采用[官方模型发布日期](https://api-docs.deepseek.com/updates/)，不代表内部研发起点。同一动作可能改善多类开销，表中按主要作用列举。

从表中可以看到，**V4 前后，优化重心逐渐从训练转向推理。** 一个主要动因是 Agent 应用带来了更长的上下文和大幅增加的 token 消耗，让缓存容量、调用成本和生成速度的优化收益更加显著。

**V4 之前，重点是用更少的资源训练出更强的模型。** 这也符合R1之前最广为人知的宣传“500多万美元训出SOTA模型”。因此GRPO 省去独立的 Critic 模型，MoE 通过专家分工减少每次计算用到的参数，FP8 与并行训练降低训练开销；MLA 也已开始压缩推理缓存。[V3 报告 §2、§3、§5.2](https://arxiv.org/html/2412.19437v2)

**V4 及之后，更侧重降低长上下文和多轮推理的开销。** 通过上下文压缩、跨层缓存共享、减少输入计算，以及优化草稿生成与验证，支撑 Agent 持续运行。[V4 报告 §1–3](https://arxiv.org/html/2606.19348v1)、[V4.1 架构说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

当然也还有一些主线是一直在优化的，例如**缓存压缩和低精度始终在持续推进。** 从 MLA 到后续缓存压缩，从 FP16/BF16、FP8 到部分环节使用 FP4，这些积累也支撑了新的推理优化。下面具体看各项设计如何省下开销。

### 3.2 参数效率与低精度计算

**扩大模型容量时，先把“有多少参数”和“每次用多少参数”分开。** MoE 让计算按需发生，Engram 让部分记忆按需读取；低精度再压缩这些参数和状态占用的空间。

#### 3.2.1 Flash 的 MoE 改动与 Engram 记忆扩展

**V4 Flash 降低激活规模，V4.1 Flash 再扩大稀疏容量并加入记忆。** 细粒度专家、共享专家和无辅助损失负载均衡都已有基础，这里直接比较新变化。以下以完整尺寸的 V3/R1 主干为参照，R1 的蒸馏模型不在比较范围内。[V3 配置 §4.2](https://arxiv.org/html/2412.19437v2)、[R1 报告](https://arxiv.org/html/2501.12948v1)

![V4 报告 Figure 2，第 6 页](article-assets/08-v4-architecture.png)

*来源：[V4 报告 Figure 2，第 6 页](https://arxiv.org/pdf/2606.19348v1#page=6)。展示 MoE 与注意力在主干中的位置；这是 V4 系列架构图，V4.1 的改动见下表。*

| 对比项 | V3/R1 主干 | V4 Flash | V4.1 Flash |
| --- | --- | --- | --- |
| 层数／隐藏宽度 | 61／7168 | 43／4096 | 40／5120，分为 20 层 encoder + 20 层 decoder |
| 每层路由专家／共享专家 | 256／1 | 256／1 | 384／1 |
| 单个专家 FFN 中间宽度 | 2048 | 2048 | 2304 |
| 每 token 激活路由专家 | 8 | 6 | 6 |
| 前 3 层 FFN | Dense | Hash MoE | 学习路由 MoE（按公开参考实现） |
| 学习路由的亲和分数 | Sigmoid | √Softplus | √Softplus |
| 每 token 的路由节点限制 | 最多 4 个节点 | 取消该限制 | 公开 Gate 在全部路由专家上取 Top-K；生产节点放置未单独披露 |
| 负载修正偏置 | 专家级偏置 | 沿用 | 图像、文本分别维护偏置 |
| Engram 记忆 | 无 | 无 | 新增 196B 参数，部署在两个模块 |
| 主干总参数／激活参数 | 671B／37B | 284B／13B | 552B 主干；Prefill 8B、Decode 16B，另有 196B Engram |

*配置依据：[V3 §4.2](https://arxiv.org/html/2412.19437v2#S4.SS2)、[V4 §2.1、§4.2.1](https://arxiv.org/html/2606.19348v1)。V4 Flash 0731 沿用该架构；V4.1 Flash 依据[报告 §4.2.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)、[发布配置](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)及[Gate/MoE 参考实现](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)。表中 V4.1 参数按报告的主干、Engram 分项口径列示。*

- **MoE 结构逐渐统一，浅层的特殊处理逐步减少。** V3 前几层保留 Dense，V4 Flash 将它们换成 Hash MoE，先把稀疏计算扩展到所有层；到 V4.1 Flash，公开实现中的浅层也使用学习路由。沿着这三代看，模型逐渐从“部分层采用 MoE”走向更统一的专家结构。[V4 §2.1](https://arxiv.org/html/2606.19348v1#S2.SS1)、[V4.1 参考实现](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)

- **放宽专家选择限制，用负载均衡和系统优化承接执行成本。** V3 为控制通信，将每个 token 的目标节点限制在最多 4 个；V4 Flash 放开这一上限，并重新设计专家并行，让计算与通信更充分地重叠。V4.1 Flash 又把负载修正细化到图像、文本各自的专家使用情况，避免总负载均衡掩盖某一模态的热点。这里体现出的工作方向是：给路由更多选择空间，再通过更细的均衡与系统调度承担执行成本。节点上限有明确的通信动机；浅层 Dense、Hash 路由的变化，则不宜全部归因于负载均衡。[V3 §4.2](https://arxiv.org/html/2412.19437v2#S4.SS2)、[V4.1 §2.1.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **扩大模型容量，同时控制每次调用的计算量。** V4 Flash 先缩小主干和激活规模，降低每步计算；V4.1 Flash 则在保持每步选中专家数不变的情况下，扩大专家池，并增加 Engram 记忆。重点从缩小一次计算，推进到用有限计算调用更大的容量。专家本身也在变宽，因此这里追求的是容量与计算之间更好的比例，并不意味着每次迭代的单步计算量都下降。

  **Engram 将这条思路从“按需算”推进到“按需读”。** MoE 选中专家后仍要执行 FFN，Engram 则根据近期 token 组合查出训练得到的向量，再由当前隐藏状态决定吸收多少信息。地址可以提前确定，读取便能与主干计算重叠，让一部分常见局部模式通过查表提供。V4.1 Flash 增加这块容量时，还移除了收益不足以抵偿实现成本的短卷积。它的取舍与前面的路由优化一致：保留有价值的能力，把反复发生的计算和数据搬运尽量压低。[Engram 论文 §2](https://arxiv.org/html/2601.07372v1)、[V4.1 §2.4.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![Engram 原论文架构图：N-gram 哈希查表、上下文门控及主干集成。](article-assets/05-engram-architecture.png)

  *图源：[Engram 原论文 Figure 1，第 3 页](https://arxiv.org/pdf/2601.07372v1#page=3)。图中 Conv 为原始设计，V4.1 Flash 已移除该短卷积。*

路由评分、稳定措施和 Engram 查表流程的细节见[技术背景补充](technical-background.md)。

#### 3.2.2 FP4 与量化感知训练：精度和成本的取舍

**低精度的新增重点，是从 V3 的 FP8 推进到 Flash 的 FP4 权重与缓存。** V3 已经解决 FP8 混合训练的分组缩放和精度适配；V4 将专家权重及索引器推进到 FP4，V4.1 再扩展到主 KV。下面重点看哪些数据压到了 4 bit、模型如何适应误差，以及存储格式如何影响执行。

| 对象 | V3/R1 基础 | V4 Flash | V4.1 Flash |
| --- | --- | --- | --- |
| 训练精度 | V3 建立 FP8 混合训练，敏感环节保留高精度 | 延续混合精度，后训练加入 FP4 QAT | 继续混合精度，并将 QAT 扩展到主 KV |
| 路由专家权重 | 以 V3 FP8 路线为基础 | FP4，减少权重存储和加载 | 发布配置仍为 FP4；共享专家精度不能据此一并推断 |
| 稀疏索引器 QK | V3/R1 无 DSA 索引器；V3.2 后引入 | FP4 存储和计算 | 沿用 FP4，配合 CSA2 的索引复用 |
| 全局主 KV | MLA 潜在缓存 | FP8 | E2M1 FP4，每 16 通道一个 E4M3 scale，读出后反量化 |
| 局部 SWA KV | 无该独立分支 | FP8 | 保留 FP8 |
| Engram 表及投影 | 无 | 无 | FP8，配合主机内存预取 |

V4.1 Flash 的[发布配置](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)确认路由专家仍使用 FP4；[报告 §2.4.2、§2.4.4](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)区分 Engram、主 KV 与局部 SWA 的精度。下面先解释 V4 Flash 的专家 QAT，再看 V4.1 Flash 新增的缓存量化。

- **量化感知训练让模型提前适应部署误差。** 以 V4 专家权重为例，训练时从 FP32 主权重量化到 FP4，再反量化到 FP8 参与前向计算，梯度通过直通估计更新主权重；推理与 rollout 则直接使用量化权重。这样，训练过程能接触量化误差，而优化器仍保留稳定的更新精度。[V3 报告 §3.3](https://arxiv.org/html/2412.19437v2)、[V4 报告 §5.2.1](https://arxiv.org/html/2606.19348v1#S5.SS2.SSS1)

  ![V4 报告 §5.2.1，第 33 页](article-assets/09-fp4-qat.png)

  *来源：[V4 报告 §5.2.1，第 33 页](https://arxiv.org/pdf/2606.19348v1#page=33)。原文截图：专家权重与索引器的 FP4 QAT，非独立架构图。*

  ```text
  FP32 主权重 → 量化成 FP4 → 反量化成 FP8 → 前向计算与损失
       ↑                                         │
       └──── 优化器更新 ← 直通估计传递梯度 ────────┘
  ```

  这里的量化包含离散舍入，不能直接用普通导数穿过去。直通估计为反向传播提供近似梯度，让主权重继续更新；前向则始终看到量化后的误差。这个过程与训练结束后才压缩权重不同，模型可以在训练中调整到更适合低精度的位置。

- **V4.1 把 FP4 扩展到主 KV，重点是长上下文的存储量。** 主缓存采用 E2M1 数值，每 16 个通道共享一个 E4M3 缩放因子；先完成 RoPE，再量化缓存，读取后反量化参与注意力。仅按这组数值和缩放计算，16 个值占 `16×4+8=72 bit`，平均每值 4.5 bit，说明实际体积还要计算缩放开销。局部 SWA 对误差更敏感，继续保留 FP8。[V4.1 §2.4.4](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4.1 报告 §2.4.4，第 14 页](article-assets/10-fp4-kv.png)

  *来源：[V4.1 报告 §2.4.4，第 14 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=14)。原文截图：主 KV 的格式、量化位置与 SWA 精度选择。*

- **位宽减半不等于服务速度翻倍。** 缩放信息、反量化、内核支持和当前瓶颈都会影响收益；V4.1 主 KV 的 FP4 设计主要节省存储，SWA KV 则继续使用 FP8。[V4.1 报告 §2.4.4](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.3 Attention 与 KV Cache 优化

模型生成新 token 时，会用 Query（查询）与历史 Key（键）计算相关性，再加权汇总 Value（值）。KV Cache 保存历史 token 的 Key 和 Value，避免每一步重新计算。上下文越长，这份缓存占用的显存、以及每步读取和计算的开销就越大。下面按 MLA → DSA → CSA/HCA → CSA2 的顺序，看这些问题怎样逐步被解决。

下面以“模型已读入一段 4096 token 的资料，现在生成下一个 token”为统一例子。各位置保存的是模型向量，不是文字摘要；我们分别追踪保存什么、读取什么、怎样形成输出。讲解方式参考[这篇 GitHub Attention 演进解读](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)，具体机制与配置以各代原论文为准。

![DeepSeek Attention 演进：MLA 缩小每条记录，DSA 减少每次读取，CSA/HCA 合并历史，CSA2 减少跨层重复。](article-assets/06-attention-evolution.png)

*Attention 演进示意：每代要解决的问题与主要做法。CSA2 的三层排列用于说明模式，非实际层序；候选池筛选用于 decoder 后续索引层，压缩率为 1 的主 KV 也可跨层共享。机制来源见下文各代论文。*

#### 3.3.1 MLA 与 DSA：提高 KV 读取与注意力计算效率

- **MLA：压缩每条 KV，减少生成时的数据搬运。** MLA（Multi-head Latent Attention，多头潜在注意力）从 V2 开始使用，延续到 V3/R1。

  ![V2 报告 Figure 3，第 7 页](article-assets/11-mla.png)

  *来源：[V2 报告 Figure 3，第 7 页](https://arxiv.org/pdf/2405.04434v5#page=7)。阴影标出推理时缓存的表示。*

  **背景**：生成新 token 时，各注意力头都需要访问历史 KV。记录越宽、历史越长，显存占用和读取量越大，GPU 就可能花更多时间等数据。

  **做法**：将各头的内容 K、V 共同表示为较小的潜在向量，位置分量单独保存。计算时利用 `qᵀ(W_K c) = (W_Kᵀq)ᵀc`，先变换当前 Query，再直接与缓存的压缩向量打分；Value 也先在压缩空间加权汇总，再投影输出。这就是矩阵吸收，避免每步先展开全部历史 KV。[V2 §2.1](https://arxiv.org/html/2405.04434v5)

  **收益**：减少每个历史位置的 KV 存储与读取量，但仍需处理全部历史位置。

- **DSA：先用轻量索引器筛选，再对 Top-K 做主注意力。** DSA（DeepSeek Sparse Attention）在 V3.2 中引入，接着解决 MLA 尚未减少的历史访问范围。

  ![V3.2 报告 Figure 2，第 4 页](article-assets/12-dsa.png)

  *来源：[V3.2 报告 Figure 2，第 4 页](https://arxiv.org/pdf/2512.02556v1#page=4)。绿色部分是索引器与 Top-K 选择，主注意力读取选中的 KV。*

  **背景**：即使每条 KV 已经压小，每次仍对长历史计算完整注意力，成本依然很高。

  **做法**：先用独立的索引 Query、Key 粗略打分，得到 Top-K 位置编号；再读取这些位置的主 KV，重新计算注意力权重并汇总输出。索引器负责“选哪里”，主注意力负责“从选中的内容得到什么”。索引器通过对齐主注意力分布训练，不是固定规则筛选。[V3.2 §2](https://arxiv.org/html/2512.02556v1)

  **收益**：主注意力只处理选中的位置；全部历史缓存和索引扫描仍然保留。

- **统一算读取与计算收益：同样 4096-token 历史，单层主 KV 的逻辑读取量从 320 MiB → 4.5 MiB → 2.25 MiB。** 固定 V3 的头数和维度，统一采用 BF16（每值 2 字节）：展开的逐头 KV 为 `128×(128+64+128)=40960` 个数/位置，MLA 为 `512+64=576` 个数/位置；DSA 在相同表示上只选 2048 个位置。

  | 计算路径 | 本次处理的历史位置 | 主 KV 逻辑读取量 | 相对上一步 |
  | --- | ---: | ---: | --- |
  | 展开的逐头 KV 对照 | 4096 | 4096 × 40960 × 2 = 320 MiB | 起点 |
  | MLA | 4096 | 4096 × 576 × 2 = 4.5 MiB | 数据量缩小约 71.1 倍 |
  | MLA + DSA | 2048 | 2048 × 576 × 2 = 2.25 MiB | 主 KV 读取及逐位置计算再减半 |

  **MLA 主要减少搬运，DSA 进一步减少主注意力参与计算的位置。** 上表是同维度、同精度的逻辑对照；71.1 倍不能当作 FLOPs 加速，DSA 的索引打分与 Top-K 也没有算进主 KV 读取量。实际耗时还取决于 kernel、量化和其他计算，不能直接用这张表推出整模型速度。[V3 §2.1.1、§4.2](https://arxiv.org/html/2412.19437v2)

#### 3.3.2 CSA/HCA 与 CSA2：提高 KV 存储效率

- **CSA/HCA：用较细的稀疏读取与较粗的全局读取，组成混合注意力。** CSA（Compressed Sparse Attention，压缩稀疏注意力）和 HCA（Heavily Compressed Attention，重度压缩注意力）共同用于 V4 Flash：前两层仅使用 SWA，后续层交替采用 CSA、HCA，并各自配合局部滑动窗口。

  ![V4 报告 Figure 3，第 9 页](article-assets/13-csa.png)

  *来源：[V4 报告 Figure 3，第 9 页](https://arxiv.org/pdf/2606.19348v1#page=9)。CSA：压缩、索引选择与局部窗口共同参与。*

  ![V4 报告 Figure 4，第 11 页](article-assets/14-hca.png)

  *来源：[V4 报告 Figure 4，第 11 页](https://arxiv.org/pdf/2606.19348v1#page=11)。HCA：重度压缩后全读；与上图 CSA 在不同层混合使用。*

  **背景**：DSA 减少了本次读取，却仍要保存大量历史。继续压缩可以降低存储成本，但压得越重，组内细节越难保留。V4 Flash 因而在不同层安排两种压缩粒度，兼顾信息保留与整体开销。

  **做法**：CSA 保留较细的历史记录，再从中选择 Top-K；HCA 将历史压得更粗，直接读取全部压缩记录。两者通过层间表示传递共同参与同一次模型计算，形成以下分工：

  | 混合架构中的路径 | 历史如何压缩 | 如何读取 |
  | --- | --- | --- |
  | CSA 层 | 学习逐通道聚合权重；覆盖 8 个位置、步长 4，窗口重叠 | 从压缩记录中选至多 512 条 |
  | HCA 层 | 每 128 个位置聚合一条，组间不重叠 | 对全部压缩记录打分并加权汇总 |
  | 两类层各自的局部 SWA | 保留最近 128 个位置的 KV | 直接处理近期细节 |

  两类全局路径都让压缩向量同时承担 Key 和 Value 的作用，由各 Query 头形成输出。这里的混合发生在不同层之间；一次请求会依次经过这些层。[V4 §2.3、§4.2.1](https://arxiv.org/html/2606.19348v1)

  **收益**：通过不同层的压缩粒度分工，减少全局缓存和读取开销；局部窗口保留近期细节。整体收益按混合布局合计。

- **CSA2：让不同层共用全局 KV，并减少重复筛选。** CSA2（第二代压缩稀疏注意力）是 V4.1 Flash 在这条路线上的进一步改进。

  ![V4.1 报告 Figure 4，第 10 页](article-assets/15-csa2.png)

  *来源：[V4.1 报告 Figure 4，第 10 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=10)。绿色为当前层计算，黄色为复用状态，红色为复用选择。*

  **背景**：CSA/HCA 已减少每份历史的条目数，但各层仍独立保存全局缓存，CSA 层还会重复计算索引。这些跨层重复成为进一步优化的对象。

  **做法**：Full 层生成全局 KV 和位置选择；Reindex 层共用 KV，但用自己的索引 Query 重选；Reuse 层连位置选择也沿用。各层仍保留自己的主 Query 和局部 SWA。V4.1 Flash 的 encoder 每 6 层共用一份全局 KV，decoder 的 20 层共用一份；后续 decoder 索引器只在前层建立的候选池内筛选。[V4.1 §2.3、§4.2.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4.1 报告 Figure 5，第 11 页](article-assets/16-hierarchical-index.png)

  *来源：[V4.1 报告 Figure 5，第 11 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=11)。decoder 的首个 Full 层构建候选池，后续索引层在池内重选。*

  **收益**：减少独立缓存份数和重复索引，让 V4.1 Flash 在保留更多历史条目的同时控制总占用；收益还与 FP4 和整体配置共同相关。

![DeepSeek 历代模型每 token 全局 KV 缓存占用：V1 为389120字节，V3.2为48068字节，V4 Flash为3514字节，V4.1 Flash为890字节。](article-assets/07-kv-cache-evolution.png)

*图源：[V4.1 Flash 技术报告 Figure 1(b)，第 1 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。统计每 token 的全局 KV 缓存字节数，不是模型总显存；不包含全部局部状态、权重和临时缓冲。*

- **统一算存储收益：同样 4096-token 历史，全局 KV 从约 187.77 MiB → 13.73 MiB → 3.48 MiB。** 用上图报告的每 token 字节数乘以 4096：

  | 模型 | 报告全局 KV（字节/token） | 4096-token 全局 KV | 相对上一行 |
  | --- | ---: | ---: | --- |
  | V3.2 | 48068 | 187.77 MiB | 对照起点 |
  | V4 Flash | 3514 | 13.73 MiB | 缩小约 13.7 倍，减少 92.7% |
  | V4.1 Flash | 890 | 3.48 MiB | 再缩小约 3.95 倍，减少 74.7% |

  这里按报告口径累计模型各层的全局 KV，与 3.3.1 的单层 BF16 教学例子不同。它包含架构、精度及模型规模共同变化，**说明实际版本的全局缓存更省，不能单独归因于 CSA 或共享**；权重、局部缓存和临时缓冲仍需另算。MiB 按 `2²⁰` 字节换算。

各代参数对照、压缩窗口示例和矩阵推导见[技术背景补充](technical-background.md)。

#### 3.3.3 缓存分层与 SWA 状态恢复

- **暂时不用的历史移出显存，局部状态在需要时恢复。** Agent 等待工具返回时，可以保存全局前缀 KV，把显存让给其他请求；恢复时加载已有全局 KV，回放前缀末尾的短窗口补齐局部 SWA，再处理新增输入。V4 已讨论保存与重算的取舍，V4.1 将有界回放与 CED 配合，减少长期保存、传输的局部状态。[V4 §3.5](https://arxiv.org/html/2606.19348v1)、[V4.1 §3.2.1–3.2.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4 报告 Figure 6，第 22 页](article-assets/17-kv-layout.png)

  *来源：[V4 报告 Figure 6，第 22 页](https://arxiv.org/pdf/2606.19348v1#page=22)。区分全局 KV 与局部 SWA、未压缩尾部状态。*

- **收益来自少存、少搬，代价是短窗口重算和近似误差。** 多层 SWA 会间接依赖更早的输入，只回放最近窗口无法完全还原所有中间状态。V4.1 通过评估及 decoder 后训练适配这条路径；如果每轮新增内容很短，回放成本占比也会上升。因此这项优化需要同时看缓存占用、恢复耗时和任务质量。[V4.1 §3.2.2、§6](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4.1 报告 §3.2.2，第 20 页](article-assets/18-swa-replay.png)

  *来源：[V4.1 报告 §3.2.2，第 20 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=20)。原文截图：有界回放与 encoder 状态恢复。*

### 3.4 输入与输出阶段的推理加速

**处理输入和生成输出，需要分别寻找加速空间。** Prefill 要消化一批已知 token，Decode 要不断产生新 token；前者可以改变输入的计算路径，后者可以减少大模型串行执行的轮数。

| 阶段 | V3/R1 | V4 Flash | V4.1 Flash |
| --- | --- | --- | --- |
| 输入 Prefill | 输入经过完整 decoder-only 主干 | 仍经过完整主干，用 CSA/HCA 减轻注意力 | CED 主要计算 encoder，再补 decoder 局部窗口 |
| 输出 Decode | 逐 token 经过完整主干，MTP 可辅助草稿 | 完整主干生成，生产服务使用 DSpark | 仍经过 40 层，配置专门的 DSpark 草稿模块 |
| 草稿训练 | V3 将 MTP 与主干联合预训练 | 沿用 MTP；服务加速另用 DSpark | 预训练取消 MTP，冻结主干训练 DSpark，后训练继续适配 |

*这里将主干计算路径与服务草稿模块分开；依据 V3、V4 报告及[V4.1 §2.2–2.4.3](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。*

#### 3.4.1 CED：减少输入阶段的计算

- **普通 decoder-only 模型必须让输入经过每一层，才能备齐各层的 KV。** 即使只想让模型继续回答，长提示词也要先走完整条计算路径。KV 命中可以复用旧输入，但工具返回的新内容或未命中的前缀，仍需要计算。CED 从这条依赖入手：如果上半部分的全局 KV 能由下半部分直接生成，就能跳过大量输入处理。

- **CED 改变了 decoder 全局 KV 的来源。** V4.1 将 40 层分成 20 层 causal encoder 和 20 层 decoder，decoder 的全局 KV 直接由 encoder 最终隐藏状态投影得到。于是，大部分已知输入完成 encoder 计算后，就能为后续生成提供所需的全局状态。[V4.1 报告 §2.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4.1 报告 Figure 3，第 7 页](article-assets/19-ced.png)

  *来源：[V4.1 报告 Figure 3，第 7 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=7)。左侧 causal encoder、右侧 decoder，展示 CED 与 CSA2、Engram 的组合。*

  **CED 将全局 KV 的来源前移，decoder 自己的 Query 仍逐层计算。** 用 `H20` 表示 encoder 最后一层的输出，对 decoder 中需要生成新全局 KV 的层 `l`，有 `C_l = H20 × W_l^KV`，压缩权重也由 `H20` 投影得到；后续共享层再沿用对应缓存。各层仍可以有不同的投影权重，因此“来自同一隐藏状态”不意味着“所有层的 KV 完全相同”。

  ```text
  长输入 → 20 层 causal encoder → H20 → decoder 所需的全局 KV
                                   └→ 提示词末尾窗口 → decoder 局部状态
  新生成 token → 20 层 encoder → 20 层 decoder → 下一 token
  ```

  这里的 causal encoder 仍遵循从左到右的因果关系，每个位置只能访问当前及之前的信息。CED 与 CSA2 分别处理“缓存从哪里生成”和“哪些层共用缓存”，两者组合后，既减少输入计算，也减少重复存储。

- **局部状态通过有限回放补齐。** decoder 的 SWA KV 仍由各层自己的隐藏状态生成，因此 Prefill 还会让提示词末尾一个窗口经过 decoder，恢复局部状态。结合上一节的近似回放，长输入可以省去大量 decoder 计算；新生成的 token 仍依次经过 encoder 和 decoder。[V4.1 报告 §3.2.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **长输入省得多，可以从 token 经过的层数直观看出来。** 取一个仅用于估算的例子：输入 `N=32768`，局部窗口 `W=128`。同为 40 层、但不采用 CED 的示意基线要处理约 `40N=1310720` 个 token-layer；CED 的主干路径约为 `20N+20W=657920` 个 token-layer。这个例子比较 CED 与同深度基线，并非直接对比 43 层的 V4 Flash；计数忽略 KV 投影、注意力差异和系统开销，只用于说明为何输入越长，节省越接近一半；实际毫秒数仍需测量。

  **处理输入占用的时间越多，减少这部分计算就越有价值。** 官方给出的激活规模是 Prefill 每 token 约 8B、Decode 约 16B。分析大量资料、读取长工具结果时，这种不对称设计有价值；实际总耗时还取决于输入输出比例、缓存命中和系统执行，不能由激活量直接推出端到端加速倍数。[V4.1 模型说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

#### 3.4.2 从 MTP 到 DSpark：草稿生成与验证调度

- **投机解码把候选生成与大模型验证分开。** 小模块先提出一段草稿，目标模型在一次前向中计算这些已知候选位置的分布，验证连续接受的前缀；遇到拒绝后校正当前位置并舍弃后缀。若能一次推进多个 token，就能减少逐步生成的串行轮数，收益同时受草稿耗时、验证耗时和推进长度影响。[DSpark §2](https://arxiv.org/html/2607.05147v1)

  **验证能并行，是因为候选 token 已经给定。** 正常生成时，后一个 token 必须等前一个被采样出来；草稿提供候选后，目标模型可以用因果掩码一次计算各候选位置的条件分布。但最终接受仍要按顺序检查：若草稿是 `a、b、c、d`，前两个通过、第三个被拒绝，就在第三个位置采样修正值，并丢弃 `d`，因为它依赖的前缀已经变化。

  对随机采样，设目标分布为 `p`、草稿分布为 `q`，常见的无损验证规则以 `min(1, p(x)/q(x))` 接受候选 `x`；拒绝后从归一化的 `max(p-q,0)` 分布采样。因此，随机采样的验证需要比较完整条件分布。只有生成、验证及调度满足相应条件，才能保持目标模型的采样分布。

  | 路线 | 草稿侧的关键设计 | 需要处理的问题 |
  | --- | --- | --- |
  | MTP | 用多 token 预测模块提供后续候选 | 草稿长度、质量与额外计算的平衡 |
  | DFlash | 利用目标模型特征并行生成一组候选 | 各位置采样后的衔接关系 |
  | DSpark | 并行主体加轻量顺序修正，并按置信度调度验证 | 接受收益与系统负载的协调 |

- **MTP 是 V3 已有的基础，Flash 的服务加速重点转向 DSpark。** V4 沿用 V3 的 MTP 训练配置；V4.1 则取消骨干预训练中的 MTP，在预训练结束后单独训练 DSpark。这里把 MTP 作为对照，重点解释 DSpark 怎样减少草稿耗时、改善候选衔接和避免无效验证。[V3 §2.2](https://arxiv.org/html/2412.19437v2#S2.SS2)

  ![V3 报告 Figure 3，第 10 页](article-assets/20-mtp.png)

  *来源：[V3 报告 Figure 3，第 10 页](https://arxiv.org/pdf/2412.19437v2#page=10)。作为演进起点；V4.1 骨干预训练不再采用 MTP。*

- **DFlash 把主要草稿计算放到一次并行前向中。** 它利用目标模型中间特征作为上下文，为一组候选位置产生预测，从而避免每个草稿 token 都运行一遍完整的草稿网络。[DFlash 论文](https://arxiv.org/html/2602.06036v1)

  ![DFlash 论文 Figure 2，第 4 页](article-assets/21-dflash.png)

  *来源：[DFlash 论文 Figure 2，第 4 页](https://arxiv.org/pdf/2602.06036v1#page=4)。并行草稿网络使用目标模型特征。*

  **并行预测的弱点，是各位置还不知道前一个位置实际选了什么。** 用一个示意例子：上下文可以接“红色汽车”或“蓝色自行车”，两个位置各自预测时，可能混出另一种低概率组合。候选块越长，这种衔接问题越容易积累；前面一个位置被拒绝，后面即使单独看合理，也不能继续接受。

  DSpark 保留 DFlash 式的并行主体，让较重的 Transformer 一次产生各位置的基础 logits；随后只用很轻的顺序模块修正，而不为每个草稿位置重新执行整个网络。

- **DSpark 同时处理候选衔接和验证浪费。** Markov head 让后续候选参考已经采样的前一个 token，缓解纯并行采样中的不一致；置信度头与调度器则结合接受概率、硬件吞吐曲线，裁掉收益偏低的后缀。这样可以少占用一些原本可能被其他请求使用的验证计算。[DSpark §3](https://arxiv.org/html/2607.05147v1)

  ![DSpark 论文 Figure 1，第 5 页](article-assets/22-dspark.png)

  *来源：[DSpark 论文 Figure 1，第 5 页](https://arxiv.org/pdf/2607.05147v1#page=5)。展示并行草稿、顺序修正、置信度调度和目标模型验证。*

  **Markov head 用前一个已采样 token，修正当前位置的基础预测。** 可以将其概括为 `当前位置 logits = 并行主体给出的 logits + 依赖前一 token 的修正项`，然后从左到右采样。重计算保持并行，轻量修正承担局部依赖。 具体实现用前一 token 的 ID 查出低维向量，再投影到词表，得到修正 logits；这相当于把词表大小平方的转移矩阵做低秩分解，避免增加一个完整的自回归草稿网络。V4.1 部署的草稿模块有 3 个 Transformer 块，一次产生 5 个草稿位置的基础预测；这属于该版本配置，并非 DSpark 的固定长度。[V4.1 §2.4.3](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  **置信度预测的是“前面都通过之后，这个位置还能否通过”。** 若三个位置的条件通过概率为 `0.9、0.8、0.5`，对应前缀存活概率就是 `0.9、0.72、0.36`。第三个位置单独看有 50% 通过率，真正能带来一个额外接受 token 的概率只有 36%。示例中验证前三个位置的预期接受数是 `0.9+0.72+0.36=1.98`，这还没有计入目标模型提供的修正或额外 token。

- **验证多长，还要看当前批量下的硬件收益。** 空闲时，多验证一两个位置可能增加很少的时间；拥挤时，它们会占用其他请求的计算位置。调度器把各请求的前缀存活概率与实测引擎吞吐曲线结合，选择验证长度。置信度还需要校准，否则概率偏高会让系统过度验证。[DSpark §3.1–3.2](https://arxiv.org/html/2607.05147v1)

- **接受率决定加速空间，验证规则决定输出分布。** 按论文规定的拒绝采样与因果调度规则，可以保持目标模型的采样分布；低接受率请求仍会付出草稿的前期计算成本。草稿更长或接受率更高，都需要结合完整一轮的耗时来判断收益。[DSpark §3.2、§5.4](https://arxiv.org/html/2607.05147v1)

  **判断是否加速，要比较“一轮推进多少”与“一轮花多久”。** 一个简化的吞吐关系是：`生成速度 ≈ 每轮有效推进的 token 数 ÷（草稿时间 + 验证时间 + 调度开销）`。裁掉难通过的尾部可以提高接受率，但也可能缩短推进长度；单看接受率，无法决定哪种设置更快。DSpark 的两项改动分别提高有效推进、减少无效验证，需要一起放进这个关系里看。

  **MTP 与 DSpark 的训练阶段需要按版本区分。** V4 预训练保留 MTP，服务中使用 DSpark；V4.1 骨干预训练取消 MTP，之后冻结骨干单独训练 DSpark，再在后训练中持续适配，DSpark 目标的梯度不传入骨干。服务加速也能用于 RL 和 OPD 的 rollout 生成。[V4 报告 §2.1](https://arxiv.org/html/2606.19348v1#S2.SS1)、[V4.1 报告 §2.4.3](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.5 算法与系统的协同落地

**少算、少存之后，还要减少硬件执行时的等待。** 中间结果反复读写、算子频繁启动、多张卡互相等待，都可能拖慢速度。下面先看算子融合如何减少数据搬运，再看通信与负载均衡如何让多张卡一起忙起来。

#### 3.5.1 mHC、算子融合与访存优化

**残差路径从 V3/R1 的普通残差，演进到 V4 Flash 的 mHC，再到 V4.1 Flash 的 Single-Pass mHC。** V4 Flash 增加多条残差流及受约束的混合；V4.1 Flash 保留 4 条流，重点修改输入混合系数的依赖，使部署时能够减少重复访存。下面围绕这两次改变展开。

- **算子融合把相邻工序合在一起，减少中间结果的反复搬运。** 可以把它理解成一道工序完成后直接交给下一道工序，减少反复搬回仓库的过程。DeepGEMM 等内核库将这些实现沉淀下来，但不同形状、批量和硬件上的收益仍需实际测量。[DeepGEMM 官方仓库](https://github.com/deepseek-ai/DeepGEMM)

  **相邻操作能否融合，取决于下一步是否必须等待完整的中间结果。** 例如一次归一化后再做精度转换，分开执行会把结果写回显存、重新读取；合并后可在片上处理并只写最终结果。如果下一步需要先汇总整个向量才能得到系数，单纯把代码放进同一个 kernel 也不能消除这个依赖。mHC 到 Single-Pass mHC 的变化，正好展示了如何修改结构来创造融合条件。

- **mHC 扩展了层间信息传递，也增加了实现负担。** 它维护多条残差流，将混合矩阵约束为非负、行列和为 1，以控制深层传播中的信号放大与衰减。更宽的残差带来额外读写，因此需要融合算子、重算和通信重叠来控制开销；不能把引入 mHC 本身直接记作一次推理降本。[mHC §3–4](https://arxiv.org/html/2512.24880v1)

  ![mHC 论文 Figure 1，第 1 页](article-assets/23-mhc.png)

  *来源：[mHC 论文 Figure 1，第 1 页](https://arxiv.org/pdf/2512.24880v1#page=1)。对比普通残差、HC 和受约束的 mHC。*

  **从残差连接到 HC，先增加的是层间传递的通道。** 普通残差可写成 `x_next = x + F(x)`；HC 保存多条残差流 `X`，先用系数 `A` 混合成子层输入，再用 `C` 把子层输出分配回各条流，同时用 `B` 混合原有残差：`X_next = B X + C F(A X)`。子层 `F` 仍处理原来的隐藏宽度，多出来的是外部流之间的组合。

  **mHC 约束残差混合矩阵，防止多层混合反复放大信号。** `B` 的元素非负，每行、每列之和为 1；因此每条新残差流是已有流的加权组合。模型通过归一化得到这样的矩阵。该约束控制的是残差混合路径，整个网络仍包含学习得到的子层输出及输入、输出映射；不能据此推断所有中间数值都不会增大。[mHC §3](https://arxiv.org/html/2512.24880v1#S3)

- **Single-Pass mHC 调整依赖关系，为融合创造条件。** V4.1 将输入混合所用的系数错开一层，使残差更新、输入混合和系数预测能够在同次遍历中完成；部署时由 Mega-mHC 融合执行，并结合归一化与精度转换。这里省下的是重复读取和写回中间状态的开销。[V4.1 报告 §2.4.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4.1 报告 §2.4.1，第 13 页](article-assets/24-single-pass.png)

  *来源：[V4.1 报告 §2.4.1，第 13 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=13)。原文公式与实现说明截图：输入混合系数错开一块。*

  **原来的阻塞点，是本层输入混合必须等本层系数算完。** 系数预测需要对当前残差做跨隐藏维度的汇总。即使把残差更新和系数预测合并，仍要在汇总完成后再读一遍残差，才能用新系数做输入混合。Single-Pass 改用上一块已算好的输入混合系数：当前残差每个 tile 到达后，既能立即形成子层输入，也能累积下一块所需的系数。

  ```text
  原依赖：读残差 → 汇总并生成当前系数 → 再读残差 → 输入混合
  新依赖：读残差 → 用已知系数做输入混合
                 └→ 同时累积下一块需要的系数
  ```

  报告按残差流数 `n`、隐藏宽度 `d` 计算这部分激活读写：原始实现为 `(4n+4)d`，Single-Pass 配合 Mega-mHC 后为 `(2n+2)d`。这里减半的是该路径的激活访存量；其他注意力、MoE 和通信仍在，所以不能直接换算成整模型速度翻倍。[V4.1 §2.4.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

#### 3.5.2 通信、负载均衡与服务吞吐

- **多卡协作既要传数据快，也要避免忙闲不均。** 如果少数专家过热，其余设备就可能等待。路由均衡与高效通信，决定了低激活计算能否真正带来吞吐收益。[辅助损失自由负载均衡论文](https://arxiv.org/abs/2408.15664)、[DeepEP 官方仓库](https://github.com/deepseek-ai/DeepEP)

  **一次 MoE 层的分布式执行，包括分发、专家计算和聚合。** 路由先得到每个 token 的专家列表，将隐藏状态发往相应设备；各设备按专家把 token 拼成批量，完成 FFN；再把专家输出送回原请求，按路由权重合并。激活专家越少可以减少运算，但小批量、跨卡通信以及专家热点仍会限制实际速度。

- **Flash 放开路由节点限制后，更依赖专家并行把通信隐藏起来。** V3 已有无辅助损失路由偏置，V4 继续沿用，V4.1 再增加前文提到的分模态偏置。这里的重点转向执行：取消每 token 最多 4 个目标节点的约束后，怎样让更自由的路由不会变成长时间的多卡等待。[负载均衡论文](https://arxiv.org/abs/2408.15664)、[V4 §2.1、§3.1](https://arxiv.org/html/2606.19348v1)

  **一边传数据、一边做计算，可以减少多卡等待。** V3 的 DualPipe 训练流水线已经重视这种重叠；V4 在专家并行中进一步把分发、两段线性计算和聚合组织成细粒度流水，让部分数据传输与其他专家的计算同时推进。网络带宽和负载分布仍会影响可隐藏的等待时间。[V3 报告 §3.2](https://arxiv.org/html/2412.19437v2)、[V4 报告 §3.1](https://arxiv.org/html/2606.19348v1)

  ![V4 报告 Figure 5，第 15 页](article-assets/25-expert-parallel.png)

  *来源：[V4 报告 Figure 5，第 15 页](https://arxiv.org/pdf/2606.19348v1#page=15)。细粒度专家并行重叠；图内为理论调度对照，不代表整模型实测加速。*

  **流水的关键，是分成小批后让不同阶段同时工作。** 示意地看，可以在计算批次 A 的专家结果时，分发批次 B 的输入，并聚合前一批结果。原先依次经历的“传入 → 计算 → 传出”，在稳定阶段有机会部分重叠；理想耗时更接近最慢阶段，而实际还会有启动、收尾和资源争用。

  V3 的 DualPipe 还要安排训练前向、反向及流水气泡；V4 推理中的专家流水关注分发、FFN 运算与聚合。两者都利用重叠，但执行对象不同。实现时必须先测出计算和通信各占多少时间，再决定分块大小及通信占用的 GPU 资源；通信抢走过多计算资源，同样会拖慢整体请求。

- **V4.1 Flash 的跨层共享，还要求训练流水线管理共享状态。** V4 Flash 重点重叠专家分发、计算和聚合；V4.1 Flash 新增的问题是：共用 KV 或索引的层可能分布在不同流水阶段。报告使用 shadow indexer，让各阶段有可执行副本、共享参数仍由一个逻辑 owner 更新；跨阶段传递必要状态，并按微批次管理其前向、重算、反向的生命周期。否则省下的模型缓存，可能被错误复制或过早释放。[V4.1 §3.1.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **原生多模态又增加了图像处理和传输的负载。** V4.1 Flash 将视觉编码训练与语言主干的前后向分阶段调度；长序列图像在上下文并行节点间均衡分片，rollout 尽量增量传输并复用图像预处理结果。这些是 V4.1 相对纯文本 V4 Flash 新增的系统工作，与专家通信优化共同支撑长任务。[V4.1 §3.1.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **既要看总共能处理多少请求，也要看每个用户等多久。** 增大批量可能提高设备利用率，也可能增加排队；投机验证占用更多位置，也可能挤压其他请求。因此，评估时应同时观察总吞吐、首 token 等待和生成速度，并结合长短请求、缓存命中与并发量进行测试。只看其中一项，很容易把成本转移误认成成本消失。

## 4. 执行成效、经验与展望

### 4.1 效率优化的执行成效与方法启发

**比较优化效果，先看各项结果测的是什么、和谁比。** 下面选取几项直接相关的报告结果；它们来自不同版本、基线和工作负载，不能把倍数直接相乘。

| 报告结果 | 比较范围 | 能说明什么 |
| --- | --- | --- |
| V4.1 全局 KV 为 890 字节/token，约为 V4 Flash 的 1/4 | 同序列长度的全局 KV 存储 | 全局缓存压缩更充分，未涵盖全部显存组成 |
| V4.1 持久 KV 约为 V4 Flash 的 1/8 | 相同工作负载下的持久缓存 | 全局压缩叠加局部状态管理减少存储负担 |
| DSpark 使 V4 Flash 单用户生成速度提高 60%–85% | 论文生产测试中，相同系统吞吐下对比 MTP-1 | 生成调度可以同时照顾交互速度与服务容量 |
| Agents’ Last Exam 得分从 V4 Flash 的 25.2% 到 V4.1 的 31.8% | V4.1 报告列出的各模型 Max 设定 | 整体版本的任务能力有所改善，不能归因于单项缓存优化 |

- **DSpark 的 60%–85% 来自 V4 Flash，不能直接套用到 V4.1 Flash。** V4.1 已采用不同主干和草稿配置；其报告提供的缓存与任务评测可以单独比较，但这里没有同口径的 V4.1 对 MTP-1 生产速度数字。

  上述结果分别来自 [V4.1 模型说明与报告](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)和 [DSpark §5.4](https://arxiv.org/html/2607.05147v1)。它们是作者报告的结果，本文未重新运行这些生产实验。

- **最值得借鉴的是把战略目标落实为可检验的技术问题。** 效率优先之后，需要继续追问：主要开销在哪里，准备改变哪个环节，能省下什么，又会引入什么代价。架构选择、训练适配和系统实现围绕同一个目标协作，才能避免各自优化局部指标。

- **最终还要看成功完成任务的成本。** 对资料研究、业务分析等工作流，模型费用之外还有工具、重试和人工接管成本；能力提升若减少了失败，价格更高的模型也可能更合适。评估可以从同一组任务和成功标准出发，再比较总支出、完成时间与稳定性。

### 4.2 效率路线的竞争边界与后续展望

- **压缩和复用的边界，会在长任务中被放大。** 稀疏选择可能漏掉关键位置，近似回放可能改变恢复后的状态，低精度也有敏感输入。V4.1 报告将长上下文稀疏检索和缓存恢复边界列为后续重点；实际使用也应关注跨段整合、少见信息检索和多次恢复后的表现。[V4.1 报告 §6](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **能否保持成本优势，要看下一轮瓶颈出现时还能怎样优化。** 随着上下文、工具调用和并发规模继续增长，节省下来的资源可能很快被新的需求消耗。值得观察的是，DeepSeek 能否继续把成本优势转化为稳定服务和真实采用，并在需要更高可靠性的任务中保持足够的能力。

## 参考文献/视频

[DeepSeek-R1之前论文简介视频](http://bilibili.com/video/BV1xuK5eREJi/)

[游凯超：模型算法Co-Design、DeepSeek的Infra](https://www.bilibili.com/video/BV18Qg96YE1W/?spm_id_from=333.337.search-card.all.click)

[DSpark](https://arxiv.org/abs/2607.05147)

[DFlash](https://arxiv.org/abs/2602.06036)

[Engram 原论文](https://arxiv.org/abs/2601.07372)

[mHC 原论文](https://arxiv.org/abs/2512.24880)

[第三、第四章的来源与核对记录](technical-sources.md)
