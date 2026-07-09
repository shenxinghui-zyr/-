#!/usr/bin/env python3
"""
生成空白拆解报告模板。
用法：python new_deconstruction.py <剧名> <总集数> [平台]
"""
import sys
from pathlib import Path
from datetime import date


TEMPLATE = """# 《{title}》爆款拆解报告

## 元信息
- 剧名：{title}
- 平台：{platform}
- 题材：（参见 GENRE_TAGS.md 选择标签）
- 总集数：{episodes}
- 首播日期：YYYY-MM-DD
- 拆解日期：{today}
- 拆解人：
- 数据来源：[截图 / 链接 / 剧本]
- 是否完结：是 / 否 / 进行中
- 付费卡点集数：第 X 集

## 1. 一句话核心冲突
（用 1 句话说清核心冲突）

## 2. 主角设定
- **身份表面**：
- **身份真实**：
- **欲望**：
- **弱点**：
- **弧光**：

## 3. 主要对手 / 反派
| 角色 | 身份 | 行为模式 | 与主角关系 |
|---|---|---|---|
| | | | |

## 4. 整体结构

### 4.1 节拍分布（按集）
| 集数 | 核心冲突 | 情绪 | 卡点 | 类型 |
|---|---|---|---|---|
| 1 | | | | 钩子集 |
| 2 | | | | |
| ... | | | | |

### 4.2 关键节点
- **付费卡点**：第 X 集（卡在什么冲突）
- **首次大反转**：第 X 集
- **首次大爆发**：第 X 集
- **中期高潮**：第 X 集
- **终局**：第 X 集

## 5. 钩子分析

### 5.1 开篇钩子（前 3 秒）
- 形式：身份质疑 / 信息差 / 冲突预告 / 视觉冲击
- 实际内容：
- 效果评估：是 / 部分 / 否

### 5.2 各集钩子分布
- 第 1 集：
- 第 2 集：
- ...

## 6. 情绪曲线

### 6.1 单集情绪曲线（第 1 集）
```
0s    冲突开场
30s   冲突升级
60s   卡点（最大悬念）
```

### 6.2 整体情绪热力图
（用 ▓/░ 表达压抑-爽 的分布）

## 7. 转折点列表
- 第 X 集：（转折类型）
- 第 X 集：（转折类型）

## 8. 可复用叙事模块
- **场景 1**：（本剧出现集数）+ 关键要素
- **场景 2**：
- ...

## 9. 节奏与卡点评分
（参见 CHECKLIST.md 逐项打分）

| 维度 | 评分 (1-5) | 备注 |
|---|---|---|
| 钩子密度 | | |
| 爽点频率 | | |
| 卡点质量 | | |
| 节奏紧凑度 | | |
| 逻辑自洽 | | |
| 平台合规 | | |

## 10. 抽象为框架的候选
- 核心冲突模型：
- 适用题材组合：
- 建议沉淀为框架：新框架 / 更新 X 框架 / 不沉淀

## 11. 素材附录
- 截图路径：
- 关键台词：
- 关键场景：
"""


def main():
    if len(sys.argv) < 3:
        print("用法: python new_deconstruction.py <剧名> <总集数> [平台]")
        print("示例: python new_deconstruction.py 逆袭狂少 80 红果")
        sys.exit(1)

    title = sys.argv[1]
    episodes = sys.argv[2]
    platform = sys.argv[3] if len(sys.argv) > 3 else "红果"

    # 清洗剧名：去书名号、去除空格
    safe_title = title.replace("《", "").replace("》", "").replace(" ", "")

    content = TEMPLATE.format(
        title=title,
        platform=platform,
        episodes=episodes,
        today=date.today().isoformat(),
    )

    output_dir = Path(__file__).parent.parent / "data" / "deconstructions"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{safe_title}_{episodes}.md"

    if output_file.exists():
        print(f"⚠️  文件已存在: {output_file}")
        sys.exit(1)

    output_file.write_text(content, encoding="utf-8")
    print(f"✅ 已生成拆解模板: {output_file}")


if __name__ == "__main__":
    main()
