from django.shortcuts import render

from llm.service import LlmService


def index(request):
    text = ""
    action = ""
    result = ""
    error_message = ""
    session = getattr(request, "session", None)
    history = session.get("history", []) if session else []
    allowed_actions = {"Markdown生成", "Mermaid生成"}

    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        action = request.POST.get("action", "")
        if text and action in allowed_actions:
            try:
                result = LlmService().generate(action, text)
                history_entry = {
                    "action": action,
                    "text": text,
                    "result": result,
                }
                history = [history_entry] + history
                history = history[:5]
                if session is not None:
                    session["history"] = history
            except Exception:
                error_message = "LLMの呼び出しに失敗しました。設定やAPIキーをご確認ください。"
        elif action and action not in allowed_actions:
            error_message = "対応していない操作です。"
        else:
            error_message = "テキストを入力し、操作ボタンを選んでください。"

    context = {
        "text": text,
        "action": action,
        "result": result,
        "error_message": error_message,
        "history": history,
    }
    return render(request, "editor/index.html", context)
