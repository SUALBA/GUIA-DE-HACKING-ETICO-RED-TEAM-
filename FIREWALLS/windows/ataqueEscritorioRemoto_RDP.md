# 💻 Cuando la puerta digital se queda abierta: Ataques reales contra RDP

---

## 🎬 Imagina esta escena

Una empresa pequeña.
Un servidor con el puerto **3389** abierto a Internet.
Una contraseña como: `Empresa2023`.

Al otro lado del mundo, un bot escaneando millones de IPs por minuto.

No es ciencia ficción.
Es martes.

---

# 🔎 ¿Qué es RDP realmente?

**RDP (Remote Desktop Protocol)** es el protocolo de Microsoft que permite conectarse gráficamente a otro equipo Windows.

Es como sentarte delante del ordenador… pero a distancia.

Puerto por defecto:

```
3389/TCP
```

Si está expuesto a Internet sin protección adecuada, es como dejar la puerta principal abierta con un cartel que dice:

> "Aquí hay un servidor. Intenta entrar."

---

# 🧨 Cómo funciona un ataque real contra RDP

## 1️⃣ Fase de descubrimiento

El atacante utiliza herramientas automáticas que buscan sistemas con el puerto 3389 abierto.

Ejemplo conceptual:

* Escaneo masivo de IPs
* Identificación de RDP activo
* Clasificación de objetivos

En este punto aún no ha pasado nada visible para la víctima.

---

## 2️⃣ Fuerza bruta o credential stuffing

Aquí comienza el ruido.

El atacante prueba:

* Miles de combinaciones de usuario/contraseña
* Listas filtradas de otras brechas
* Patrones típicos (Admin, Administrador, Empresa2024, Welcome123…)

En los logs de Windows esto aparece como:

* Evento **4625** → intento fallido

Muchos 4625 seguidos desde la misma IP = alerta roja.

---

## 3️⃣ Acceso exitoso

Si consigue una contraseña válida:

* Evento **4624** → inicio de sesión correcto

En ese momento el atacante ya tiene:

🖥️ Escritorio completo
📂 Acceso a archivos
⚙️ Posibilidad de ejecutar comandos

Ya no es un "intento".
Es un intruso dentro.

---

## 4️⃣ Movimiento lateral

Una vez dentro, el atacante puede:

* Extraer credenciales de memoria
* Acceder a otros servidores
* Mapear la red interna
* Elevar privilegios

Aquí empiezan eventos como:

* 4672 → privilegios especiales asignados
* 4688 → creación de procesos sospechosos

---

## 5️⃣ El golpe final

Dependiendo del objetivo:

* Despliegue de ransomware
* Exfiltración de datos
* Creación de cuentas ocultas
* Instalación de puertas traseras

Muchos ataques famosos como SamSam, Dharma o Ryuk utilizaron este método.

No explotaban una vulnerabilidad mágica.
Explotaban mala configuración.

---

# 🧠 Por qué RDP es tan peligroso cuando se expone mal

Porque ofrece:

* Control gráfico total
* Persistencia sencilla
* Interacción humana directa
* Movimiento lateral fácil

Es mucho más potente que explotar un servicio aislado.

---

# 🛡️ Cómo se protege correctamente RDP

❌ No exponer 3389 directamente a Internet

✅ Usar VPN
✅ Activar Network Level Authentication (NLA)
✅ Implementar MFA
✅ Políticas de bloqueo tras intentos fallidos
✅ Monitorización activa de eventos 4624/4625

Cambiar el puerto NO es protección real.

---

# 🔥 Mentalidad profesional

Un ataque RDP exitoso no suele ser:

"Un hacker genio rompiendo el sistema"

Suele ser:

"Una contraseña débil en un servicio expuesto"

La diferencia entre incidente y seguridad está en la configuración.

---

# 📊 Mini checklist para tus seguidores

Si gestionas Windows en empresa:

* ¿Tienes 3389 abierto a Internet?
* ¿Tienes MFA activado?
* ¿Revisas intentos fallidos repetidos?
* ¿Tienes alertas automáticas configuradas?

Si dudaste en alguna respuesta… ya sabes por dónde empezar.

---

# 🎯 Conclusión

RDP no es el enemigo.

La exposición sin control sí lo es.

En ciberseguridad profesional, el 80% de los incidentes graves no vienen de exploits sofisticados.
Vienen de puertas mal cerradas.

Y RDP es una de las puertas más grandes.

---
© 2026 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 
Seguimos subiendo nivel. 💙
