#!/usr/bin/env python3
# YouTubeDL 0.7 graphical frontend (c) Barry Kauler, 2016-2026.
# Original software licensed under GPL-3.0; see /usr/share/doc/pp4mnk-youtubedl/GPL-3.
# Trixie64 adaptation 1.2, PP4MNK, 2026. Revised dependency checks,
# gtkdialog actions, YAD dialogs, safe subprocess handling and private yt-dlp.
# SPDX-License-Identifier: GPL-3.0-only
from pathlib import Path
from contextlib import contextmanager
import html
import os
import re
import shutil
import signal
import subprocess as sp
import sys
import tempfile
import time
from urllib.parse import urlsplit

APP = Path(__file__).resolve().parent
BUNDLED = APP / "bin" / "yt-dlp"
QJS = APP / "bin" / "qjs"
DATA = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share") / "pp4mnk-youtubedl"
UPDATED = DATA / "yt-dlp"
_USE_BUNDLED = False
ICON = "/usr/share/pixmaps/pp4mnk-youtubedl.png"
TITLE = "YouTubeDL - Trixie64 1.2"
ES = (os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG", "")).lower().startswith("es")
def t(en, es):
    return es if ES else en
def escape(value):
    return html.escape(str(value), quote=True)
def say(kind, msg):
    if shutil.which("yad"):
        sp.run(["yad", "--"+kind, "--title="+TITLE, "--window-icon="+ICON,
                "--width=430", "--text="+escape(msg), "--button=OK:0"], check=False)
    else:
        print(msg, file=sys.stderr)
def run_text(args, timeout=15):
    return sp.run([str(a) for a in args], capture_output=True, text=True, timeout=timeout, check=False)
def engine():
    return UPDATED if not _USE_BUNDLED and UPDATED.is_file() and os.access(UPDATED, os.X_OK) else BUNDLED
def base(binary=None):
    return [sys.executable, str(binary or engine()), "--ignore-config", "--no-js-runtimes",
            "--js-runtimes", "quickjs:"+str(QJS)]
def dependencies():
    global _USE_BUNDLED
    need = [x for x in ("gtkdialog", "yad", "ffmpeg", "ffprobe") if not shutil.which(x)]
    if not BUNDLED.is_file(): need.append("yt-dlp (bundled)")
    if not QJS.is_file(): need.append("QuickJS (bundled)")
    if need:
        say("error", t("Missing: ", "Faltan: ")+", ".join(need))
        return False
    try:
        version = run_text([sys.executable, str(engine()), "--version"])
        if version.returncode != 0 and engine() != BUNDLED:
            # Do not delete the user's cached engine. Fall back to the packaged copy.
            version = run_text([sys.executable, str(BUNDLED), "--version"])
            if version.returncode == 0:
                _USE_BUNDLED = True
        q = run_text([str(QJS), "-e", "console.log(42)"])
        if version.returncode or q.returncode or q.stdout.strip() != "42":
            raise RuntimeError("yt-dlp / QuickJS")
    except (OSError, sp.TimeoutExpired, RuntimeError) as e:
        say("error", t("Engine check failed: ", "Error al comprobar el motor: ")+str(e))
        return False
    return True
def valid_url(value):
    if not value or len(value) > 8192 or any(c.isspace() or ord(c)<32 or c in '\\\"\'' for c in value):
        return False
    try:
        p = urlsplit(value)
        return p.scheme in ("http", "https") and bool(p.hostname) and p.username is None and p.password is None
    except ValueError:
        return False
def parse_result(raw):
    # Gtkdialog sends NAME="value" lines. Never evaluate them as shell code.
    values = {}
    for line in raw.splitlines():
        m = re.fullmatch(r'([A-Z][A-Z0-9_]*)="(.*)"', line)
        if m:
            values[m[1]] = m[2]
    return values
def main_dialog(url, folder, audio, auth=None):
    # Main dialog follows the original GPL YouTubeDL 0.7 interface:
    # browser-drag illustration, URL field, audio checkbox, Update, Help and Download.
    xml = f'''
<window title="{TITLE}" image-name="{ICON}">
<vbox>
  <text><label>"{escape(t("Welcome, this is a GUI for yt-dlp to download videos from youtube.com", "Bienvenido a YouTubeDL, interfaz para descargar vídeos con yt-dlp"))}"</label></text>
  <text><label>"{escape(t("The URL of the video can be obtained from the web browser:", "La dirección del vídeo puede obtenerse desde el navegador:"))}"</label></text>
  <pixmap><input file>{escape(APP / "browser-drag423x154.png")}</input></pixmap>
  <text use-markup="true"><label>"<b>{escape(t("Drag the URL from your browser, or paste, here", "Arrastra o pega aquí la URL del navegador"))} ↓</b>"</label></text>
  <hbox>
   <text><label>URL:</label></text>
   <entry>{('<default>'+escape(url)+'</default>') if url else ''}<variable>SOURCEURL</variable></entry>
  </hbox>
  <hbox>
   <checkbox><label>"{t("Download audio only (MP3)", "Descargar solo audio (MP3)")}"</label><default>{str(audio).lower()}</default><variable>AUDFLG</variable></checkbox>
  </hbox>
  <hbox>
   <text><label>{t("Folder:", "Carpeta:")}</label></text>
   <entry><default>{escape(folder)}</default><variable>DESTDIR</variable></entry>
   <button><label>{t("Browse", "Elegir")}</label><action type="exit">folder</action></button>
  </hbox>
  <hbox>
   <button><label>{t("Update", "Actualizar")}</label><action type="exit">update</action></button>
   <button><label>"{t("Cookies ON", "Cookies activas") if auth else t("Cookies", "Cookies")}"</label><action type="exit">cookies</action></button>
   <button><label>{t("Help", "Ayuda")}</label><action type="exit">help</action></button>
   <text space-expand="true" space-fill="true"><label>""</label></text>
   <button><label>{t("Exit", "Salir")}</label><action type="exit">quit</action></button>
   <button><label>{t("DOWNLOAD", "DESCARGAR")}</label><action type="exit">download</action></button>
  </hbox>
</vbox>
</window>'''
    env = dict(os.environ, YOUTUBEDL_DLG=xml)
    result = sp.run(["gtkdialog", "--program=YOUTUBEDL_DLG", "--center"], env=env, capture_output=True, text=True)
    if result.returncode and not result.stdout:
        if result.stderr:
            say("error", result.stderr[-1500:])
        return {"EXIT":"quit"}
    return parse_result(result.stdout)
def choose_folder(folder):
    result = run_text(["yad","--file","--directory","--title="+t("Download folder", "Carpeta de descarga"),
                       "--filename="+str(Path(folder).expanduser())+"/"], timeout=None)
    return result.stdout.strip() if result.returncode==0 and result.stdout.strip() else folder
def is_youtube(url):
    try:
        host = (urlsplit(url).hostname or "").lower().rstrip(".")
        return host == "youtu.be" or host == "youtube.com" or host.endswith(".youtube.com") or host == "youtube-nocookie.com" or host.endswith(".youtube-nocookie.com")
    except ValueError:
        return False

def auth_required(log):
    text = log.lower().replace("’", "'")
    return any(x in text for x in ("sign in to confirm", "confirm you're not a bot",
               "login required", "cookies-from-browser", "authentication required"))

def choose_auth(current=None, after_error=False):
    # No automatic access to any browser. The user must explicitly choose a source.
    note = t(
        "Use cookies from your own signed-in YouTube session only when needed. "
        "Cookies are sensitive; do not share them. YouTube may restrict accounts using download tools. "
        "Authentication applies only to YouTube links in this running app.",
        "Usa cookies de tu propia sesión de YouTube solo si hace falta. "
        "Son datos sensibles: no las compartas. YouTube puede restringir cuentas que usen descargadores. "
        "La autenticación se aplica solo a enlaces de YouTube mientras este programa esté abierto."
    )
    if after_error:
        note = t("YouTube requests authentication.\n\n",
                 "YouTube solicita autenticación.\n\n") + note + t(
                 "\n\nChoose a method, then press Download again.",
                 "\n\nSelecciona un método y vuelve a pulsar Descargar.")
    result = run_text(["yad", "--question", "--title="+TITLE,
                       "--width=560", "--text="+escape(note),
                       "--button="+t("Normal Firefox", "Firefox normal")+":10",
                       "--button="+t("Portable Firefox / profile", "Firefox portable / perfil")+":11",
                       "--button="+t("Cookies file", "Archivo cookies.txt")+":12",
                       "--button="+t("Disable cookies", "Sin cookies")+":13",
                       "--button="+t("Cancel","Cancelar")+":1"], timeout=None)
    if result.returncode == 13:
        return None
    if result.returncode in (10, 11):
        try:
            import sqlite3  # noqa: F401
        except ImportError:
            say("error", t("This Python lacks SQLite. Choose a Netscape cookies file.",
                            "Este Python no incluye SQLite. Selecciona un archivo de cookies Netscape."))
            return current
        if result.returncode == 10:
            return ("firefox", None)
        # Portable profiles can live anywhere, including on an external SSD.
        # Start at a likely folder; the explicit selection is always required.
        start = Path("/opt/Firefox-portable64")
        if not start.is_dir():
            start = Path("/opt/Firefox-ESR-portable64")
        if not start.is_dir():
            start = Path("/opt")
        if not start.is_dir():
            start = Path.home()
        for sub in ("profile", "Profile", "PROFILE"):
            if (start/sub/"cookies.sqlite").is_file():
                start = start/sub
                break
        say("info",t("In Firefox, open about:support and find Profile Folder. Choose that folder (the one containing cookies.sqlite). Log in to YouTube in that profile first.",
                     "En Firefox abre about:support y localiza Carpeta del perfil. Selecciona esa carpeta (la que contiene cookies.sqlite). Antes, inicia sesión en YouTube en ese perfil."))
        chosen = run_text(["yad","--file","--directory",
                           "--title="+t("Select Firefox profile folder", "Seleccionar carpeta del perfil Firefox"),
                           "--filename="+str(start)+"/"], timeout=None)
        if chosen.returncode != 0 or not chosen.stdout.strip(): return current
        folder = Path(chosen.stdout.strip()).expanduser().resolve()
        if not (folder/"cookies.sqlite").is_file():
            say("error",t("The selected folder does not contain cookies.sqlite.",
                          "La carpeta elegida no contiene cookies.sqlite."))
            return current
        if "::" in str(folder):
            say("error",t("The profile path contains an unsupported separator.",
                          "La ruta del perfil contiene un separador no admitido."))
            return current
        return ("firefox", str(folder))
    if result.returncode == 12:
        chosen = run_text(["yad","--file",
                           "--title="+t("Select a Netscape cookie file", "Seleccionar cookies en formato Netscape"),
                           "--filename="+str(Path.home())+"/",
                           "--file-filter="+t("Text files | *.txt", "Archivos de texto | *.txt"),
                           "--file-filter="+t("All files | *", "Todos los archivos | *")], timeout=None)
        if chosen.returncode != 0 or not chosen.stdout.strip(): return current
        file=Path(chosen.stdout.strip()).expanduser().resolve()
        try:
            validate_cookie_file(file)
        except (OSError,ValueError) as e:
            say("error",str(e))
            return current
        return ("file",str(file))
    return current

def validate_cookie_file(file):
    # Do not log cookie values, or accept a directory/huge file.
    if not file.is_file() or file.stat().st_size>10*1024*1024:
        raise ValueError(t("Choose a valid cookie file (maximum 10 MB).",
                           "Selecciona un archivo de cookies válido (máximo 10 MB)."))
    with file.open("rb") as f:
        header=f.readline(200).strip()
    if header not in (b"# Netscape HTTP Cookie File", b"# HTTP Cookie File"):
        raise ValueError(t("Expected a Netscape HTTP Cookie File.", "Se esperaba un archivo de cookies Netscape."))

@contextmanager
def authentication_args(auth,url):
    # Only use account cookies for explicitly selected YouTube URLs. Never
    # export an entire browser profile or log credentials. yt-dlp accesses
    # Firefox itself, using its own temporary database copy.
    if not auth or not is_youtube(url):
        yield []
        return
    kind, source=auth
    if kind=="firefox":
        yield ["--cookies-from-browser","firefox"+(":"+source if source else "")]
    elif kind=="file":
        # yt-dlp may write an updated cookie jar on exit. Use a private
        # temporary copy rather than modifying the original cookie file.
        original=Path(source)
        validate_cookie_file(original)
        with tempfile.TemporaryDirectory(prefix="pp4mnk-youtubedl-auth-") as tmp:
            file=Path(tmp)/"cookies.txt"
            fd=os.open(file,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            with os.fdopen(fd,"wb") as target, original.open("rb") as src:
                shutil.copyfileobj(src,target)
            yield ["--cookies",str(file)]
    else:
        raise ValueError("Invalid cookie source")

def choose_quality():
    opts = ["TRUE", t("Up to 1080p (recommended)", "Hasta 1080p (recomendado)"), "1080",
            "FALSE", t("Up to 720p", "Hasta 720p"), "720",
            "FALSE", t("Up to 480p", "Hasta 480p"), "480",
            "FALSE", t("Up to 360p", "Hasta 360p"), "360",
            "FALSE", t("Best available", "Máxima disponible"), "best"]
    p=run_text(["yad","--list","--radiolist","--title="+TITLE,
                "--text="+t("Choose video resolution:", "Selecciona la resolución del vídeo:"),
                "--width=450","--height=280","--column=:RD","--column="+t("Quality","Calidad"),
                "--column=ID","--hide-column=3","--print-column=3","--separator=",
                "--button="+t("Cancel","Cancelar")+":1","--button=OK:0",*opts], timeout=None)
    selection=p.stdout.strip()
    return selection if p.returncode==0 and selection in ("1080","720","480","360","best") else None
def download_args(url, folder, audio=False, quality="1080", binary=None, auth_args=()):
    if not valid_url(url):
        raise ValueError("Invalid URL")
    args = base(binary) + ["--no-playlist","--no-simulate","--newline","--progress",
      "--socket-timeout","20","--retries","3","--no-overwrites","--no-mtime",
      "--paths",str(folder), "--output","%(title).180B [%(id)s].%(ext)s",
      "--print","after_move:PP4MNK_FILE:%(filepath)s"]
    if audio:
        args += ["-f","ba/b","-x","--audio-format","mp3","--audio-quality","0"]
    else:
        if quality not in ("1080","720","480","360","best"):
            raise ValueError("Invalid quality")
        h = "" if quality=="best" else "[height<=?"+quality+"]"
        # Prefer widely compatible AVC/AAC, but allow other formats when needed.
        fmt = "bv*"+h+"[vcodec^=avc1][ext=mp4]+ba[ext=m4a]/b"+h+"[ext=mp4]/bv*"+h+"+ba/b"+h
        args += ["-f",fmt,"--merge-output-format","mp4/mkv"]
    return args + list(auth_args) + ["--",url]
def stop_child(proc):
    if proc.poll() is None:
        try: os.killpg(proc.pid, signal.SIGTERM)
        except ProcessLookupError: pass
        try: proc.wait(timeout=5)
        except sp.TimeoutExpired:
            try: os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError: pass
            proc.wait()
def run_with_progress(args, title):
    # No shell interpolation, no killall, no shared temp names.
    # Monitor a unique log file; cancellation terminates only this download process group.
    with tempfile.TemporaryDirectory(prefix="pp4mnk-youtubedl-") as tmp:
        log=Path(tmp)/"progress.log"
        with log.open("wb") as w:
            proc=sp.Popen([str(a) for a in args], stdout=w, stderr=sp.STDOUT, start_new_session=True)
        box=None; canceled=False
        try:
            box=sp.Popen(["yad","--progress","--pulsate","--auto-close","--title="+TITLE,
                         "--text="+escape(title),"--width=550",
                         "--button="+t("Cancel","Cancelar")+":1"],
                         stdin=sp.PIPE, text=True)
            with log.open("r",encoding="utf-8",errors="replace") as reader:
                while proc.poll() is None:
                    if box.poll() is not None:
                        canceled=True; stop_child(proc); break
                    lines=reader.readlines()
                    if lines:
                        msg=lines[-1].strip()
                        if msg:
                            try:
                                box.stdin.write("# "+escape(msg[-350:])+"\n"); box.stdin.flush()
                            except (BrokenPipeError, OSError):
                                canceled=True; stop_child(proc); break
                    time.sleep(.25)
            rc=proc.wait()
            if box.poll() is None:
                try: box.stdin.write("100\n"); box.stdin.flush()
                except (BrokenPipeError,OSError): pass
            return rc, log.read_text(encoding="utf-8",errors="replace"), canceled
        finally:
            stop_child(proc)
            if box is not None:
                if box.stdin:
                    try: box.stdin.close()
                    except OSError: pass
                if box.poll() is None:
                    box.terminate()
                    try: box.wait(timeout=2)
                    except sp.TimeoutExpired: box.kill(); box.wait()
def update():
    global _USE_BUNDLED
    try:
        DATA.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="update-", dir=DATA) as td:
            # Retain exact name "yt-dlp" for upstream self-updater.
            checked=Path(td)/"yt-dlp"
            shutil.copy2(engine(),checked); checked.chmod(0o755)
            rc, log, cancel = run_with_progress([sys.executable,str(checked),"--ignore-config","-U"],
                                               t("Checking for updates...", "Buscando actualizaciones..."))
            if cancel: return
            check=run_text([sys.executable,str(checked),"--version"])
            if rc or check.returncode:
                raise RuntimeError(log[-1600:])
            os.replace(checked, UPDATED)
            _USE_BUNDLED = False
            say("info",t("Engine ready: ","Motor listo: ")+check.stdout.strip())
    except (OSError, RuntimeError, sp.TimeoutExpired) as e:
        say("error",t("Update failed. Previous version preserved.\n","Error de actualización. Se conserva la versión anterior.\n")+str(e))
def open_folder(folder):
    for cmd in (["thunar",str(folder)],["xdg-open",str(folder)],["rox",str(folder)]):
        if shutil.which(cmd[0]):
            sp.Popen(cmd,stdout=sp.DEVNULL,stderr=sp.DEVNULL,start_new_session=True)
            return
def main():
    if "--check" in sys.argv:
        try:
            y = run_text([sys.executable,str(engine()),"--version"])
            q = run_text([str(QJS),"--version"])
            print("yt-dlp:",y.stdout.strip() or y.stderr.strip())
            print("QuickJS:",q.stdout.strip() or q.stderr.strip())
            required = ("ffmpeg","ffprobe","gtkdialog","yad")
            for x in required: print(x+":",shutil.which(x) or "MISSING")
            return int(bool(y.returncode or q.returncode or any(not shutil.which(x) for x in required)))
        except Exception as e:
            print(e,file=sys.stderr); return 1
    if not dependencies(): return 1
    url=sys.argv[1] if len(sys.argv)>1 and valid_url(sys.argv[1]) else ""
    folder=str(Path.home()/"Downloads")
    audio=False
    auth=None
    while True:
        r=main_dialog(url,folder,audio,auth)
        action=r.get("EXIT","quit")
        url=r.get("SOURCEURL",url).strip()
        folder=r.get("DESTDIR",folder).strip() or str(Path.home()/"Downloads")
        audio=r.get("AUDFLG","false").lower()=="true"
        if action in ("quit","abort","cancel",""): return 0
        if action=="folder":
            folder=choose_folder(folder); continue
        if action=="update":
            update(); continue
        if action=="cookies":
            auth=choose_auth(auth); continue
        if action=="help":
            say("info",t("YouTubeDL 0.7 by Barry Kauler (GPL-3.0). Trixie64 adaptation by PP4MNK.\n"
                          "Paste a video URL, choose a folder and quality or MP3. Update refreshes only the private engine. "
                          "Download only content you have permission to save.",
                          "YouTubeDL 0.7 de Barry Kauler (GPL-3.0). Adaptación para Trixie64 por PP4MNK.\n"
                          "Pega una URL y selecciona carpeta, calidad o MP3. Actualizar solo cambia el motor privado. "
                          "Descarga únicamente contenido que tengas permiso para guardar.")); continue
        if action!="download": return 0
        if not valid_url(url):
            say("error",t("Enter a valid HTTP(S) URL.", "Introduce una URL HTTP(S) válida.")); continue
        try:
            dest=Path(folder).expanduser().resolve()
            dest.mkdir(parents=True,exist_ok=True)
            if not dest.is_dir() or not os.access(dest,os.W_OK): raise OSError("Not writable")
            quality="best" if audio else choose_quality()
            if not quality: continue
            with authentication_args(auth,url) as auth_args:
                rc,log,cancel=run_with_progress(download_args(url,dest,audio,quality,auth_args=auth_args),
                                               t("Downloading...", "Descargando..."))
            if cancel: continue
            if rc:
                if is_youtube(url) and auth_required(log):
                    if auth:
                        say("error",t("YouTube still requests authentication. Check that the selected profile is signed in, or choose another cookie source.\nDetails:\n",
                                      "YouTube aún solicita autenticación. Comprueba que has iniciado sesión en el perfil elegido o selecciona otra fuente de cookies.\nDetalles:\n")+log[-1000:])
                    auth=choose_auth(auth,after_error=True)
                else:
                    say("error",t("Download failed. Details:\n","Error de descarga. Detalles:\n")+log[-1900:])
                continue
            files=[x.removeprefix("PP4MNK_FILE:") for x in log.splitlines() if x.startswith("PP4MNK_FILE:")]
            say("info",t("Download complete:\n","Descarga completada:\n")+("\n".join(files) if files else str(dest)))
            open_folder(dest)
        except (OSError,ValueError,sp.TimeoutExpired) as e:
            say("error",str(e))
if __name__=="__main__":
    sys.exit(main())
