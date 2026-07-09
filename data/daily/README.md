# 每日榜单快照

按 `references/BOARD_SCHEMA.md` 标准化字段记录每日榜单数据。

## 命名规范

`YYYY-MM-DD.md`

## 文件模板

参见 `references/BOARD_SCHEMA.md` 中的"快照文件结构"段。

## 第一次使用

1. 复制 SKILL.md 中"采集摘要"段作为首条记录
2. 跑 `scripts/validate_snapshot.py <文件名>` 校验字段完整性
