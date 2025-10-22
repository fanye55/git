from collections import defaultdict
from typing import List

def dedupe_header(columns: List[str]) -> List[str]:
    """处理重复列名：首列保留原名，后续加 .1/.2 后缀，保留原顺序"""
    seen_counts = defaultdict(int)
    result: List[str] = []
    for col in columns:
        count = seen_counts[col]
        if count == 0:
            result.append(col)
        else:
            result.append(f"{col}.{count}")
        seen_counts[col] += 1
    return result

# 新增文档 3 要求的“额外功能”（示例：批量去重）
def batch_dedupe(columns_list: List[List[str]]) -> List[List[str]]:
    return [dedupe_header(cols) for cols in columns_list]