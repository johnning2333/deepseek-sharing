# DeepSeek V4 Flash - 读懂DeepSeek的战略性放弃

> 🥷 **个人暴论：DeepSeek-V4-Flash-0731 是2026年对大模型竞争格局影响最大的模型**

## 1. DeepSeek 的战略选择与竞争格局

### 1.1 Flash 模型带来的性价比竞争

最近常被提起的“DeepSeek 斩杀线”，把大模型竞争中的成本问题摆到了台前：相近的能力，完成同样任务的成本可以差多少。先把时间拉回到 2026 年 7 月 31 日，看看 DeepSeek-V4-Flash-0731 正式发布时的竞争格局。

![2026 年 7 月 31 日 Artificial Analysis 同期评测：上半图为能力排名，下半图为能力与任务成本；DeepSeek V4 Flash 0731 与 Luna max 均位于当时的帕累托前沿。](article-assets/04-aa-0731-official.jpg)

*图源：Artificial Analysis 2026 年 7 月 31 日评测 [\[1\]](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)，采用当时的 Intelligence Index v4.1 和 API 价格。*

**图里的 Luna max 已采用降价 80% 后的价格。** 按 OpenAI 官方公告的日期，就在 DeepSeek-V4-Flash-0731 正式发布的前一天——**2026 年 7 月 30 日**——OpenAI 一次性把 GPT-5.6 Luna 的 API 价格降低了 **80%**：每百万 token 的输入价格从 1 美元降到 0.20 美元，输出价格从 6 美元降到 1.20 美元。这次大降价把 Luna 的成本位置明显向左推，让它以更低的价格加入了这条性价比战线。 [\[2\]](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)

**0731 的任务成本仍比降价后的 Luna max 低约 60%。** AA 同期评测中，两者的能力指数只差 1 分：Luna max 为 51，0731 为 50。即使面对大幅降价后的 Luna，DeepSeek 仍在相近的能力水平上留出了明显的成本空间。 [\[1\]](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)

再把时间推到 9 月 11 日，GLM-5.3-Flash 等后续模型已经改变了左上角的竞争格局。

![2026 年 9 月 11 日 Artificial Analysis 能力—任务成本图：展示从 646 个模型中选出的 26 个模型，GLM-5.3-Flash 位于左上角绿色区间的帕累托前沿。](article-assets/01-intelligence-cost.png)

*截图时间：2026 年 9 月 11 日。两图采用各自时点的评测与价格口径，期间 AA 指数从 v4.1 更新到 v4.3，分数变化不能直接解释为模型能力的升降。 [\[3\]](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3)*

截至这张截图，GLM-5.3-Flash 已经站上了绿色区间的帕累托前沿。这片区域的领先者会变化，0731 的意义可以理解为把“相近能力下大幅降低成本”这条竞争路线推到了台前。

这与 Anthropic 围绕 Coding 形成竞争焦点有相似之处：DeepSeek 把效率与成本摆到了更醒目的位置。对应到公司的战略选择，就能看到两条战线：一条是右上角的高价区，争取领先智能带来的溢价；另一条是左上角的性价比区，紧跟前沿能力，把效率做上去，押注以较低的短期溢价换取更长期的应用生态位。

用一个不完全贴切的比喻来理解这种分野，就有点像苹果与安卓对长期生态位的争夺。

![图片以手机战争为喻，对比苹果和安卓路线。苹果路线强调单台赚得多，领先体验换取高溢价；安卓路线追求更多用户与开发者，追近体验降低门槛。两者均争夺长期生态位。图中苹果手机旁有“苹果路线”“单台赚得多”“领先体验，换取高溢价”字样，安卓手机旁有“安卓路线”“更多用户与开发者”“追近体验，降低门槛”字样，直观呈现两种路线的差异。](article-assets/02-apple-android.png)

一个手机战争的例子

**左上角的低成本普及，更可能改变竞争格局。** 过去几年，模型能力反复经历“领先—追赶—追平”。如果这一趋势延续，今天令人惊艳的能力，也可能在随后 6—12 个月里被更便宜的模型追近。随着算力投入、训练数据和反馈质量不断改善，右上角继续抬高能力上限；而谁能更早把足够强的能力做到足够便宜，谁就更可能改变哪些应用值得做、能够服务多少用户，以及开发者把谁当作默认选择。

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

从老板、产品和 R&D 三个视角看，共同得出“效率优先”的选择。

### 2.1 老板视角：资源、商业竞争与人才组织

**资金与算力需要兼顾训练、迭代和线上服务。** 面对资源更充足的国际大厂，DeepSeek 更需要算清有限资源的投入顺序。资金和算力既要支撑基础模型训练，也要支撑后训练实验、持续迭代和线上推理，不能只算“训出一个模型”的账。让同样的预算做更多实验、服务更多请求，比单纯追求投入规模更有战略价值。

**高价值客户的信任，是后来者需要跨过的门槛。** OpenAI 和 Anthropic 已经优先占据了一批高价值、低容错用户的心智，Coding、金融、医疗和专业研究都属于值得观察的场景。这些用户一次出错的损失，可能远高于模型调用费用，因此更愿意为自己信任的能力支付溢价。即使后来者在部分评测中追近，甚至价格明显更低，也未必能让他们立即迁移。这种先发位置既带来高支付意愿的需求，也让领先厂商更有机会接触复杂的真实任务与专业反馈。从更广泛的开发者与应用市场切入，则有机会用成本优势争取新的客户。

**组织带宽有限，需要对产品线作出取舍。** 基础模型、多模态、消费产品、企业服务和开发者平台，需要不同的人才与执行体系，不能只靠增加资金就同时做好。真正稀缺的还包括关键人才的精力、管理者的注意力和跨团队协同能力。把有限人力集中在能够反复复用的模型与系统能力上，让开发者和合作伙伴承接更多应用，是一种深思熟虑后的取舍。

![组织聚焦配图：去别的地方玩，不要耽误 AGI 训练。](article-assets/28-agi-focus.png)

### 2.2 产品视角：让足够好的能力大规模可用

**大量日常需求，已经跨过模型能力“够用”的门槛。** 对普通用户的问答、写作、翻译和资料整理，当前模型已能满足其中相当一部分需求。能力达到要求后，回答是否及时、服务是否稳定、使用是否方便，会更直接地影响体验。降低单次服务的资源消耗，也让有限算力有机会承接更多用户和更高的使用频次。

**开发者需要把“做得出来”变成“长期跑得起”。** 当模型已能完成目标任务，开发者还要考虑接入是否方便、调用是否稳定，以及每增加一个用户要付出多少成本。Agent 的多轮推理、工具调用和重试会不断累加账单与等待时间。推理更便宜、更快，才能让更多应用从演示走向持续运行，也更有机会成为开发者的默认选择。

### 2.3 R&D 视角：为下一代模型扩大探索空间

**优化推理，也是在解决 RL 的关键卡点：rollout。** 大模型的强化学习需要先生成回答或与环境交互，得到一批轨迹（rollout），再根据奖励更新参数。长推理、多轮工具调用和同题多次采样，都会放大这笔生成开销；少数特别长的轨迹还会拖慢整批训练。V4.1 报告明确将 rollout 的长尾问题列为训练效率的主要瓶颈。 [\[12，§5.2\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**要大规模探索有效的 RL 训练范式，优化推理是绕不过去的门槛。** 推理更快、更省，同样的预算才有空间覆盖更多任务、尝试更长的交互，并反复比较不同的奖励与训练方案。V4.1 的 DSpark 就同时用于在线服务和 RL 采样加速。效率投入因此有两份回报：降低当下的服务成本，也扩大下一轮模型训练的探索空间。 [\[12，§2.4.3\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**效率能力的持续积累，会成为下一代研发的起点。** 从 MoE、MLA 到低精度、缓存压缩与生成加速，DeepSeek 长期围绕计算和存储开销做改进。这些积累既支撑当前版本的性价比，也让后续研发可以在已有基础上扩大实验规模。沿着历代工作，可以看到这条路线的延续：

| 模型 | 论文完整名称 | 论文日期 |
| --- | --- | --- |
| DeepSeek LLM | DeepSeek LLM: Scaling Open-Source Language Models with Longtermism [\[4\]](https://arxiv.org/abs/2401.02954) | 2024/1/5 |
| DeepSeekMoE | DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models [\[5\]](https://arxiv.org/abs/2401.06066) | 2024/1/11 |
| DeepSeek-V2 | DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model [\[6\]](https://arxiv.org/abs/2405.04434) | 2024/5/7 |
| DeepSeek-V3 | DeepSeek-V3 Technical Report [\[7\]](https://arxiv.org/abs/2412.19437) | 2024/12/27 |
| DeepSeek-R1／R1-Zero | DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning [\[8\]](https://arxiv.org/abs/2501.12948) | 2025/1/22 |
| DeepSeek-V3.2-Exp | DeepSeek-V3.2-Exp: Boosting Long-Context Efficiency with DeepSeek Sparse Attention [\[9\]](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf) | 2025-09-29* |
| DeepSeek-V3.2／Speciale | DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models [\[10\]](https://arxiv.org/abs/2512.02556) | 2025/12/2 |
| DeepSeek-V4 | DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence [\[11\]](https://arxiv.org/abs/2606.19348) | 2026/4/26 |
| DeepSeek-V4.1-Flash | DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf) | 2026-09-10* |

![老板、产品与 R&D 三个视角：有限资源、规模化使用与 rollout 成本，共同指向提升推理效率。](article-assets/27-efficiency-three-perspectives.png)

*三个视角汇到同一方向：提升推理效率，让有限资源同时支撑商业规模、产品体验和研发探索。*

## 3. 从效率战略到技术执行

**效率战略需要拆成具体的优化目标，再落实到技术选择与工程执行。** 沿着第二章的分析，接下来可以从降低训练成本、支撑更长上下文、提高生成速度等目标出发，逐一找到计算、缓存和通信中的主要瓶颈，再看 DeepSeek 如何选择优化环节，将架构设计、训练方法与服务系统配合起来，最终把局部改进转化为整体效率。

### 3.1 效率优化的方向与重点变化

**效率优化可以从四处入手：少算、少存、少搬数据、少等通信。** 先看模型训练和推理中有哪些开销，再看 DeepSeek 在不同时期把力气花在哪里。

| 优化方向 | 主要开销 | 希望达到的效果 | DeepSeek 对应动作与时间 |
| --- | --- | --- | --- |
| 少算：减少计算 | 激活参数、Attention、草稿生成与验证 | 完成同样任务，需要的运算更少 | **2024-01-11**：DeepSeekMoE [\[5\]](https://arxiv.org/abs/2401.06066)，细分专家、设置共享专家，提高稀疏计算效率。<br>**2024-02-05**：GRPO [\[13\]](https://arxiv.org/abs/2402.03300)，省去独立 Critic 的训练和计算。<br>**2025-09-29***：DSA（V3.2-Exp） [\[9\]](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf)，只对选中的历史位置做主注意力计算。<br>**2026-07-06**：DSpark [\[14\]](https://arxiv.org/abs/2607.05147)，用草稿与验证减少大模型串行生成轮数。<br>**2026-09-10***：CED（V4.1） [\[15\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)，减少长输入经过 decoder 的计算。 |
| 少存：节省存储 | 权重、KV Cache、临时缓冲 | 同样的显存能容纳更长上下文、更多请求 | **2024-05-07**：MLA（V2） [\[6\]](https://arxiv.org/abs/2405.04434)，把 KV 压缩成潜在向量。<br>**2024-12-27**：FP8 混合精度（V3） [\[7\]](https://arxiv.org/abs/2412.19437)，降低部分训练状态的存储开销。<br>**2026-04-26**：CSA/HCA、FP4 专家权重（V4） [\[11\]](https://arxiv.org/abs/2606.19348)，压缩历史条目和权重体积。<br>**2026-09-10***：CSA2、FP4 KV、SWA 状态恢复（V4.1） [\[15\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)，跨层共用缓存，并减少长期保存的局部状态。 |
| 少搬数据：减少访存 | 权重、缓存和中间结果的读写 | 减少读写量，让计算单元少等数据 | **2024-05-07**：MLA（V2） [\[6\]](https://arxiv.org/abs/2405.04434)，缩小每次读取的 KV 数据。<br>**2025-09-29***：DSA（V3.2-Exp） [\[9\]](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf)，减少主注意力读取的历史位置。<br>**2026-04-26**：FP4 专家权重（V4） [\[11\]](https://arxiv.org/abs/2606.19348)，减少权重加载量。<br>**2026-09-10***：Single-Pass／Mega-mHC（V4.1） [\[15\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)，融合相邻计算，减少中间结果的重复读写。 |
| 少等通信：优化多卡协作 | 专家分发、结果聚合、设备间传输 | 减少传输等待，让通信与计算同时进行 | **2024-08-28**：无辅助损失负载均衡 [\[16\]](https://arxiv.org/abs/2408.15664)，改善专家负载分布，减少忙闲不均。<br>**2024-12-27**：DualPipe（V3） [\[7\]](https://arxiv.org/abs/2412.19437)，在训练中重叠计算与通信。<br>**2026-04-26**：细粒度专家并行流水（V4） [\[11\]](https://arxiv.org/abs/2606.19348)，让专家分发、计算和结果聚合交错执行。 |

日期说明：采用论文首次提交日期；带星号的条目采用官方模型发布日期 [\[17\]](https://api-docs.deepseek.com/updates/)，不代表内部研发起点。同一动作可能改善多类开销，表中按主要作用列举。

从表中可以看到，**V4 前后，优化重心逐渐从训练转向推理。** 一个主要动因是 Agent 应用带来了更长的上下文和大幅增加的 token 消耗，让缓存容量、调用成本和生成速度的优化收益更加显著。

**V4 之前，重点是用更少的资源训练出更强的模型。** 这也符合R1之前最广为人知的宣传“500多万美元训出SOTA模型”。因此GRPO 省去独立的 Critic 模型，MoE 通过专家分工减少每次计算用到的参数，FP8 与并行训练降低训练开销；MLA 也已开始压缩推理缓存。 [\[7，§2、§3、§5.2\]](https://arxiv.org/abs/2412.19437)

**V4 及之后，更侧重降低长上下文和多轮推理的开销。** 通过上下文压缩、跨层缓存共享、减少输入计算，以及优化草稿生成与验证，支撑 Agent 持续运行。 [\[11，§1–3\]](https://arxiv.org/abs/2606.19348) [\[15\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

当然也还有一些主线是一直在优化的，例如**缓存压缩和低精度始终在持续推进。** 从 MLA 到后续缓存压缩，从 FP16/BF16、FP8 到部分环节使用 FP4，这些积累也支撑了新的推理优化。下面具体看各项设计如何省下开销。

### 3.2 参数效率与低精度计算

**扩大模型容量时，先把“有多少参数”和“每次用多少参数”分开。** MoE 让计算按需发生，Engram 让部分记忆按需读取；低精度再压缩这些参数和状态占用的空间。

#### 3.2.1 Flash 的 MoE 改动与 Engram 记忆扩展

**V4 Flash 降低激活规模，V4.1 Flash 再扩大稀疏容量并加入记忆。** 细粒度专家、共享专家和无辅助损失负载均衡都已有基础，这里直接比较新变化。以下以完整尺寸的 V3/R1 主干为参照，R1 的蒸馏模型不在比较范围内。 [\[7，§4.2\]](https://arxiv.org/abs/2412.19437) [\[8\]](https://arxiv.org/abs/2501.12948)

![V4 报告 Figure 2，第 6 页](article-assets/08-v4-architecture.png)

*来源：V4 报告 Figure 2，第 6 页 [\[11\]](https://arxiv.org/abs/2606.19348)。展示 MoE 与注意力在主干中的位置；这是 V4 系列架构图，V4.1 的改动见下表。*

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

*配置依据：V3 §4.2 [\[7\]](https://arxiv.org/abs/2412.19437)、V4 §2.1、§4.2.1 [\[11\]](https://arxiv.org/abs/2606.19348)。V4 Flash 0731 沿用该架构；V4.1 Flash 依据报告 §4.2.1 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)、发布配置 [\[18\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)及Gate/MoE 参考实现 [\[19\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)。表中 V4.1 参数按报告的主干、Engram 分项口径列示。*

- **MoE 结构逐渐统一，浅层的特殊处理逐步减少。** V3 前几层保留 Dense，V4 Flash 将它们换成 Hash MoE，先把稀疏计算扩展到所有层；到 V4.1 Flash，公开实现中的浅层也使用学习路由。沿着这三代看，模型逐渐从“部分层采用 MoE”走向更统一的专家结构。 [\[11，§2.1\]](https://arxiv.org/abs/2606.19348) [\[19\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)

- **放宽专家选择限制，用负载均衡和系统优化承接执行成本。** V3 为控制通信，将每个 token 的目标节点限制在最多 4 个；V4 Flash 放开这一上限，并重新设计专家并行，让计算与通信更充分地重叠。V4.1 Flash 又把负载修正细化到图像、文本各自的专家使用情况，避免总负载均衡掩盖某一模态的热点。这里体现出的工作方向是：给路由更多选择空间，再通过更细的均衡与系统调度承担执行成本。节点上限有明确的通信动机；浅层 Dense、Hash 路由的变化，则不宜全部归因于负载均衡。 [\[7，§4.2\]](https://arxiv.org/abs/2412.19437) [\[12，§2.1.1\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **扩大模型容量，同时控制每次调用的计算量。** V4 Flash 先缩小主干和激活规模，降低每步计算；V4.1 Flash 则在保持每步选中专家数不变的情况下，扩大专家池，并增加 Engram 记忆。重点从缩小一次计算，推进到用有限计算调用更大的容量。专家本身也在变宽，因此这里追求的是容量与计算之间更好的比例，并不意味着每次迭代的单步计算量都下降。

  **Engram 将这条思路从“按需算”推进到“按需读”。** MoE 选中专家后仍要执行 FFN，Engram 则根据近期 token 组合查出训练得到的向量，再由当前隐藏状态决定吸收多少信息。地址可以提前确定，读取便能与主干计算重叠，让一部分常见局部模式通过查表提供。V4.1 Flash 增加这块容量时，还移除了收益不足以抵偿实现成本的短卷积。它的取舍与前面的路由优化一致：保留有价值的能力，把反复发生的计算和数据搬运尽量压低。 [\[20，§2\]](https://arxiv.org/html/2601.07372v1) [\[12，§2.4.2\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![Engram 原论文架构图：N-gram 哈希查表、上下文门控及主干集成。](article-assets/05-engram-architecture.png)

  *图源：Engram 原论文 Figure 1，第 3 页 [\[20\]](https://arxiv.org/html/2601.07372v1)。图中 Conv 为原始设计，V4.1 Flash 已移除该短卷积。*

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

V4.1 Flash 的发布配置 [\[18\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)确认路由专家仍使用 FP4；报告 §2.4.2、§2.4.4 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)区分 Engram、主 KV 与局部 SWA 的精度。下面先解释 V4 Flash 的专家 QAT，再看 V4.1 Flash 新增的缓存量化。

- **量化感知训练让模型提前适应部署误差。** 以 V4 专家权重为例，训练时从 FP32 主权重量化到 FP4，再反量化到 FP8 参与前向计算，梯度通过直通估计更新主权重；推理与 rollout 则直接使用量化权重。这样，训练过程能接触量化误差，而优化器仍保留稳定的更新精度。 [\[7，§3.3\]](https://arxiv.org/abs/2412.19437) [\[11，§5.2.1\]](https://arxiv.org/abs/2606.19348)

  ```text
  FP32 主权重 → 量化成 FP4 → 反量化成 FP8 → 前向计算与损失
       ↑                                         │
       └──── 优化器更新 ← 直通估计传递梯度 ────────┘
  ```

  这里的量化包含离散舍入，不能直接用普通导数穿过去。直通估计为反向传播提供近似梯度，让主权重继续更新；前向则始终看到量化后的误差。这个过程与训练结束后才压缩权重不同，模型可以在训练中调整到更适合低精度的位置。

- **V4.1 把 FP4 扩展到主 KV，重点是长上下文的存储量。** 主缓存采用 E2M1 数值，每 16 个通道共享一个 E4M3 缩放因子；先完成 RoPE，再量化缓存，读取后反量化参与注意力。仅按这组数值和缩放计算，16 个值占 `16×4+8=72 bit`，平均每值 4.5 bit，说明实际体积还要计算缩放开销。局部 SWA 对误差更敏感，继续保留 FP8。 [\[12，§2.4.4\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **位宽减半不等于服务速度翻倍。** 缩放信息、反量化、内核支持和当前瓶颈都会影响收益；V4.1 主 KV 的 FP4 设计主要节省存储，SWA KV 则继续使用 FP8。 [\[12，§2.4.4\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.3 Attention 与 KV Cache 优化

模型生成新 token 时，会用 Query（查询）与历史 Key（键）计算相关性，再加权汇总 Value（值）。KV Cache 保存历史 token 的 Key 和 Value，避免每一步重新计算。上下文越长，这份缓存占用的显存、以及每步读取和计算的开销就越大。下面按 MLA → DSA → CSA/HCA → CSA2 的顺序，看这些问题怎样逐步被解决。

下面以“模型已读入一段 4096 token 的资料，现在生成下一个 token”为统一例子。各位置保存的是模型向量，不是文字摘要；我们分别追踪保存什么、读取什么、怎样形成输出。

![DeepSeek Attention 演进：MLA 缩小每条记录，DSA 减少每次读取，CSA/HCA 合并历史，CSA2 减少跨层重复。](article-assets/06-attention-evolution.png)

*Attention 演进示意：每代要解决的问题与主要做法。CSA2 的三层排列用于说明模式，非实际层序；候选池筛选用于 decoder 后续索引层，压缩率为 1 的主 KV 也可跨层共享。*

#### 3.3.1 MLA 与 DSA：提高 KV 读取与注意力计算效率

**本节回顾 V2—V3.2 的历史方案；V4 Flash 与 V4.1 Flash 已采用新的注意力架构。** V4 的 CSA/HCA、V4.1 的 CSA2 使用 MQA（Multi-Query Attention，多查询注意力）式的核心计算：多个 Query 头共享同一组 KV，且记录同时承担 Key 和 Value。旧版 MLA 的 KV 上投影与矩阵吸收路径不再沿用

- **MLA：压缩每条 KV，减少生成时的数据搬运。** MLA（Multi-head Latent Attention，多头潜在注意力）从 V2 开始使用，延续到 V3/R1/V3.2。

  ![V2 报告 Figure 3，第 7 页](article-assets/11-mla.png)

  *来源：V2 报告 Figure 3，第 7 页 [\[6\]](https://arxiv.org/abs/2405.04434)。阴影标出推理时缓存的表示。*

  **背景**：生成新 token 时，各注意力头都需要访问历史 KV。记录越宽、历史越长，显存占用和读取量越大，GPU 就可能花更多时间等数据。

  **做法**：将各头的内容 K、V 共同表示为较小的潜在向量，位置分量单独保存。计算时利用 `qᵀ(W_K c) = (W_Kᵀq)ᵀc`，先变换当前 Query，再直接与缓存的压缩向量打分；Value 也先在压缩空间加权汇总，再投影输出。这就是矩阵吸收，避免每步先展开全部历史 KV。 [\[6，§2.1\]](https://arxiv.org/abs/2405.04434)

  **收益**：减少每个历史位置的 KV 存储与读取量，但仍需处理全部历史位置。

- **DSA：先用轻量索引器筛选，再对 Top-K 做主注意力。** DSA（DeepSeek Sparse Attention）在 V3.2 中引入，接着解决 MLA 尚未减少的历史访问范围。

  ![V3.2 报告 Figure 2，第 4 页](article-assets/12-dsa.png)

  *来源：V3.2 报告 Figure 2，第 4 页 [\[10\]](https://arxiv.org/abs/2512.02556)。绿色部分是索引器与 Top-K 选择，主注意力读取选中的 KV。*

  **背景**：即使每条 KV 已经压小，每次仍对长历史计算完整注意力，成本依然很高。

  **做法**：先用独立的索引 Query、Key 粗略打分，得到 Top-K 位置编号；再读取这些位置的主 KV，重新计算注意力权重并汇总输出。索引器负责“选哪里”，主注意力负责“从选中的内容得到什么”。索引器通过对齐主注意力分布训练，不是固定规则筛选。 [\[10，§2\]](https://arxiv.org/abs/2512.02556)

  **收益**：主注意力只处理选中的位置；全部历史缓存和索引扫描仍然保留。

- **统一算读取与计算收益：同样 4096-token 历史，单层主 KV 的逻辑读取量从 320 MiB → 4.5 MiB → 2.25 MiB。** 固定 V3 的头数和维度，统一采用 BF16（每值 2 字节）：展开的逐头 KV 为 `128×(128+64+128)=40960` 个数/位置，MLA 为 `512+64=576` 个数/位置；DSA 在相同表示上只选 2048 个位置。

  | 计算路径 | 本次处理的历史位置 | 主 KV 逻辑读取量 | 相对上一步 |
  | --- | ---: | ---: | --- |
  | 展开的逐头 KV 对照 | 4096 | 4096 × 40960 × 2 = 320 MiB | 起点 |
  | MLA | 4096 | 4096 × 576 × 2 = 4.5 MiB | 数据量缩小约 71.1 倍 |
  | MLA + DSA | 2048 | 2048 × 576 × 2 = 2.25 MiB | 主 KV 读取及逐位置计算再减半 |

  **MLA 主要减少搬运，DSA 进一步减少主注意力参与计算的位置。** 上表是同维度、同精度的逻辑对照；71.1 倍不能当作 FLOPs 加速，DSA 的索引打分与 Top-K 也没有算进主 KV 读取量。实际耗时还取决于 kernel、量化和其他计算，不能直接用这张表推出整模型速度。 [\[7，§2.1.1、§4.2\]](https://arxiv.org/abs/2412.19437)

#### 3.3.2 CSA/HCA 与 CSA2：提高 KV 存储效率

- **CSA/HCA：用较细的稀疏读取与较粗的全局读取，组成混合注意力。** CSA（Compressed Sparse Attention，压缩稀疏注意力）和 HCA（Heavily Compressed Attention，重度压缩注意力）共同用于 V4 Flash：前两层仅使用 SWA，后续层交替采用 CSA、HCA，并各自配合局部滑动窗口。

  ![V4 报告 Figure 3，第 9 页](article-assets/13-csa.png)

  *来源：V4 报告 Figure 3，第 9 页 [\[11\]](https://arxiv.org/abs/2606.19348)。CSA：压缩、索引选择与局部窗口共同参与。*

  ![V4 报告 Figure 4，第 11 页](article-assets/14-hca.png)

  *来源：V4 报告 Figure 4，第 11 页 [\[11\]](https://arxiv.org/abs/2606.19348)。HCA：重度压缩后全读；与上图 CSA 在不同层混合使用。*

  **背景**：DSA 减少了本次读取，却仍要保存大量历史。继续压缩可以降低存储成本，但压得越重，组内细节越难保留。V4 Flash 因而在不同层安排两种压缩粒度，兼顾信息保留与整体开销。

  **做法**：CSA 保留较细的历史记录，再从中选择 Top-K；HCA 将历史压得更粗，直接读取全部压缩记录。两者通过层间表示传递共同参与同一次模型计算，形成以下分工：

  | 混合架构中的路径 | 历史如何压缩 | 如何读取 |
  | --- | --- | --- |
  | CSA 层 | 学习逐通道聚合权重；覆盖 8 个位置、步长 4，窗口重叠 | 从压缩记录中选至多 512 条 |
  | HCA 层 | 每 128 个位置聚合一条，组间不重叠 | 对全部压缩记录打分并加权汇总 |
  | 两类层各自的局部 SWA | 保留最近 128 个位置的 KV | 直接处理近期细节 |

  两类全局路径都让压缩向量同时承担 Key 和 Value 的作用，由各 Query 头形成输出。这里的混合发生在不同层之间；一次请求会依次经过这些层。 [\[11，§2.3、§4.2.1\]](https://arxiv.org/abs/2606.19348)

  **收益**：通过不同层的压缩粒度分工，减少全局缓存和读取开销；局部窗口保留近期细节。整体收益按混合布局合计。

- **CSA2：用更轻的序列压缩保留历史，再通过跨层共享和分层索引降低开销。** CSA2（第二代压缩稀疏注意力）同时调整了历史压缩方式、缓存共享方式和 indexer 的工作路径。

  ![V4.1 报告 Figure 4，第 10 页](article-assets/15-csa2.png)

  *来源：V4.1 报告 Figure 4，第 10 页 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。绿色为当前层计算，黄色为复用状态，红色为复用选择。*

  **压缩比例变小，缓存改为跨层共享。** V4 Flash 的 CSA/HCA 分别按 4:1、128:1 缩短历史；V4.1 Flash 的 encoder CSA2 改为 **2:1**，每两个相邻位置聚合一条全局 KV，decoder 则为 **1:1**，每个位置保留一条。压缩器也去掉了 CSA 的窗口重叠和压缩内部的绝对位置嵌入。以 4096-token 历史为例，实际层序如下：

  | 位置（从第 1 层计数） | 序列压缩比例 | 每份全局 KV 的条目数 | 跨层共享方式 |
  | --- | --- | ---: | --- |
  | encoder 第 1–2 层 | 仅局部 SWA | 无全局 KV | 各层独立保存局部窗口 |
  | encoder 第 3–20 层 | 2:1 | 2048 | 每 6 层一组，Full + 5 层 Reuse，共 3 份全局 KV |
  | decoder 第 21–40 层 | 1:1 | 4096 | 20 层共用 1 份全局 KV，每 4 层更新一次选择 |

  decoder 的 1:1 指不合并序列位置，仍会做 KV 投影、量化和稀疏读取；结合 CED，它的全局 KV 来自 encoder 最终表示。这样既保留较细的历史，又通过减少独立缓存份数控制总量。 [\[12，§2.3、§4.2.1\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf) [\[18\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)

  **三种模式，把“共享内容”和“共享选择”分开。** Full 生成主 KV、索引 K 和 Top-K；Reindex 共用主 KV 与索引 K，用本层的索引 Query 重新选位置；Reuse 连 Top-K 也沿用，不再运行 indexer。decoder 第 21 层为 Full，第 25、29、33、37 层为 Reindex，其余为 Reuse。各层仍计算自己的主 Query、局部 SWA KV 和注意力输出，局部窗口保持 128 个位置。 [\[12，§2.3.1、§4.2.1\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  **Indexer 的索引 K，改为从主 KV 投影得到。** V4 CSA 从隐藏状态分别走主 KV 和索引 K 的压缩路径；CSA2 先形成主 KV，再投影出索引 K，共享主 KV 的层也共用对应的索引 K。它既减少独立压缩路径，也避免各层重复生成、保存索引状态。索引 K 用于筛选位置，主 KV 用于实际注意力，两者职责仍然不同。 [\[12，§2.3\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  ![V4.1 报告 Figure 5，第 11 页](article-assets/16-hierarchical-index.png)

  *来源：V4.1 报告 Figure 5，第 11 页 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。decoder 首个 Full 层建立共享候选池，后续 Reindex 层在池内各自选 Top-512。*

  **分层索引，让后续 indexer 少扫描历史。** decoder 首个 Full 层先对全部因果可见位置打分，选出自己要读的 Top-512；同时把位置按每 8 个一块分组，以块内最高分作为块分数，选出至多 2048 块，组成至多 **16384 个位置的候选池**。后续 Reindex 层只在这个池内重新打分、各选 Top-512，Reuse 层直接沿用最近的选择。候选池限定搜索范围，Top-512 才决定实际读取哪些全局 KV；这套候选限制也在后训练中适配。 [\[12，§2.3.2、§4.2.1\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  首个 Full 层仍需扫描完整历史，分层索引省下的是后续索引层的扫描量。在本节 4096-token 示例中，候选池可以覆盖全部历史；随着上下文超过候选池上限，这项节省才更明显。

  **收益**：较轻的压缩保留更细的历史，跨层共享减少缓存份数，索引复用与候选池减少重复筛选；再配合 FP4，共同降低长上下文的存储与读取开销。

![DeepSeek 历代模型每 token 全局 KV 缓存占用：V1 为389120字节，V3.2为48068字节，V4 Flash为3514字节，V4.1 Flash为890字节。](article-assets/07-kv-cache-evolution.png)

*图源：V4.1 Flash 技术报告 Figure 1(b)，第 1 页 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。统计每 token 的全局 KV 缓存字节数，不是模型总显存；不包含全部局部状态、权重和临时缓冲。*

- **统一算存储收益：同样 4096-token 历史，全局 KV 从约 187.77 MiB → 13.73 MiB → 3.48 MiB。** 用上图报告的每 token 字节数乘以 4096：

  | 模型 | 报告全局 KV（字节/token） | 4096-token 全局 KV | 相对上一行 |
  | --- | ---: | ---: | --- |
  | V3.2 | 48068 | 187.77 MiB | 对照起点 |
  | V4 Flash | 3514 | 13.73 MiB | 缩小约 13.7 倍，减少 92.7% |
  | V4.1 Flash | 890 | 3.48 MiB | 再缩小约 3.95 倍，减少 74.7% |

  这里按报告口径累计模型各层的全局 KV，与 3.3.1 的单层 BF16 教学例子不同。它包含架构、精度及模型规模共同变化，**说明实际版本的全局缓存更省，不能单独归因于 CSA 或共享**；权重、局部缓存和临时缓冲仍需另算。MiB 按 `2²⁰` 字节换算。


### 3.4 输出与输入阶段的推理加速

**输出侧争取一轮多生成，输入侧减少长提示的计算。** Decode 是逐步生成新 token；Prefill 是处理已经给定的输入。下面先沿 MTP、DFlash、DSpark 说明输出加速，再看 CED 如何降低输入开销。V4.1 Flash 将两条路径配合使用。

![推理加速演进：输出侧从MTP、DFlash到DSpark，输入侧由CED减少长提示计算。](article-assets/26-inference-evolution.png)

*推理加速思路示意：MTP、DFlash、DSpark 展示草稿生成与验证的改进；CED 优化输入处理，与 DSpark 配合使用。图中 decoder 仅回放窗口指 Prefill 阶段，新生成 token 仍经过完整主干。*

#### 3.4.1 从 MTP 到 DSpark：草稿生成与验证调度

投机解码先让小模块提出候选，再由目标模型集中验证。候选已经给定，所以目标模型可以一次计算多个位置的条件分布；接受时仍按顺序检查。例如草稿 `a、b、c、d` 中，前两个通过、第三个被拒绝，就修正第三个位置，并丢弃依赖错误前缀的 `d`。能一次推进多个 token，就能减少大模型串行运行的轮数。 [\[14，§2\]](https://arxiv.org/abs/2607.05147)

**投机解码要优化的是平均每个有效输出 token 的耗时。** DSpark 论文在 §2.1 的公式（1）中写为： [\[14，§2.1，公式（1）\]](https://arxiv.org/html/2607.05147v1)

$$
L = \frac{T_{\mathrm{draft}} + T_{\mathrm{verify}}}{\tau}
$$

其中，`T_draft` 是一轮草稿生成耗时，`T_verify` 是该轮目标模型的验证耗时，`τ` 是每轮平均实际产出的 token 数，包含接受的草稿前缀以及目标模型补出的一个 token。草稿长度和接受情况共同决定 `τ`，接受率的影响已经体现在分母里。

因此，下面几种方案都围绕三个方向展开：**草稿生成更快、每轮有效输出更多、验证开销更低。** 三者需要一起权衡，才能降低最终的平均 token 时延。

- **MTP：利用已有预测模块提供草稿，减少大模型逐步生成的轮数。** MTP（Multi-Token Prediction，多 token 预测）是 V3 已有的训练设计，V4 Flash 继续沿用。

  ![V3 报告 Figure 3，第 10 页](article-assets/20-mtp.png)

  *来源：V3 报告 Figure 3，第 10 页 [\[7\]](https://arxiv.org/abs/2412.19437)。作为演进起点；V4.1 骨干预训练不再采用 MTP。*

  **背景**：只训练“预测下一个 token”，每个位置提供的监督范围有限；推理时，大模型也要逐 token 反复运行。

  **做法**：在主模型表示之后接入小型预测模块，结合后续 token 的嵌入，学习预测更远的位置。训练时使用真实后续 token；用于投机解码时使用已生成的候选，再交回目标模型验证。 [\[7，§2.2\]](https://arxiv.org/abs/2412.19437)

  **收益**：增加训练信号，也提供可复用的草稿模块。但草稿仍有顺序依赖，预测得越远，额外计算和错误累积越需要控制。

- **DFlash：将较重的草稿计算并行化，缩短等待草稿的时间。** DFlash 是这里用于理解 DSpark 的并行草稿方案，不对应一个独立的 DeepSeek 发布代次。

  ![DFlash 论文 Figure 2，第 4 页](article-assets/21-dflash.png)

  *来源：DFlash 论文 Figure 2，第 4 页 [\[21\]](https://arxiv.org/pdf/2602.06036v1#page=4)。并行草稿网络使用目标模型特征。*

  **背景**：大模型虽然少运行了几轮，如果小模型仍逐 token 起草，草稿自身也会形成串行等待。

  **做法**：将目标模型的中间特征提供给草稿网络，一次前向同时预测多个候选位置。各位置主要依赖已知上下文，减少反复运行草稿网络的次数。 [\[21\]](https://arxiv.org/pdf/2602.06036v1#page=4)

  **收益**：草稿生成更容易并行，但候选之间缺少已采样前缀的约束。例如上下文允许“红色汽车”或“蓝色自行车”，各位置独立预测可能混出低概率组合；前面一个位置被拒绝，后缀也会随之作废。

- **DSpark：把并行草稿、顺序修正和验证调度作为一套方案。** 它在 V4 Flash 的服务中使用，并成为 V4.1 Flash 专门训练的草稿模块。

  ![DSpark 论文 Figure 1，第 5 页](article-assets/22-dspark.png)

  *来源：DSpark 论文 Figure 1，第 5 页 [\[14\]](https://arxiv.org/abs/2607.05147)。展示并行草稿、顺序修正、置信度调度和目标模型验证。*

  **背景**：并行草稿可能衔接不佳，而完整验证一个很长的草稿，又会把算力花在很难被接受的尾部。

  **做法**：较重的网络先并行生成基础预测，轻量的 Markov head 再根据前一个已采样 token 修正当前位置。这一步通过查出低维向量、投影成词表偏置实现，保留顺序依赖而不反复运行整个草稿网络。随后，置信度头估计各位置在前缀通过条件下的接受概率，调度器结合当前负载和引擎吞吐曲线，决定保留多长的前缀去验证。 [\[14，§3\]](https://arxiv.org/abs/2607.05147)

  **收益**：一方面提高草稿的有效推进长度，另一方面少验证低收益后缀。三个模块需要共同评估：接受率更高可能只是因为删掉了更多候选，是否更快还要看每轮真正推进多少、耗时多久。

  V4.1 Flash 使用 3 个草稿 Transformer 块，一次产生 5 个位置的基础预测。它取消骨干预训练中的 MTP，随后冻结骨干训练 DSpark，在后训练中继续适配；草稿目标的梯度不传回骨干。这让草稿模块跟随主模型更新，也可用于强化学习和蒸馏时的采样生成。 [\[12，§2.4.3\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **并排看三种方案，区分重计算、Token 依赖与验证调度的改动。** [打开 MTP-1／DFlash／DSpark 对比演示](speculative-drafters-comparison.html)，沿着同一组候选 token，查看哪些计算串行执行、哪些并行完成，以及 DSpark 如何修正和裁剪草稿。

#### 3.4.2 CED：减少输入阶段的计算

- **CED：让 encoder 提供全局 KV，减少长输入经过 decoder 的计算。** CED（Causal Encoder-Decoder，因果编码器—解码器）是 V4.1 Flash 的输入加速结构。

  ![V4.1 报告 Figure 3，第 7 页](article-assets/19-ced.png)

  *来源：V4.1 报告 Figure 3，第 7 页 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。左侧 causal encoder、右侧 decoder，展示 CED 与 CSA2、Engram 的组合。*

  **背景**：V4 Flash 仍需要让新输入经过完整主干，才能得到各层 KV。Agent 每轮追加资料和工具结果，缓存未命中的部分必须重新处理；输出已经加快后，这笔 Prefill 开销更加突出。

  **做法**：V4.1 将 40 层分成 20 层 causal encoder 和 20 层 decoder。需要生成新全局 KV 的 decoder 层直接对 encoder 最终表示投影，后续共享层沿用对应缓存。长输入因而主要经过 encoder，就能准备好后续生成需要的全局信息。这里的 encoder 仍只看当前位置及之前的信息。 [\[12，§2.2\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  **收益**：省去长输入在 decoder 中的大量计算。CED 改变全局 KV 的生成来源，CSA2 减少重复保存份数，两者共同作用；新输出 token 仍会经过完整的 40 层。

- **局部窗口回放是 CED 的配套步骤，用少量重算补齐 decoder 状态。** 全局 KV 可以来自 encoder，但各 decoder 层的局部 SWA KV 仍依赖自己的隐藏状态。

  **做法**：Prefill 额外让提示词末尾的短窗口经过 decoder，近似恢复局部状态，再开始生成。后训练也会适配这种有界回放路径。 [\[12，§3.2.2\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

  **收益**：用固定长度的窗口计算，替代大部分完整输入的 decoder 计算；输入越短，回放在总耗时中的占比越高。

- **统一算输入收益：长输入的主干处理量接近减半，输出计算保持完整。** 沿用 4096-token 输入、128-token 窗口，以同为 40 层但不采用 CED 的模型作示意基线。一个 token 经过一层记为一个 token-layer：

  | 路径 | 主干处理量 |
  | --- | ---: |
  | 40 层完整处理输入 | 40 × 4096 = 163840 token-layer |
  | CED：encoder 处理全部输入，decoder 回放末尾窗口 | 20 × 4096 + 20 × 128 = 84480 token-layer |
  | 相对减少 | 48.4%，处理量缩小约 1.94 倍 |

  这是隔离 CED 路径的计数示例，未计额外投影与不同层的计算差异，也不是直接与 43 层 V4 Flash 比速度。报告给出的 Prefill/Decode 激活规模约为 8B/16B，与输入、输出承担不同计算深度的设计一致；实际耗时还受缓存命中和硬件执行影响。 [\[15\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

讲完两条路径，再看各代怎样组合它们：

| 阶段 | V3/R1 基础 | V4 Flash | V4.1 Flash |
| --- | --- | --- | --- |
| 输出 Decode | V3 引入 MTP，可辅助投机解码 | 沿用 MTP 训练，服务使用 DSpark | 专门训练 DSpark，与主干后训练持续适配 |
| 输入 Prefill | 新输入经过完整主干 | 仍经过完整主干，CSA/HCA 降低注意力开销 | CED 主要计算 encoder，decoder 补局部窗口 |

*对照的是训练模块、服务模块与主干路径的组合；依据V3 §2.2 [\[7\]](https://arxiv.org/abs/2412.19437)、V4 §2.1 [\[11\]](https://arxiv.org/abs/2606.19348)及V4.1 §2.2–2.4.3 [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)。*

**交互对照：把 V4.1 Flash、V4 Flash 与普通 Transformer 的缓存放在一起看。** 下方演示先展示全部 KV 分配，再通过“播放”或“下一层”逐层点亮读取与写入位置。可以重点观察 V4.1 的 encoder 与 decoder 如何使用共享的全局缓存，以及每层独立保留的 SWA 缓存。

*演示采用 4096-token 历史上下文、统一 40 层的教学口径；V4 Flash 实际为 43 层。动画展示 Decode 时的缓存访问，可配合前文理解 CED 与 CSA2 的分工；Prefill 的计算裁剪与局部窗口回放见上文。图中存储与读写量为示意估算。*

[单独打开三种架构的 KV Cache 对比演示](kv-cache-comparison.html)

<html5-block path="@outputs/kv-cache-comparison.html"></html5-block>

### 3.5 算法与系统的协同落地

**算法省下的运算和存储，还需要系统优化把它转化成实际速度。** 这里简要看三个方向：

- **单卡减少数据搬运。** V4 Flash 的 mHC 通过多条残差流增强层间信息传递；V4.1 的 Single-Pass mHC 与 Mega-mHC 进一步调整计算依赖、融合相邻运算，减少中间状态的重复读写。 [\[25\]](https://arxiv.org/abs/2512.24880) [\[12，§2.4.1\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

- **多卡减少通信等待。** 专家并行把 token 分发到不同设备，计算后再汇总。V4 将分发、计算与聚合重叠执行，配合负载均衡，减少设备空等。 [\[11，§3.1\]](https://arxiv.org/abs/2606.19348) [\[16\]](https://arxiv.org/abs/2408.15664)

- **新架构配套新的调度。** V4.1 为跨层共享 KV 和索引增加状态管理，并优化图像处理与传输，让缓存复用和多模态能力能在分布式系统中高效运行。 [\[12，§3.1.1–3.1.2\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

## 4. 总结

### 4.1 全文回顾

**大模型时代，想清楚不做什么，比做什么更重要。** 无论是去年围绕 OpenAI 和 Anthropic 反复被提起的战略聚焦，还是今年 DeepSeek Flash 系列的成功，都在说明：明确放弃哪些机会，才能把有限的资源集中到最值得投入的方向上。

**超低价格，靠的是一系列方向一致的技术改进。** 稀疏计算、低精度、缓存压缩和生成调度共同压低服务成本，V4.1 再通过缓存共享和输入加速继续降本。这些工作让战略选择有了执行上的支撑。 [\[11\]](https://arxiv.org/abs/2606.19348) [\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf) [\[14\]](https://arxiv.org/abs/2607.05147)

**低价也可以有高毛利，关键是成本能降到多低。** 据公开报道，DeepSeek API 业务毛利率达到 **82.9%**；Anthropic 报道中的毛利率也超过 **80%**。两者披露的数值都处于八成以上的高毛利区间，DeepSeek 的 API 毛利水平也被行业研究评价为国内领先。效率优势让它有空间把价格降下来，同时保留可观的毛利。 [\[28\]](https://finance.sina.com.cn/roll/2026-08-31/doc-iniqetnr7852345.shtml) [\[29\]](https://wsau.com/2026/09/13/anthropic-tells-investors-it-will-be-profitable-for-second-straight-quarter-ft-reports/) [\[30\]](https://www.ifenxi.com/research/content/6931)

**性价比竞争，争的是未来的默认选择。** 当足够强的模型变得足够便宜，更多应用才有机会从演示走向规模化使用。0731 把这条战线推到了台前，后续的 Flash 模型则继续争夺这个位置。谁能持续降低使用门槛，谁就更有机会成为开发者和应用的默认选择。

### 4.2 技术执行中的启发

**真正的降本空间，常藏在习以为常的设计前提里。** MoE 把模型容量与每次激活分开，CSA2 打破各层独立保存全局缓存的惯例，CED 则让输入和输出采用不同的计算路径。它们启发我们：把流程做快之前，先想清楚其中哪些工作还需要做、哪些可以共用。

**算子融合的空间，可以通过调整算法依赖创造出来。** Single-Pass mHC 改用前一块生成的输入混合系数，让当前残差到达时就能混合，省去等待系数后再次读取的过程。遇到访存瓶颈时，可以沿依赖关系向上追：调整中间结果的生成和使用时机，能否让原本分开的操作一次完成？ [\[12，§2.4.1\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

**把部署时的压缩和近似，提前变成训练条件。** FP4 QAT 让模型在训练时就接触量化误差，CED 的后训练则适配局部窗口回放。这两项工作的共同启发是：先定义实际要部署的计算路径，再让训练适应其中的信息损失，给低精度和少计算争取更大的可用空间。 [\[11，§5.2.1\]](https://arxiv.org/abs/2606.19348) [\[12，§3.2.2\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

## 参考文献

- **[\[1\]](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)** [Artificial Analysis：V4 Flash 0731 同期能力与任务成本评测](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)。

- **[\[2\]](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)** [OpenAI：GPT-5.6 Luna 价格调整公告](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)。

- **[\[3\]](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3)** [Artificial Analysis：Intelligence Index v4.3 更新说明](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3)。

- **[\[4\]](https://arxiv.org/abs/2401.02954)** [DeepSeek LLM: Scaling Open-Source Language Models with Longtermism](https://arxiv.org/abs/2401.02954)。

- **[\[5\]](https://arxiv.org/abs/2401.06066)** [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066)。

- **[\[6\]](https://arxiv.org/abs/2405.04434)** [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434)；[V2 报告 Figure 3，第 7 页](https://arxiv.org/pdf/2405.04434v5#page=7)；[V2 §2.1](https://arxiv.org/html/2405.04434v5)。

- **[\[7\]](https://arxiv.org/abs/2412.19437)** [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)；[V3 报告 §2、§3、§5.2](https://arxiv.org/html/2412.19437v2)；[V3 §4.2](https://arxiv.org/html/2412.19437v2#S4.SS2)；[V3 报告 Figure 3，第 10 页](https://arxiv.org/pdf/2412.19437v2#page=10)；[V3 §2.2](https://arxiv.org/html/2412.19437v2#S2.SS2)。

- **[\[8\]](https://arxiv.org/abs/2501.12948)** [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948)；[R1 报告](https://arxiv.org/html/2501.12948v1)。

- **[\[9\]](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf)** [DeepSeek-V3.2-Exp：报告与官方仓库](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf)；[DSA（V3.2-Exp）](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp)。

- **[\[10\]](https://arxiv.org/abs/2512.02556)** [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/abs/2512.02556)；[V3.2 报告 Figure 2，第 4 页](https://arxiv.org/pdf/2512.02556v1#page=4)；[V3.2 §2](https://arxiv.org/html/2512.02556v1)。

- **[\[11\]](https://arxiv.org/abs/2606.19348)** [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348)；[V4 报告 §1–3](https://arxiv.org/html/2606.19348v1)；[V4 报告 Figure 2，第 6 页](https://arxiv.org/pdf/2606.19348v1#page=6)；[V4 §2.1](https://arxiv.org/html/2606.19348v1#S2.SS1)；[V4 报告 §5.2.1](https://arxiv.org/html/2606.19348v1#S5.SS2.SSS1)；[V4 报告 Figure 3，第 9 页](https://arxiv.org/pdf/2606.19348v1#page=9)；[V4 报告 Figure 4，第 11 页](https://arxiv.org/pdf/2606.19348v1#page=11)；[V4 报告 Figure 5，第 15 页](https://arxiv.org/pdf/2606.19348v1#page=15)。

- **[\[12\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)** [DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)；[V4.1 报告 Figure 4，第 10 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=10)；[V4.1 报告 Figure 5，第 11 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=11)；[V4.1 报告 Figure 3，第 7 页](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf#page=7)。

- **[\[13\]](https://arxiv.org/abs/2402.03300)** [DeepSeekMath（GRPO）](https://arxiv.org/abs/2402.03300)。

- **[\[14\]](https://arxiv.org/abs/2607.05147)** [DSpark 论文](https://arxiv.org/abs/2607.05147)；[DSpark §2](https://arxiv.org/html/2607.05147v1)；[DSpark 论文 Figure 1，第 5 页](https://arxiv.org/pdf/2607.05147v1#page=5)。

- **[\[15\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)** [DeepSeek-V4.1-Flash 官方模型说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)。

- **[\[16\]](https://arxiv.org/abs/2408.15664)** [无辅助损失负载均衡论文](https://arxiv.org/abs/2408.15664)。

- **[\[17\]](https://api-docs.deepseek.com/updates/)** [DeepSeek 官方模型更新记录](https://api-docs.deepseek.com/updates/)。

- **[\[18\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)** [DeepSeek-V4.1-Flash 发布配置（config.json）](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)。

- **[\[19\]](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)** [DeepSeek-V4.1-Flash 官方参考实现（inference/model.py）](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/inference/model.py)。

- **[\[20\]](https://arxiv.org/html/2601.07372v1)** [Engram 原论文](https://arxiv.org/html/2601.07372v1)；[Engram 原论文 Figure 1，第 3 页](https://arxiv.org/pdf/2601.07372v1#page=3)；[Engram 原论文](https://arxiv.org/abs/2601.07372)。

- **[\[21\]](https://arxiv.org/pdf/2602.06036v1#page=4)** [DFlash 论文](https://arxiv.org/pdf/2602.06036v1#page=4)；[DFlash 论文](https://arxiv.org/html/2602.06036v1)；[DFlash](https://arxiv.org/abs/2602.06036)。

- **[\[22\]](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)** [ForceInjection：DeepSeek Attention 演进解读](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)。参考其讲解方式；机制与配置以原论文和官方实现为准。

- **[\[23\]](http://bilibili.com/video/BV1xuK5eREJi/)** [DeepSeek-R1之前论文简介视频](http://bilibili.com/video/BV1xuK5eREJi/)。

- **[\[24\]](https://www.bilibili.com/video/BV18Qg96YE1W/?spm_id_from=333.337.search-card.all.click)** [游凯超：模型算法Co-Design、DeepSeek的Infra](https://www.bilibili.com/video/BV18Qg96YE1W/?spm_id_from=333.337.search-card.all.click)。

- **[\[25\]](https://arxiv.org/abs/2512.24880)** [mHC 原论文](https://arxiv.org/abs/2512.24880)；[mHC §3–4](https://arxiv.org/html/2512.24880v1)；[mHC §3](https://arxiv.org/html/2512.24880v1#S3)；[mHC 论文 Figure 1，第 1 页](https://arxiv.org/pdf/2512.24880v1#page=1)。

- **[\[26\]](https://github.com/deepseek-ai/DeepGEMM)** [DeepGEMM 官方仓库](https://github.com/deepseek-ai/DeepGEMM)。

- **[\[27\]](https://github.com/deepseek-ai/DeepEP)** [DeepEP 官方仓库](https://github.com/deepseek-ai/DeepEP)。

- **[\[28\]](https://finance.sina.com.cn/roll/2026-08-31/doc-iniqetnr7852345.shtml)** [InfoQ：DeepSeek 凭什么值 5000 亿？外媒曝其 API 毛利率高达 82.9%](https://finance.sina.com.cn/roll/2026-08-31/doc-iniqetnr7852345.shtml)。2026-08-31，援引 The Information 对 DeepSeek 2026 年前七个月经营数据的报道。

- **[\[29\]](https://wsau.com/2026/09/13/anthropic-tells-investors-it-will-be-profitable-for-second-straight-quarter-ft-reports/)** [Reuters：Anthropic tells investors it will be profitable for second straight quarter, FT reports](https://wsau.com/2026/09/13/anthropic-tells-investors-it-will-be-profitable-for-second-straight-quarter-ft-reports/)。2026-09-13，转述 Financial Times；超过 80% 的毛利率未扣渠道分成和模型训练成本。

- **[\[30\]](https://www.ifenxi.com/research/content/6931)** [爱分析：2026 中国 AI 厂商 Token 收入榜单](https://www.ifenxi.com/research/content/6931)。2026-09-09，§2.4 讨论 DeepSeek 的 API 毛利与国内竞争位置；属于行业研究评价。
