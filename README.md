# Informe Técnico de Automatización de Red con Compliance Auditado

### 1. Objetivo del proyecto
Implementación automatizada y auditoría del ciclo de aprovisionamiento de infraestructura de red para la empresa DataCenter Sur SpA. El fin principal consiste en mitigar errores manuales mediante el despliegue estandarizado de configuraciones operativas basándose en directrices de compliance institucional.

### 2. Alcance
Configuración básica de parámetros globales esenciales, incluyendo el hostname corporativo, banner de advertencia de acceso, servidores de sincronización horaria mediante NTP, descripción identificativa en la interfaz WAN GigabitEthernet1 y el direccionamiento IPv4 lógico dentro de la interfaz Loopback 10 de gestión. Quedaron fuera del alcance las políticas de enrutamiento dinámico complejo o listas de control de acceso avanzado.

### 3. Infraestructura utilizada
* **Estación de Trabajo:** DEVASC VM (labvm) bajo entorno virtualizado Ubuntu Linux.
* **Dispositivo de Red Objetivo:** Router Cisco CSR1kv ejecutando el sistema operativo de red IOS-XE.
* **Software Core:** Ansible, pyATS Framework / Genie core, y Python 3 con librerías ncclient y requests.

### 4. Tecnologías empleadas y justificación
* **pyATS / Genie:** Empleado en las fases inicial y final para capturar la línea base operativa y realizar análisis automatizado de diferencias ("diff") directamente sobre estados funcionales del hardware.
* **Ansible:** Utilizado en el aprovisionamiento masivo debido a su motor declarativo e idempotente, garantizando que el router mantenga el estado deseado sin duplicar configuraciones CLI.
* **NETCONF:** Seleccionado como protocolo programático independiente de auditoría para verificar la correcta integración de los datos mediante árboles jerárquicos estructurados en XML nativo.
* **RESTCONF:** Utilizado para comprobar de forma complementaria recursos específicos de red de manera ágil usando peticiones API HTTPS con estructuras de datos codificadas en JSON.

### 5. Configuración aplicada
* **Código de Alumno:** 004D-02
* **Nombre de la Empresa:** DataCenter Sur SpA
* **Hostname Corporativo:** RTR-DCSUR
* **Dirección Loopback 10:** 10.4.2.1 / 255.255.255.0
* **Descripción de Interfaz WAN (Gi1):** Enlace-WAN-Valparaiso
* **Servidor de NTP:** 8.8.8.8

### 6. Resultados de validación
| Protocolo de Auditoría | Criterios Evaluados | Resultado Final |
| :--- | :--- | :--- |
| Validación vía NETCONF | 5 / 5 Atributos Correctos | **CONFORME** |
| Validación vía RESTCONF | 4 / 4 Atributos Correctos | **CONFORME** |

### 7. Conclusiones
El ciclo de automatización e infraestructura como código concluyó de manera exitosa. El enrutador corporativo de DataCenter Sur SpA cumple íntegramente con los estándares de compliance técnico establecidos, verificando programáticamente la consistencia de sus datos operacionales en el router. El dispositivo se declara en estado óptimo y es entregado formalmente al área de operaciones de red.
