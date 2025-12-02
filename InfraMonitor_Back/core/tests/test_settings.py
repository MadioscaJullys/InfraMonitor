def test_settings_loaded():
    from core import config

    assert hasattr(config, "settings")
    assert config.settings.DATABASE_URL
    assert config.settings.SECRET_KEY
