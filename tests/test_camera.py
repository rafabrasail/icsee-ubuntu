from icsee_ubuntu.camera import CameraProbe
from icsee_ubuntu.camera import build_rtsp_url


def test_mock_probe_returns_healthy_camera():
    result = CameraProbe(mock=True).probe()

    assert result.reachable is True
    assert result.label == "Câmera simulada"
    assert result.detail == "Modo mock ativo"


def test_build_rtsp_url_encodes_credentials():
    assert build_rtsp_url("192.168.3.24", 554, "user", "p@ss", "live/ch00_0") == (
        "rtsp://user:p%40ss@192.168.3.24:554/live/ch00_0"
    )
