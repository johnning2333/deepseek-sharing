# Luna 在 0731 同期图中的位置与降价时间线

## 可确认的时间线

价格单位为美元／百万 token，标准 API 价格。

| 日期（按官方公告标注） | 事件 | 输入 | 输出 |
| --- | --- | ---: | ---: |
| 2026-07-09 | GPT-5.6 系列公开发布；Luna 初始价格 | 1.00 | 6.00 |
| 2026-07-30 | Luna 一次性降价 80% | 0.20 | 1.20 |
| 2026-07-31 | AA 发布 DeepSeek 0731 评测，已经计入 Luna 的这次降价 | 0.20 | 1.20 |

[7 月 9 日 OpenAI 发布公告](https://openai.com/index/gpt-5-6/)保留初始价格；[7 月 30 日降价公告](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)明确降幅与新价格。本文检索没有发现 7 月 31 日之前 Luna 连续多轮降价的证据。[当前官方模型文档](https://developers.openai.com/api/docs/models/gpt-5.6-luna)仍列出输入 0.20、缓存输入 0.02、输出 1.20。

AA 在 7 月 31 日文章里称其为当天的降价，OpenAI 公告标注 7 月 30 日；两者说的是同一次 80% 降价，不应计成两轮。

## 能力分数与成本移动是两件事

[AA 在 7 月 9 日的首发评测](https://artificialanalysis.ai/articles/gpt-5-6-has-landed)已经报告 Luna max 为 51 分，Terra max 为 55 分，Sol max 为 59 分。Luna 的 51 分先于 7 月 30 日降价出现。

降价改变横轴，不提高纵轴。若固定输入、输出、缓存使用和计费档位，所有相关 token 单价同比例下降 80%，计算得到的 token 成本将变为原来的五分之一。这是固定工作负载下的价格效应，不是对两个不同日期运行结果的直接复算。

[7 月 31 日官方图](article-assets/04-aa-0731-official.jpg)里，Luna medium 的分数约为 38，max 为 51。图中的 max 结果不能直接代表较低档位的实际体验。图采用当时由 9 项评测组成的 Intelligence Index v4.1；不同任务、评测组合和 Agent 框架也可能产生不同的相对表现。

## 对文章的影响

这条时间线不支持“0731 发布后 OpenAI 才推出 Luna 或启动此次降价”的叙述。Luna 提前公开发布；降价公告也早于 7 月 31 日。官方把降价与部署效率改善联系起来，但公开材料不能排除或确认其他竞争动机。

更有直接依据的表述是：

> 0731 发布时，OpenAI 刚把 Luna 的价格降低了 80%。即使面对这一新价格，Artificial Analysis 当时测得 DeepSeek V4 Flash 0731 的任务成本仍比 Luna max 低约 60%，两者的能力指数只差 1 分。

上述成本与能力比较来自 [AA 7 月 31 日评测](https://artificialanalysis.ai/articles/deepseek-v4-flash-0731-scores-50-on-the-artificial-analysis-intelligence-index-10-points-above-previous-deepseek-v4-flash)，限定于其当时的第一方 API、评测工作负载和计价口径。
