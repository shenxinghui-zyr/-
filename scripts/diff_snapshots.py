#!/usr/bin/env python3
"""
对比今日与昨日榜单快照，输出排名变化与黑马识别。
用法：python diff_snapshots.py <today_file> <yesterday_file>
"""
import sys
import re
from pathlib import Path


def parse_table(md_text: str) -> list:
    """解析 markdown 中的所有表格"""
    tables = []
    current_table = []
    in_table = False
    for line in md_text.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("|"):
            if in_table:
                tables.append(current_table)
                current_table = []
                in_table = False
            continue
        if "---" in stripped:
            # 分隔行忽略但不结束当前表
            continue
        current_table.append(stripped)
        in_table = True
    if current_table:
        tables.append(current_table)
    return tables


def extract_top50(path: Path) -> dict:
    """提取 Top 50 榜单为 {title: (rank, heat, genres)}"""
    text = path.read_text(encoding="utf-8")
    tables = parse_table(text)

    # 找 Top 50 节对应的表
    for i, table in enumerate(tables):
        if not table:
            continue
        header = [h.strip() for h in table[0].strip("|").split("|")]
        if "title" in header and "rank" in header and "heat" in header and "genres" in header:
            result = {}
            title_idx = header.index("title")
            rank_idx = header.index("rank")
            heat_idx = header.index("heat")
            genres_idx = header.index("genres")
            for row in table[2:]:
                cells = [c.strip() for c in row.strip("|").split("|")]
                if len(cells) <= max(title_idx, rank_idx, heat_idx, genres_idx):
                    continue
                title = cells[title_idx]
                try:
                    rank = int(cells[rank_idx])
                except ValueError:
                    continue
                try:
                    heat = float(cells[heat_idx]) if cells[heat_idx] != "null" else 0.0
                except ValueError:
                    heat = 0.0
                genres = cells[genres_idx]
                result[title] = (rank, heat, genres)
            return result
    return {}


def main():
    if len(sys.argv) != 3:
        print("用法: python diff_snapshots.py <today_file> <yesterday_file>")
        sys.exit(1)

    today = Path(sys.argv[1])
    yesterday = Path(sys.argv[2])

    if not today.exists():
        print(f"❌ 今日快照不存在: {today}")
        sys.exit(1)
    if not yesterday.exists():
        print(f"❌ 昨日快照不存在: {yesterday}")
        print("  （首次跑 diff 时可忽略此项，先建立今日基线）")
        sys.exit(0)

    today_data = extract_top50(today)
    yesterday_data = extract_top50(yesterday)

    if not today_data or not yesterday_data:
        print("❌ 无法从快照中提取 Top 50 数据，请检查表格格式")
        sys.exit(1)

    print(f"📊 榜单 diff: {yesterday.name} → {today.name}\n")

    # 1. 新上榜
    new_entries = set(today_data) - set(yesterday_data)
    if new_entries:
        print(f"🆕 新上榜 ({len(new_entries)} 部):")
        for title in sorted(new_entries, key=lambda t: today_data[t][0]):
            rank, heat, genres = today_data[title]
            print(f"  + {title} (排名 {rank}, 热度 {heat}, {genres})")

    # 2. 下榜
    dropped = set(yesterday_data) - set(today_data)
    if dropped:
        print(f"\n📉 下榜 ({len(dropped)} 部):")
        for title in sorted(dropped, key=lambda t: yesterday_data[t][0]):
            rank, heat, genres = yesterday_data[title]
            print(f"  - {title} (原排名 {rank}, 热度 {heat}, {genres})")

    # 3. 排名变化
    changes = []
    for title in today_data:
        if title in yesterday_data:
            t_rank = today_data[title][0]
            y_rank = yesterday_data[title][0]
            delta = y_rank - t_rank  # 正数表示上升
            if delta != 0:
                changes.append((title, delta, t_rank, today_data[title][1], today_data[title][2]))
    changes.sort(key=lambda x: -x[1])
    print(f"\n📈 排名变化 (Top {min(30, len(changes))}):")
    for title, delta, t_rank, heat, genres in changes[:30]:
        arrow = "↑" if delta > 0 else "↓"
        print(f"  {arrow} {title}: {arrow}{abs(delta)} 位 → 排名 {t_rank} (热度 {heat}, {genres})")

    # 黑马（上升 >20 位 且 进入 Top 30）
    print(f"\n🐎 黑马识别 (上升 >20 位):")
    dark_horses = [c for c in changes if c[1] > 20 and c[2] <= 30]
    if dark_horses:
        for title, delta, t_rank, heat, genres in dark_horses:
            print(f"  🐎 {title}: +{delta} 位 → 排名 {t_rank} (热度 {heat}, {genres})")
    else:
        print("  （无）")

    # 4. 整体 Top 10 变化率
    today_top10 = set(t for t, (r, _, _) in today_data.items() if r <= 10)
    yesterday_top10 = set(t for t, (r, _, _) in yesterday_data.items() if r <= 10)
    change_rate = len(today_top10 ^ yesterday_top10) / 10 * 100
    print(f"\n📊 头部稳定性: Top 10 变化率 {change_rate:.0f}%")

    # 5. 题材分布对比
    print(f"\n🎭 题材分布对比:")
    today_genres = {}
    yesterday_genres = {}
    for title, (_, _, genres_str) in today_data.items():
        for g in re.findall(r"[\u4e00-\u9fa5]+", genres_str):
            today_genres[g] = today_genres.get(g, 0) + 1
    for title, (_, _, genres_str) in yesterday_data.items():
        for g in re.findall(r"[\u4e00-\u9fa5]+", genres_str):
            yesterday_genres[g] = yesterday_genres.get(g, 0) + 1
    all_genres = set(today_genres) | set(yesterday_genres)
    for g in sorted(all_genres, key=lambda x: -today_genres.get(x, 0)):
        t = today_genres.get(g, 0)
        y = yesterday_genres.get(g, 0)
        delta = t - y
        arrow = "↑" if delta > 0 else ("↓" if delta < 0 else "→")
        print(f"  {g}: {y} → {t} {arrow}{abs(delta)}")


if __name__ == "__main__":
    main()
