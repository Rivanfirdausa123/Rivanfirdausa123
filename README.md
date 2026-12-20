<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img src="assets/header-light.svg" width="640" alt="Hi, I'm Rivan">
  </picture>
</p>
<p align="center"><sub>EMBEDDED ENGINEER &nbsp;·&nbsp; C / C++ &nbsp;·&nbsp; RTOS &nbsp;·&nbsp; EMBEDDED LINUX</sub></p>

Embedded engineer who likes code that sits close to the hardware. Computer Engineering graduate from PENS (Politeknik Elektronika Negeri Surabaya).

<img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; **Now** &nbsp;·&nbsp; bringing up the Bao hypervisor on a Toradex Verdin iMX8M Plus  
<img src="assets/dot-blue.svg" width="9" height="9" alt="">&nbsp; **Day to day** &nbsp;·&nbsp; microcontrollers, RTOS and embedded Linux, in C and C++  
<img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; **Off hours** &nbsp;·&nbsp; automotive HMI demos in Qt and small C++ games  
<img src="assets/dot-blue.svg" width="9" height="9" alt="">&nbsp; **Into** &nbsp;·&nbsp; PCB design, robotics, IoT

<sub>C &nbsp;·&nbsp; C++ &nbsp;·&nbsp; STM32 &nbsp;·&nbsp; FreeRTOS &nbsp;·&nbsp; Zephyr &nbsp;·&nbsp; Yocto &nbsp;·&nbsp; Buildroot &nbsp;·&nbsp; Arm &nbsp;·&nbsp; Qt/QML &nbsp;·&nbsp; CAN &nbsp;·&nbsp; CMake &nbsp;·&nbsp; Git &nbsp;·&nbsp; Bash</sub>

<img src="assets/rule.svg" width="100%" height="4" alt="">

### <img src="assets/mark-green.svg" width="14" height="14" alt=""> Hypervisor & OS

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/bao-verdin-imx8mp-workspace"><b>bao-verdin-imx8mp-workspace</b></a>
      <p>Bao hypervisor workspace for the Toradex Verdin iMX8M Plus, with Linux and FreeRTOS guests.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C · Buildroot · Arm</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/bao-demos"><b>bao-demos</b></a>
      <p>Bao demo setups: baremetal, Linux + FreeRTOS, Linux + Zephyr, Torizon OS + FreeRTOS.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; Makefile · FreeRTOS · Zephyr</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/xen-gateway-lab"><b>xen-gateway-lab</b></a>
      <p>Xen 4.20 inside QEMU/KVM with a Dom0 CAN gateway and an ECU guest on vcan. Frames cross the domains over virtual Ethernet, with ID filtering and rate limiting in Dom0, plus tests for scheduling latency, CPU contention, memory overhead and fault isolation.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C · Xen · SocketCAN</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/kernelproject"><b>kernelproject</b></a>
      <p>Linux 6.12 for x86_64, arm64 and riscv64 from one script: cross-built, booted in QEMU on a BusyBox initramfs and debugged line by line with gdb, module included. All three fit in about 430 MB.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C · Shell · QEMU · GDB</sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <a href="https://github.com/Rivanfirdausa123/minikvm"><b>minikvm</b></a>
      <p>A virtual machine monitor in about 250 lines of C on the raw KVM API. It creates the VM and vCPU through /dev/kvm, runs 113 bytes of real mode guest code and handles its port I/O as a console, no QEMU involved.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C · KVM · x86 Assembly</sub>
    </td>
  </tr>
</table>

### <img src="assets/mark-blue.svg" width="14" height="14" alt=""> Embedded & Hardware

<table>
  <tr>
    <td colspan="2" valign="top">
      <a href="https://github.com/Rivanfirdausa123/RTOS-1"><b>RTOS-1</b></a>
      <p>FreeRTOS on an STM32F103C8 Blue Pill. Separate tasks sample an analog input on the ADC, show the reading on an SSD1306 OLED over I2C and debounce two push buttons, with the ADC task at the highest priority.</p>
      <sub><img src="assets/dot-blue.svg" width="9" height="9" alt="">&nbsp; C · FreeRTOS · STM32</sub>
    </td>
  </tr>
</table>

### <img src="assets/mark-green.svg" width="14" height="14" alt=""> Automotive

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/instrument-cluster"><b>instrument-cluster</b></a>
      <p>Qt 6 / QML instrument cluster fed from SocketCAN and decoded with a custom DBC. Includes a driving simulator and BeamNG, LFS and ETS2 telemetry bridges.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C++ · Qt 6 · SocketCAN</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/climate-panel"><b>climate-panel</b></a>
      <p>Dual-zone HVAC climate control panel in Qt 6 / QML. Settings go out as CAN frames, and a simulated HVAC unit answers with the cabin temperature.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C++ · Qt 6 · CAN</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/car-core"><b>car-core</b></a>
      <p>Portrait centre screen for the body functions: locks, windows, tailgate, mirrors, lamps and tyre pressures. Requests go to a simulated BCM over CAN, and it shares the bus with the cluster and the climate panel.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C++ · Qt 6 · SocketCAN</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/canseal"><b>canseal</b></a>
      <p>Encryption and authentication for CAN and CAN FD messages, with a frame layout modelled on AUTOSAR SecOC. AES-128, CMAC and replay protection in a small C library without heap, plus a command line tool for SocketCAN.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C99 · C++17 · SocketCAN</sub>
    </td>
  </tr>
</table>

### <img src="assets/mark-blue.svg" width="14" height="14" alt=""> C/C++

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/techcalc"><b>techcalc</b></a>
      <p>Desktop calculator for engineering students. Covers the things you keep looking up during labs: expressions with SI suffixes and resistor codes, number bases with a bit editor and IEEE 754 breakdown, unit conversion, and electronics helpers.</p>
      <sub><img src="assets/dot-blue.svg" width="9" height="9" alt="">&nbsp; C++17 · Dear ImGui · SDL2</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/padcal"><b>padcal</b></a>
      <p>Gamepad tester and calibrator for Linux. Reads the controller straight from evdev, re-centres the sticks, tightens the deadzone and writes the result back to the kernel, so every game picks it up. Works over Bluetooth or USB.</p>
      <sub><img src="assets/dot-blue.svg" width="9" height="9" alt="">&nbsp; C++17 · evdev · Dear ImGui</sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <a href="https://github.com/Rivanfirdausa123/tapline"><b>tapline</b></a>
      <p>Terminal packet sniffer for Ethernet, Wi-Fi and CAN. Listens on several interfaces at once, filters by protocol, host, port or CAN id, and records to pcapng for Wireshark. Reads raw sockets, no libraries needed.</p>
      <sub><img src="assets/dot-blue.svg" width="9" height="9" alt="">&nbsp; C++17 · AF_PACKET · SocketCAN</sub>
    </td>
  </tr>
</table>

### <img src="assets/mark-green.svg" width="14" height="14" alt=""> Games

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/tetrisgame"><b>tetrisgame</b></a>
      <p>Falling-block puzzle game with SRS rotation, hold, ghost piece and a 7-bag randomizer. Pastel colors and a hand-made pixel font, no asset files.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C++17 · SDL2</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Rivanfirdausa123/catflap"><b>catflap</b></a>
      <p>One-button arcade game: help Mochi the ginger cat flap home past the scratching posts. Everything on screen is drawn in code.</p>
      <sub><img src="assets/dot-green.svg" width="9" height="9" alt="">&nbsp; C++17 · SDL2</sub>
    </td>
  </tr>
</table>

### <img src="assets/mark-blue.svg" width="14" height="14" alt=""> Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rivanfirdausa123/rivanfirdausa123/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Rivanfirdausa123/rivanfirdausa123/output/snake-light.svg" width="100%" alt="Contribution graph being eaten by a snake">
</picture>

<br>

<sub>LinkedIn: Rivan Muhammad Firdausa</sub>
