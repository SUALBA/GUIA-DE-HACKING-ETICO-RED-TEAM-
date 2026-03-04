# 🛡️ Guía Avanzada: Windows Defender Firewall con Seguridad Avanzada

Esta guía ha sido diseñada como material de referencia profesional para estudiantes de ciberseguridad y analistas SOC. Cubre desde los conceptos fundamentales hasta técnicas avanzadas de administración, auditoría y endurecimiento (hardening) del sistema.

---

## 1. Arquitectura y Fundamentos

El **Windows Defender Firewall con Seguridad Avanzada (WfAS)** no es solo un filtro de paquetes básico; es un firewall de estado (stateful) que inspecciona el tráfico entrante y saliente basándose en reglas, perfiles y protocolos de seguridad IP (IPsec).

### 1.1 Perfiles de Red
Windows aplica diferentes conjuntos de reglas dependiendo de la red a la que esté conectado el equipo. La seguridad se basa en la **confianza**.

| Perfil | Descripción | Nivel de Seguridad Sugerido |
| :--- | :--- | :--- |
| **Dominio** | Se activa cuando el equipo está unido a un dominio de Active Directory y puede autenticarse con el controlador de dominio. | Moderado (confianza en la red corporativa). |
| **Privado** | Para redes domésticas o de oficina pequeña donde el usuario identifica la red como confiable. | Bajo-Moderado (permite descubrimiento de redes). |
| **Público** | Perfil por defecto para redes desconocidas (cafeterías, aeropuertos). | **Máximo** (bloquea casi todo el tráfico entrante). |

> **Nota de Seguridad:** Un error común de configuración es permitir tráfico en el perfil "Público" que solo debería estar en "Dominio". Los atacantes suelen buscar servicios expuestos en perfiles públicos.

---

## 2. Gestión de Reglas: Entrada vs. Salida

### 2.1 Reglas de Entrada (Inbound)
Controlan el tráfico que intenta acceder a servicios locales. En ciberseguridad, seguimos el principio de **Mínimo Privilegio**: todo lo que no esté explícitamente permitido, debe estar bloqueado.

*   **Puertos Críticos a Monitorear:**
    *   `3389` (RDP): Objetivo principal para ataques de fuerza bruta y movimiento lateral.
    *   `445` (SMB): Utilizado por exploits como EternalBlue y ransomware (WannaCry).
    *   `135-139` (NetBIOS/RPC): Información de enumeración del sistema.

### 2.2 Reglas de Salida (Outbound)
A menudo ignoradas, son vitales para detener la **exfiltración de datos** y la comunicación con servidores de **Comando y Control (C2)**.

*   **Estrategia SOC:** Bloquear por defecto todas las salidas y permitir solo puertos necesarios (80, 443, 53). Si un proceso desconocido intenta salir por el puerto `4444` (común en Metasploit), el firewall lo detendrá.

---

## 3. Administración mediante PowerShell (Nivel Pro)

Para un analista de ciberseguridad, la interfaz gráfica (GUI) es lenta. PowerShell permite automatizar auditorías y respuestas ante incidentes.

### Comandos Esenciales de Auditoría

| Acción | Comando PowerShell |
| :--- | :--- |
| **Listar reglas activas** | `Get-NetFirewallRule | Where-Object {$_.Enabled -eq 'True'}` |
| **Ver reglas de un puerto** | `Get-NetFirewallPortFilter | Where-Object {$_.LocalPort -eq 445} | Get-NetFirewallRule` |
| **Estado de los perfiles** | `Get-NetFirewallProfile` |
| **Ver reglas de bloqueo** | `Get-NetFirewallRule -Action Block` |

### Creación de Reglas de Emergencia
Si detectas un ataque en curso, puedes bloquear un puerto o IP instantáneamente:

```powershell
# Bloquear todo el tráfico entrante desde una IP sospechosa
New-NetFirewallRule -DisplayName "Bloqueo Ataque IP" -Direction Inbound -RemoteAddress "192.168.1.50" -Action Block

# Bloquear salida de un ejecutable malicioso detectado
New-NetFirewallRule -DisplayName "Bloqueo Malware" -Direction Outbound -Program "C:\Users\Public\malware.exe" -Action Block
```

---

## 4. Auditoría y Análisis de Logs (Mentalidad SOC)

El firewall no sirve de nada si no sabemos qué está bloqueando. Los logs de Windows Firewall son una mina de oro para la forense digital.

### 4.1 Configuración de Logs
Por defecto, el logging suele estar desactivado o limitado. Se recomienda habilitarlo para "Paquetes Descartados" (Dropped Packets).

*   **Ruta por defecto:** `%SystemRoot%\System32\LogFiles\Firewall\pfirewall.log`
*   **Comando para habilitar logs:**
    ```powershell
    Set-NetFirewallProfile -Profile Domain,Public,Private -LogFileName %SystemRoot%\System32\LogFiles\Firewall\pfirewall.log -LogDroppedPackets True -LogAllowedPackets True
    ```

### 4.2 Eventos Clave en el Visor de Eventos
Los eventos de seguridad del firewall se encuentran en: `Applications and Services Logs -> Microsoft -> Windows -> Windows Firewall with Advanced Security`.

| ID de Evento | Descripción | Significado en Ciberseguridad |
| :--- | :--- | :--- |
| **2004** | Se añadió una regla. | Posible persistencia de un atacante. |
| **2005** | Se modificó una regla. | Intento de debilitar la seguridad. |
| **2006** | Se eliminó una regla. | Intento de borrar huellas o deshabilitar servicios. |
| **4946** | Cambio en la lista de excepciones. | Alerta de cambios en la configuración del firewall. |

---

## 5. Hardening (Endurecimiento) del Firewall

Para un entorno profesional, sigue estas mejores prácticas de endurecimiento basadas en estándares **CIS (Center for Internet Security)**:

1.  **Bloqueo por Defecto:** Configurar todos los perfiles para que la acción por defecto sea `Block` en entrada y `Allow` en salida (restringiendo la salida gradualmente).
2.  **Deshabilitar Reglas Predefinidas:** Windows viene con muchas reglas de "Asistencia Remota" o "Xbox" activadas. Deshabilita todo lo que no sea estrictamente necesario para el rol del equipo.
3.  **Protección de la Configuración:** Asegurar que solo usuarios con privilegios de Administrador de Dominio puedan modificar las reglas mediante GPO (Group Policy Objects).
4.  **Uso de IPsec:** Para comunicaciones críticas entre servidores, utiliza reglas de **Seguridad de Conexión** que requieran autenticación y cifrado.

---

## 6. Ejemplo de Escenario de Ataque y Defensa

### El Ataque
Un atacante logra ejecución de código mediante un documento de Word malicioso (Phishing). Intenta abrir un puerto para una Reverse Shell.

```powershell
# Comando del atacante (intenta abrir el puerto 4444)
New-NetFirewallRule -DisplayName "WinUpdate" -Direction Inbound -Action Allow -Protocol TCP -LocalPort 4444
```

### La Defensa (Tu labor)
1.  **Detección:** El SIEM alerta del Evento ID `2004` (Nueva regla creada con nombre sospechoso "WinUpdate").
2.  **Análisis:** Verificas la regla: `Get-NetFirewallRule -DisplayName "WinUpdate"`.
3.  **Respuesta:** Eliminas la regla y bloqueas el puerto:
    ```powershell
    Remove-NetFirewallRule -DisplayName "WinUpdate"
    New-NetFirewallRule -DisplayName "Block 4444" -Direction Inbound -LocalPort 4444 -Protocol TCP -Action Block
    ```

---

> **Consejo Final:** Recuerda que el Firewall de Windows es la **última línea de defensa** en la red interna. Una configuración robusta aquí puede detener un ataque incluso si el antivirus falla.

© 2026 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 