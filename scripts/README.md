# 辅助脚本

按需在终端调用，纯 Python 标准库，无需安装依赖。

## 脚本列表

### `validate_snapshot.py` — 校验每日快照
```bash
python scripts/validate_snapshot.py data/daily/2026-06-09.md
```
校验字段完整性和 genres 标签合法性。

### `diff_snapshots.py` — 对比今日与昨日
```bash
python scripts/diff_snapshots.py data/daily/2026-06-09.md data/daily/2026-06-08.md
```
输出新上榜、下榜、排名变化、黑马识别、题材分布对比。

### `new_deconstruction.py` — 生成拆解模板
```bash
python scripts/new_deconstruction.py 《逆袭狂少》 80 红果
```
在 `data/deconstructions/` 下生成空白拆解模板。
