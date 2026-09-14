# DeepSeek V4 Flash - 读懂DeepSeek的战略性放弃

> 🥷 **个人暴论：DeepSeek-V4-Flash-0731 是2026年对大模型竞争格局影响最大的模型**

## 1. DeepSeek 的战略选择与竞争格局

### 1.1 Flash 模型带来的性价比竞争

最近常被提起的“DeepSeek 斩杀线”，把大模型竞争中的成本问题摆到了台前：相近的能力，完成同样任务的成本可以差多少。先把时间拉回到 2026 年 7 月 31 日，看看 DeepSeek-V4-Flash-0731 正式发布时的竞争格局。

![2026 年 7 月 31 日 Artificial Analysis 同期评测：上半图为能力排名，下半图为能力与任务成本；DeepSeek V4 Flash 0731 与 Luna max 均位于当时的帕累托前沿。](article-assets/04-aa-0731-official.jpg)

*图源：[Artificial Analysis 2026 年 7 月 31 日评测](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)，采用当时的 Intelligence Index v4.1 和 API 价格。*

**这里有个关键背景：图里的 Luna max，已经是价格砍掉 80% 之后的 Luna。** 按 OpenAI 官方公告的日期，就在 DeepSeek-V4-Flash-0731 正式发布的前一天——**2026 年 7 月 30 日**——OpenAI 一次性把 GPT-5.6 Luna 的 API 价格降低了 **80%**：每百万 token 的输入价格从 1 美元降到 0.20 美元，输出价格从 6 美元降到 1.20 美元。这次大降价把 Luna 的成本位置明显向左推，让它以更低的价格加入了这条性价比战线。[OpenAI 降价公告](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)

即便如此，AA 的同期评测里，**0731 的任务成本仍比降价后的 Luna max 低约 60%，两者的能力指数只差 1 分：Luna max 为 51，0731 为 50。** 在我看来，这才是当时值得关注的竞争强度：Luna 已经一刀砍掉了八成价格，DeepSeek 仍然在相近的能力水平上留出了明显的成本空间。[AA 同期比较](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)

再把时间推到 9 月 11 日，GLM-5.3-Flash 等后续模型已经改变了左上角的竞争格局。

![2026 年 9 月 11 日 Artificial Analysis 能力—任务成本图：展示从 646 个模型中选出的 26 个模型，GLM-5.3-Flash 位于左上角绿色区间的帕累托前沿。](article-assets/01-intelligence-cost.png)

*截图时间：2026 年 9 月 11 日。两图采用各自时点的评测与价格口径，期间 AA 指数从 v4.1 更新到 v4.3，分数变化不能直接解释为模型能力的升降。[AA 指数更新说明](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3)*

截至这张截图，GLM-5.3-Flash 已经站上了绿色区间的帕累托前沿。这片区域的领先者会变化，而在我看来，0731 的意义在于把“相近能力下大幅降低成本”这条竞争路线推到了台前。

这与 Anthropic 围绕 Coding 形成竞争焦点有相似之处：DeepSeek 把效率与成本摆到了更醒目的位置。对应到公司的战略选择，就能看到两条战线：一条是右上角的高价区，争取领先智能带来的溢价；另一条是左上角的性价比区，紧跟前沿能力，把效率做上去，押注以较低的短期溢价换取更长期的应用生态位。

用一个不完全贴切的比喻来理解这种分野，就有点像苹果与安卓对长期生态位的争夺。

![图片以手机战争为喻，对比苹果和安卓路线。苹果路线强调单台赚得多，领先体验换取高溢价；安卓路线追求更多用户与开发者，追近体验降低门槛。两者均争夺长期生态位。图中苹果手机旁有“苹果路线”“单台赚得多”“领先体验，换取高溢价”字样，安卓手机旁有“安卓路线”“更多用户与开发者”“追近体验，降低门槛”字样，直观呈现两种路线的差异。](article-assets/02-apple-android.png)

一个手机战争的例子

**我之所以更看重左上角对竞争格局的影响，是因为过去几年反复出现的“领先—追赶—追平”，已经让我形成了一个预期：今天令人惊艳的能力，往往会在随后 6—12 个月里被更便宜的模型追近。** 随着算力投入、训练数据和反馈质量不断改善，右上角继续抬高能力上限，是我预料中的进步；而谁能更早把足够强的能力做到足够便宜，谁就更可能改变哪些应用值得做、能够服务多少用户，以及开发者把谁当作默认选择。

### 1.2 DeepSeek 与主流厂商的战略选择

> 🧑‍🦽 楚汉争霸时，刘邦退守汉中，不争一时之关中；暗度陈仓，再取三秦而争天下。

很有意思的是当这两条战线逐渐明朗之后，各个逐鹿中原的诸侯们也做了各自的战略选择：

![图片是一幅战略示意图，以山地地形为背景，标注了“高价值·沃野平原”和“性价比·险隘山谷”两条战线。图中分布着多个模型，如Anthropic Coding、OpenAI主力、OpenAI - Luna、Meta Muse Spark、DeepSeek、Z.AI GLM5.3 - Flash、MoonShot、MiniMax、Alibaba多尺寸路线、Seed隐身中等。箭头指向不同模型，显示其战略选择。该图与上下文紧密相关，直观呈现了各模型在两条战线上的战略部署，如DeepSeek完全放弃高价值区、All in性价比战线，Anthropic依旧保持All in Coding等战略选择。](article-assets/03-strategy-map.png)

幻想中的战略示意图

- **DeepSeek：**完全放弃高价值区（“**不要为了大一点的芝麻，放弃AGI的西瓜**”），All in性价比战线；
- **Anthropic：**依旧保持之前All in Coding的战略聚焦，给人感觉目前更高度关注高价值战线；
- **OpenAI：**继去年同时押注C端、视频生成、生图，OAI吃到了不聚焦的战术失利之后；OAI再次秉持着“我全都要”风格，使用Luna分兵来参与性价比区的战争；
- **Z.AI：**继去年尝到了All in Coding的战略胜利之后，退出 GLM5.3-Flash 开始学OpenAI选择双线作战；
- **MoonShot：**All in Kimi-K3，在高价值战线拿到了一张生存的船票；
- **Meta：**直接放弃了高价值区，Muse Spark 1.2-1.3直接去性价比战线和DeepSeek近身肉搏；
- **Google：**发了多版Flash模型，目前感觉战术性放弃了高价值区的战斗，加入了对性价比战线；
- **MiniMax：**努力活在随便哪个区；
- **Seed：**隐身中；
- **Alibaba：**继续维持之前多尺寸路线，再次我全都要；

## 2. 效率优先的战略动因与竞争优势

> 🧑‍🦽 **幻想时刻：**假如你是梁文锋，你为什么会这么做......

### 2.1 资源约束与竞争起点

- **资金与算力的投入约束：**面对资源更充足的国际大厂，DeepSeek 更需要算清有限资源的投入顺序。资金和算力既要支撑基础模型训练，也要支撑后训练实验、持续迭代和线上推理，不能只算“训出一个模型”的账。在我看来，优先提高单位资源的产出，让同样的预算做更多实验、服务更多请求，比单纯追求投入规模更有战略价值。

- **高价值客户的心智与信任优势：**在我看来，OpenAI 和 Anthropic 已经优先占据了一批高价值、低容错用户的心智，Coding、金融、医疗和专业研究都属于值得观察的场景。这些用户一次出错的损失，可能远高于模型调用费用，因此更愿意为自己信任的能力支付溢价。即使后来者在部分评测中追近，甚至价格明显更低，也未必能让他们立即迁移。这种先发位置既带来高支付意愿的需求，也让领先厂商更有机会接触复杂的真实任务与专业反馈。

- **团队规模与组织带宽的取舍：**基础模型、多模态、消费产品、企业服务和开发者平台，需要不同的人才与执行体系，不能只靠增加资金就同时做好。真正稀缺的还包括关键人才的精力、管理者的注意力和跨团队协同能力。把有限人力集中在能够反复复用的模型与系统能力上，让开发者和合作伙伴承接更多应用，是一种深思熟虑后的取舍。
### 2.2 Agent 时代的成本需求与规模优势

### 2.3 长期积累的效率路线

把 DeepSeek 几代工作放在一起看，可以看到它一直在同时追问两件事：模型能达到怎样的能力，以及训练和使用这些能力要付出多少资源。下面这份论文清单，是观察这条路线的一组线索。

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

这条路线的连续性，体现在具体设计的继承与扩展上。V2 已经把 MoE 的稀疏计算和 MLA 的 KV 压缩作为核心结构，V3 明确继承了这两项经过验证的设计；到 V4.1，优化进一步延伸到跨层 KV 复用和输入阶段的计算减负。每一代面对的瓶颈和采用的手段有所变化，前面积累的结构与实现经验也在为后续工作提供基础。[V3 技术报告](https://arxiv.org/abs/2412.19437)、[V4.1 架构说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)

效率提升也为能力扩展留下了空间。以 V2 为例，它有 236B 总参数，但每个 token 只激活 21B 参数，使模型容量与每次计算的规模能够分别扩展；压缩 KV，则为更长的上下文或更多并发请求腾出了存储空间。这些例子让我更倾向于把效率理解为“有限资源下还能做到多少”：不同环节省下的开销，可以用来承载更大的模型容量、更长的上下文，或支撑更多实验与迭代。[V2 技术报告](https://arxiv.org/abs/2405.04434)

模型结构之外，还需要系统实现把收益兑现出来。MoE 减少了每个 token 激活的计算量，同时也引入了专家之间的通信需求；DeepEP 就把专家并行通信作为独立问题进行优化。一次模型设计上的改进，能否真正提高训练效率或服务吞吐，还取决于数据如何搬运、算子如何执行，以及多张卡如何协同。从这些公开工作中，可以看到一条从架构延伸到系统的研发路线：识别瓶颈、调整设计、完成实现，再验证实际收益。[DeepEP 官方仓库](https://github.com/deepseek-ai/DeepEP)

**在我看来，Flash 的性价比，是 DeepSeek 多年架构与系统投入在一个产品上的集中兑现。** 有了这些积累，效率优先的战略才有了能够持续落地的技术基础。

## 3. 从效率战略到技术执行

定好效率优先的方向之后，接下来要看：DeepSeek V4 Flash 如何通过模型结构和推理服务，把“便宜且快速”落实到具体环节。

### 3.1 推理成本拆解与优化优先级

### 3.2 参数效率与低精度计算

#### 3.2.1 MoE 与 Engram：容量、记忆与激活开销

- 参数稀疏（激活比极低）。

#### 3.2.2 FP4 与量化感知训练：精度和成本的取舍

- 预训练采用混合精度训练。
- 后训练引入 FP4 量化感知训练。
- 需要区分被量化的对象和前后向过程：以 V4 的 MoE 专家权重为例，前向将权重量化到 FP4 后反量化到 FP8 计算，反向将梯度传回 FP32 主权重。

[V4 技术报告：FP4 量化感知训练](https://arxiv.org/html/2606.19348v1#S5.SS2.SSS1)

### 3.3 Attention 与 KV Cache 优化

#### 3.3.1 MLA 与 DSA：表示压缩与稀疏读取

- [从 GQA/MQA，到 DeepSeek V2 MLA，再到 DeepSeek V3.2 DSA](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)。

#### 3.3.2 CSA/HCA 与 CSA2：上下文压缩与跨层复用

- 上下文压缩与稀疏化：DeepSeek V4 的 CSA/HCA → V4.1 的 CSA2。

#### 3.3.3 缓存分层与 SWA 状态恢复

### 3.4 输入与输出阶段的推理加速

#### 3.4.1 CED：减少输入阶段的计算

#### 3.4.2 从 MTP 到 DSpark：草稿生成与验证调度

- 从 DeepSeek V3 的 MTP-1，到 DFlash，再到 DSpark。
- 训练阶段需按版本区分：V4 预训练保留 MTP；V4.1 在骨干预训练结束后冻结骨干、单独训练 DSpark，并在后训练中持续适配。

[V4 技术报告：MTP](https://arxiv.org/html/2606.19348v1#S2.SS1)；[V4.1 技术报告 §2.4.3：DSpark](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

### 3.5 算法与系统的协同落地

#### 3.5.1 mHC、算子融合与访存优化

#### 3.5.2 通信、负载均衡与服务吞吐

## 4. 执行成效、经验与展望

### 4.1 效率优化的执行成效与方法启发

### 4.2 效率路线的竞争边界与后续展望

## 参考文献/视频

[DeepSeek-R1之前论文简介视频](http://bilibili.com/video/BV1xuK5eREJi/)

[游凯超：模型算法Co-Design、DeepSeek的Infra](https://www.bilibili.com/video/BV18Qg96YE1W/?spm_id_from=333.337.search-card.all.click)

[Dspark](https://arxiv.org/abs/2607.05147)

[DFlash](https://arxiv.org/abs/2602.06036)
