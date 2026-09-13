---
source_url: "https://xiaopeng.feishu.cn/wiki/LT44wCg3GiEVVUk8QT3c7g4fnwd"
document_id: "TKBSdn2cuoVRFzx7xkdcDEh9nYd"
document_revision: 1511
exported_at: "2026-09-13T16:42:38+08:00"
export_method: "lark-cli; user identity"
export_note: "原文措辞、错字和未完成句均保留；飞书提示块转换为 Markdown 引用块；内嵌论文表展开为 Markdown 表格。"
image_status: "3 张图片已保存到 article-assets，正文图片使用本地相对路径。"
---
# DeepSeek V4 Flash - 读懂DeepSeek的战略性放弃

> 🥷 **个人暴论：DeepSeek-V4-Flash-0731 是2026年对大模型竞争格局影响最大的模型**

## 一、DeepSeek 大模型的战略选择/结果

### 1.1 斩杀线之后的大模型竞争格局

![这是一张用于展示大模型性能与成本关系的散点图，标题为“Intelligence Index vs. Cost per Intelligence Index Task”，统计了646个模型，重点呈现DeepSeek相关模型的对应位置。图中浅色绿色的“Most attractive quadrant”即DeepSeek定义的“斩杀区”，标注了该区域的帕累托最优模型为GLM-5.3-Flash，还标注了DeepSeek-V4 Flash、DeepSeek-V4 Pro等DeepSeek推出的模型，它们在图中对应“斩杀区”附近的位置，直观体现了大模型在该项任务上的智能指数与每任务成本的对应关系，契合DeepSeek大模型战略选择相关内容的图示说明。](article-assets/01-intelligence-cost.png)

\*图片截于0911

相信大家最近都刷到过著名的DeepSeek斩杀线（截止到0911，斩杀区的帕累托最优已经是GLM-5.3-Flash），图中绿色区间就是"斩杀区"。这是DeepSeek定义出来的一片区域，排除掉在其之后发布的模型，这个区间真正引起主流厂商的旗舰/次旗舰模型角逐，就是在DeepSeek-V4-Flash的发布。



我觉得这是继Anthropic开辟出Coding这个赛道之后，DeepSeek 在这个领域发掘的新战线。战线一是右上角高价区，大家充分竞逐模型智力溢出带来的高溢价（Fable、Astra、K3、GLM5.3）；战线二是左上角性价比区，我紧跟SOTA模型，做好模型效率，押注的是舍弃短期的智能溢价，换取更长期的应用生态位。



为了便于理解，我举一个比较失真的例子用于比较，现在的竞争格局类似于App Store发明之前的安卓手机和苹果手机的战争

![图片以手机战争为喻，对比苹果和安卓路线。苹果路线强调单台赚得多，领先体验换取高溢价；安卓路线追求更多用户与开发者，追近体验降低门槛。两者均争夺长期生态位。图中苹果手机旁有“苹果路线”“单台赚得多”“领先体验，换取高溢价”字样，安卓手机旁有“安卓路线”“更多用户与开发者”“追近体验，降低门槛”字样，直观呈现两种路线的差异。](article-assets/02-apple-android.png)

一个手机战争的例子

### 1.2 后斩杀线时代的战略选择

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



## 二、为什么（公司战略）

> 🧑‍🦽 **幻想时刻：**假如你是梁文锋，你为什么会这么做......

### 2.1 资源不足

- **硬件问题：**资源对比美国同行实在差了太多（训练卡、数据质量、推理卡和资金规模），不具备和国际大厂在正面战场掰手腕的可能性；只能退一步押注应用生态的位置，而开启下一阶段的钥匙
- **用户规模/质量差距太大：**OpenAI和Anthropic之前的生态位和定价策略本身就帮他们筛选出一批价值最高的用户（"苹果公司"），这批客户的粘性、撒币慷慨程度、贡献的数据质量都远远超过其他公司；
- 



### 2.2 DeepSeek一贯的效率信仰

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





## 三、DeepSeek的战术与执行

推理服务



### DeepSeek V4 Flash为什么能够这么便宜且快速？

- Dspark

  - 训练：预训练MTP、后训练Dspark
  - 从DeepSeekV3 MTP-1 -> DFlash -> Dspark
- 精度稀疏（FP4）

  - 预训练的时候高精度
  - 后训练时候低精度
  - 后训练前向时部分输出FP4量化，但是梯度回传时不做梯度量化
- 参数稀疏（激活比极低）
- 上下文稀疏（CSA/HCA->CSA2）

  - [从 GQA/MQA ->DeepSeek V2 MLA -> DeepSeek V3.2 NSA -> DeepSeek V4 CSA/HCA](https://github.com/ForceInjection/AI-fundamentals/blob/main/09_inference_system/vllm/module_analysis/deepseek_attention_evolution_mla_to_csa_hca.md)





【参考文献/视频】

[DeepSeek-R1之前论文简介视频](http://bilibili.com/video/BV1xuK5eREJi/)

[游凯超：模型算法Co-Design、DeepSeek的Infra](https://www.bilibili.com/video/BV18Qg96YE1W/?spm_id_from=333.337.search-card.all.click)

[Dspark](https://arxiv.org/abs/2607.05147)

[DFlash](https://arxiv.org/abs/2602.06036)
