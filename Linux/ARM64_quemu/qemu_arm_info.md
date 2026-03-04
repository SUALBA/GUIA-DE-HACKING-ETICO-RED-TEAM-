# Información clave sobre QEMU y emulación ARM64

## Conceptos básicos

- QEMU puede emular CPUs ARM de 32-bit y 64-bit
- Para emular máquinas ARM de 64-bit se usa el ejecutable `qemu-system-aarch64`
- Para emular máquinas ARM de 32-bit se puede usar `qemu-system-arm` o `qemu-system-aarch64`

## Diferencias entre hardware ARM y x86

- El hardware ARM es mucho más variado que el hardware x86
- Las CPUs ARM generalmente se construyen en diseños "system-on-chip" (SoC)
- Estos SoCs son creados por diferentes compañías con diferentes dispositivos
- Las imágenes de sistema operativo para una máquina ARM generalmente NO funcionarán en otra máquina ARM diferente
- Esto es diferente al mundo x86 donde cada sistema se ve como una PC estándar

## Selección del modelo de placa

- Se debe especificar el modelo de placa con la opción `-M` o `--machine`
- No hay valor por defecto
- Comando para ver máquinas disponibles: `qemu-system-aarch64 -machine help`

## Placa "virt" (recomendada para virtualización)

- Es una plataforma que no corresponde a hardware real
- Diseñada específicamente para uso en máquinas virtuales
- Ventajas:
  - Soporta PCI
  - Soporta virtio
  - Soporta CPUs recientes
  - Soporta grandes cantidades de RAM
  - Soporta CPUs de 64-bit
- Es la mejor opción si no se necesita reproducir las características específicas de hardware real

## Tipos de CPUs ARM soportadas

- CPUs "A-profile": Tienen MMUs y pueden ejecutar Linux
- CPUs "M-profile": Microcontroladores como Cortex-M0, Cortex-M4, Cortex-M33 (usados en placas embebidas)

## Fuente

- Documentación oficial de QEMU: https://www.qemu.org/docs/master/system/target-arm.html

## Tutorial práctico: Ejecutar binarios ARM64 en x86_64

### Instalación de paquetes necesarios

Para ARM64:
```bash
sudo apt update -y && sudo apt upgrade -y
sudo apt install qemu-user qemu-user-static gcc-aarch64-linux-gnu binutils-aarch64-linux-gnu binutils-aarch64-linux-gnu-dbg build-essential
```

Para ARM32:
```bash
sudo apt install gcc-arm-linux-gnueabihf binutils-arm-linux-gnueabihf binutils-arm-linux-gnueabihf-dbg
```

### Compilación de programas C para ARM64

Ejemplo de programa simple en C (hello.c):
```c
#include <stdio.h>

int main(void) { 
    return printf("Hello, I'm executing ARM64 instructions!\n"); 
}
```

Compilación estática:
```bash
aarch64-linux-gnu-gcc -static -o hello64 hello.c
```

Ejecución directa (gracias a qemu-user-static):
```bash
./hello64
```

Compilación dinámica:
```bash
aarch64-linux-gnu-gcc -o hello64dyn hello64.c
qemu-aarch64 -L /usr/aarch64-linux-gnu ./hello64dyn
```

### Compilación de programas C para ARM32

Compilación estática:
```bash
arm-linux-gnueabihf-gcc -static -o hello32 hello32.c
./hello32
```

Compilación dinámica:
```bash
arm-linux-gnueabihf-gcc -o hello32 hello32.c
qemu-arm -L /usr/arm-linux-gnueabihf ./hello32
```

### Ensamblado de código Assembly ARM64

Ejemplo de programa en assembly (asm64.s):
```asm
.section .text
.global _start

_start:
/* syscall write(int fd, const void *buf, size_t count) */
    mov x0, #1     
    ldr x1, =msg 
    ldr x2, =len 
    mov w8, #64 
    svc #0

/* syscall exit(int status) */
    mov x0, #0 
    mov w8, #93 
    svc #0

msg:
.ascii "Hello, ARM64!\n"
len = . - msg
```

Ensamblado y enlazado:
```bash
aarch64-linux-gnu-as asm64.s -o asm64.o
aarch64-linux-gnu-ld asm64.o -o asm64
./asm64
```

### Ensamblado de código Assembly ARM32

```bash
arm-linux-gnueabihf-as asm32.s -o asm32.o
arm-linux-gnueabihf-ld -static asm32.o -o asm32
./asm32
```

### Diferencia entre qemu-user y qemu-user-static

- **qemu-user-static**: Permite ejecutar binarios ARM enlazados estáticamente directamente (./binario)
- **qemu-user**: Requiere especificar el emulador y las bibliotecas (qemu-aarch64 -L /ruta ./binario)

### Por qué funciona esto

El problema original es que las instrucciones ARM están codificadas de manera diferente a las instrucciones x86_64. QEMU user mode emulation traduce las instrucciones ARM a instrucciones x86_64 en tiempo de ejecución, permitiendo ejecutar binarios ARM en un host x86_64.

## Fuentes adicionales

- Tutorial de Azeria Labs: https://azeria-labs.com/arm-on-x86-qemu-user/

## Emulación de sistema completo ARM64 en x86_64

### Diferencia entre QEMU User Mode y QEMU System Mode

**QEMU User Mode** (qemu-user):
- Emula solo el espacio de usuario
- Ejecuta binarios ARM individuales en el host x86_64
- Más rápido y sencillo para pruebas simples
- No requiere un sistema operativo completo ARM

**QEMU System Mode** (qemu-system-aarch64):
- Emula un sistema completo ARM64 con hardware virtual
- Permite instalar y ejecutar un sistema operativo ARM64 completo
- Más lento pero más completo
- Útil para desarrollo de kernels, drivers y sistemas embebidos

### Instalación de QEMU desde código fuente

```bash
sudo apt-get build-dep qemu
git clone https://git.qemu.org/git/qemu.git
cd qemu
./configure --target-list=aarch64-softmmu --enable-virtfs
make -j$(nproc)
```

### Instalación del firmware UEFI

```bash
sudo apt-get install qemu-efi-aarch64
```

El archivo `QEMU_EFI.fd` se ubicará en `/usr/share/qemu-efi-aarch64/`

### Preparación del entorno para instalación

1. Crear directorio de trabajo:
```bash
mkdir qemu-host
cd qemu-host
```

2. Crear disco virtual:
```bash
~/qemu/build/qemu-img create -f qcow2 disk.img 16G
```

3. Preparar particiones de firmware:
```bash
truncate -s 64m varstore.img
truncate -s 64m efi.img
dd if=/usr/share/qemu-efi-aarch64/QEMU_EFI.fd of=efi.img conv=notrunc
```

4. Descargar imagen de instalación:
```bash
wget https://cdimage.debian.org/debian-cd/current/arm64/iso-cd/debian-12.2.0-arm64-netinst.iso
```

### Comando para iniciar la máquina virtual ARM64

```bash
~/qemu/build/aarch64-softmmu/qemu-system-aarch64 -M virt \
  -machine virtualization=true -machine virt,gic-version=3 \
  -cpu max,pauth-impdef=on -smp 2 -m 4096 \
  -drive if=pflash,format=raw,file=efi.img,readonly=on \
  -drive if=pflash,format=raw,file=varstore.img \
  -drive if=virtio,format=qcow2,file=disk.img \
  -device virtio-scsi-pci,id=scsi0 \
  -object rng-random,filename=/dev/urandom,id=rng0 \
  -device virtio-rng-pci,rng=rng0 \
  -device virtio-net-pci,netdev=net0 \
  -netdev user,id=net0,hostfwd=tcp::8022-:22 \
  -nographic \
  -drive if=none,id=cd,file=debian-12.2.0-arm64-netinst.iso \
  -device scsi-cd,drive=cd
```

### Explicación de parámetros importantes

- `-M virt`: Usa la máquina virtual "virt" (diseñada para virtualización)
- `-cpu max`: Emula una CPU ARM64 con todas las características disponibles
- `-smp 2`: Asigna 2 CPUs virtuales
- `-m 4096`: Asigna 4GB de RAM
- `-nographic`: Modo sin interfaz gráfica (usa terminal)
- `-netdev user,id=net0,hostfwd=tcp::8022-:22`: Redirige el puerto 22 (SSH) al puerto 8022 del host

### Conectarse a la máquina virtual por SSH

```bash
ssh -p 8022 localhost
```

### Trucos avanzados

**Arrancar con kernel personalizado:**
```bash
-kernel /path/to/custom/Image -append "earlycon root=/dev/vda2"
```

**Compartir archivos con 9pfs:**
```bash
-virtfs local,path=/path/to/shared/dir,mount_tag=host0,security_model=mapped,id=host0
```

Montar desde dentro de la VM ARM64:
```bash
mount -t 9p -o trans=virtio,version=9p2000.L host0 /path/to/mount/point
```

**Depuración con GDB:**
Iniciar QEMU con: `-S -s`

Conectar desde otra terminal:
```bash
aarch64-linux-gdb vmlinux
(gdb) target remote :1234
```

## Fuente

- Guía completa de Will Deacon: https://cdn.kernel.org/pub/linux/kernel/people/will/docs/qemu/qemu-arm64-howto.html

********************************************


© 2026 [sualba.dev] Todos los derechos reservados

Este material forma parte de mi portfolio profesional y ha sido desarrollado como parte de mi formación en ciberseguridad. 
********************************************