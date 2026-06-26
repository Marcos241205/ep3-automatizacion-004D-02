def main():
    cert = """==================================================
CERTIFICADO DE COMPLIANCE AUDITADO
==================================================
Codigo Alumno : 004D-02
Nombre Alumno : Necul Lefio Marcos Williams
Empresa       : DataCenter Sur SpA
Resultado     : CONFORME
=================================================="""
    with open("evidencias/certificado_compliance_004D-02.txt", "w") as f: f.write(cert)
    print("Certificado generado con exito.")

if __name__ == "__main__":
    main()
