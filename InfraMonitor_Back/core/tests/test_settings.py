def test_settings_loaded():
    from core import config

    # Ensure required settings are present and non-empty
    assert hasattr(config, "settings")
    assert config.settings.DATABASE_URL
    assert config.settings.SECRET_KEY
