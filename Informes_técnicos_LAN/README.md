## 📚 Dossier de Ciberseguridad (HTML) — Enumeración Web, Metodología y Fundamentos

Este repositorio contiene un **dossier técnico en formato HTML** orientado a prácticas de ciberseguridad (nivel máster), centrado en **reconocimiento, enumeración web y análisis de hallazgos**, siguiendo marcos metodológicos y buenas prácticas de documentación.

### 🎯 Objetivo del dossier
Construir un material **reproducible, estructurado y profesional** que explique:
- cómo preparar un laboratorio,
- cómo realizar enumeración web de forma ordenada,
- cómo interpretar resultados (códigos HTTP, redirecciones, tamaños, falsos positivos),
- cómo clasificar riesgos con estándares reconocidos (OWASP),
- y cómo documentar evidencias y mitigaciones sin entrar en instrucciones ofensivas.

### 🧩 Contenido (temas incluidos)
Los HTML desarrollan de forma progresiva:

1. **Conectividad y resolución de nombres en el lab**  
   Verificación de conectividad (ping), resolución local (hosts), alias locales y validación de resolución.

2. **Subdominios, DNS y Virtual Hosts**  
   Diferencias reales entre subdominios y vhosts, limitaciones en laboratorios sin DNS público y alternativas.

3. **(Tema 3)**  
   Desarrollo específico del bloque 3 según la estructura del curso, con enfoque de laboratorio y documentación.

4. **Feroxbuster: uso y lectura de salida**  
   Qué es, opciones relevantes, interpretación de resultados (status codes, líneas/palabras/caracteres), recursividad, falsos positivos, y gestión de escaneos.

5. **SecLists y wordlists**  
   Qué es SecLists, por qué aparece, rutas típicas en Kali y criterios para elegir listas de discovery.

6. **Enumeración del objetivo en :9000 (sin autenticación)**  
   Hallazgos típicos, interpretación de 301, directory listing, backups (.bak) y endpoints relevantes.

7. **Gobuster (uso y salida)**  
   Enumeración de directorios, parámetros clave, filtrado, extensiones y lectura profesional del output.

8. **Enumeración autenticada vs no autenticada**  
   Diferencias de superficie de ataque antes y después de login, concepto de sesión/cookie a nivel conceptual.

9. **OWASP Top 10 (2021) y clasificación de hallazgos**  
   Qué es OWASP, cómo usar Top10 como marco de justificación, y mapeo de hallazgos (A01/A05) con criterio.

10. **PTES / PTF / OWASP Testing Guide (metodologías)**  
   Qué es un marco de pentesting, fases (recon, discovery, enumeración, evaluación, explotación, post, reporting) y relación con la práctica del lab.

11. **Explotación y post-explotación (conceptual)**  
   Explotación como demostración de impacto, post-explotación como medición de alcance y evidencias, enfoque ético y documentación/mitigación.

12. **Insiders (amenazas internas)**  
   Tipos (malicioso, negligente, comprometido), tácticas habituales a nivel conceptual y defensas (MFA/PAM, SIEM, UEBA, DLP, offboarding).

13. **Montaje de Windows en VirtualBox para practicar**  
   VM, recursos, redes, Guest Additions, snapshots, creación de 4 usuarios locales y prácticas (NTFS, auditoría local y Event Viewer).

14. **Planificación del aprendizaje (enumeración y fuzzing)**  
   Cómo dejar la enumeración lista hoy y enfoque de mañana: enumeración dirigida + fuzzing como siguiente fase.

### ✅ Enfoque del repositorio
- **Didáctico y profesional**, orientado a dossier académico y prácticas de laboratorio.
- **Basado en metodología**, evidencias y clasificación de riesgos.
- **Sin contenido ofensivo paso a paso**: se prioriza la comprensión, la documentación y la mitigación.

---
📌 Recomendación: usar los HTML como material navegable y ampliable, añadiendo capturas y outputs reales del laboratorio como evidencias.

© 2025 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 
