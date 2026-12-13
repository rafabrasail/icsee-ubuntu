# iCSee Ubuntu

Cliente nativo para Ubuntu, inicialmente em modo mock.

## Executar

```bash
cd /home/rosenberg/Desktop/icsee-ubuntu
./run.sh
```

O destino da câmera fica em `.env`:

```env
CAMERA_IP=192.168.3.24
CAMERA_PORT=554
CAMERA_USER=
CAMERA_PASSWORD=
CAMERA_MOCK=false
```

Preencha `CAMERA_USER` e `CAMERA_PASSWORD` e use o botão **Abrir vídeo RTSP**. O cliente abre o `ffplay` com transporte TCP e o caminho `live/ch00_0`, que é compatível com a câmera encontrada na rede.

## Testes

```bash
python3 -m pytest -q
```
