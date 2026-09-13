# DeepSeek分享：版本记录

正文文件：[deepseek-strategy.original.md](deepseek-strategy.original.md)。

以下历史快照由已保存的本地正文备份重建，所有提交均在本次建库时创建。

| 标签 | 内容 |
| --- | --- |
| `v0.1-original` | 飞书版本 1511 的正文导出，保留三章结构、3 张原始配图和 9 条论文记录。 |
| `v0.2-0731-chart` | 补入 7 月 31 日官方同期图、Luna 降价背景及来源记录。 |
| `v0.3-outline` | 按已确认的四章大纲迁入已有正文；尚未讨论的章节保留标题并留空。 |

## 查看历史正文

```bash
git log --oneline --decorate
git show v0.1-original:outputs/deepseek-strategy.original.md
```

## 对照当前正文与旧版本

```bash
git diff v0.1-original HEAD -- outputs/deepseek-strategy.original.md
```

## 恢复正文

把命令中的标签替换成需要恢复的版本；恢复会覆盖当前正文，请先提交希望保留的修改。

```bash
git restore --source=v0.1-original -- outputs/deepseek-strategy.original.md
git add outputs/deepseek-strategy.original.md
git commit -m "恢复正文到 v0.1-original"
```
