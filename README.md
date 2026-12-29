# Vena Cava

**English** · [Castellano](README.es.md)

Your own cloud at home: files, photos and links to share, on a computer of yours. One small program,
written from end to end in the [Blood](https://github.com/anomalyco/blood) language. Its pages have no
JavaScript, so they work in [Hemoglobin](https://github.com/G-man3207/Hemoglobin) as well as in the
browsers that everybody has.

![The list of files, with a folder of holidays, a recipe and an electricity bill](docs/files.png)

## What it does

- **Files:** upload files or whole folders, make folders, move, copy, rename, search, and download many
  things at once as a .zip.
- **Photos:** all your pictures and videos by month, whichever folder they are in.
- **Look inside:** pictures, video, sound, PDF and text open in the browser. Text can be edited there.
- **Links to share:** for one file or a folder, for some days or for good, with a password if you like.
- **As a disk (WebDAV):** Mac, Windows, Linux and phones can open the files without a browser.
- **Calendar:** by month or as a list, with events that repeat and several calendars. Phones and computers
  keep theirs in step with it (CalDAV).
- **Contacts:** with photos, birthdays and a search, also in step with your devices (CardDAV). Both take in
  what you have elsewhere, from .ics and .vcf files, and give all of it back the same way.
- **People at home:** everybody has an account and files of their own.
- **Trash:** what you delete stays there for 30 days.
- In English, and in Spanish for those who choose it. Light and dark, on a phone or a computer.

Your files are ordinary files in `venacava-data/users/NAME/files`. To make a backup, copy
`venacava-data`.

## How light it is

Measured on 64-bit Linux:

| | |
|---|---|
| The program | One file of about 3 MB, with nothing to install and no database |
| Memory when nobody uses it | 4.5 MB |
| Memory in use | About 25 MB, and up to 50 MB for a moment while people sign in |
| Processor when nobody uses it | None to speak of |
| A page with 30 files | 3 kB on the way, half a millisecond of work |
| A .zip of 9 GB | Made while it is downloaded, with 27 MB of memory |

## Where it works

The server runs on 64-bit Linux with glibc 2.34 or later (Ubuntu 22.04, Debian 12, or newer), on a PC or
on an ARM computer such as a Raspberry Pi with a 64-bit system.

| Browser | Tested with |
|---|---|
| Hemoglobin | 0.6.6 |
| Chrome, Edge and others based on Chromium | Chromium 159 |
| Firefox | 153 ESR |
| Safari | WebKitGTK 2.52, which has the same engine. Not on a Mac or an iPhone |

The ARM program was tested in an emulator that behaves like a Raspberry Pi 3, not on a real one.

## Starting it

```sh
./venacava
```

It prints an address with a code. Open that in a browser and create the first account. Other computers
and phones in your network use the second address that it prints.

```
venacava                    start the server
venacava password NAME      give NAME a new password, if it was forgotten

--data DIR    where everything is kept (default: venacava-data)
--port N      the port to listen on (default: 8400)
--local       only for this computer, not for the network
```

To keep it running, save this as `/etc/systemd/system/venacava.service`, with your user and folder, and
run `sudo systemctl enable --now venacava`:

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

`--https home` encrypts the connections within your home, with certificates from an authority that belongs
to your server alone. Install `venacava-data/https/authority.pem` once on each device, and browsers trust
it. Open it by name or by the address that is printed. With a certificate that you already have:

```sh
./venacava --https cloud.example.com --cert chain.pem --key key.pem
```

This comes from [MitralS](https://github.com/anartz/MitralS), a library of its own. It doesn't get
certificates from Let's Encrypt by itself yet.

## From outside your home

Don't open the port to the internet for now: the encryption of Blood's library hasn't been audited. Put one
of these in front of Vena Cava:

- **Tailscale:** `tailscale serve --bg 8400` gives you an address with HTTPS that only your devices reach.
- **Caddy**, with a domain of yours: `cloud.example.com { reverse_proxy localhost:8400 }`

Start Vena Cava with `--local` then, so that nobody gets around it. Windows opens WebDAV disks only with
HTTPS, also at home.

## What to know before you trust it

- This is version 0.1, and Blood itself is still a preview. Keep a copy of your files somewhere else.
- Nobody has audited its security, nor the cryptography of Blood's library.
- It has no office documents, as Nextcloud does. A program that syncs a folder is
  being written.
- The calendar and the contacts were tried with vdirsyncer and the `caldav` library, but not yet with a
  real iPhone, a Mac, DAVx5 or Thunderbird.
- iPhone photos in HEIC are kept and shown among the photos, but without a preview.
- WebDAV passes the `litmus` tests except those that store properties of their own with a file, which
  Vena Cava refuses.

## Building it

With Blood 0.0.23:

```sh
blood test
blood build venacava.main --opt s -o venacava
```

For a PC from before 2013, put `BLOOD_CPU=x86-64` in front of the second line.

## Licence

Copyright (C) 2026 anartz. Free software under the [GPL](LICENSE), version 3 or later, with no warranty.
The parts of Blood that end up in the program are under the [MIT licence](licenses/blood.txt).
