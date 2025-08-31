import requests
from humapi.utils import mask_token, retry_request

def test_mask_token():
    assert mask_token(None) == ""
    assert mask_token("") == ""
    assert mask_token("a") == "*"
    assert mask_token("abc") == "a**"
    assert mask_token("abcdef") == "a*****"
    assert mask_token("abcdefg").startswith("abc") and mask_token("abcdefg").endswith("efg")

def test_retry_request_success():
    calls = {"n": 0}
    def ok():
        calls["n"] += 1
        class R: status_code=200
        return R()
    r = retry_request(ok, retries=2)
    assert calls["n"] == 1

def test_retry_request_retries_then_raises():
    calls = {"n": 0}
    def boom():
        calls["n"] += 1
        raise requests.RequestException("net err")
    try:
        retry_request(boom, retries=2, delay=0.01, backoff=1.0)
        assert False, "should have raised"
    except requests.RequestException:
        pass
    assert calls["n"] == 2
