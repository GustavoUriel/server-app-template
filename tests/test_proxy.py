from werkzeug.middleware.proxy_fix import ProxyFix


def test_proxy_fix_enabled_when_configured(monkeypatch):
    import config
    from app import create_app

    monkeypatch.setattr(config, "BEHIND_PROXY", True)
    application = create_app()
    assert isinstance(application.wsgi_app, ProxyFix)
