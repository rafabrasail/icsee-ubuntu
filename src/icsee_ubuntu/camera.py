from dataclasses import dataclass
import socket
from urllib.parse import quote


def build_rtsp_url(ip: str, port: int, username: str, password: str, path: str) -> str:
    """Build an RTSP URL without leaking special characters in credentials."""
    auth = ""
    if username:
        auth = quote(username, safe="")
        if password:
            auth += ":" + quote(password, safe="")
        auth += "@"
    return f"rtsp://{auth}{ip}:{port}/{path.lstrip('/')}"


@dataclass(frozen=True)
class ProbeResult:
    reachable: bool
    label: str
    detail: str


class CameraProbe:
    def __init__(self, ip: str = "", port: int = 554, mock: bool = False):
        self.ip = ip
        self.port = port
        self.mock = mock

    def probe(self) -> ProbeResult:
        if self.mock:
            return ProbeResult(True, "Câmera simulada", "Modo mock ativo")
        try:
            with socket.create_connection((self.ip, self.port), timeout=2):
                return ProbeResult(True, "Câmera alcançável", f"TCP {self.ip}:{self.port}")
        except OSError as exc:
            return ProbeResult(False, "Câmera não alcançável", str(exc))
