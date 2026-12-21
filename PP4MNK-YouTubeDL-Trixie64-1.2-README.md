# PP4MNK YouTubeDL — Trixie64 Edition 1.2

**Barry Kauler's lightweight graphical YouTube downloader, adapted for TrixiePup64 and TRIXIE64_XFCE_FUSILLI.**

[🇬🇧 English](#english) · [🇪🇸 Español](#español)

**Release:** 1.2 — 21 December 2026  
**Platform:** GNU/Linux x86_64 · Puppy Linux / TrixiePup64  
**Package:** `pp4mnk-youtubedl-1.2-amd64.pet` (3.93 MiB)

> Developed by PP4MNK.  
> Teacher by profession. Developer by passion. Open source by conviction.

---

## English

### About the project

Barry Kauler's YouTubeDL for EasyOS is a remarkably simple graphical frontend for downloading media. It is an excellent example of the lightweight, practical software philosophy that makes the Puppy Linux family so appealing.

However, EasyOS-specific assumptions and changes to YouTube's extraction requirements can prevent the original PET from working correctly on TrixiePup64.

**PP4MNK YouTubeDL — Trixie64 Edition** retains the original application's spirit and browser-drag illustration while adapting its graphical interface, backend, dependencies and download workflow to TrixiePup64. It was designed particularly for **TRIXIE64_XFCE_FUSILLI**, without requiring a heavyweight desktop framework or changes to system libraries.

### What's new in version 1.2

Version 1.2 addresses the YouTube authentication error commonly reported by yt-dlp as “Sign in to confirm you're not a bot.”

- New **Cookies** button, with optional authentication.
- Support for an ordinary Firefox profile and an explicitly chosen Firefox portable profile.
- Support for an existing Netscape-format cookie file (`cookies.txt`).
- When an authentication error is detected, the interface offers the available authentication methods.
- Cookies are used only for YouTube URLs during the current application session and are not accessed until the user chooses a source.
- If a cookie file is selected, yt-dlp operates on a private temporary copy rather than modifying the original.
- Includes the GTKdialog startup fix from version 1.1.

This change provides a way to use one's own authenticated browser session when needed. It does **not** guarantee that every video can be downloaded or that YouTube will accept every session.

### Features

| Feature | Description |
|---|---|
| Lightweight interface | GTKdialog and YAD, with Spanish and English labels depending on the system locale |
| Video | Maximum-resolution choices of 360p, 480p, 720p, 1080p or best available |
| Audio | MP3 extraction and conversion with FFmpeg |
| Download folder | Select the destination; defaults to `~/Downloads` |
| Progress | Download progress with cancellation |
| Firefox authentication | Normal or portable profile, or existing Netscape-format cookies |
| Private engine | Includes yt-dlp and QuickJS-NG; does not replace system executables |
| Engine updates | Update yt-dlp from the graphical interface; keep the previous version if the update fails |
| XFCE integration | Desktop menu launcher and opens the destination using Thunar when available |
| File protection | Existing output files are not overwritten |
| Diagnostics | `pp4mnk-youtubedl --check` |

### Requirements

- 64-bit x86_64 Linux (target: TrixiePup64 / TRIXIE64_XFCE_FUSILLI).
- Python 3, with SQLite support for Firefox authentication.
- GTKdialog, YAD, FFmpeg and FFprobe.
- Internet connection for downloads and optional engine updates.

These dependencies were already present in the target TRIXIE64_XFCE_FUSILLI setup. The PET itself includes:

| Bundled component | Version |
|---|---|
| yt-dlp | 2026.12.12 |
| QuickJS-NG | 0.18.0, static x86_64 build |
| yt-dlp-ejs | 0.9.0, included in the official yt-dlp executable |

No APT installation, pip installation, global symlink or network request is performed during PET installation.

### Installation

1. Download `pp4mnk-youtubedl-1.2-amd64.pet` from the project's distribution location.
2. If version 1.0 or 1.1 is installed, uninstall that previous PET in Puppy Package Manager before installing the new full package. The standalone script update described below is an alternative.
3. Double-click the new PET in Thunar and accept the Puppy installation dialog.
4. Open **YouTubeDL - Trixie64 (PP4MNK)** from the Internet application menu.

To launch from a terminal:

```bash
pp4mnk-youtubedl
```

If Barry's original EasyOS PET is installed, removing it is optional. This edition uses separate paths and a separate menu launcher, so the two packages do not need to overwrite one another.

#### Updating only the script from v1.0 or v1.1

If the PP4MNK edition is already installed, its engines can be retained. Use the corrected v1.2 `youtubedl.py` file distributed with the release, then copy it into:

```text
/usr/local/pp4mnk-youtubedl/youtubedl.py
```

For example, from the directory where you saved the corrected file:

```bash
install -m 755 ./youtubedl.py /usr/local/pp4mnk-youtubedl/youtubedl.py
```

Run as the user authorized to modify the installation. Restart the application. This replaces only the application script; the full PET is preferable if a consistent package-manager version record is required.

### How to use

1. Copy the URL of a video you have permission to download.
2. Paste it into the URL field.
3. Choose the destination folder.
4. Select **Download audio only (MP3)** if you want audio instead of video.
5. Press **DOWNLOAD**. For video, choose a maximum resolution.
6. Wait for the process to finish. The destination folder opens after a successful download.

#### Firefox portable: authentication when required

Most importantly, authentication is **optional**. Try the ordinary download first. If YouTube requests authentication:

1. Open Firefox portable and sign in to your own YouTube session.
2. In Firefox, enter `about:support` in the address bar.
3. Find **Profile Folder**, then open or note its actual location.
4. In YouTubeDL, press **Cookies** and choose **Portable Firefox / profile**.
5. Select the profile directory containing `cookies.sqlite`, not the database file itself.
6. Return to the main window and press **DOWNLOAD** again.

There is also a **Normal Firefox** option for standard Firefox profiles, and a **Cookies file** option if you already have a compatible Netscape-format cookie file. To return to anonymous operation, choose **Disable cookies**.

The program does not request or store your password. Firefox cookies are accessed by yt-dlp only after you select an authentication source. Keep all cookie files private: they may contain credentials for an active session. Do not upload them to issue reports or public repositories.

Using an authenticated account with third-party download tools may lead to service restrictions. Use the feature only when required, respect YouTube's terms and download only content you have permission to save. See the [yt-dlp authentication guidance](https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies) for further information.

### Troubleshooting

| Problem | Suggested action |
|---|---|
| No menu entry | Try `pp4mnk-youtubedl` in a terminal; refresh the application menu if needed. |
| YouTube requests sign-in | Try the Cookies button using your own signed-in Firefox profile. |
| Portable profile is not found | Use Firefox's `about:support` to locate the folder containing `cookies.sqlite`. |
| Authentication still fails | Verify the selected profile, the current session and any service restrictions; authentication is not a guaranteed solution. |
| Video extraction fails | Try the **Update** button to obtain a newer stable yt-dlp release. |
| Missing dependency | Run `pp4mnk-youtubedl --check`. |
| Audio conversion fails | Check that FFmpeg is installed and the destination has sufficient free space. |

### Engine and application paths

| Purpose | Path |
|---|---|
| Launcher | `/usr/local/bin/pp4mnk-youtubedl` |
| Application | `/usr/local/pp4mnk-youtubedl/youtubedl.py` |
| Bundled yt-dlp | `/usr/local/pp4mnk-youtubedl/bin/yt-dlp` |
| Bundled QuickJS | `/usr/local/pp4mnk-youtubedl/bin/qjs` |
| Privately updated engine | `~/.local/share/pp4mnk-youtubedl/` (or under `XDG_DATA_HOME`) |
| Default download folder | `~/Downloads` |
| Licences and documentation | `/usr/share/doc/pp4mnk-youtubedl/` |

The **Update** button updates only the private yt-dlp engine. It does not update the application interface or interfere with other system installations of yt-dlp.

### Uninstallation

Uninstall the PET through Puppy Package Manager. Downloaded videos and audio are not removed. A privately updated engine may remain in the user data directory indicated above; it can be removed separately if no longer needed.

### Verification and limitations

Testing completed:

- Original PET integrity and bundled binary checksums.
- yt-dlp and QuickJS runtime version checks.
- URL validation and argument handling without shell interpolation.
- GTKdialog markup generation and simulated interface output.
- Actual HTTP MP4 download and MP3 conversion using a local test server.
- Upstream yt-dlp extraction of a synthetic Firefox SQLite cookie profile.
- Private cookie-file copy, cleanup and authentication restricted to YouTube URLs.
- PET archive integrity and included executable permissions.

**Pending verification:** full v1.2 operation in a real TrixiePup64 graphical session and successful authenticated downloading from YouTube. Changes on YouTube's side can still prevent downloads.

Package SHA-256:

```text
8a58638b9360a4038a3a0abb488e62151ee4adc35c2c60ac0f848883cc2c4c55
```

### Author, acknowledgements and licence

**Original YouTubeDL 0.7 frontend and illustration: Barry Kauler.**  
**TrixiePup64 adaptation, integration and rewritten backend: PP4MNK (Ibáñez Hinojosa).**

This project would not have been possible without Barry Kauler's original work and the excellent open-source projects on which it depends.

- [Barry Kauler's EasyOS packages](https://distro.ibiblio.org/easyos/noarch/packages/pet/pet_packages-noarch/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [QuickJS-NG](https://github.com/quickjs-ng/quickjs)
- [yt-dlp-ejs](https://github.com/yt-dlp/ejs)

The original GUI and adaptation are distributed under **GPL-3.0**. The official bundled third-party components retain their own licences (yt-dlp: Unlicense; QuickJS-NG: MIT; bundled EJS components retain upstream notices). The relevant licence texts and the readable adaptation source are supplied inside the PET.

**Please preserve proper attribution to Barry Kauler and PP4MNK when redistributing this work, its source, or derivatives.** If you are considering integrating this adaptation into a commercial product or service, please contact PP4MNK to discuss cooperation and acknowledgement. This is a request for professional courtesy and collaboration, not an additional condition restricting the permissions granted by the applicable open-source licences.

---

## Español

### Sobre el proyecto

YouTubeDL de Barry Kauler, desarrollado para EasyOS, es una interfaz gráfica sencilla y ligera para descargar contenidos multimedia. Representa muy bien la filosofía de programas útiles, eficientes y accesibles que caracteriza a Puppy Linux.

Sin embargo, algunas particularidades de EasyOS y los cambios de YouTube pueden dificultar el funcionamiento del PET original en TrixiePup64.

**PP4MNK YouTubeDL — Trixie64 Edition** conserva el espíritu del programa original y su ilustración de arrastre desde el navegador, adaptando la interfaz, el motor, las dependencias y el proceso de descarga a TrixiePup64. Se ha diseñado especialmente para **TRIXIE64_XFCE_FUSILLI**, sin añadir un entorno gráfico pesado ni modificar bibliotecas esenciales del sistema.

### Novedades de la versión 1.2

La versión 1.2 aborda el error de autenticación de YouTube que yt-dlp suele mostrar con el mensaje “Sign in to confirm you're not a bot”.

- Nuevo botón **Cookies**, con autenticación opcional.
- Compatibilidad con el perfil habitual de Firefox o con un perfil portable elegido expresamente por el usuario.
- Posibilidad de seleccionar un archivo de cookies existente en formato Netscape (`cookies.txt`).
- Detección del error de autenticación y presentación de los métodos disponibles.
- Las cookies solo se utilizan para enlaces de YouTube durante la sesión actual del programa; no se accede a ellas hasta que el usuario elige una fuente.
- Si se selecciona un archivo de cookies, el programa trabaja sobre una copia temporal privada en vez de modificar el original.
- Incluye la corrección del arranque de GTKdialog de la versión 1.1.

Esta mejora permite utilizar una sesión propia autenticada cuando sea necesario. No garantiza que se puedan descargar todos los vídeos ni que YouTube acepte todas las sesiones.

### Características principales

| Característica | Descripción |
|---|---|
| Interfaz ligera | GTKdialog y YAD, con textos en español o inglés según el idioma del sistema |
| Vídeo | Resolución máxima de 360p, 480p, 720p, 1080p o máxima disponible |
| Audio | Extracción y conversión a MP3 con FFmpeg |
| Carpeta de destino | Seleccionable; por defecto, `~/Downloads` |
| Progreso | Información de descarga y posibilidad de cancelar |
| Autenticación | Firefox normal, portable o archivo de cookies Netscape |
| Motor privado | Incluye yt-dlp y QuickJS-NG sin sustituir ejecutables del sistema |
| Actualización | Actualización del motor desde la interfaz, conservando el anterior en caso de error |
| Integración XFCE | Lanzador en el menú y apertura de la carpeta de destino con Thunar cuando está disponible |
| Protección de archivos | No sobrescribe archivos de salida existentes |
| Diagnóstico | `pp4mnk-youtubedl --check` |

### Requisitos

- GNU/Linux x86_64 de 64 bits, especialmente TrixiePup64 / TRIXIE64_XFCE_FUSILLI.
- Python 3, con soporte SQLite si se usa la autenticación de Firefox.
- GTKdialog, YAD, FFmpeg y FFprobe.
- Conexión a Internet para las descargas y las actualizaciones opcionales del motor.

Las dependencias anteriores ya estaban presentes en la configuración de TRIXIE64_XFCE_FUSILLI utilizada como objetivo. El PET incorpora:

| Componente incluido | Versión |
|---|---|
| yt-dlp | 2026.12.12 |
| QuickJS-NG | 0.18.0, compilación estática x86_64 |
| yt-dlp-ejs | 0.9.0, incluido en el ejecutable oficial de yt-dlp |

Durante la instalación no se utiliza APT, pip ni se crean enlaces simbólicos globales. Tampoco se necesita descargar nada adicional en ese momento.

### Instalación

1. Descarga el paquete `pp4mnk-youtubedl-1.2-amd64.pet` desde el lugar de distribución del proyecto.
2. Si tienes instalada la versión 1.0 o 1.1, desinstálala primero mediante Puppy Package Manager antes de instalar el nuevo paquete completo. También puedes optar por actualizar solo el script, como se explica más abajo.
3. Haz doble clic sobre el PET desde Thunar y acepta la instalación.
4. Abre **YouTubeDL - Trixie64 (PP4MNK)** desde el menú Internet.

También puedes iniciarlo directamente desde la terminal:

```bash
pp4mnk-youtubedl
```

Si tienes el PET original de Barry instalado, su desinstalación es opcional, puesto que esta adaptación utiliza rutas y lanzador independientes.

#### Actualización exclusiva del script desde v1.0 o v1.1

Si ya tienes instalada la edición PP4MNK, puedes conservar sus motores. Descarga el archivo corregido de la versión 1.2, `youtubedl.py`, y cópialo a:

```text
/usr/local/pp4mnk-youtubedl/youtubedl.py
```

Por ejemplo, desde el directorio en el que has guardado el archivo:

```bash
install -m 755 ./youtubedl.py /usr/local/pp4mnk-youtubedl/youtubedl.py
```

Ejecuta el comando con permisos para modificar la instalación. Reinicia el programa. Esta operación solo sustituye el script; para mantener actualizado el registro de versiones de Puppy Package Manager, es preferible instalar el PET completo.

### Cómo utilizar el programa

1. Copia la URL del vídeo que tengas permiso para descargar.
2. Pégala en el campo URL.
3. Selecciona la carpeta de destino.
4. Marca **Descargar solo audio (MP3)** si no deseas vídeo.
5. Pulsa **DESCARGAR**. Si descargas vídeo, elige la resolución máxima.
6. Espera a que termine el proceso. Después de una descarga correcta se abrirá la carpeta de destino.

#### Autenticación con Firefox portable

La autenticación es **opcional**. Prueba primero la descarga sin cookies. Si YouTube solicita iniciar sesión:

1. Abre Firefox portable e inicia sesión en tu propia cuenta de YouTube.
2. Escribe `about:support` en la barra de direcciones.
3. Busca **Carpeta del perfil** y localiza su ruta.
4. En YouTubeDL pulsa **Cookies** y selecciona **Firefox portable / perfil**.
5. Elige la carpeta que contiene `cookies.sqlite`, no el archivo de base de datos.
6. Regresa a la ventana principal y vuelve a pulsar **DESCARGAR**.

Puedes seleccionar **Firefox normal** si utilizas un perfil convencional, o **Archivo cookies.txt** si ya dispones de un archivo compatible en formato Netscape. Para desactivar la autenticación, pulsa **Sin cookies**.

El programa no solicita ni almacena tu contraseña. El acceso a las cookies de Firefox lo realiza yt-dlp después de elegir expresamente una fuente. Mantén los archivos de cookies en privado: pueden contener credenciales de una sesión activa. No los incluyas en informes de errores ni repositorios públicos.

El uso de una cuenta autenticada con herramientas de descarga de terceros puede implicar restricciones del servicio. Utiliza la función únicamente si es necesario, respeta las condiciones de YouTube y descarga solo contenidos que tengas permiso para guardar. Consulta la [documentación de autenticación de yt-dlp](https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies).

### Solución de problemas

| Problema | Solución sugerida |
|---|---|
| No aparece en el menú | Ejecuta `pp4mnk-youtubedl` en la terminal y actualiza el menú si es necesario. |
| YouTube solicita iniciar sesión | Usa Cookies con tu propia sesión autenticada de Firefox. |
| No encuentra el perfil portable | Localiza la carpeta que contiene `cookies.sqlite` mediante `about:support`. |
| La autenticación sigue fallando | Comprueba el perfil elegido, el estado de la sesión y las restricciones del servicio. |
| Error al obtener el vídeo | Prueba el botón **Actualizar** para obtener una versión estable más reciente de yt-dlp. |
| Dependencia no encontrada | Ejecuta `pp4mnk-youtubedl --check`. |
| Error al convertir audio | Comprueba FFmpeg y el espacio disponible en la carpeta de destino. |

### Rutas de instalación

| Elemento | Ruta |
|---|---|
| Lanzador | `/usr/local/bin/pp4mnk-youtubedl` |
| Aplicación | `/usr/local/pp4mnk-youtubedl/youtubedl.py` |
| yt-dlp incluido | `/usr/local/pp4mnk-youtubedl/bin/yt-dlp` |
| QuickJS incluido | `/usr/local/pp4mnk-youtubedl/bin/qjs` |
| Motor actualizado de forma privada | `~/.local/share/pp4mnk-youtubedl/` (o bajo `XDG_DATA_HOME`) |
| Carpeta por defecto | `~/Downloads` |
| Licencias y documentación | `/usr/share/doc/pp4mnk-youtubedl/` |

El botón **Actualizar** renueva exclusivamente el motor privado de yt-dlp. No actualiza la interfaz ni interfiere con otras instalaciones de yt-dlp del sistema.

### Desinstalación

Utiliza Puppy Package Manager para desinstalar el PET. No se eliminan tus vídeos ni tus audios descargados. Si has actualizado el motor, puede quedar una copia privada en el directorio de datos mencionado anteriormente; puedes eliminarla por separado si ya no la necesitas.

### Pruebas y limitaciones

Comprobaciones realizadas:

- Integridad del PET original y sumas de los ejecutables incluidos.
- Comprobación de versiones de yt-dlp y QuickJS.
- Validación de URLs y argumentos sin interpolación en una shell.
- Generación de la interfaz y simulación de la salida de GTKdialog.
- Descarga real MP4 y conversión MP3 con un servidor HTTP local.
- Lectura mediante yt-dlp de un perfil SQLite sintético de Firefox.
- Copia privada de cookies, eliminación posterior y limitación de la autenticación a enlaces de YouTube.
- Integridad del PET y permisos de ejecución.

**Pendiente:** verificar la versión 1.2 completa en una sesión gráfica real de TrixiePup64 y una descarga autenticada directamente desde YouTube. Los cambios del servicio pueden seguir afectando al funcionamiento.

SHA-256 del paquete:

```text
8a58638b9360a4038a3a0abb488e62151ee4adc35c2c60ac0f848883cc2c4c55
```

### Autoría, agradecimientos y licencia

**Interfaz original YouTubeDL 0.7 e ilustración: Barry Kauler.**  
**Adaptación a TrixiePup64, integración y renovación del backend: PP4MNK (Ibáñez Hinojosa).**

Este trabajo no habría sido posible sin el excelente programa original de Barry Kauler y los proyectos de código abierto en los que se apoya.

- [Paquetes de EasyOS de Barry Kauler](https://distro.ibiblio.org/easyos/noarch/packages/pet/pet_packages-noarch/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [QuickJS-NG](https://github.com/quickjs-ng/quickjs)
- [yt-dlp-ejs](https://github.com/yt-dlp/ejs)

La interfaz original y la adaptación se distribuyen bajo **GPL-3.0**. Los componentes externos incluidos conservan sus licencias correspondientes (yt-dlp: Unlicense; QuickJS-NG: MIT; los componentes EJS mantienen los avisos originales). Los textos de licencia y el código legible de la adaptación se incluyen dentro del paquete PET.

**Se solicita expresamente que se reconozca la autoría de Barry Kauler y PP4MNK en cualquier redistribución, modificación o trabajo derivado.** Si estás interesado en integrar esta aplicación en un producto o servicio comercial, se agradece que contactes con PP4MNK para hablar de posibles vías de colaboración y reconocimiento. Esta petición de cortesía profesional no añade restricciones a los derechos reconocidos por las licencias de código abierto aplicables.

---

**PP4MNK — Teacher by profession. Developer by passion. Open source by conviction.**
