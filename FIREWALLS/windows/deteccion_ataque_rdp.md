# 🔍 Cómo Detectar un Ataque RDP en Logs (Paso a Paso)
## Guía práctica para análisis SOC en entornos Windows

---

# 🎯 Objetivo

Aprender a identificar un posible ataque contra **RDP (Remote Desktop Protocol)** mediante el análisis de logs de Windows.

Puerto por defecto:
3389/TCP


---

# 🧠 ¿Qué estamos buscando?

Un ataque RDP típico suele seguir este patrón:

1. Muchos intentos fallidos de login (fuerza bruta)
2. Un login exitoso
3. Creación de procesos sospechosos
4. Elevación de privilegios o movimientos laterales

Vamos paso por paso.

---

# 1️⃣ Detectar intentos fallidos (Evento 4625)

## 📌 Evento clave:
Event ID 4625


Significa:
> An account failed to log on.

## 🔎 Dónde verlo:
Event Viewer → Windows Logs → Security

O en PowerShell:

```powershell
Get-WinEvent -FilterHashtable @{LogName="Security"; ID=4625}
🧩 Qué revisar dentro del evento:
Account Name

Logon Type

Source Network Address

Failure Reason

🎯 Logon Type importante para RDP
Logon Type 10 = RemoteInteractive (RDP)
Si ves muchos 4625 con:

Logon Type 10

Desde la misma IP

En pocos segundos

🚨 Probable fuerza bruta.

2️⃣ Buscar login exitoso (Evento 4624)
📌 Evento clave:
Event ID 4624
Significa:

An account was successfully logged on.

Filtrar por Logon Type 10:

Get-WinEvent -FilterHashtable @{LogName="Security"; ID=4624} | Where-Object {$_.Message -match "Logon Type:\s+10"}
🔥 Señal crítica
Secuencia sospechosa:

4625
4625
4625
4625
4624  ← éxito
Esto suele indicar que el atacante adivinó la contraseña.

3️⃣ Ver privilegios especiales (Evento 4672)
📌 Evento clave:
Event ID 4672
Significa:

Special privileges assigned to new logon.

Si después del 4624 aparece un 4672 con:

Cuenta Administrator

O usuario con privilegios elevados

⚠️ El atacante puede tener control administrativo.

4️⃣ Creación de procesos sospechosos (Evento 4688)
📌 Evento clave:
Event ID 4688
Significa:

A new process has been created.

Buscar procesos como:

cmd.exe

powershell.exe

net.exe

whoami.exe

mimikatz.exe

herramientas desconocidas en AppData o Temp

Ejemplo en PowerShell:

Get-WinEvent -FilterHashtable @{LogName="Security"; ID=4688}
5️⃣ Ver actividad posterior al acceso
Después del login RDP sospechoso, revisar:

Creación de usuarios nuevos (4720)

Cambio de contraseñas (4723)

Añadir usuario a grupo admin (4728)

Instalación de servicios

Tareas programadas nuevas

🧪 Caso práctico simplificado
Ejemplo de timeline:

Hora	Evento	Interpretación
03:14	4625	Intento fallido
03:14	4625	Fuerza bruta
03:15	4624	Login exitoso
03:15	4672	Privilegios admin
03:16	4688	powershell.exe ejecutado
03:18	4720	Usuario creado
📌 Esto ya es incidente confirmado.

🛡️ Cómo automatizar detección
En entorno profesional se configuran alertas cuando:

Más de X intentos fallidos en Y minutos

Logon Type 10 desde IP externa

Login fuera de horario laboral

Login admin desde país inesperado

Herramientas comunes:

SIEM (Splunk, Wazuh, Sentinel)

Sysmon para mayor visibilidad

EDR con detección de comportamiento

🚨 Indicadores claros de ataque RDP
✔ Muchos 4625 consecutivos
✔ Logon Type 10
✔ IP externa desconocida
✔ Login admin
✔ Procesos administrativos posteriores
✔ Movimiento lateral

🎯 Buenas prácticas defensivas
No exponer 3389 a Internet

Usar VPN

Activar MFA

Habilitar Network Level Authentication (NLA)

Política de bloqueo tras intentos fallidos

Monitorización activa de eventos 4624/4625

🧠 Mentalidad SOC
Un ataque RDP no empieza cuando cifran el servidor.

Empieza en el primer 4625 ignorado.

La detección temprana es la diferencia entre:

🟢 Incidente contenido
🔴 Crisis empresarial

📌 Conclusión
RDP no es inseguro por sí mismo.

La exposición sin control y la falta de monitorización es el problema.

Revisar logs no es una tarea administrativa.

Es inteligencia defensiva.

🔎 Próximo nivel
Correlación automática en SIEM

Detección de movimiento lateral

Protección avanzada de credenciales (LSASS)

Hardening avanzado de RDP en entorno corporativo


**************************************

© 2026 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 
*****************************