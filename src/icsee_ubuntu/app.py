from pathlib import Path
import subprocess
import tkinter as tk
from tkinter import ttk

from .camera import CameraProbe
from .camera import build_rtsp_url
from .config import load_config


class CameraApp:
    def __init__(self, root: tk.Tk, env_path: Path):
        self.root = root
        self.root.title("iCSee Ubuntu — Cliente nativo")
        self.root.geometry("900x560")
        self.config = load_config(env_path)
        self.probe = CameraProbe(
            self.config.ip, self.config.port, mock=self.config.mock
        )

        frame = ttk.Frame(root, padding=18)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="iCSee Ubuntu", font=("Sans", 20, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Cliente nativo — vídeo RTSP/ONVIF").pack(anchor="w", pady=(0, 18))

        self.status = tk.StringVar(value="Pronto")
        ttk.Label(frame, textvariable=self.status, font=("Sans", 14)).pack(anchor="w")
        self.details = tk.StringVar(value=f"Destino configurado: {self.config.ip}:{self.config.port}")
        ttk.Label(frame, textvariable=self.details).pack(anchor="w", pady=(6, 18))

        video = tk.Frame(frame, background="#20242b", height=350)
        video.pack(fill="both", expand=True)
        video.pack_propagate(False)
        ttk.Label(video, text="Área de vídeo\n\nRTSP será conectado aqui", foreground="white", background="#20242b", anchor="center").pack(fill="both", expand=True)

        ttk.Button(frame, text="Testar câmera", command=self.test_camera).pack(anchor="e", pady=(16, 0))
        ttk.Button(frame, text="Abrir vídeo RTSP", command=self.open_video).pack(anchor="e", pady=(8, 0))

    def test_camera(self):
        result = self.probe.probe()
        self.status.set(("● " if result.reachable else "● ") + result.label)
        self.details.set(result.detail)

    def open_video(self):
        url = build_rtsp_url(
            self.config.ip,
            self.config.port,
            self.config.username,
            self.config.password,
            "live/ch00_0",
        )
        subprocess.Popen(["ffplay", "-rtsp_transport", "tcp", "-window_title", "iCSee Ubuntu", url])
        self.status.set("● Vídeo RTSP aberto")
        self.details.set("Caminho: live/ch00_0 (transporte TCP)")


def main():
    root = tk.Tk()
    CameraApp(root, Path(__file__).parents[2] / ".env")
    root.mainloop()


if __name__ == "__main__":
    main()
