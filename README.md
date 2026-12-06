# ARGOS
este es un proyecto algo básico escrito en phyton, solo es un gestionador de IP conectadas a tu red wifi o housepot esto está en veta y si tienen sugerencias díganmelas :)

# ARGOS

Monitor sencillo en Python para detectar cambios de hosts activos en una red local o hotspot usando Nmap y listas de control (`whitelist.txt` y `blacklist.txt`).

## Requisitos

- Python 3.x
- Binario de **Nmap** instalado en el sistema
- Paquetes de Python: `python-nmap` y `netifaces`

### Instalación en Termux

```bash
pkg update && pkg upgrade -y
pkg install -y nmap python clang libffi openssl
pip install python-nmap netifaces
```

### Instalación en Linux (Debian / Ubuntu)

```bash
sudo apt update && sudo apt install -y nmap python3-nmap python3-netifaces python3-pip
```

### Instalación en Kali Linux

```bash
sudo apt update && sudo apt install -y nmap python3-nmap python3-netifaces python3-pip
```

## Uso

```bash
python3 ARGOS.py
```

Opciones del menú:
- `[1]` Iniciar monitoreo continuo (escaneo `-sn` cada 10 segundos sobre el rango detectado).
- `[2]` Agregar una IP a `whitelist.txt`.
- `[0]` Salir.

## Archivos generados

- `whitelist.txt`: IPs conocidas que no disparan alerta.
- `blacklist.txt`: IPs detectadas fuera de la lista blanca durante el monitoreo.

## Limitaciones conocidas

- Identifica dispositivos por IP, lo cual puede cambiar o repetirse en redes dinámicas.
- Solo detecta apariciones entre intervalos de escaneo, no el estado completo de la red desde cero.
- En entornos sin root (como Termux), el comportamiento de los escaneos depende de las restricciones del sistema y de la red.
- La detección automática de interfaz busca `wlan` o `ap`, por lo que en otras interfaces (como `eth0` o nombres predictivos en Linux/Kali) puede caer en el rango por defecto.

## Aviso legal

Úsalo únicamente en redes de tu propiedad o donde tengas autorización explícita.
