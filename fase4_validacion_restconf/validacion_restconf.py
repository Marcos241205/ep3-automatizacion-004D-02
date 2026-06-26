import os, datetime, json, requests, yaml, urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def main():
    with open("../vars/vars_004D-02.yaml", "r") as f: 
        v = yaml.safe_load(f)
        
    auth = (v['router']['usuario'], v['router']['password'])
    hd = {"Accept": "application/yang-data+json"}
    base = f"https://{v['router']['ip']}/restconf/data"

    print("=== VALIDACION RESTCONF ===")
    print(f"Fecha: {datetime.datetime.now()} | VM: {os.uname()[1]}")
    print("===========================")
    os.makedirs("evidencias/responses", exist_ok=True)
    c = 0

    # 1. Hostname
    r1 = requests.get(f"{base}/Cisco-IOS-XE-native:native/hostname", auth=auth, headers=hd, verify=False)
    with open("evidencias/responses/get_hostname.json", "w") as f: json.dump(r1.json(), f, indent=2)
    if v['cliente']['hostname'] in r1.text: 
        print("[OK] Hostname verificado vía JSON.")
        c += 1
    else: print("[FAIL] Hostname")

    # 2. Loopback10
    r2 = requests.get(f"{base}/ietf-interfaces:interfaces/interface=Loopback10", auth=auth, headers=hd, verify=False)
    with open("evidencias/responses/get_loopback.json", "w") as f: json.dump(r2.json(), f, indent=2)
    if v['router']['loopback_ip'] in r2.text: 
        print("[OK] IP Loopback verificada vía JSON.")
        c += 1
    else: print("[FAIL] IP Loopback")

    # 3. Interface GigabitEthernet1
    r3 = requests.get(f"{base}/ietf-interfaces:interfaces/interface=GigabitEthernet1", auth=auth, headers=hd, verify=False)
    with open("evidencias/responses/get_interfaces.json", "w") as f: json.dump(r3.json(), f, indent=2)
    if v['router']['descripcion_wan'] in r3.text: 
        print("[OK] Descripción WAN verificada vía JSON.")
        c += 1
    else: print("[FAIL] Descripción WAN")

    # 4. NTP
    r4 = requests.get(f"{base}/Cisco-IOS-XE-native:native/ntp", auth=auth, headers=hd, verify=False)
    with open("evidencias/responses/get_ntp.json", "w") as f: json.dump(r4.json(), f, indent=2)
    if v['router']['ntp_server'] in r4.text: 
        print("[OK] Servidor NTP verificado vía JSON.")
        c += 1
    else: print("[FAIL] Servidor NTP")

    res = "CONFORME" if c == 4 else "NO CONFORME"
    print(f"\nRESULTADO GLOBAL: {res} ({c}/4 OK)")

if __name__ == "__main__":
    main()
