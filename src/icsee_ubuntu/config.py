from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CameraConfig:
    ip: str
    port: int
    username: str
    password: str
    mock: bool = False


def _read_env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def load_config(path: Path) -> CameraConfig:
    values = _read_env(path)
    ip = values.get("CAMERA_IP", "").strip()
    if not ip:
        raise ValueError("CAMERA_IP é obrigatório no arquivo .env")
    try:
        port = int(values.get("CAMERA_PORT", "554"))
    except ValueError as exc:
        raise ValueError("CAMERA_PORT deve ser um número") from exc
    return CameraConfig(
        ip=ip,
        port=port,
        username=values.get("CAMERA_USER", ""),
        password=values.get("CAMERA_PASSWORD", ""),
        mock=values.get("CAMERA_MOCK", "false").lower() in {"1", "true", "yes"},
    )
