#!/usr/bin/env python3
"""
校验每日榜单快照（data/daily/YYYY-MM-DD.md）的字段完整性。
按节区分必填字段：Top 50 严格，飙升榜/新剧榜 简化。
用法：python validate_snapshot.py <snapshot_file>
"""
import sys
import re
from pathlib import Path


REQUIRED_BY_SECTION = {
    "Top 50 热播榜": ["rank", "title", "platform", "genres", "episodes", "heat", "delta_rank", "tags"],
    "飙升榜": ["rank", "title", "delta_rank", "heat", "genres"],
    "新剧榜": ["rank", "title", "premiere_date", "heat", "genres"],
}
VALID_GENRES_PATH = Path(__file__).parent.parent / "references" / "GENRE_TAGS.md"


def load_valid_genres() -> set:
    """从 GENRE_TAGS.md 提取有效标签集"""
    if not VALID_GENRES_PATH.exists():
        return set()
    text = VALID_GENRES_PATH.read_text(encoding="utf-8")
    return set(re.findall(r"`([\u4e00-\u9fa5]+)`", text))


def parse_table(text_block: str) -> list:
    """从文本块中解析所有表格（每行以 | 开头且非分隔行）"""
    tables = []
    current_table = []
    in_table = False
    for line in text_block.split("\n"):
        stripped = line.strip()
        if not stripped.startswith("|"):
            if in_table:
                tables.append(current_table)
                current_table = []
                in_table = False
            continue
        if "---" in stripped:
            # 分隔行，忽略但不结束当前表
            continue
        current_table.append(stripped)
        in_table = True
    if current_table:
        tables.append(current_table)
    return tables


def split_by_sections(md_text: str) -> dict:
    """按 ## 节标题切分 markdown"""
    sections = {}
    current_title = None
    current_body = []
    for line in md_text.split("\n"):
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            if current_title is not None:
                sections[current_title] = "\n".join(current_body)
            current_title = m.group(1).strip()
            current_body = []
        else:
            current_body.append(line)
    if current_title is not None:
        sections[current_title] = "\n".join(current_body)
    return sections


def check_section(section_title: str, section_body: str, valid_genres: set) -> list:
    """校验单个节"""
    errors = []
    if section_title not in REQUIRED_BY_SECTION:
        return errors
    required = REQUIRED_BY_SECTION[section_title]
    tables = parse_table(section_body)
    for i, table in enumerate(tables):
        if not table:
            continue
        header = [h.strip() for h in table[0].strip("|").split("|")]
        missing = [f for f in required if f not in header]
        if missing:
            errors.append(f"[{section_title}] 表 {i + 1} 缺少必填字段: {missing}")
            continue
        # genres 标签合法性
        if "genres" in header and valid_genres:
            genres_idx = header.index("genres")
            for row_idx, row in enumerate(table[2:], start=3):  # 跳过表头 + 分隔行
                cells = [c.strip() for c in row.strip("|").split("|")]
                if len(cells) <= genres_idx:
                    continue
                row_genres = re.findall(r"[\u4e00-\u9fa5]+", cells[genres_idx])
                unknown = [g for g in row_genres if g not in valid_genres]
                if unknown:
                    errors.append(f"[{section_title}] 第 {row_idx} 行包含未识别标签: {unknown} (在 GENRE_TAGS.md 中未找到)")
    return errors


def check_snapshot(path: Path) -> list:
    """返回错误列表（空列表表示通过）"""
    if not path.exists():
        return [f"文件不存在: {path}"]
    text = path.read_text(encoding="utf-8")
    valid_genres = load_valid_genres()
    sections = split_by_sections(text)
    if not sections:
        return ["未发现任何 ## 节，请按 BOARD_SCHEMA.md 结构组织内容"]
    errors = []
    for title, body in sections.items():
        errors.extend(check_section(title, body, valid_genres))
    return errors


def main():
    if len(sys.argv) != 2:
        print("用法: python validate_snapshot.py <snapshot_file>")
        sys.exit(1)
    path = Path(sys.argv[1])
    errors = check_snapshot(path)
    if errors:
        print(f"❌ 校验失败: {path}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        print(f"✅ 校验通过: {path}")
        sys.exit(0)


if __name__ == "__main__":
    main()
