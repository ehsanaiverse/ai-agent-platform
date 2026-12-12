from app.core.config import Settings


def _settings(database_url):
    return Settings(
        _env_file=None,
        GROQ_API_KEY="test-key",
        GROQ_MODEL="test-model",
        DATABASE_URL=database_url,
        APP_NAME="Hamraaz (test)",
    )


def test_render_style_postgresql_url_gets_psycopg_driver():
    s = _settings("postgresql://user:pass@host:5432/db")
    assert s.DATABASE_URL == "postgresql+psycopg://user:pass@host:5432/db"


def test_legacy_postgres_url_gets_psycopg_driver():
    s = _settings("postgres://user:pass@host:5432/db")
    assert s.DATABASE_URL == "postgresql+psycopg://user:pass@host:5432/db"


def test_explicit_driver_url_is_unchanged():
    url = "postgresql+psycopg://user:pass@host:5432/db"
    assert _settings(url).DATABASE_URL == url
