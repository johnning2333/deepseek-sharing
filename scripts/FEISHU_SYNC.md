# 本项目飞书快速同步

目标固定为 `outputs/feishu-sync.json` 中的原飞书文档。用户要求更新飞书后，运行：

```bash
python3 scripts/feishu_sync.py
python3 scripts/feishu_sync.py --apply
```

第一条是离线预检，不写飞书。第二条执行同步；已有授权无需重复询问。它依赖已安装的 lark-cli 和 Codex bundled Node/marked；更换运行环境时检查脚本顶部路径。

## 最短执行路径

- 输入没有变化：返回 `unchanged`，不调用 CLI。此结果仅说明本地与上次同步快照相同，不宣称当前远端没有其他人的修改。
- 少量普通段落或标题修改：一次完整回读检查远端 revision，按唯一匹配的 block ID 局部替换，再一次完整回读验证。最多 8 个安全候选，歧义或容器变化转为 XML 重建。
- 表格、列表、图片、HTML 或整体结构变化：复用缓存里的素材 token，直接写 XML；只上传 SHA-256 改变的图片/附件。禁止再试已知会丢段的 Markdown overwrite。
- 保持串行写入，不用并发改同一文档。完整响应留在 `work/feishu-sync-cache`，终端只报变更项、数量和最终状态。

## 缓存与恢复

`work/feishu-sync-cache/state.json` 保存本机已核验的输入哈希、资源 token、revision 与转换结果，不入库，不包含登录令牌。

当前缓存已从本项目最后一次完整回读及素材上传记录初始化，含 21 张图片、2 个附件。移动项目时连同 work 目录保留。**不要删掉缓存后把当前文件哈希直接当成已上传状态。** 缓存缺失时，以最后一次可验证的回读及哈希记录重新初始化；若没有对应记录，先重新核对远端内容与素材。

每次确认上传成功后写检查点，中断后已完成的上传可以复用。命令失败、响应不确定或回读不匹配时保留 `pending` 并停止；不要盲目重放写请求。先读取 `before.json`、`after.json`、`payload.xml` 与远端状态，确认实际发生了什么，再完成核验或恢复备份。不要仅清除 pending 继续。

远端 revision 与上次不同则保存 conflict.json 并停止，先检查在线新增内容。上传期间也会检查原有正文是否发生变化。

## 转换与核验

- Markdown → marked HTML → 原生 XML。列表主旨仍是列表；后续段落、图片、表格独立成块，规避列表内资源后的段落被吞。
- 保留原飞书标题。图片使用缓存 token；HTML 在原入口处用 HTML5 block 内嵌；补充材料使用附件。
- 回读比较全文、全部外链、每张表格的每个单元格、标题、图片/附件/HTML 数量，以及 HTML 原文。成功后才更新 revision 和输入指纹。
- 视觉样式和 HTML 交互不在这些结构核验的证明范围内；仅在排版或互动问题需要时另做客户端检查。

```bash
python3 -m unittest discover -s tests -v
```

测试不调用真实飞书、不写在线文档。
