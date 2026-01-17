import django
from django.test import RequestFactory


def test_index_get():
    django.setup()
    from editor.views import index

    request = RequestFactory().get("/")
    response = index(request)
    assert response.status_code == 200
    assert "Markdownジェネレーター" in response.content.decode("utf-8")
