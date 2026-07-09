# hongguo-board-monitor

红果短剧榜单采集 + 趋势监测 + 爆款拆解 + 框架沉淀的完整 SOP Skill。

## 目录结构

```
hongguo-board-monitor/
├── SKILL.md              # 核心文件：4 阶段工作流 + 上下文加载策略
├── references/           # 模板与领域知识（按需加载）
│   ├── BOARD_SCHEMA.md   #   榜单字段标准
│   ├── GENRE_TAGS.md     #   红果题材标签体系
│   ├── TREND_REPORT.md   #   趋势报告模板
│   ├── DECONSTRUCTION.md #   拆解报告模板
│   ├── HOOKS.md          #   钩子模式库
│   ├── TROPES.md         #   爆款元素库
│   ├── FRAMEWORKS.md     # 框架库（运行时维护）
│   └── CHECKLIST.md      # 节奏与卡点质检清单
├── scripts/              # 辅助脚本
│   ├── validate_snapshot.py
│   ├── diff_snapshots.py
│   └── new_deconstruction.py
└── data/                 # 运行时数据
    ├── daily/            #   每日榜单快照
    ├── reports/          #   趋势报告
    ├── deconstructions/  #   单剧拆解
    └── frameworks/       #   框架历史快照
```

## 4 阶段流水线

1. **采集** → `data/daily/YYYY-MM-DD.md`
2. **监测** → `data/reports/YYYY-WXX.md` + 当日建议
3. **拆解** → `data/deconstructions/<剧名>_<集数>.md`
4. **框架沉淀** → 更新 `references/FRAMEWORKS.md`
5. **评估迭代** → 按同级目录 `../hongguo-board-monitor-evaluation/references/EVALUATION_CHECKLIST.md` 打分，必要时用 `create-skill` 跑 eval

## 快速开始

详见 `SKILL.md` 中的"每日 SOP"节。

## 触发关键词

红果榜单、采集榜单、监测趋势、分析榜单、拆解爆款、提取框架、爆款拆解、框架沉淀、今日红果、榜单 diff、黑马识别。
