# Informe Técnico de Automatización de Red con Compliance Auditado

### 1. Objetivo del proyecto
[cite_start]Implementación automatizada y auditoría del ciclo de aprovisionamiento de infraestructura de red para la empresa DataCenter Sur SpA[cite: 10, 21, 26]. [cite_start]El fin principal consiste en mitigar errores manuales mediante el despliegue estandarizado de configuraciones operativas basándose en directrices de compliance institucional[cite: 12, 17, 240].

### 2. Alcance
[cite_start]Configuración básica de parámetros globales esenciales, incluyendo el hostname corporativo, banner de advertencia de acceso, servidores de sincronización horaria mediante NTP, descripción identificativa en la interfaz WAN GigabitEthernet1 y el direccionamiento IPv4 lógico dentro de la interfaz Loopback 10 de gestión[cite: 26, 145, 146, 147, 148, 149]. Quedaron fuera del alcance las políticas de enrutamiento dinámico complejo o listas de control de acceso avanzado.

### 3. Infraestructura utilizada
* [cite_start]**Estación de Trabajo:** DEVASC VM (labvm) bajo entorno virtualizado Ubuntu Linux[cite: 20].
* [cite_start]**Dispositivo de Red Objetivo:** Router Cisco CSR1kv ejecutando el sistema operativo de red IOS-XE[cite: 20].
* [cite_start]**Software Core:** Ansible, pyATS Framework / Genie core, y Python 3 con librerías ncclient y requests[cite: 79, 126, 172, 207, 238].

### 4. Tecnologías empleadas y justificación
* [cite_start]**pyATS / Genie:** Empleado en las fases inicial y final para capturar la línea base operativa y realizar análisis automatizado de diferencias ("diff") directamente sobre estados funcionales del hardware[cite: 80, 81, 240, 243, 245].
* [cite_start]**Ansible:** Utilizado en el aprovisionamiento masivo debido a su motor declarativo e idempotente, garantizando que el router mantenga el estado deseado sin duplicar configuraciones CLI[cite: 127, 129].
* [cite_start]**NETCONF:** Seleccionado como protocolo programático independiente de auditoría para verificar la correcta integración de los datos mediante árboles jerárquicos estructurados en XML nativo[cite: 15, 173, 175].
* [cite_start]**RESTCONF:** Utilizado para comprobar de forma complementaria recursos específicos de red de manera ágil usando peticiones API HTTPS con estructuras de datos codificadas en JSON[cite: 16, 208].

### 5. Configuración aplicada
* [cite_start]**Código de Alumno:** 004D-02 [cite: 25]
* [cite_start]**Nombre de la Empresa:** DataCenter Sur SpA [cite: 26]
* [cite_start]**Hostname Corporativo:** RTR-DCSUR [cite: 26]
* [cite_start]**Dirección Loopback 10:** 10.4.2.1 / 255.255.255.0 [cite: 26]
* [cite_start]**Descripción de Interfaz WAN (Gi1):** Enlace-WAN-Valparaiso [cite: 26]
* [cite_start]**Servidor de NTP:** 8.8.8.8 [cite: 26]

### 6. Results de validación
| Protocolo de Auditoría | Criterios Evaluados | Resultado Final |
| :--- | :--- | :--- |
| Validación vía NETCONF | 5 / 5 Atributos Correctos | [cite_start]**CONFORME** [cite: 194, 197]|
| Validación vía RESTCONF | 4 / 4 Atributos Correctos | [cite_start]**CONFORME** [cite: 228, 235]|

### 7. Conclusiones
El ciclo de automatización e infraestructura como código concluyó de manera exitosa. [cite_start]El enrutador corporativo de DataCenter Sur SpA cumple íntegramente con los estándares de compliance técnico establecidos, verificando programáticamente la consistencia de sus datos operacionales en el router[cite: 17, 173]. [cite_start]El dispositivo se declara en estado óptimo y es entregado formalmente al área de operaciones de red[cite: 240].
