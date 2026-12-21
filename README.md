# YoutubeDownloader-by-PP4MNK

En Trixie64_xfce_fusilli era imposible para mí instalar un programa de Barry Kauler preparado para la descarga de videos de youtube.

Hace tiempo lo probé en EasyOS y me gustaba como funcionaba, así que me decidí a instalarlo en Trixie64_xfce_fusilli (a partir de ahora Trixie64)

Fui al gestor de paquetes ppm y no aparecía de forma alguna, así que fui a Synaptic y ahí si que lo encontré, así que me dispuse a instalarlo y me daba error.

Pense en descargar el pet (https://distro.ibiblio.org/easyos/noarch/packages/pet/pet_packages-noarch/youtubedl-gui-0.7.pet?utm_source=chatgpt.com) , lo instalé y me daba errores, así que me puse a codificar y conseguí que estuviera listo para ser instalado en Trixie64.

Lo primero comprobé si Trixie64 tenía las dependencias necesaria y tenía casi toda ellas.

# command -v python3 yt-dlp youtube-dl ffmpeg ffprobe gtkdialog yad wget curl
/bin/python3
/bin/ffmpeg
/bin/ffprobe
/sbin/gtkdialog
/bin/yad
/bin/wget
/bin/curl
# python3 --version
apt-cache policy yt-dlp
Python 3.13.5
yt-dlp:
  Installed: (none)
  Candidate: 2025.04.30-1
  Version table:
     2025.04.30-1 500
        500 http://deb.debian.org/debian trixie/main amd64 Packages

Así que instalo el yt-dlp actulizado

wget -O /usr/local/bin/yt-dlp https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp
chmod 755 /usr/local/bin/yt-dlp

creo la compatibilidad con el de Barry

ln -s /usr/local/bin/yt-dlp /usr/bin/youtube-dl

tras muchas pruebas y modificaciones, conseguí que todo estuviera correcto así que me dispuse a descargar y ya realizaba todos los pasos, PERO.... justo cuando debía ponerse a descargar me aparecía un informe indicando...

Y aquí si que entrabamos en arenas movedizas, porque parece que YouTube no te deja acceder al video a menos que hayas iniciado sesion así que TODO UN PROBLEMA.

Como lo solucioné, para que youtube me dejara acceder tenía que iniciar sesión en youtube con mi Firefox Portable ESR, para que así se creara la cookie de sesión y la guardara en /opt/FirefoxESR-portable64/profile (ESTO LO INDICO PORQUE AL UTILIZARLO TENDRÁS QUE IR A ESTE ARCHIVO) y ahora si que te deja descargar ya.

COMO SE DESCARGA:

Tienes que tener una cuenta de youtube, para poder iniciar sesion.

Vas a youtube, inicias sesión y empiezas a ver videos.....

Encuentras uno que te gusta, y lo quieres descargar, lo pausar,  copias su url y vas a YouTubedl y lo inicias

Le das a UPDATE y lo ACTUALIZAS

Le das a COOKIES y pones donde tienes guardada la cookie 

DOWNLOAD  .....

Y A DESCARGAR.

(si te dejas algún paso, ya te lo recordará el programa)
