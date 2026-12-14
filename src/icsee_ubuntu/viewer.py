from pathlib import Path
import subprocess

from .camera import build_rtsp_url
from .config import load_config


def main() -> None:
    config = load_config(Path(__file__).parents[2] / ".env")
    url = build_rtsp_url(
        config.ip, config.port, config.username, config.password, "live/ch00_0"
    )
    subprocess.run([
        "ffplay",
        "-rtsp_transport", "tcp",
        "-fflags", "nobuffer",
        "-flags", "low_delay",
        "-framedrop",
        "-threads", "2",
        "-an",
        "-vf", "scale=1280:-2",
        "-window_title", "iCSee — câmera ao vivo",
        url,
    ], check=False)


if __name__ == "__main__":
    main()