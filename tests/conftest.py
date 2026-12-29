import pytest

from status import mikrotik_client, poller
from status.config import Settings


@pytest.fixture
def settings(monkeypatch):
    config = Settings(
        _env_file=None,
        face_host="router.example.invalid",
        known_hosts_path="",
        min_refresh_interval=10,
        ping_count=3,
        poll_interval_seconds=15,
        routing_table="remote",
        show_recovered=True,
        ssh_key_path="/test/router.key",
        ssh_port=2222,
        ssh_timeout_seconds=5,
        ssh_username="status-test",
        tunnel_network="10.0.0.0/24",
    )
    monkeypatch.setattr(mikrotik_client, "settings", config)
    monkeypatch.setattr(poller, "settings", config)
    return config
