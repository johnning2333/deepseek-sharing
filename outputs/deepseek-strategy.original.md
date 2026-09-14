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

**沿着这些方向，优化重点逐渐从“更省地训练模型”，扩展到“更省、更快地使用模型”。** 下面以 V4 为观察节点，分两段梳理这种变化：前期更多关注训练和基础架构，后期更突出长上下文与推理服务。两段都有训练和推理优化，区别在于关注重点。

**V4 之前，重点是用更少的资源训练出更强的模型。** GRPO 省去独立的 Critic 模型，MoE 通过专家分工减少每次计算用到的参数，FP8 与并行训练降低训练开销；MLA 也已开始压缩推理缓存。[V3 报告 §2、§3、§5.2](https://arxiv.org/html/2412.19437v2)

**V4 及之后，更突出处理长上下文和加快生成。** 输入越来越长，多轮调用又不断追加新内容，缓存和推理耗时变得更加突出。相应的优化包括压缩上下文、让不同层共享缓存、减少输入处理中的重复计算，以及加快草稿生成与验证。[V4 报告 §1–3](https://arxiv.org/html/2606.19348v1)、[V4.1 架构说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

**贯穿各代的方向，是让同样的算力和显存做更多事。** MLA 及后续缓存压缩持续减少需要保存和读取的数据，低精度则从 FP16/BF16、FP8 推进到部分环节使用 FP4。接下来按这些优化方向展开，看每项设计具体省在哪里。

### 3.2 参数效率与低精度计算

**参数这一块，可以少调用、按需查表，也可以压缩每个数值的大小。** 下面分别看 MoE、Engram 和低精度计算，如何在保留模型能力的同时减少计算和存储开销。

#### 3.2.1 MoE 与 Engram：容量、记忆与激活开销

**MoE 让每个 token 只经过部分专家。** DeepSeekMoE 进一步把专家拆得更细，在相近计算预算下组合更多小专家，并设置所有 token 都会经过的共享专家。共享部分承接共通知识，路由专家获得更细的分工空间；原论文通过固定总参数和激活参数的实验，比较这些设计的效果。[DeepSeekMoE §3–4](https://arxiv.org/html/2401.06066v1)

**低激活比例主要控制每步计算量。** V4 Flash 的公开配置为 284B 总参数、每 token 激活约 13B；其 MoE 层包含一个共享专家和 256 个路由专家，每 token 选择其中六个路由专家。13B 描述激活规模，部署时仍要安排全部权重的存放、分片和访问。[V4 报告 §4.2.1](https://arxiv.org/html/2606.19348v1)

**Engram 把部分局部模式交给可学习的查表记忆。** 它根据最近若干 token 形成 N-gram，通过哈希定位表项，再结合当前隐藏状态决定注入多少信息。可以把它理解成给模型增加一份“训练出来的局部模式索引”：每次只读取少量表项，表的容量可以很大。[Engram 论文 §2](https://arxiv.org/html/2601.07372v1)

**查表的成本仍需要系统配合。** V4.1 增加了 196B Engram 参数，利用地址可提前确定的特点，从主机内存预取数据并与计算重叠；这部分仍有随机访问、传输和融合开销。Engram 保存的是训练得到的参数，对话过程中的临时状态仍由上下文与 KV Cache 承担。[V4.1 报告 §2.4.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)、[Engram 官方实现](https://github.com/deepseek-ai/Engram)

#### 3.2.2 FP4 与量化感知训练：精度和成本的取舍

**降低位宽，首先减少需要存储和搬运的数据。** 从 FP16/BF16 到 FP8、再到部分环节的 FP4，数值能表示的范围和精细程度随之受限，因此模型会混合使用不同精度，并保留缩放因子与较高精度的关键计算。

| 阶段或对象 | 采用方式 | 主要收益 |
| --- | --- | --- |
| V3 训练 | FP8 混合精度，关键环节保留较高精度 | 降低矩阵运算、激活存储和通信开销 |
| V4 专家权重 | 后训练引入 FP4 量化感知训练 | 减少权重存储与加载量 |
| V4 CSA 索引器 QK | FP4 存储和运算 | 降低索引打分开销 |
| V4.1 主 KV | FP4 缓存，注意力计算前反量化 | 压缩缓存体积 |
| V4.1 局部 SWA KV | 保留 FP8 | 照顾局部状态对量化的敏感性 |

**量化感知训练让模型提前适应部署误差。** 以 V4 专家权重为例，训练时从 FP32 主权重量化到 FP4，再反量化到 FP8 参与前向计算，梯度通过直通估计更新主权重；推理与 rollout 则直接使用量化权重。这样，训练过程能接触量化误差，而优化器仍保留稳定的更新精度。[V3 报告 §3.3](https://arxiv.org/html/2412.19437v2)、[V4 报告 §5.2.1](https://arxiv.org/html/2606.19348v1#S5.SS2.SSS1)

**位宽减半不等于服务速度翻倍。** 缩放信息、反量化、内核支持和当前瓶颈都会影响收益；V4.1 主 KV 的 FP4 设计主要节省存储，SWA KV 则继续使用 FP8。[V4.1 报告 §2.4.4](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.3 Attention 与 KV Cache 优化

**优化上下文，先看每条记录有多大、要存多少条、每次读多少条，以及各层能否共用。** MLA 压缩每条记录，DSA 减少主注意力读取的位置，CSA/HCA 合并历史记录，CSA2 则进一步让不同层共享缓存和索引结果。下面沿这个顺序介绍。

#### 3.3.1 MLA 与 DSA：表示压缩与稀疏读取

**MLA 让每个历史 token 的 KV 表示更紧凑。** MHA 为不同注意力头维护各自的 K、V；GQA/MQA 减少 KV 头数，MLA 则通过训练学得的低秩投影，把 KV 的共同信息压入潜在向量，配合独立的位置编码分量保存。推理时利用矩阵吸收等变换处理这个紧凑表示，减少缓存与读取负担。[V2 报告 §2.1](https://arxiv.org/html/2405.04434v5)

**表示压缩之后，历史长度仍然影响读取开销。** MLA 保留对历史位置的注意力交互，缓存条目仍随序列增长。可以把这一层优化理解为“每份记录更薄”，但记录数量仍然很多。

**DSA 再决定这一步重点读取哪些位置。** V3.2 引入轻量索引器，先为历史位置打分，再选择 Top-K 交给主注意力；公开训练配置选择 2048 个 KV 位置。主缓存仍然保存历史，索引器也有自己的状态与打分成本，因此 Top-K 表示一次访问范围，不能当成全部缓存长度。[V3.2 报告 §2](https://arxiv.org/html/2512.02556v1)

**MLA 让记录更小，DSA 让每次主注意力少读一些记录。** 对同一段长资料，MLA 缩小每个位置的记录，DSA 根据当前问题挑出重点位置；后者的索引器仍需扫描候选范围。[Attention 演进解读](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)可以辅助阅读，这里统一按原论文使用 DSA 命名。

#### 3.3.2 CSA/HCA 与 CSA2：上下文压缩与跨层复用

**CSA/HCA 开始压缩历史记录的数量。** CSA 将一组 token 通过可学习的加权聚合形成压缩 KV，再从中稀疏选择；HCA 使用更强压缩，直接关注压缩后的历史。两者配合局部 SWA，保留最近上下文的细节。V4 Flash 的 CSA 压缩率为 4、Top-K 为 512，HCA 压缩率为 128，局部窗口为 128。[V4 报告 §2.3、§4.2.1](https://arxiv.org/html/2606.19348v1)

**下面的简化例子区分“存了多少”和“读了多少”。** 假设有 4096 个历史 token，忽略压缩尾部、额外索引状态和元数据，只看一层中的逻辑条目：

| V4 Flash 路径 | 全局压缩条目约数 | 一次主注意力读取范围 |
| --- | ---: | --- |
| CSA | 4096 ÷ 4 = 1024 | 最多选取 512 个全局条目，加上局部窗口 |
| HCA | 4096 ÷ 128 = 32 | 全局压缩条目，加上局部窗口 |

**CSA2 进一步让部分层共享全局 KV 和索引结果。** V4.1 将层分成三种静态模式，按需要保留不同程度的独立计算；共享的是全局状态和选择结果，各层仍计算自己的 Query、局部 SWA KV 与注意力输出。[V4.1 报告 §2.3.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)、[官方 Attention 实现](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)

| 模式 | 全局主 KV 与索引器 K | Top-K 选择 |
| --- | --- | --- |
| Full | 当前层生成 | 当前层重新计算 |
| Reindex | 复用前面层的状态 | 用当前层索引查询重新选择 |
| Reuse | 复用前面层的状态 | 复用已有选择 |

**层级索引继续压缩重复搜索的范围。** 在 V4.1 decoder 中，首个 Full 层建立候选池，后续 Reindex 层在池内重新选择。首层仍扫描完整可见历史，后续层的索引开销才受到候选池大小的约束；最终读取的 Top-K 与候选池也要区分。[V4.1 报告 §2.3.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

#### 3.3.3 缓存分层与 SWA 状态恢复

**常用缓存放在显存，暂时不用的历史可以移到主机内存或磁盘。** 正在计算的状态需要快速访问，暂时不用的历史前缀可以保存在主机内存或 SSD。V4 已经设计了磁盘 KV 与前缀复用；V4.1 进一步区分长期保留的全局 KV 和短期活跃的局部 SWA 状态。[V4 报告 §3.5](https://arxiv.org/html/2606.19348v1)、[V4.1 报告 §3.2.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**需要时重算一小段，就能少保存一部分缓存。** 例如 Agent 等待工具返回时，历史资料对应的全局 KV 仍可复用，但局部状态可能已经过期。V4.1 的 encoder 回放缓存前缀末尾的一个窗口，补出 SWA 状态，再处理新增输入；已命中的全局 KV 保持复用，不在这段回放中重新覆盖。

**只重算最近一段，恢复的状态会有误差。** 多层 SWA 的依赖范围会向历史扩展，只回放最近窗口不能精确还原完整前向。报告对这种近似做了质量评估，并在 decoder 回放中加入后训练适配；长距离依赖、缓存命中边界和连续恢复仍是需要检查的场景。[V4.1 报告 §3.2.2、§6](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.4 输入与输出阶段的推理加速

**处理输入和生成输出，需要分别寻找加速空间。** Prefill 要消化一批已知 token，Decode 要不断产生新 token；前者可以改变输入的计算路径，后者可以减少大模型串行执行的轮数。

#### 3.4.1 CED：减少输入阶段的计算

**CED 改变了 decoder 全局 KV 的来源。** V4.1 将 40 层分成 20 层 causal encoder 和 20 层 decoder，decoder 的全局 KV 直接由 encoder 最终隐藏状态投影得到。于是，大部分已知输入完成 encoder 计算后，就能为后续生成提供所需的全局状态。[V4.1 报告 §2.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**局部状态通过有限回放补齐。** decoder 的 SWA KV 仍由各层自己的隐藏状态生成，因此 Prefill 还会让提示词末尾一个窗口经过 decoder，恢复局部状态。结合上一节的近似回放，长输入可以省去大量 decoder 计算；新生成的 token 仍依次经过 encoder 和 decoder。[V4.1 报告 §3.2.2](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**输入越长，减少输入计算的价值越明显。** 官方给出的激活规模是 Prefill 每 token 约 8B、Decode 约 16B。分析大量资料、读取长工具结果时，这种不对称设计有价值；实际总耗时还取决于输入输出比例、缓存命中和系统执行，不能由激活量直接推出端到端加速倍数。[V4.1 模型说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

#### 3.4.2 从 MTP 到 DSpark：草稿生成与验证调度

**投机解码把候选生成与大模型验证分开。** 小模块先提出一段草稿，目标模型在一次前向中计算这些已知候选位置的分布，验证连续接受的前缀；遇到拒绝后校正当前位置并舍弃后缀。若能一次推进多个 token，就能减少逐步生成的串行轮数，收益同时受草稿耗时、验证耗时和推进长度影响。[DSpark §2](https://arxiv.org/html/2607.05147v1)

| 路线 | 草稿侧的关键设计 | 需要处理的问题 |
| --- | --- | --- |
| MTP | 用多 token 预测模块提供后续候选 | 草稿长度、质量与额外计算的平衡 |
| DFlash | 利用目标模型特征并行生成一组候选 | 各位置采样后的衔接关系 |
| DSpark | 并行主体加轻量顺序修正，并按置信度调度验证 | 接受收益与系统负载的协调 |

**DFlash 把主要草稿计算放到一次并行前向中。** 它利用目标模型中间特征作为上下文，为一组候选位置产生预测，从而避免每个草稿 token 都运行一遍完整的草稿网络。[DFlash 论文](https://arxiv.org/html/2602.06036v1)

**DSpark 同时处理候选衔接和验证浪费。** Markov head 让后续候选参考已经采样的前一个 token，缓解纯并行采样中的不一致；置信度头与调度器则结合接受概率、硬件吞吐曲线，裁掉收益偏低的后缀。这样可以少占用一些原本可能被其他请求使用的验证计算。[DSpark §3](https://arxiv.org/html/2607.05147v1)

**接受率决定加速空间，验证规则决定输出分布。** 按论文规定的拒绝采样与因果调度规则，可以保持目标模型的采样分布；低接受率请求仍会付出草稿的前期计算成本。草稿更长或接受率更高，都需要结合完整一轮的耗时来判断收益。[DSpark §3.2、§5.4](https://arxiv.org/html/2607.05147v1)

**MTP 与 DSpark 的训练阶段需要按版本区分。** V4 预训练保留 MTP，服务中使用 DSpark；V4.1 骨干预训练取消 MTP，之后冻结骨干单独训练 DSpark，再在后训练中持续适配，DSpark 目标的梯度不传入骨干。服务加速也能用于 RL 和 OPD 的 rollout 生成。[V4 报告 §2.1](https://arxiv.org/html/2606.19348v1#S2.SS1)、[V4.1 报告 §2.4.3](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.5 算法与系统的协同落地

**少算、少存之后，还要减少硬件执行时的等待。** 中间结果反复读写、算子频繁启动、多张卡互相等待，都可能拖慢速度。下面先看算子融合如何减少数据搬运，再看通信与负载均衡如何让多张卡一起忙起来。

#### 3.5.1 mHC、算子融合与访存优化

**算子融合把相邻工序合在一起，减少中间结果的反复搬运。** 可以把它理解成一道工序完成后直接交给下一道工序，减少反复搬回仓库的过程。DeepGEMM 等内核库将这些实现沉淀下来，但不同形状、批量和硬件上的收益仍需实际测量。[DeepGEMM 官方仓库](https://github.com/deepseek-ai/DeepGEMM)

**mHC 扩展了层间信息传递，也增加了实现负担。** 它维护多条残差流，将混合矩阵约束为非负、行列和为 1，以控制深层传播中的信号放大与衰减。更宽的残差带来额外读写，因此需要融合算子、重算和通信重叠来控制开销；不能把引入 mHC 本身直接记作一次推理降本。[mHC §3–4](https://arxiv.org/html/2512.24880v1)

**Single-Pass mHC 调整依赖关系，为融合创造条件。** V4.1 将输入混合所用的系数错开一层，使残差更新、输入混合和系数预测能够在同次遍历中完成；部署时由 Mega-mHC 融合执行，并结合归一化与精度转换。这里省下的是重复读取和写回中间状态的开销。[V4.1 报告 §2.4.1](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

#### 3.5.2 通信、负载均衡与服务吞吐

**专家分布在多张卡上，需要把数据送到对应的专家，并避免忙闲不均。** 专家分布在不同设备上，token 要先分发，再聚合结果；如果少数专家过热，其余设备就可能等待。路由均衡与高效通信，决定了低激活计算能否真正带来吞吐收益。[辅助损失自由负载均衡论文](https://arxiv.org/abs/2408.15664)、[DeepEP 官方仓库](https://github.com/deepseek-ai/DeepEP)

**一边传数据、一边做计算，可以减少多卡等待。** V3 的 DualPipe 训练流水线已经重视这种重叠；V4 在专家并行中进一步把分发、两段线性计算和聚合组织成细粒度流水，让部分数据传输与其他专家的计算同时推进。网络带宽和负载分布仍会影响可隐藏的等待时间。[V3 报告 §3.2](https://arxiv.org/html/2412.19437v2)、[V4 报告 §3.1](https://arxiv.org/html/2606.19348v1)

**既要看总共能处理多少请求，也要看每个用户等多久。** 增大批量可能提高设备利用率，也可能增加排队；投机验证占用更多位置，也可能挤压其他请求。因此，评估时应同时观察总吞吐、首 token 等待和生成速度，并结合长短请求、缓存命中与并发量进行测试。只看其中一项，很容易把成本转移误认成成本消失。

## 4. 执行成效、经验与展望

### 4.1 效率优化的执行成效与方法启发

**比较优化效果，先看各项结果测的是什么、和谁比。** 下面选取几项直接相关的报告结果；它们来自不同版本、基线和工作负载，不能把倍数直接相乘。

| 报告结果 | 比较范围 | 能说明什么 |
| --- | --- | --- |
| V4.1 全局 KV 为 890 字节/token，约为 V4 Flash 的 1/4 | 同序列长度的全局 KV 存储 | 全局缓存压缩更充分，未涵盖全部显存组成 |
| V4.1 持久 KV 约为 V4 Flash 的 1/8 | 相同工作负载下的持久缓存 | 全局压缩叠加局部状态管理减少存储负担 |
| DSpark 使 V4 Flash 单用户生成速度提高 60%–85% | 论文生产测试中，相同系统吞吐下对比 MTP-1 | 生成调度可以同时照顾交互速度与服务容量 |
| Agents’ Last Exam 得分从 V4 Flash 的 25.2% 到 V4.1 的 31.8% | V4.1 报告列出的各模型 Max 设定 | 整体版本的任务能力有所改善，不能归因于单项缓存优化 |

上述结果分别来自 [V4.1 模型说明与报告](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)和 [DSpark §5.4](https://arxiv.org/html/2607.05147v1)。它们是作者报告的结果，本文未重新运行这些生产实验。

**最值得借鉴的是把战略目标落实为可检验的技术问题。** 效率优先之后，需要继续追问：主要开销在哪里，准备改变哪个环节，能省下什么，又会引入什么代价。架构选择、训练适配和系统实现围绕同一个目标协作，才能避免各自优化局部指标。

**最终还要看成功完成任务的成本。** 对资料研究、业务分析等工作流，模型费用之外还有工具、重试和人工接管成本；能力提升若减少了失败，价格更高的模型也可能更合适。评估可以从同一组任务和成功标准出发，再比较总支出、完成时间与稳定性。

### 4.2 效率路线的竞争边界与后续展望

**压缩和复用的边界，会在长任务中被放大。** 稀疏选择可能漏掉关键位置，近似回放可能改变恢复后的状态，低精度也有敏感输入。V4.1 报告将长上下文稀疏检索和缓存恢复边界列为后续重点；实际使用也应关注跨段整合、少见信息检索和多次恢复后的表现。[V4.1 报告 §6](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**能否持续领先，要看下一轮成本问题出现时还能怎样优化。** 随着上下文、工具调用和并发规模继续增长，节省下来的资源可能很快被新的需求消耗。值得观察的是，DeepSeek 能否继续把成本优势转化为稳定服务和真实采用，并在需要更高可靠性的任务中保持足够的能力。

## 参考文献/视频

[DeepSeek-R1之前论文简介视频](http://bilibili.com/video/BV1xuK5eREJi/)

[游凯超：模型算法Co-Design、DeepSeek的Infra](https://www.bilibili.com/video/BV18Qg96YE1W/?spm_id_from=333.337.search-card.all.click)

[DSpark](https://arxiv.org/abs/2607.05147)

[DFlash](https://arxiv.org/abs/2602.06036)

[Engram 原论文](https://arxiv.org/abs/2601.07372)

[mHC 原论文](https://arxiv.org/abs/2512.24880)

[第三、第四章的来源与核对记录](technical-sources.md)
