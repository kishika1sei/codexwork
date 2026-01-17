PROMPT_TEMPLATES = {
    "Markdown生成": (
        "次の元テキストをMarkdown文書に整形してください。"
        "見出しや箇条書きなど構造が分かるようにし、"
        "Markdownのみを出力してください。\n\n{text}"
    ),
    "Mermaid生成": (
        "次の元テキストからUML図やクラス図をMermaidで表現してください。"
        "Mermaidコードのみを出力し、必要なら適切なdiagramタイプを選んでください。\n\n{text}"
    ),
}


def build_prompt(action: str, text: str) -> str:
    template = PROMPT_TEMPLATES.get(action)
    if not template:
        raise ValueError("Unsupported action")
    return template.format(text=text)
