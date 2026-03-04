# Guía Completa para Usar Sherlock en Kali Linux

Sherlock es una potente herramienta de código abierto diseñada para la recolección de información en fuentes abiertas (OSINT). Su función principal es buscar un nombre de usuario específico a través de cientos de redes sociales y plataformas en línea. Esta guía te proporcionará todos los pasos necesarios para utilizar Sherlock de manera efectiva en tu sistema Kali Linux.

## ¿Qué es Sherlock?

Sherlock es una herramienta de línea de comandos que te permite encontrar perfiles de redes sociales asociados a un nombre de usuario. Funciona consultando las URLs de los sitios web para ver si un nombre de usuario está registrado. Actualmente, Sherlock puede verificar la existencia de un nombre de usuario en más de 300 sitios, incluyendo plataformas populares como Facebook, Instagram, Twitter y GitHub [1].

## Instalación

En la mayoría de las versiones recientes de Kali Linux, Sherlock viene preinstalado. Sin embargo, si no lo tienes o si deseas asegurarte de tener la última versión, puedes instalarlo fácilmente con el siguiente comando:

```bash
sudo apt update && sudo apt install sherlock
```

## Uso Básico

La forma más sencilla de usar Sherlock es ejecutar el comando `sherlock` seguido del nombre de usuario que deseas investigar. Por ejemplo, para buscar el nombre de usuario "johndoe", usarías el siguiente comando:

```bash
sherlock johndoe
```

Sherlock comenzará a buscar en todas las redes sociales que tiene en su base de datos y te mostrará las URLs donde encuentre una coincidencia.

## Opciones Avanzadas

Sherlock ofrece varias opciones para refinar tu búsqueda y personalizar la salida. A continuación, se presentan algunas de las más útiles:

| Opción | Descripción |
| :--- | :--- |
| `--verbose` o `-v` | Muestra información de depuración adicional. |
| `--output <archivo>` o `-o <archivo>` | Guarda los resultados en un archivo de texto. |
| `--csv` | Exporta los resultados a un archivo CSV. |
| `--xlsx` | Exporta los resultados a un archivo de Excel. |
| `--site <nombre_sitio>` | Limita la búsqueda a uno o más sitios específicos. |
| `--proxy <URL_proxy>` | Realiza las solicitudes a través de un proxy. |
| `--tor` o `-t` | Realiza las solicitudes a través de la red Tor. |
| `--browse` o `-b` | Abre todos los resultados encontrados en tu navegador web. |
| `--print-found` | Muestra solo los sitios donde se encontró el nombre de usuario. |

### Ejemplos de Uso Avanzado

**Buscar un nombre de usuario y guardar los resultados en un archivo:**

```bash
sherlock johndoe -o resultados_johndoe.txt
```

**Buscar en sitios específicos:**

```bash
sherlock janedoe --site twitter --site github
```

**Usar un proxy para la búsqueda:**

```bash
sherlock user123 -p socks5://127.0.0.1:1080
```

## Referencias

[1] [sherlock | Kali Linux Tools](https://www.kali.org/tools/sherlock/)


*****************************************************

© 2026 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 
*****************************************************