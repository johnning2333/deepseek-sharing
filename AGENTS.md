# DeepSeek分享协作约定

撰写、改写或讨论本文的大纲与行文时，先读取并遵循 [中文技术分享写作技能](outputs/technical-sharing-writing/SKILL.md)，无需用户反复提醒；用户当前明确要求优先。

- 当前正文为 `outputs/deepseek-strategy.original.md`，来源元数据单独保存在 `outputs/deepseek-strategy.source.yaml`。
- 以已确认的大纲和章节分工为准，尚未讨论的内容保持留空。
- 保留用户自行修改的文字、原配图、论文表与超链接。
- 本项目已约定使用 Git 保存每轮修改；同步远端遵循已有授权，工作目录和授权资料不入库。
- 仓库中的技能副本用于版本管理；安装到个人技能目录的版本应与已确认的副本保持一致。

## 飞书同步快速路径

- 用户要求同步时，先读 [同步操作说明](scripts/FEISHU_SYNC.md)，执行 `python3 scripts/feishu_sync.py` 预检，授权范围内再执行 `--apply`。
- 复用已验证的 XML 转换与素材缓存；不要重新探索全套 CLI，也不要再试 Markdown 全文导入。无变更零调用，普通段落优先局部替换，结构变化才重建。
- 详细响应写入 work，只汇报摘要；保留冲突检测和全文、链接、表格、图片、HTML 回读核验。
