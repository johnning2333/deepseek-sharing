---
source_url: "https://xiaopeng.feishu.cn/wiki/LT44wCg3GiEVVUk8QT3c7g4fnwd"
document_id: "TKBSdn2cuoVRFzx7xkdcDEh9nYd"
document_revision: 1511
exported_at: "2026-09-13T16:42:38+08:00"
export_method: "lark-cli; user identity"
export_note: "基于飞书版本 1511 及本地 0731 补充段落，按已确认大纲重组；迁入已有内容，补充必要衔接和已核实的技术表述，未写部分留空。"
image_status: "4 张图片已保存到 article-assets，正文图片使用本地相对路径。"
---

# DeepSeek V4 Flash - 读懂DeepSeek的战略性放弃

> 🥷 **个人暴论：DeepSeek-V4-Flash-0731 是2026年对大模型竞争格局影响最大的模型**

## 1. DeepSeek 的战略选择与竞争格局

### 1.1 Flash 模型带来的性价比竞争

先把时间拉回到 2026 年 7 月 31 日，看看 DeepSeek-V4-Flash-0731 正式发布时的竞争格局。

![2026 年 7 月 31 日 Artificial Analysis 同期评测：上半图为能力排名，下半图为能力与任务成本；DeepSeek V4 Flash 0731 与 Luna max 均位于当时的帕累托前沿。](article-assets/04-aa-0731-official.jpg)

*图源：[Artificial Analysis 2026 年 7 月 31 日评测](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)，采用当时的 Intelligence Index v4.1 和 API 价格。*

**这里有个关键背景：图里的 Luna max，已经是价格砍掉 80% 之后的 Luna。** 按 OpenAI 官方公告的日期，就在 DeepSeek-V4-Flash-0731 正式发布的前一天——**2026 年 7 月 30 日**——OpenAI 一次性把 GPT-5.6 Luna 的 API 价格降低了 **80%**：每百万 token 的输入价格从 1 美元降到 0.20 美元，输出价格从 6 美元降到 1.20 美元。这次大降价把 Luna 的成本位置明显向左推，让它以更低的价格加入了这条性价比战线。[OpenAI 降价公告](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)

即便如此，AA 的同期评测里，**0731 的任务成本仍比降价后的 Luna max 低约 60%，两者的能力指数只差 1 分：Luna max 为 51，0731 为 50。** 在我看来，这才是当时值得关注的竞争强度：Luna 已经一刀砍掉了八成价格，DeepSeek 仍然在相近的能力水平上留出了明显的成本空间。[AA 同期比较](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)

再看 9 月 11 日的截图，后续模型已经进一步改变了这片战场。两张图反映各自时点的竞争位置；期间 AA 的评测口径从 v4.1 更新到 v4.3，不能把两图的分数变化直接当成模型能力的升降。[AA 指数更新说明](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3)

![这是一张用于展示大模型性能与成本关系的散点图，标题为“Intelligence Index vs. Cost per Intelligence Index Task”，统计了646个模型，重点呈现DeepSeek相关模型的对应位置。图中浅色绿色的“Most attractive quadrant”即DeepSeek定义的“斩杀区”，标注了该区域的帕累托最优模型为GLM-5.3-Flash，还标注了DeepSeek-V4 Flash、DeepSeek-V4 Pro等DeepSeek推出的模型，它们在图中对应“斩杀区”附近的位置，直观体现了大模型在该项任务上的智能指数与每任务成本的对应关系，契合DeepSeek大模型战略选择相关内容的图示说明。](article-assets/01-intelligence-cost.png)

\*图片截于0911

相信大家最近都刷到过著名的DeepSeek斩杀线（截止到0911，斩杀区的帕累托最优已经是GLM-5.3-Flash），图中绿色区间就是"斩杀区"。这是DeepSeek定义出来的一片区域，排除掉在其之后发布的模型，这个区间真正引起主流厂商的旗舰/次旗舰模型角逐，就是在DeepSeek-V4-Flash的发布。



我觉得这是继Anthropic开辟出Coding这个赛道之后，DeepSeek 在这个领域发掘的新战线。战线一是右上角高价区，大家充分竞逐模型智力溢出带来的高溢价（Fable、Astra、K3、GLM5.3）；战线二是左上角性价比区，我紧跟SOTA模型，做好模型效率，押注的是舍弃短期的智能溢价，换取更长期的应用生态位。



为了便于理解，我举一个比较失真的例子用于比较，现在的竞争格局类似于App Store发明之前的安卓手机和苹果手机的战争

![图片以手机战争为喻，对比苹果和安卓路线。苹果路线强调单台赚得多，领先体验换取高溢价；安卓路线追求更多用户与开发者，追近体验降低门槛。两者均争夺长期生态位。图中苹果手机旁有“苹果路线”“单台赚得多”“领先体验，换取高溢价”字样，安卓手机旁有“安卓路线”“更多用户与开发者”“追近体验，降低门槛”字样，直观呈现两种路线的差异。](article-assets/02-apple-android.png)

一个手机战争的例子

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

- **硬件问题：**资源对比美国同行实在差了太多（训练卡、数据质量、推理卡和资金规模），不具备和国际大厂在正面战场掰手腕的可能性；只能退一步押注应用生态的位置，把效率与应用生态当作开启下一阶段的钥匙。
- **用户规模/质量差距太大：**OpenAI和Anthropic之前的生态位和定价策略本身就帮他们筛选出一批价值最高的用户（"苹果公司"），这批客户的粘性、撒币慷慨程度、贡献的数据质量都远远超过其他公司；

### 2.2 长期积累的效率路线

| 模型 | 论文完整名称 | 论文日期 |
| --- | --- | --- |
| DeepSeek LLM | DeepSeek LLM: Scaling Open-Source Language Models with Longtermism | 2024/1/5 |
| DeepSeekMoE | DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models | 2024/1/11 |
| DeepSeek-V2 | DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model | 2024/5/7 |
| DeepSeek-V3 | DeepSeek-V3 Technical Report | 2024/12/27 |
| DeepSeek-R1／R1-Zero | DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning | 2025/1/22 |
| DeepSeek-V3.2-Exp | DeepSeek-V3.2-Exp: Boosting Long-Context Efficiency with DeepSeek Sparse Attention | 2025-09-29* |
| DeepSeek-V3.2／Speciale | DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models | 2025/12/2 |
| DeepSeek-V4 | DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence | 2026/4/26 |
| DeepSeek-V4.1-Flash | DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression | 2026-09-10* |

我们可以从这一连串的工作List里面看到，从始至终，DeepSeek在大模型领域一直非常强调Efficient，直接在标题里面出现的次数都非常多。即使标题里面没有出现的代表作，正文里其实也花了很多的篇幅介绍架构效率和推理效率优化。

### 2.3 Agent 时代的成本需求与规模优势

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
