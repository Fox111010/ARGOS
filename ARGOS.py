import nmap
import time
import os
import sys
import netifaces

# --- Configuración Dinámica ---
nm = nmap.PortScanner()
archivo_blanco = "whitelist.txt"
archivo_negro = "blacklist.txt"

def obtener_rango_red():
    """Detecta automáticamente el rango de IP de la red activa (Wi-Fi o Hotspot)"""
    try:
        # Buscamos la interfaz activa (usualmente wlan0 en Android)
        interfaces = netifaces.interfaces()
        for iface in interfaces:
            if 'wlan' in iface or 'ap' in iface: # ap0 suele ser el punto de acceso
                addrs = netifaces.ifaddresses(iface)
                if netifaces.AF_INET in addrs:
                    ip = addrs[netifaces.AF_INET][0]['addr']
                    # Convertimos la IP (ej. 192.168.43.1) en rango (192.168.43.0/24)
                    base_ip = ".".join(ip.split(".")[:-1]) + ".0/24"
                    return base_ip
        return "192.168.1.0/24" # Valor por defecto si falla la detección
    except:
        return "192.168.1.0/24"

def mostrar_banner():
    banner = """
           . .¬%ii%o, .
        . :iS$$$$$$$SSIi: .
      . iS$$$$Z$$$$$$$SIib: .
     ji$$$$Z$S$$$$$$$$SSISI: .
    :iIS$$$$$$S$$SI?:ii?iSii: .
   j'°?$$i:4$k??:i;iISiiiiiiii:
   ?      Id?     '?b·::iISii::
   j._,'?SL        j$ -::i?i::
   $$:  ?$$p,.j$$L_,.:i::
     ?i, ;$$$ª4$$$?ª', .::
      :$j$%k:: . :.d7 -'
       -i.ib^:· - iS?
        ,         .$S:
        ,     -\,d$S7'
        ?i:.\,oi$S7°
         j$iS$SI?ª'
          '^ººªJ'-
    --------------------------
    MODO: DETECCIÓN AUTOMÁTICA
    [1] INICIAR MONITOREO
    [2] AGREGAR A LISTA BLANCA
    [0] SALIR
    --------------------------
    """
    print(banner)

def monitorear():
    rango = obtener_rango_red()
    print(f"\n[+] Red detectada: {rango}")
    print("[+] Escaneando cada 10 segundos... (Ctrl+C para volver)")
    
    try:
        nm.scan(hosts=rango, arguments='-sn')
        dispositivos_hace_10_seg = set(nm.all_hosts())
        
        while True:
            time.sleep(10)
            nm.scan(hosts=rango, arguments='-sn')
            dispositivos_ahora = set(nm.all_hosts())
            whitelist = set()
            if os.path.exists(archivo_blanco):
                with open(archivo_blanco, "r") as f:
                    whitelist = set(line.strip() for line in f if line.strip())

            nuevos = dispositivos_ahora - dispositivos_hace_10_seg
            
            if nuevos:
                for ip in nuevos:
                    if ip not in whitelist:
                        print(f"\n[ALERTA] ¡Intruso en tu Hotspot!: {ip}")
                        with open(archivo_negro, "a") as f:
                            f.write(ip + "\n")
                    else:
                        print(f"\n[OK] Dispositivo conocido: {ip}")
            
            dispositivos_hace_10_seg = dispositivos_ahora
            print(".", end="", flush=True)
            
    except KeyboardInterrupt:
        print("\n\n[!] Detenido.")

# --- Bucle de Menú ---
while True:
    os.system('clear')
    mostrar_banner()
    op = input("Selecciona: ")
    if op == "1": monitorear()
    elif op == "2":
        ip_w = input("IP para Whitelist: ")
        with open(archivo_blanco, "a") as f: f.write(ip_w + "\n")
    elif op == "0": break
