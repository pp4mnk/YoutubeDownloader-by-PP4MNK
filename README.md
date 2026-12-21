# YoutubeDownloader-by-PP4MNK   based in youtubedl by BARRY KAULER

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


ENGLISH.-



CC2 BARRY KAULER.

In Trixie64_xfce_fusilli it was impossible for me to install a program by Barry Kauler designed for downloading YouTube videos.

I tried it on EasyOS a while ago and liked how it worked, so I decided to install it on Trixie64_xfce_fusilli (from now on Trixie64)

I went to the ppm package manager and it didn't appear at all, so I went to Synaptic and there I found it, so I tried to install it and it gave me an error.

I thought about downloading the pet package ( https://distro.ibiblio.org/easyos/noarch/packages/pet/pet_packages-noarch/youtubedl-gui-0.7.pet?utm_source=chatgpt.com ), I installed it and it gave me errors, so I started coding and got it ready to be installed on Trixie64.

First I checked if Trixie64 had the necessary dependencies and it had almost all of them.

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

So I install the updated yt-dlp

wget -O /usr/local/bin/yt-dlp https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp
chmod 755 /usr/local/bin/yt-dlp

I believe it's compatible with Barry's.

ln -s /usr/local/bin/yt-dlp /usr/bin/youtube-dl

After many tests and modifications, I got everything working correctly, so I started the download and followed all the steps, BUT… just when it was supposed to start downloading, a report appeared indicating…

And here we really entered into quicksand, because it seems that YouTube doesn't let you access the video unless you're logged in, so QUITE A PROBLEM.

How I solved it: to get YouTube to let me access, I had to log in to YouTube with my Firefox Portable ESR, so that the session cookie would be created and saved in /opt/FirefoxESR-portable64/profile (I'm mentioning this because when using it you'll have to go to this file) and now it lets you download.

HOW TO DOWNLOAD:

You need a YouTube account to log in.

You go to YouTube, log in, and start watching videos...

You find one you like, and you want to download it, you pause it, copy its URL, go to YouTubedl, and start it.

You click UPDATE and UPDATE it

You click on COOKIES and specify where you have the cookie stored.

DOWNLOAD …..

DOWNLOAD NOW.

(If you miss a step, the program will remind you)

CC2 BARRY KAULER 
