# Guía Didáctica Completa: Emulando ARM64 en x86_64 con QEMU

**Autor:** sualba.dev
**Fecha:** 31 de Octubre de 2025

## 1. Introducción

En el mundo del desarrollo de software y la ciberseguridad, a menudo surge la necesidad de trabajar con diferentes arquitecturas de procesador. Mientras que la mayoría de los ordenadores de escritorio y servidores utilizan la arquitectura **x86_64** (también conocida como AMD64), el ecosistema de dispositivos móviles, embebidos e incluso algunos servidores está dominado por la arquitectura **ARM**, y más concretamente, su variante de 64 bits, **ARM64** (o AArch64). 

¿Pero qué sucede cuando un desarrollador necesita compilar, probar o analizar software para ARM64 sin tener acceso físico a dicho hardware? La respuesta es la **emulación**. Aquí es donde entra en juego **QEMU (Quick EMUlator)**, una herramienta de código abierto extraordinariamente potente y versátil que permite emular una arquitectura de CPU en otra.

Este documento sirve como un recurso didáctico completo para entender y utilizar QEMU en un sistema Linux x86_64 para emular la arquitectura ARM64. Exploraremos desde los conceptos teóricos fundamentales hasta guías prácticas paso a paso, acompañadas de gráficos para facilitar la comprensión.

![Diagrama de Flujo de Configuración de QEMU](https://private-us-east-1.manuscdn.com/sessionFile/FpRsLDDCOM2t2enVg0uxTJ/sandbox/4nCVp8sy6jamlwSHOSEDRg-images_1761909171903_na1fn_L2hvbWUvdWJ1bnR1L3FlbXVfZ3VpZGVfaW1hZ2VzL3FlbXVfc2V0dXBfZmxvdw.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvRnBSc0xERENPTTJ0MmVuVmcwdXhUSi9zYW5kYm94LzRuQ1ZwOHN5NmphbWx3U0hPU0VEUmctaW1hZ2VzXzE3NjE5MDkxNzE5MDNfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwzRmxiWFZmWjNWcFpHVmZhVzFoWjJWekwzRmxiWFZmYzJWMGRYQmZabXh2ZHcucG5nIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk4NzYxNjAwfX19XX0_&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=NaQXCENWdI7wv-jymLttrp7qCmVagguwiVzH9gXPXc6JBZbpC-wolPQGiX-IB5IRVSpbHJGgUnZJXNs3hESi0VzlQDq9FE~ZXMDfAzkvmfEnssbnCthJU75sXNhHUSA-5HSAMqq9JC7YIxXizwar58-w-RTq1nlEIwoitW-K6Qsd2mU83l5rap5KjMyzQHkVxwvQSGkNzcFZXPhcqgmhrbcSbmSHIw-K8nDfe5DSaC7W082pwIzpfL~NF79WdgQB~n4VGgObGIrayVLxJ49D8574glQAQiePqWT7v-1xnVqN~UE4SkFCayvLDiuh0xp76EgbdR14IPu27ZMjZkaLag__)
*Figura 1: Diagrama de flujo general para decidir qué modo de QEMU utilizar y los pasos de configuración.* 

## 2. Conceptos Fundamentales: ARM vs. x86 y la Magia de QEMU

Antes de sumergirnos en los comandos, es crucial entender por qué es necesaria la emulación y cómo QEMU logra esta proeza técnica.

### 2.1. Arquitecturas de Computador: RISC vs. CISC

Las arquitecturas x86_64 y ARM64 pertenecen a dos filosofías de diseño de procesadores fundamentalmente diferentes:

- **CISC (Complex Instruction Set Computer):** La arquitectura x86_64 es un ejemplo de CISC. Se caracteriza por tener un conjunto de instrucciones amplio y complejo, donde una sola instrucción puede realizar múltiples operaciones de bajo nivel (como leer de memoria, realizar una operación aritmética y escribir en memoria, todo a la vez). Esto puede simplificar la escritura de compiladores, pero a costa de un diseño de chip más complejo y un mayor consumo de energía.

- **RISC (Reduced Instruction Set Computer):** La arquitectura ARM es el principal exponente de RISC. Se enfoca en un conjunto de instrucciones más pequeño y optimizado. Cada instrucción realiza una operación muy simple y se ejecuta en un solo ciclo de reloj. Esto conduce a un diseño de chip más simple, eficiente y con menor consumo energético, razón por la cual domina el mercado de dispositivos móviles.

![Comparación ARM vs x86](https://private-us-east-1.manuscdn.com/sessionFile/FpRsLDDCOM2t2enVg0uxTJ/sandbox/4nCVp8sy6jamlwSHOSEDRg-images_1761909171904_na1fn_L2hvbWUvdWJ1bnR1L3FlbXVfZ3VpZGVfaW1hZ2VzL2FybV92c194ODY.jpg?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvRnBSc0xERENPTTJ0MmVuVmcwdXhUSi9zYW5kYm94LzRuQ1ZwOHN5NmphbWx3U0hPU0VEUmctaW1hZ2VzXzE3NjE5MDkxNzE5MDRfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwzRmxiWFZmWjNWcFpHVmZhVzFoWjJWekwyRnliVjkyYzE5NE9EWS5qcGciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=ZCw5vaeNpPCq7BoSVJaaEJkWaMFJ~v5O8bsfTJe1IYMFC~2GzoIgO~eHPFCZR1uoKFBMTbQQZ2MUaDZuQ57APx4fAnSxkDoRGiJvPxF0BbLpLOHvcKct~nb3Yzxb2WXWFlWXfDstaQX5me3ZN67sASyzOLo~Ce9gcxp-Cgvpdpyt558Hg0Z80DTBOGPAvypBQvcgYjV3QIBAm5g90PtfwMX44o7xyaZ3bU8uEyai6DfheVRoqG-p53idnPCGqhRjWIVa9mJ6Qn2rFOB1uns-gnlMax0CNCGysdys-8iQdG6MK9pChp~lRVa4CTe~P-OYHZOu3-EIntlFZEZGlQQhNg__)
*Figura 2: Comparación visual de los principios de diseño RISC (ARM) y CISC (x86). Fuente: CoastIPC [1].*

Esta diferencia fundamental en el "lenguaje" que habla cada procesador hace que un programa compilado para x86_64 sea incomprensible para un procesador ARM, y viceversa. Es como intentar que un hablante nativo de español entienda un manual escrito en chino sin un traductor.

### 2.2. ¿Cómo funciona QEMU? La Traducción Binaria Dinámica

QEMU actúa como ese traductor universal. No es magia, sino una técnica sofisticada llamada **Traducción Binaria Dinámica (DBT)**. El componente clave para esto es el **Tiny Code Generator (TCG)**.

El proceso, a grandes rasgos, es el siguiente:

1.  **Lectura:** QEMU lee un bloque de código máquina del programa huésped (ARM64).
2.  **Traducción:** El TCG descompone estas instrucciones ARM64 en una representación intermedia (IR), una especie de "lenguaje universal" dentro de QEMU.
3.  **Optimización:** Se aplican optimizaciones a esta representación intermedia.
4.  **Generación de código:** El TCG traduce la representación intermedia a un bloque de código máquina equivalente para la arquitectura anfitriona (x86_64).
5.  **Ejecución y Caché:** Este bloque de código x86_64 recién generado se ejecuta en la CPU del anfitrión. Para acelerar el proceso, el bloque traducido se guarda en una caché. La próxima vez que se necesite ejecutar el mismo bloque de código ARM64, QEMU lo tomará directamente de la caché en lugar de volver a traducirlo.

![Diagrama de Flujo de Emulación QEMU](https://private-us-east-1.manuscdn.com/sessionFile/FpRsLDDCOM2t2enVg0uxTJ/sandbox/4nCVp8sy6jamlwSHOSEDRg-images_1761909171905_na1fn_L2hvbWUvdWJ1bnR1L3FlbXVfZ3VpZGVfaW1hZ2VzL3FlbXVfZW11bGF0aW9uX2Zsb3c.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvRnBSc0xERENPTTJ0MmVuVmcwdXhUSi9zYW5kYm94LzRuQ1ZwOHN5NmphbWx3U0hPU0VEUmctaW1hZ2VzXzE3NjE5MDkxNzE5MDVfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwzRmxiWFZmWjNWcFpHVmZhVzFoWjJWekwzRmxiWFZmWlcxMWJHRjBhVzl1WDJac2IzYy5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=WgmE3JbPQgcs4hOQeGnGNYdMMiLrfKwuQmN7Zohi2vwPuFz671UZkSEgJGMLJqu~df-knh92w2vkfQm1byom0RGcqFA7aCXxaMHJ5u9w32NGCRbDwcp3Xrjsc86kQ-xR3qIH-d3JwuIuyOWyIZrezz9pz5Th6Zce754pJC9kVodUYvimRdTuUoNEqClfUm-S-cu2AWrU90coR4j04RBqI6b79oWMZdT3TfLM9TF5kLbNCIRsZnbR4zssjb-BEBzdWuAtrV0Ph2zdzeVm--fRpfHihChrN24l1sSZIu0iyBygZH6KVX3lrw30HlRRjYfgYoV0VOBn9Z0bFbWFFpO5aw__)
*Figura 3: Diagrama de flujo que ilustra el proceso de traducción binaria dinámica en QEMU.* 

QEMU ofrece dos modos principales de operación que utilizan esta tecnología de formas ligeramente diferentes.

## 3. Modo 1: Emulación en Modo Usuario (QEMU User Mode)

Este es el modo más simple y directo. Permite ejecutar un único programa (binario) compilado para una arquitectura diferente directamente en el sistema anfitrión, como si fuera una aplicación nativa más.

### 3.1. ¿Cuándo usar el Modo Usuario?

- Para probar o depurar rápidamente un programa ARM sin la sobrecarga de un sistema operativo completo.
- Para análisis de malware o reverse engineering de binarios ARM.
- Para ejecutar herramientas de línea de comandos de ARM en un entorno de desarrollo x86.

### 3.2. Guía Práctica: Compilando y Ejecutando Binarios ARM64

Siguiendo el excelente tutorial de Azeria Labs [2], los pasos son los siguientes:

**1. Instalar las herramientas necesarias:**

```bash
sudo apt update && sudo apt install -y qemu-user qemu-user-static gcc-aarch64-linux-gnu
```

- `qemu-user-static`: Es la clave. Registra en el kernel un manejador para los binarios ARM, permitiendo ejecutarlos directamente (`./mi_programa_arm`). Funciona para binarios enlazados estáticamente.
- `qemu-user`: Proporciona los emuladores individuales (ej. `qemu-aarch64`) necesarios para ejecutar binarios enlazados dinámicamente.
- `gcc-aarch64-linux-gnu`: Es el compilador cruzado que nos permite generar código ARM64 en nuestro sistema x86_64.

**2. Crear y compilar un programa de ejemplo:**

Crea un fichero `hello.c`:

```c
#include <stdio.h>

int main(void) {
    printf("¡Hola desde un binario ARM64 emulado!\n");
    return 0;
}
```

**3. Compilar y ejecutar (enlazado estático):**

```bash
# Compilar con la toolchain de aarch64 y la bandera -static
aarch64-linux-gnu-gcc -static -o hello_arm_static hello.c

# ¡Ejecutarlo directamente!
./hello_arm_static
```

La salida será: `¡Hola desde un binario ARM64 emulado!`

**4. Compilar y ejecutar (enlazado dinámico):**

```bash
# Compilar sin la bandera -static
aarch64-linux-gnu-gcc -o hello_arm_dynamic hello.c

# Ejecutar usando el emulador y especificando la ruta de las librerías
qemu-aarch64 -L /usr/aarch64-linux-gnu/ ./hello_arm_dynamic
```

Ambos métodos logran el mismo resultado, pero el primero es más transparente gracias a `qemu-user-static`.

## 4. Modo 2: Emulación de Sistema Completo (QEMU System Mode)

Este es el modo más potente. En lugar de emular un solo programa, QEMU emula una máquina completa, incluyendo la CPU, memoria, disco, tarjeta de red y otros periféricos. Sobre este hardware virtual, podemos instalar y ejecutar un sistema operativo completo para ARM64.

### 4.1. ¿Cuándo usar el Modo de Sistema Completo?

- Para desarrollo y depuración del kernel de Linux para ARM.
- Para probar drivers de dispositivos.
- Para crear un entorno de desarrollo ARM64 completo y aislado.
- Para emular dispositivos IoT o embebidos específicos (como una Raspberry Pi).

### 4.2. Guía Práctica: Creando una Máquina Virtual ARM64 Completa

Este proceso es más complejo, pero la guía de Will Deacon para el kernel de Linux [3] es una referencia excelente. Aquí la adaptamos y simplificamos:

**1. Instalar QEMU para sistema y firmware:**

```bash
sudo apt update && sudo apt install -y qemu-system-arm qemu-efi-aarch64
```

- `qemu-system-arm`: Contiene el emulador de sistema completo (`qemu-system-aarch64`).
- `qemu-efi-aarch64`: Proporciona un firmware UEFI precompilado para máquinas ARM64 virtuales, necesario para el arranque.

**2. Preparar el entorno:**

```bash
# Crear un directorio para nuestra VM
mkdir arm64-vm && cd arm64-vm

# Crear un disco duro virtual (15GB, formato qcow2 que crece bajo demanda)
qemu-img create -f qcow2 debian-arm64.qcow2 15G

# Descargar una imagen de instalación de un SO ARM64 (usaremos Debian)
wget https://cdimage.debian.org/debian-cd/current/arm64/iso-cd/debian-12-arm64-netinst.iso
```

**3. Crear el script de arranque:**

Crea un fichero `start-vm.sh` con el siguiente contenido. Este comando es largo y complejo, pero cada parte tiene su función:

```bash
#!/bin/bash

qemu-system-aarch64 \
  -M virt \
  -cpu cortex-a72 \
  -smp 2 \
  -m 4096 \
  -pflash /usr/share/qemu-efi-aarch64/QEMU_EFI.fd \
  -drive if=none,id=hd,file=debian-arm64.qcow2,format=qcow2 \
  -device virtio-blk-device,drive=hd \
  -drive if=none,id=cdrom,file=debian-12-arm64-netinst.iso,media=cdrom \
  -device virtio-scsi-pci -device scsi-cd,drive=cdrom \
  -netdev user,id=net0,hostfwd=tcp::2222-:22 \
  -device virtio-net-device,netdev=net0 \
  -nographic
```

- `-M virt`: Especifica la máquina "virt", una placa virtual genérica y optimizada para QEMU.
- `-cpu cortex-a72`: Emula una CPU ARM Cortex-A72, un modelo común de 64 bits.
- `-smp 2 -m 4096`: Asigna 2 núcleos de CPU y 4GB de RAM a la VM.
- `-pflash ...`: Carga el firmware UEFI.
- `-drive ... -device ...`: Configura el disco duro virtual y la imagen ISO de instalación.
- `-netdev ...,hostfwd=tcp::2222-:22`: Configura la red y redirige el puerto 2222 del anfitrión al puerto 22 (SSH) del huésped.
- `-nographic`: Inicia la VM en la consola, sin ventana gráfica.

**4. Instalar y usar el sistema:**

```bash
# Dar permisos de ejecución al script
chmod +x start-vm.sh

# Iniciar la VM
./start-vm.sh
```

Verás el instalador de Debian en tu terminal. Sigue los pasos como en una instalación normal. Una vez completado, apaga la VM, comenta o elimina las líneas del CD-ROM en el script `start-vm.sh` y vuelve a iniciarla. Ahora arrancará desde el disco duro virtual.

Podrás conectarte a tu máquina virtual ARM64 recién instalada vía SSH:

```bash
ssh -p 2222 <tu_usuario>@localhost
```

![Arquitectura de QEMU System Mode](https://private-us-east-1.manuscdn.com/sessionFile/FpRsLDDCOM2t2enVg0uxTJ/sandbox/4nCVp8sy6jamlwSHOSEDRg-images_1761909171905_na1fn_L2hvbWUvdWJ1bnR1L3FlbXVfZ3VpZGVfaW1hZ2VzL3FlbXVfc3lzdGVtX2FyY2hpdGVjdHVyZQ.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvRnBSc0xERENPTTJ0MmVuVmcwdXhUSi9zYW5kYm94LzRuQ1ZwOHN5NmphbWx3U0hPU0VEUmctaW1hZ2VzXzE3NjE5MDkxNzE5MDVfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwzRmxiWFZmWjNWcFpHVmZhVzFoWjJWekwzRmxiWFZmYzNsemRHVnRYMkZ5WTJocGRHVmpkSFZ5WlEucG5nIiwiQ29uZGl0aW9uIjp7IkRhdGVMZXNzVGhhbiI6eyJBV1M6RXBvY2hUaW1lIjoxNzk4NzYxNjAwfX19XX0_&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=VqlEsA8rtqj-~Z-9v9gafil0E2WhhiI0lKNpoTb8bVeesAs4LcTkcqNpXDS3Va5bsw9dYrHlMgjD5Ky619n-yauaOCYRZKR-3xqHw~MGtwz1cqk9FSnt0jYowZrwlDFPDHuUWTJl41iVtmMhYSLxtAD~qXcHxvjPRMrvIBNBvTPnHuu4nEDDUpB08R9wLnf~6XTUFRMZnbFd-WqQdEd8ViYWp08BIw3k4wMXldhBpLz6RbDDSfKcxz7y03CcOmIQszY-sXdSny7Dy4wL74Ybk76gsVTJiAUhDv68TsX4v3Vad5KbQUOxio0O-hUNx0ULOVHf6Zo-kZfv~unypWm08A__)
*Figura 4: Diagrama de la arquitectura de QEMU en modo sistema, mostrando la interacción entre el anfitrión, QEMU y el sistema huésped.* 

## 5. Tabla Comparativa: QEMU User Mode vs. System Mode

Para clarificar, aquí tienes una tabla que resume las diferencias clave:

| Característica | QEMU User Mode | QEMU System Mode |
| :--- | :--- | :--- |
| **Qué emula** | Un solo proceso de usuario | Una máquina completa (CPU, RAM, etc.) |
| **Ejecutable** | `qemu-aarch64`, `qemu-arm` | `qemu-system-aarch64`, `qemu-system-arm` |
| **Necesita SO Huésped** | No | Sí (se debe instalar) |
| **Aislamiento** | A nivel de proceso | Aislamiento completo (VM) |
| **Rendimiento** | Más rápido (menor sobrecarga) | Más lento (emulación de hardware) |
| **Caso de uso principal**| Ejecutar y depurar binarios individuales | Desarrollo de kernel, pruebas de SO, emulación de dispositivos |

![Comparación de Modos QEMU](https://private-us-east-1.manuscdn.com/sessionFile/FpRsLDDCOM2t2enVg0uxTJ/sandbox/4nCVp8sy6jamlwSHOSEDRg-images_1761909171906_na1fn_L2hvbWUvdWJ1bnR1L3FlbXVfZ3VpZGVfaW1hZ2VzL3FlbXVfbW9kZXNfY29tcGFyaXNvbg.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvRnBSc0xERENPTTJ0MmVuVmcwdXhUSi9zYW5kYm94LzRuQ1ZwOHN5NmphbWx3U0hPU0VEUmctaW1hZ2VzXzE3NjE5MDkxNzE5MDZfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwzRmxiWFZmWjNWcFpHVmZhVzFoWjJWekwzRmxiWFZmYlc5a1pYTmZZMjl0Y0dGeWFYTnZiZy5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2HSFNDJXOU9YS&Signature=hUJybp4ySA4FnV5OGk2-PUt3hWt0VRJYwMT4B-PW3Y60NHlKQWmhUA64MqxUu3qlmQ9Vv2OL7HEqanWOeZzmNEISn4D7YbVOPp-MkdGpqcz9ClaWXnvgkD4AQ-Z5hFPjlOH-cMcRyRpNJb3go3S-5KTaoi42ctk78sWtxQPuUlTgjl3hgJyQ1K9cTD1LtBCPF~1QsTyQfUHdGQ1-Q4ZSL3q71i0PVjrBXtiK4ilk0yePNfWm5z1HNGZgwpStNsGsybgo2BzlM9IV-aEvdAbwfQiQc3XhYmqx75RzQ8K5Q-54CuRL8C~3GvxVdkU9I7a976g7LKosXr3LqaWjfi~UQg__)
*Figura 5: Diagrama conceptual comparando el flujo de trabajo en Modo Usuario y Modo Sistema.* 

## 6. Conclusión

QEMU es una herramienta indispensable en el arsenal de cualquier desarrollador o investigador que trabaje en entornos multi-arquitectura. Ya sea que necesites ejecutar rápidamente un binario ARM con **QEMU User Mode** o sumergirte en un entorno ARM64 completo con **QEMU System Mode**, esta navaja suiza de la emulación ofrece una solución robusta y flexible. 

Comprender sus fundamentos, especialmente la diferencia entre arquitecturas y el proceso de traducción binaria, permite no solo usar la herramienta de manera efectiva, sino también apreciar la complejidad y elegancia de su diseño. Con las guías prácticas proporcionadas, ahora tienes el conocimiento para empezar a emular ARM64 en tu máquina x86_64 y abrir un nuevo mundo de posibilidades de desarrollo y prueba.

## 7. Referencias

[1] CoastIPC. (s.f.). *ARM and arm with x86*. Recuperado de [https://coastipc.com/blogs/resource-center/arm-and-arm-with-x86](https://coastipc.com/blogs/resource-center/arm-and-arm-with-x86)

[2] Azeria Labs. (2020, 29 de diciembre). *Running Arm Binaries on x86 with QEMU-User*. Recuperado de [https://azeria-labs.com/arm-on-x86-qemu-user/](https://azeria-labs.com/arm-on-x86-qemu-user/)

[3] Deacon, W. (2023, 7 de noviembre). *Running a full arm64 system stack under QEMU*. Recuperado de [https://cdn.kernel.org/pub/linux/kernel/people/will/docs/qemu/qemu-arm64-howto.html](https://cdn.kernel.org/pub/linux/kernel/people/will/docs/qemu/qemu-arm64-howto.html)

[4] QEMU. (s.f.). *Arm System emulator documentation*. Recuperado de [https://www.qemu.org/docs/master/system/target-arm.html](https://www.qemu.org/docs/master/system/target-arm.html)

********************************************


© 2026 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 
********************************************
