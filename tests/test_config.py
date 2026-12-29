from status.config import Settings


def test_settings_read_prefixed_environment(monkeypatch):
    monkeypatch.setenv("STATUS_FACE_HOST", "test.example.invalid")
    monkeypatch.setenv("STATUS_SSH_PORT", "2222")
    monkeypatch.setenv("STATUS_MIN_REFRESH_INTERVAL", "45")
    monkeypatch.setenv("STATUS_SHOW_RECOVERED", "false")

    config = Settings(_env_file=None)

    assert config.face_host == "test.example.invalid"
    assert config.ssh_port == 2222
    assert config.min_refresh_interval == 45
    assert config.show_recovered is False
