from aiquotabar import providers


def test_fetch_deepseek_parses_balance(monkeypatch):
    def fake_api_get(url, headers, cookies=None, keep_cf=False):
        assert url == "https://api.deepseek.com/user/balance"
        assert headers["Authorization"] == "Bearer test-key"
        return {
            "is_available": True,
            "balance_infos": [
                {
                    "currency": "CNY",
                    "total_balance": "110.00",
                    "granted_balance": "10.00",
                    "topped_up_balance": "100.00",
                }
            ],
        }

    monkeypatch.setattr(providers, "_api_get", fake_api_get)
    data = providers.fetch_deepseek("test-key")

    assert data.name == "DeepSeek"
    assert data.balance == 110.0
    assert data.currency == "CNY"
    assert data.error is None


def test_fetch_deepseek_usd_and_string_amount(monkeypatch):
    monkeypatch.setattr(
        providers,
        "_api_get",
        lambda url, headers, cookies=None, keep_cf=False: {
            "is_available": True,
            "balance_infos": [{"currency": "USD", "total_balance": "5.50"}],
        },
    )

    data = providers.fetch_deepseek("k")

    assert data.balance == 5.5
    assert data.currency == "USD"
    assert data.error is None


def test_fetch_deepseek_unavailable(monkeypatch):
    monkeypatch.setattr(
        providers,
        "_api_get",
        lambda url, headers, cookies=None, keep_cf=False: {
            "is_available": False,
            "balance_infos": [{"currency": "CNY", "total_balance": "1.00"}],
        },
    )

    data = providers.fetch_deepseek("k")

    assert data.name == "DeepSeek"
    assert data.balance is None
    assert data.error == "Unavailable"


def test_fetch_deepseek_empty_balance_infos(monkeypatch):
    monkeypatch.setattr(
        providers,
        "_api_get",
        lambda url, headers, cookies=None, keep_cf=False: {
            "is_available": True,
            "balance_infos": [],
        },
    )

    data = providers.fetch_deepseek("k")

    assert data.name == "DeepSeek"
    assert data.balance is None
    assert data.error == "No balance info"


def test_fetch_deepseek_invalid_key_returns_error(monkeypatch):
    def fake_api_get(url, headers, cookies=None, keep_cf=False):
        raise RuntimeError("HTTP 401 Unauthorized")

    monkeypatch.setattr(providers, "_api_get", fake_api_get)
    data = providers.fetch_deepseek("bad-key")

    assert data.name == "DeepSeek"
    assert data.balance is None
    assert data.error
    assert "401" in data.error
