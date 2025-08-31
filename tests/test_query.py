from unittest.mock import patch, MagicMock
from humapi.query import execute

def test_execute_httpbin_get_success():
    parsed = {
        "service": "httpbin",
        "endpoint": "/get",
        "method": "GET",
        "params": {"q": "hello"}
    }
    token = "tkn"

    with patch("humapi.query.requests.get") as mock_get:
        m = MagicMock()
        m.ok = True
        m.status_code = 200
        m.url = "https://httpbin.org/get?q=hello"
        m.json.return_value = {"args": {"q": "hello"}}
        mock_get.return_value = m

        res = execute(parsed, token)
        assert res["status"] == "success"
        assert res["status_code"] == 200
        assert "response" in res

def test_execute_github_get_error():
    parsed = {
        "service": "github",
        "endpoint": "/user",
        "method": "GET",
        "params": {}
    }
    token = "tkn"

    with patch("humapi.query.requests.get") as mock_get:
        m = MagicMock()
        m.ok = False
        m.status_code = 401
        m.url = "https://api.github.com/user"
        m.json.return_value = {"message": "Bad credentials"}
        mock_get.return_value = m

        res = execute(parsed, token)
        assert res["status"] == "error"
        assert res["status_code"] == 401
