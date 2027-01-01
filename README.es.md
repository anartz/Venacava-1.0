# Vena Cava

[English](README.md) · **Castellano**

Tu propia nube en casa: archivos, fotos, calendario, tareas y contactos, en un ordenador tuyo. Es un solo
programa pequeño, escrito de principio a fin en el lenguaje [Blood](https://github.com/anomalyco/blood).
Sus páginas no llevan JavaScript, así que funcionan en
[Hemoglobin](https://github.com/G-man3207/Hemoglobin) y también en los navegadores de siempre.

![Tu propio Google Drive, en casa. Las fotos en un ordenador y el calendario en un móvil](docs/cover.webp)

## Qué hace

![La lista de archivos, con una carpeta de vacaciones, una receta y una factura de la luz](docs/files.png)

- **Archivos:** sube archivos o carpetas enteras, crea carpetas, mueve, copia, cambia nombres, busca y
  descarga muchas cosas a la vez en un .zip.
- **Fotos:** todas tus fotos y vídeos por meses, estén en la carpeta que estén.
- **Ver sin descargar:** las imágenes, los vídeos, el sonido, los PDF y los textos se abren en el
  navegador. Los textos se pueden editar ahí mismo.
- **Versiones anteriores:** cuando un archivo se sustituye, lo que había antes se queda 30 días. Puedes verlo,
  descargarlo o recuperarlo.
- **Carpetas en común:** dale una carpeta a la gente de casa, solo para verla o también para cambiarla. Sale entre
  sus propios archivos, en todos sus dispositivos.
- **Enlaces para compartir:** de un archivo o de una carpeta, por unos días o para siempre, y con
  contraseña si quieres.
- **Como un disco (WebDAV):** Mac, Windows, Linux y los móviles pueden abrir los archivos sin navegador.
- **Calendario:** por meses o en lista, con eventos que se repiten y varios calendarios. Los móviles y los
  ordenadores mantienen el suyo al día con él (CalDAV).
- **Tareas:** apúntalas, con fecha, prioridad o aviso si quieres, y márcalas como hechas. Las que se repiten pasan
  solas a la próxima vez. Salen también en las aplicaciones de tareas de tus dispositivos.
- **Contactos:** con fotos, cumpleaños y buscador, también al día con tus aparatos (CardDAV). Los dos
  aceptan lo que tengas en otro sitio, en archivos .ics y .vcf, y te lo devuelven todo igual.
- **Una carpeta al día:** en un ordenador con Linux, el mismo programa mantiene iguales una carpeta y tus
  archivos del servidor, en los dos sentidos.
- **La gente de casa:** cada persona tiene su cuenta y sus archivos, y comparte solo lo que quiere.
- **Papelera:** lo que borras se queda ahí 30 días.
- En inglés, y en castellano si lo eliges. Claro y oscuro, en el móvil o en el ordenador.

Tus archivos son archivos normales y están en `venacava-data/users/NOMBRE/files`. Cada evento y cada tarea es un
archivo .ics y cada contacto un archivo .vcf, en las carpetas de al lado. Para hacer una copia de seguridad, copia
`venacava-data`.

![Todas las fotos, mes a mes, con el aspecto oscuro, y una puesta de sol en un móvil](docs/photos.webp)

![Un mes en el calendario, la lista de tareas en un móvil, y un contacto con foto y teléfonos](docs/days.webp)

![La lista de archivos con una carpeta compartida con dos personas, y las versiones anteriores de una receta](docs/family.webp)

## Lo ligera que es

Medido en Linux de 64 bits:

| | |
|---|---|
| El programa | Un archivo de unos 4,4 MB, sin nada que instalar y sin base de datos |
| Memoria cuando nadie la usa | 5 MB |
| Memoria en uso | Unos 10 MB |
| Memoria como mucho, un momento | 25 MB mientras alguien entra, 15 MB para hacer la copia pequeña de una foto de móvil, y 100 MB o más con un PNG enorme |
| Procesador cuando nadie la usa | Prácticamente nada |
| Una página con 30 archivos | 3 kB de datos y un tercio de milisegundo de trabajo |
| Una carpeta con 400 archivos | Unos 1,3 milisegundos |
| Un mes, con 10.000 eventos guardados | Unos 4 milisegundos |
| La lista de contactos, con 5.000 | Unos 6 milisegundos |
| Mantener al día 10.000 archivos, cuando nada cambia | 14 MB de memoria en ese ordenador y el 0,1 % de su procesador |
| Un .zip de 9 GB | Se hace mientras se descarga, con menos de 10 MB de memoria |

## Dónde funciona

![Funciona en todos los navegadores: primero Hemoglobin, y luego Chrome, Edge, Firefox y Safari](docs/browsers.webp)

El servidor va en:

- **Windows** 10 y 11, de 64 bits. Se ha probado en Windows Server 2022 y 2025, que están hechos con las mismas
  piezas, y ahí ocupa menos de 10 MB de memoria. Lo que cambia está [más abajo](#en-windows).
- **Linux** de 64 bits con glibc 2.34 o posterior (Ubuntu 22.04, Debian 12 o más nuevos), en un PC o en un
  ordenador ARM, como una Raspberry Pi con un sistema de 64 bits.

Para Mac todavía no hay. Sus navegadores y su Finder pueden usar uno que esté en otro ordenador.

| Navegador | Probado con |
|---|---|
| Hemoglobin | 0.8.1 |
| Chrome, Edge y los demás basados en Chromium | Chromium 159 |
| Firefox | 153 ESR |
| Safari | WebKitGTK 2.52, que tiene el mismo motor. No en un Mac ni en un iPhone |

El programa para ARM se ha probado en un emulador que se comporta como una Raspberry Pi 3, no en una de
verdad.

## Descargarla

Hay un programa listo para usar. No hace falta tener Blood.

| Ordenador | Archivo |
|---|---|
| Windows 10 u 11 | [venacava-windows-x64.zip](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-windows-x64.zip) |
| PC con Linux, de 2013 en adelante | [venacava-linux-x64.tar.gz](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-x64.tar.gz) |
| PC más antiguo con Linux | [venacava-linux-x64-old.tar.gz](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-x64-old.tar.gz) |
| ARM, como una Raspberry Pi con un sistema de 64 bits | [venacava-linux-arm64.tar.gz](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-arm64.tar.gz) |

En un PC con Linux, por ejemplo:

```sh
curl -L https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-x64.tar.gz | tar xz
cd venacava
./venacava
```

Si se para con «Illegal instruction», usa la de PC más antiguos. Para actualizar, párala, descomprime la
versión nueva encima de la anterior y vuelve a arrancarla. Tus archivos se quedan.

### En Windows

1. Descomprime el .zip donde quieras tener tus archivos, por ejemplo en `C:\Users\tu-usuario\venacava`. No es buen
   sitio una carpeta que sincronice OneDrive. Todo estará en `venacava-data`, junto al programa.
2. Abre `venacava.exe`. Windows no sabe quién lo ha hecho y avisa: elige *Más información* y *Ejecutar de todas
   formas*.
3. Cuando pregunte el firewall, permítelo en las redes privadas. Si no, los móviles y los demás ordenadores no
   podrán entrar.
4. Una ventana muestra una dirección con un código. Ábrela en un navegador y crea la primera cuenta.

Funciona mientras esa ventana esté abierta y el ordenador, despierto. Para que arranque con Windows, pulsa Win+R,
escribe `shell:startup` y pon un acceso directo a `venacava.exe` en la carpeta que se abre.

Lo que cambia ahí:

- Los nombres que Windows no admite, como `a:b.txt` o `con`, se rechazan, y dos que solo se distingan en las
  mayúsculas no pueden estar juntos.
- Mientras otro programa tenga abierto un archivo, puede que no se pueda cambiar ni borrar. Vena Cava lo dice y
  lo deja como está.
- `venacava sync` todavía no va en Windows. Un ordenador con Linux sí puede mantener una carpeta al día con un
  servidor en Windows.

## Ponerla en marcha

```sh
./venacava
```

Muestra una dirección con un código. Ábrela en un navegador y crea la primera cuenta. Los demás
ordenadores y los móviles de tu red usan la segunda dirección que aparece.

```
venacava                    arranca el servidor
venacava password NOMBRE    le da a NOMBRE una contraseña nueva, si la ha olvidado
venacava sync DIR CARPETA   mantiene una carpeta al día con el servidor DIR (más abajo)

--data CARPETA    dónde se guarda todo (si no, en venacava-data)
--port N          el puerto (si no, el 8400)
--local           solo para este ordenador, no para la red
```

Para que esté siempre en marcha, guarda esto en `/etc/systemd/system/venacava.service`, con tu usuario y
tu carpeta, y ejecuta `sudo systemctl enable --now venacava`:

```ini
[Unit]
Description=Vena Cava
After=network-online.target
Wants=network-online.target

[Service]
User=emma
ExecStart=/home/emma/venacava --data /home/emma/venacava-data
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

## Carpetas en común y versiones anteriores

Para compartir una carpeta en casa, abre sus opciones y elige a la persona en *Compartir en casa*. La encontrará al
principio de sus propios archivos, y ahí puede ponerle otro nombre. Si la borra, solo sale de ella, y a la tuya no le
pasa nada. Lo que borre dentro va a tu papelera. En *Compartido* está todo lo que compartes y lo que comparten
contigo, y ahí se deja de compartir.

Cuando un archivo se sustituye, en las páginas, por WebDAV o con el sincronizador, se guarda el de antes. Están en
*Versiones anteriores*, en las opciones del archivo. Se quedan hasta 30 de cada archivo, durante 30 días. Si el disco
del servidor está casi lleno, se van primero las más antiguas. Los ajustes dicen cuánto ocupan y permiten borrarlas.

## Calendario, tareas y contactos en tus dispositivos

Crea en los ajustes una contraseña para el dispositivo. En esa misma página están la dirección, que es la que
abres en el navegador, y tu usuario. Después:

- **iPhone y iPad:** Ajustes → Apps → Calendario → Cuentas de calendario → Añadir cuenta → Añadir otra cuenta →
  Añadir cuenta CalDAV. Para los contactos, lo mismo en Contactos, con Añadir cuenta CardDAV.
- **Mac:** en Calendario, Añadir cuenta → Otra cuenta CalDAV → Manual. En Contactos, lo mismo con CardDAV.
- **Android:** instala [DAVx⁵](https://www.davx5.com) y añade una cuenta con la dirección y el usuario.
- **Thunderbird:** crea un calendario nuevo en la red, y añade una libreta de direcciones CardDAV.

Lo que manda un dispositivo se guarda tal cual, también lo que Vena Cava no enseña. Los calendarios aún no se
pueden compartir entre personas y no hay invitaciones por correo. Las tareas están en los mismos calendarios, para las
aplicaciones que también las enseñan, como Thunderbird, o Tasks.org junto a DAVx⁵.

## Mantener una carpeta al día

![Una carpeta de un ordenador y los archivos del servidor de casa, unidos por dos venas, una en cada sentido](docs/sync.webp)

`venacava sync` mantiene iguales una carpeta de un ordenador con Linux y tus archivos del servidor, en los dos
sentidos, mientras esté en marcha:

```sh
venacava sync https://cloud.example.com ~/Cloud --user emma
```

Pide la contraseña una sola vez. Mejor que la tuya es una solo para ese dispositivo: se crea en los ajustes y
se puede retirar ahí cuando quieras. Si el servidor usa `--https home`, copia su `https/authority.pem` y añade
`--authority authority.pem`.

- Si un archivo cambió en los dos lados, se quedan las dos versiones. La de este ordenador pasa a llamarse
  `report (conflict, laptop, 2026-12-29).txt`.
- Si un programa sigue con un archivo abierto cuando llega una versión más nueva, lo que escriba en la
  antigua se guarda igual. En el propio ordenador del servidor va a la papelera.
- Lo que borras aquí va a la papelera del servidor. Lo que se borró allí se queda aquí 30 días, en
  `~/.local/state/venacava`.
- Las carpetas que otros comparten contigo también están. En una que solo puedes ver, lo que cambies se queda en tu
  ordenador, y lo que borres vuelve.
- Si falta la carpeta, o ha desaparecido la mayoría de los archivos en un lado, se para y no borra nada. Casi
  siempre es que un disco no está conectado. Con `--allow-deletions` le dices que era a propósito.
- Se puede parar en cualquier momento y sigue donde estaba. Si el servidor no está, espera.
- `--once` hace una sola pasada y termina. `--every SEGUNDOS` dice cada cuánto busca cambios (20).
  `venacava sync --help` enseña lo demás.
- Los archivos van de uno en uno, y el que se corta empieza otra vez desde el principio. No toca los enlaces,
  los dispositivos ni los nombres con una barra invertida.

Para que esté en marcha siempre que tengas la sesión abierta, arráncalo una vez a mano por la contraseña.
Después guarda esto en `~/.config/systemd/user/venacava-sync.service` y ejecuta
`systemctl --user enable --now venacava-sync`:

```ini
[Service]
ExecStart=%h/venacava sync https://cloud.example.com %h/Cloud --user emma
Restart=on-failure

[Install]
WantedBy=default.target
```

## HTTPS

![HTTPS incluido: lleva MitralS dentro. Una gota pasa por una válvula que solo se abre hacia un lado](docs/https.webp)

`--https home` cifra las conexiones dentro de casa, con certificados de una autoridad que es solo de tu
servidor. Instala `venacava-data/https/authority.pem` una vez en cada dispositivo y los navegadores se
fiarán. El archivo también está en la dirección `/authority.pem` y en los ajustes de quien gestiona las cuentas.
Abre Vena Cava por su nombre o por la dirección que sale al arrancar. Con un certificado que ya tengas:

```sh
./venacava --https cloud.example.com --cert chain.pem --key key.pem
```

O deja que lo consiga de Let's Encrypt y lo renueve ella sola:

```sh
./venacava --port 443 --https cloud.example.com --email you@example.com
```

El nombre tiene que llevar a tu casa, y el puerto 443 del router a este. Hasta que llegue el certificado, los
navegadores avisan de uno provisional, y en los ajustes se ve cómo va. Con `--email` aceptas las condiciones
de Let's Encrypt. De momento solo se ha probado con su servidor de pruebas, Pebble.

Los navegadores antiguos entran con TLS 1.2, y quien escribe `http://` acaba en `https://`. Todo esto viene de
[MitralS](https://github.com/anartz/MitralS), una biblioteca aparte.

## Desde fuera de casa

De momento no abras el puerto a internet, ni siquiera con un certificado de Let's Encrypt: nadie ha auditado
el cifrado de la biblioteca de Blood ni el de MitralS. Pon una de estas dos cosas delante de Vena Cava:

- **Tailscale:** `tailscale serve --bg 8400` te da una dirección con HTTPS a la que solo llegan tus
  dispositivos.
- **Caddy**, con un dominio tuyo: `cloud.example.com { reverse_proxy localhost:8400 }`

En ese caso, arranca Vena Cava con `--local`, para que nadie se lo salte. Windows solo abre discos WebDAV
con HTTPS, también en casa.

## Lo que debes saber antes de confiar en ella

- Es la versión 0.2.4, y el propio Blood está todavía en pruebas. Guarda otra copia de tus archivos en otro
  sitio.
- Nadie ha auditado su seguridad, ni la criptografía de la biblioteca de Blood y de MitralS.
- No tiene documentos de oficina, como sí tiene Nextcloud, ni aplicaciones propias para el móvil.
- El sincronizador es nuevo. Se ha parado a la fuerza cientos de veces mientras cambiaban archivos en los dos
  lados y no perdió nada, pero nunca se ha usado con una conexión lenta ni durante días. Solo va en Linux.
- Para Blood, Windows todavía está en pruebas. El servidor ha pasado ahí todas sus comprobaciones, pero aún no
  lo ha usado nadie durante días.
- El calendario y los contactos se han probado con vdirsyncer y la biblioteca `caldav`, pero todavía no con
  un iPhone, un Mac, DAVx5 o Thunderbird de verdad.
- Las fotos HEIC del iPhone se guardan y salen entre las fotos, pero sin vista previa. Igual las imágenes de más
  de 67 megapíxeles, o de 32 si no son JPEG.
- El WebDAV pasa las pruebas de `litmus`, salvo las que guardan propiedades propias junto a un archivo,
  que Vena Cava rechaza.

## Compilarla

Con Blood 0.0.30:

```sh
blood test
blood build venacava.main --opt s -o venacava
```

Para un PC anterior a 2013, pon `BLOOD_CPU=x86-64` delante de la segunda línea. En Windows, Blood necesita además LLVM
y las Build Tools de Visual Studio, y el programa se llama `venacava.exe`.

## Licencia

Copyright (C) 2026 anartz. Software libre bajo la [GPL](LICENSE), versión 3 o posterior, sin garantía.
[MitralS](https://github.com/anartz/MitralS), en `pkg/MitralS`, está bajo la [licencia MIT](licenses/MitralS.txt), igual que las
partes de [Blood](licenses/blood.txt) que acaban dentro del programa.
