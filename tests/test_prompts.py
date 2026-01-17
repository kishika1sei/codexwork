import pytest

from llm.prompts import build_prompt


def test_build_prompt_markdown():
    prompt = build_prompt("Markdown生成", "テスト文章")
    assert "Markdown" in prompt
    assert "テスト文章" in prompt


def test_build_prompt_mermaid():
    prompt = build_prompt("Mermaid生成", "テスト文章")
    assert "Mermaid" in prompt
    assert "テスト文章" in prompt


def test_build_prompt_invalid_action():
    with pytest.raises(ValueError):
        build_prompt("不明", "テスト")
