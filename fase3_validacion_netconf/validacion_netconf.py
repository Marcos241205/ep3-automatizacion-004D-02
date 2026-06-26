import os, datetime, yaml
import xml.etree.ElementTree as ET
from ncclient import manager

def cargar_vars():
    with open("../vars/vars_004D-02.yaml", "r") as f:
        return yaml.safe_load(f)

def main():
    v = cargar_vars()
    print("=== VALIDACION NETCONF ===")
    print(f"Script: validacion_netconf.py | Fecha: {datetime.datetime.now()} | VM: {os.uname()[1]}")
    print("==========================")

    filtro = """
    <filter>
      <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native"/>
    </filter>
    """
    try:
        with manager.connect(host=v['router']['ip'], port=830, username=v['router']['usuario'], password=v['router']['password'], hostkey_verify=False, allow_agent=False, look_for_keys=False) as m:
            reply = m.get_config(source='running', filter=filtro)
            os.makedirs("evidencias", exist_ok=True)
            with open("evidencias/rpc_reply_raw.xml", "w") as f:
                f.write(reply.xml)
            
            c = 0
            if v['cliente']['hostname'] in reply.xml: print("[OK] Hostname Corporativo coincide."); c+=1
            else: print("[FAIL] Hostname Corporativo")
            if v['router']['loopback_ip'] in reply.xml: print("[OK] IP Loopback coincide."); c+=1
            else: print("[FAIL] IP Loopback")
            if v['router']['loopback_mask'] in reply.xml: print("[OK] Mascara Loopback coincide."); c+=1
            else: print("[FAIL] Mascara Loopback")
            if v['router']['descripcion_wan'] in reply.xml: print("[OK] Descripcion WAN coincide."); c+=1
            else: print("[FAIL] Descripcion WAN")
            if v['router']['ntp_server'] in reply.xml: print("[OK] Servidor NTP coincide."); c+=1
            else: print("[FAIL] Servidor NTP")

            res = "CONFORME" if c == 5 else "NO CONFORME"
            print(f"\nRESULTADO GLOBAL: {res} ({c}/5 OK)")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
