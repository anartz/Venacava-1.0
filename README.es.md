# Vena Cava

[English](README.md) · **Castellano**

Tu propia nube en casa: archivos, fotos y enlaces para compartir, en un ordenador tuyo. Es un solo
programa pequeño, escrito de principio a fin en el lenguaje [Blood](https://github.com/anomalyco/blood).
Sus páginas no llevan JavaScript, así que funcionan en
[Hemoglobin](https://github.com/G-man3207/Hemoglobin) y también en los navegadores de siempre.

![La lista de archivos, con una carpeta de vacaciones, una receta y una factura de la luz](docs/files.png)

## Qué hace

- **Archivos:** sube archivos o carpetas enteras, crea carpetas, mueve, copia, cambia nombres, busca y
  descarga muchas cosas a la vez en un .zip.
- **Fotos:** todas tus fotos y vídeos por meses, estén en la carpeta que estén.
- **Ver sin descargar:** las imágenes, los vídeos, el sonido, los PDF y los textos se abren en el
  navegador. Los textos se pueden editar ahí mismo.
- **Enlaces para compartir:** de un archivo o de una carpeta, por unos días o para siempre, y con
  contraseña si quieres.
- **Como un disco (WebDAV):** Mac, Windows, Linux y los móviles pueden abrir los archivos sin navegador.
- **Calendario:** por meses o en lista, con eventos que se repiten y varios calendarios. Los móviles y los
  ordenadores mantienen el suyo al día con él (CalDAV).
- **Contactos:** con fotos, cumpleaños y buscador, también al día con tus aparatos (CardDAV). Los dos
  aceptan lo que tengas en otro sitio, en archivos .ics y .vcf, y te lo devuelven todo igual.
- **La gente de casa:** cada persona tiene su cuenta y sus archivos.
- **Papelera:** lo que borras se queda ahí 30 días.
- En inglés, y en castellano si lo eliges. Claro y oscuro, en el móvil o en el ordenador.

Tus archivos son archivos normales y están en `venacava-data/users/NOMBRE/files`. Para hacer una copia de
seguridad, copia `venacava-data`.

## Lo ligera que es

Medido en Linux de 64 bits:

| | |
|---|---|
| El programa | Un archivo de unos 3 MB, sin nada que instalar y sin base de datos |
| Memoria cuando nadie la usa | 4,5 MB |
| Memoria en uso | Unos 25 MB, y hasta 50 MB un momento mientras alguien entra |
| Procesador cuando nadie la usa | Prácticamente nada |
| Una página con 30 archivos | 3 kB de datos y medio milisegundo de trabajo |
| Un .zip de 9 GB | Se hace mientras se descarga, con 27 MB de memoria |

## Dónde funciona

El servidor va en Linux de 64 bits con glibc 2.34 o posterior (Ubuntu 22.04, Debian 12 o más nuevos), en
un PC o en un ordenador ARM, como una Raspberry Pi con un sistema de 64 bits.

| Navegador | Probado con |
|---|---|
| Hemoglobin | 0.6.6 |
| Chrome, Edge y los demás basados en Chromium | Chromium 159 |
| Firefox | 153 ESR |
| Safari | WebKitGTK 2.52, que tiene el mismo motor. No en un Mac ni en un iPhone |

El programa para ARM se ha probado en un emulador que se comporta como una Raspberry Pi 3, no en una de
verdad.

## Ponerla en marcha

```sh
./venacava
```

Muestra una dirección con un código. Ábrela en un navegador y crea la primera cuenta. Los demás
ordenadores y los móviles de tu red usan la segunda dirección que aparece.

```
venacava                    arranca el servidor
venacava password NOMBRE    le da a NOMBRE una contraseña nueva, si la ha olvidado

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

## HTTPS

`--https home` cifra las conexiones dentro de casa, con certificados de una autoridad que es solo de tu
servidor. Instala `venacava-data/https/authority.pem` una vez en cada dispositivo y los navegadores se
fiarán. Ábrelo por su nombre o por la dirección que sale al arrancar. Con un certificado que ya tengas:

```sh
./venacava --https cloud.example.com --cert chain.pem --key key.pem
```

Esto viene de [MitralS](https://github.com/anartz/MitralS), una biblioteca aparte. Todavía no consigue sola
los certificados de Let's Encrypt.

## Desde fuera de casa

De momento no abras el puerto a internet: nadie ha auditado el cifrado de la biblioteca de Blood. Pon una de
estas dos cosas delante de Vena Cava:

- **Tailscale:** `tailscale serve --bg 8400` te da una dirección con HTTPS a la que solo llegan tus
  dispositivos.
- **Caddy**, con un dominio tuyo: `cloud.example.com { reverse_proxy localhost:8400 }`

En ese caso, arranca Vena Cava con `--local`, para que nadie se lo salte. Windows solo abre discos WebDAV
con HTTPS, también en casa.

## Lo que debes saber antes de confiar en ella

- Es la versión 0.1, y el propio Blood está todavía en pruebas. Guarda otra copia de tus archivos en otro
  sitio.
- Nadie ha auditado su seguridad, ni la criptografía de la biblioteca de Blood.
- No tiene documentos de oficina, como sí tiene Nextcloud. Un programa que sincroniza
  una carpeta se está escribiendo.
- El calendario y los contactos se han probado con vdirsyncer y la biblioteca `caldav`, pero todavía no con
  un iPhone, un Mac, DAVx5 o Thunderbird de verdad.
- Las fotos HEIC del iPhone se guardan y salen entre las fotos, pero sin vista previa.
- El WebDAV pasa las pruebas de `litmus`, salvo las que guardan propiedades propias junto a un archivo,
  que Vena Cava rechaza.

## Compilarla

Con Blood 0.0.23:

```sh
blood test
blood build venacava.main --opt s -o venacava
```

Para un PC anterior a 2013, pon `BLOOD_CPU=x86-64` delante de la segunda línea.

## Licencia

Copyright (C) 2026 anartz. Software libre bajo la [GPL](LICENSE), versión 3 o posterior, sin garantía.
Las partes de Blood que acaban dentro del programa están bajo la [licencia MIT](licenses/blood.txt).
