# Introducing ColenA

ColenA is a hobby operating system for 64-bit PCs. It is not a Linux distribution:
the kernel, window system and built-in apps are written in Rust for ColenA,
with open source libraries where they make sense.

## Highlights

- **Its own desktop.** Windows, a dock, a searchable app menu, and light, night and dark themes.
- **Built-in apps.** File Manager, Notepad, Paint, Calculator, Clock, Image Viewer, Sound Player, Terminal, Task Manager and Minesweeper.
- **Settings.** Themes, wallpaper, keyboard layout, notifications, sound, power and accessibility.
- **BetaCode.** A tabbed code editor that runs your scripts with F5.
- **Wandering Wolf.** A tabbed web browser. ColenA 27 brings the Chromium engine, with JavaScript, modern websites and video.
- **Colmail.** A mail app for your existing IMAP and SMTP account.
- **Accounts.** Each user can protect their files with a password; protected files are encrypted.
- **Runs Linux programs.** A compatibility layer runs unmodified Linux programs, including Python, Git, curl, GCC and GTK 3 apps.
- **Uses all processor cores.** Heavy work moves to the other cores, so the desktop stays responsive.
- **Make your own apps.** Write small windowed apps in Rhai, or native programs in Rust or C.

## Screenshots

The interface is currently in Turkish. English is planned.

| | |
|---|---|
| ![Files](screenshots/files.png) File Manager | ![BetaCode](screenshots/betacode.png) BetaCode |
| ![Night theme](screenshots/night-theme.png) Night theme | ![Wandering Wolf](screenshots/wandering-wolf.png) Wandering Wolf |
| ![Paint](screenshots/paint.png) Paint | ![GCC in the terminal](screenshots/linux-gcc.png) GCC, a Linux program, in the ColenA terminal |
| ![Settings](screenshots/settings.png) Settings | |

## What to expect today

- ColenA is developed and tested in the QEMU emulator. Earlier builds have started on a real ThinkPad E495; the current version has not been tested on it yet.
- It starts from a USB drive. It does not install to, or write to, the internal disk.
- There is no Wi-Fi support yet.
- It is an early hobby project. Do not rely on it for important files.

## Roadmap

| Step | State |
|---|---|
| Desktop, built-in apps, saving to USB | Works in QEMU |
| Networking, HTTPS, mail | Works in QEMU |
| Linux programs: Python, Git, GCC, GTK 3 | Works in QEMU |
| Updates and app store through this repository | In progress |
| Multi-core support | Works in QEMU |
| Firefox | First experiments: the window opens, web pages are not shown yet |
| Chromium as the engine of Wandering Wolf | First experiments done |
| Installing to an internal NVMe or SATA disk | Planned |
| Graphics card driver and Wi-Fi | Planned |
| DoReMi, ColenA's own programming language | Planned |
| **ColenA 27**, the first public release | Planned for 2027 |
