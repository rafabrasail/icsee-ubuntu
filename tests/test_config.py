from pathlib import Path

from icsee_ubuntu.config import CameraConfig, load_config


def test_load_config_uses_env_file_and_mock_mode(tmp_path: Path):
    env = tmp_path / ".env"
    env.write_text("CAMERA_IP=192.168.3.77\nCAMERA_PORT=554\nCAMERA_USER=admin\nCAMERA_PASSWORD=secret\nCAMERA_MOCK=true\n")

    config = load_config(env)

    assert config == CameraConfig(
        ip="192.168.3.77",
        port=554,
        username="admin",
        password="secret",
        mock=True,
    )


def test_missing_ip_is_rejected(tmp_path: Path):
    env = tmp_path / ".env"
    env.write_text("CAMERA_MOCK=true\n")

    try:
        load_config(env)
    except ValueError as exc:
        assert "CAMERA_IP" in str(exc)
    else:
        raise AssertionError("missing CAMERA_IP must fail")
