import pytest
from app.app import dedupe_header, batch_dedupe

# 测试基础去重场景
def test_dedupe_basic():
    assert dedupe_header(["id", "name", "id"]) == ["id", "name", "id.1"]

# 测试全重复场景
def test_dedupe_all_duplicate():
    assert dedupe_header(["age", "age", "age"]) == ["age", "age.1", "age.2"]

# 测试空列表（边界场景）
def test_dedupe_empty():
    assert dedupe_header([]) == []

# 测试批量去重（新增功能）
def test_batch_dedupe():
    input_data = [["id", "name"], ["name", "age", "name"]]
    expected = [["id", "name"], ["name", "age", "name.1"]]
    assert batch_dedupe(input_data) == expected