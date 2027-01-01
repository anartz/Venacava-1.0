# Vena Cava

**English** · [Castellano](README.es.md)

Your own cloud at home: files, photos, calendar, tasks and contacts, on a computer of yours. One small program,
written from end to end in the [Blood](https://github.com/anomalyco/blood) language. Its pages have no
JavaScript, so they work in [Hemoglobin](https://github.com/G-man3207/Hemoglobin) as well as in the
browsers that everybody has.

![Your own Google Drive, at home. The photos on a computer and the calendar on a phone](docs/cover.webp)

## What it does

![The list of files, with a folder of holidays, a recipe and an electricity bill](docs/files.png)

- **Files:** upload files or whole folders, make folders, move, copy, rename, search, and download many
  things at once as a .zip.
- **Photos:** all your pictures and videos by month, whichever folder they are in.
- **Look inside:** pictures, video, sound, PDF and text open in the browser. Text can be edited there.
- **Earlier versions:** when a file is replaced, what it was before stays for 30 days. Look at it, download it
  or bring it back.
- **Folders in common:** give a folder to the people at home, to look at or to change as well. It shows up among
  their own files, on all their devices.
- **Links to share:** for one file or a folder, for some days or for good, with a password if you like.
- **As a disk (WebDAV):** Mac, Windows, Linux and phones can open the files without a browser.
- **Calendar:** by month or as a list, with events that repeat and several calendars. Phones and computers
  keep theirs in step with it (CalDAV).
- **Tasks:** write them down, with a date, a priority or a reminder if you like, and mark them as done. One that
  repeats goes on to its next time. They show up in the apps for tasks on your devices too.
- **Contacts:** with photos, birthdays and a search, also in step with your devices (CardDAV). Both take in
  what you have elsewhere, from .ics and .vcf files, and give all of it back the same way.
- **A folder in step:** on a Linux computer, the same program keeps a folder and your files on the server
  the same, both ways.
- **People at home:** everybody has an account and files of their own, and shares only what they choose to.
- **Trash:** what you delete stays there for 30 days.
- In English, and in Spanish for those who choose it. Light and dark, on a phone or a computer.

Your files are ordinary files in `venacava-data/users/NAME/files`. Each event and each task is an .ics file and
each contact a .vcf file, in the folders next to it. To make a backup, copy `venacava-data`.

![Every photo, month by month, in the dark look, and a sunset on a phone](docs/photos.webp)

![A month in the calendar, the list of tasks on a phone, and a contact with a photo and telephones](docs/days.webp)

![The list of files with a folder that is shared with two people, and the earlier versions of a recipe](docs/family.webp)

## How light it is

Measured on 64-bit Linux:

| | |
|---|---|
| The program | One file of about 4.4 MB, with nothing to install and no database |
| Memory when nobody uses it | 5 MB |
| Memory in use | About 10 MB |
| Memory at most, for a moment | 25 MB while somebody signs in, 15 MB to make a small copy of a phone's photo, and 100 MB or more for an enormous PNG |
| Processor when nobody uses it | None to speak of |
| A page with 30 files | 3 kB on the way, a third of a millisecond of work |
| A folder with 400 files | About 1.3 milliseconds |
| A month, with 10,000 events kept | About 4 milliseconds |
| The list of contacts, with 5,000 of them | About 6 milliseconds |
| Keeping 10,000 files in step, when nothing changes | 14 MB of memory on that computer, 0.1 % of its processor |
| A .zip of 9 GB | Made while it is downloaded, with less than 10 MB of memory |

## Where it works

![Works in every browser: Hemoglobin first, then Chrome, Edge, Firefox and Safari](docs/browsers.webp)

The server runs on:

- **Windows** 10 and 11, 64-bit. It was tested on Windows Server 2022 and 2025, which are built from the same
  parts, and there it takes less than 10 MB of memory. What is different is told [below](#on-windows).
- **Linux**, 64-bit, with glibc 2.34 or later (Ubuntu 22.04, Debian 12, or newer), on a PC or on an ARM
  computer such as a Raspberry Pi with a 64-bit system.

There is none for a Mac yet. Its browsers and its Finder can use one that runs elsewhere.

| Browser | Tested with |
|---|---|
| Hemoglobin | 0.8.1 |
| Chrome, Edge and others based on Chromium | Chromium 159 |
| Firefox | 153 ESR |
| Safari | WebKitGTK 2.52, which has the same engine. Not on a Mac or an iPhone |

The ARM program was tested in an emulator that behaves like a Raspberry Pi 3, not on a real one.

## Download

There is a program ready to run. You don't need Blood for it.

| Computer | File |
|---|---|
| Windows 10 or 11 | [venacava-windows-x64.zip](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-windows-x64.zip) |
| PC with Linux, from 2013 or later | [venacava-linux-x64.tar.gz](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-x64.tar.gz) |
| Older PC with Linux | [venacava-linux-x64-old.tar.gz](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-x64-old.tar.gz) |
| ARM, such as a Raspberry Pi with a 64-bit system | [venacava-linux-arm64.tar.gz](https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-arm64.tar.gz) |

On a PC with Linux, for example:

```sh
curl -L https://github.com/anartz/Venacava-1.0/raw/main/downloads/venacava-linux-x64.tar.gz | tar xz
cd venacava
./venacava
```

If it stops with "Illegal instruction", take the one for older PCs. To update, stop it, unpack the newer
version over the old one and start it again. Your files stay.

### On Windows

1. Unpack the .zip where your files are to be, such as `C:\Users\you\venacava`. A folder that OneDrive keeps in
   step isn't a good place. Everything will be in `venacava-data`, next to the program.
2. Open `venacava.exe`. Windows doesn't know who made it and warns: choose *More info* and *Run anyway*.
3. When the firewall asks, allow it in private networks. Otherwise phones and other computers can't get in.
4. A window shows an address with a code. Open that in a browser and create the first account.

It runs as long as that window is open and the computer is awake. To have it start with Windows, press Win+R,
type `shell:startup`, and put a shortcut to `venacava.exe` in the folder that opens.

What is different there:

- Names that Windows doesn't take, such as `a:b.txt` or `con`, are refused, and two that differ only in capital
  letters can't be next to each other.
- While another program has a file open, it may not be possible to replace it or to delete it. Vena Cava says so
  and leaves it as it is.
- `venacava sync` doesn't run on Windows yet. A computer with Linux can keep a folder in step with a server on
  Windows.

## Starting it

```sh
./venacava
```

It prints an address with a code. Open that in a browser and create the first account. Other computers
and phones in your network use the second address that it prints.

```
venacava                    start the server
venacava password NAME      give NAME a new password, if it was forgotten
venacava sync URL FOLDER    keep a folder in step with a server, see below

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

## Folders in common and earlier versions

To share a folder at home, open its options and choose the person under *Share at home*. They find it at the top
of their own files, where they can give it another name. If they delete it there, they only leave it, and nothing
happens to yours. What they delete inside of it goes to your trash. *Shared* shows everything that you share and
that others share with you, and ends it.

Whenever a file is replaced, on the pages, by WebDAV or by the synchroniser, the one before is kept. They are
under *Earlier versions* in the options of the file. Up to 30 of each file stay, for 30 days. When the disk of the
server gets nearly full, the oldest go first. The settings show how much room they take and can delete them.

## Calendar, tasks and contacts on your devices

Make a password for the device in the settings. The same page shows the address, which is the one that you
open in the browser, and your user name. Then:

- **iPhone and iPad:** Settings → Apps → Calendar → Calendar Accounts → Add Account → Add Other Account → Add
  CalDAV Account. For the contacts, the same under Contacts, with Add CardDAV Account.
- **Mac:** in Calendar, Add Account → Other CalDAV Account → Manual. In Contacts, the same with CardDAV.
- **Android:** install [DAVx⁵](https://www.davx5.com) and add an account with the address and the user name.
- **Thunderbird:** New Calendar → On the Network, and Add CardDAV Address Book.

What a device sends is kept as it is, also the parts that Vena Cava doesn't show. Calendars can't be shared
between people yet, and there are no invitations by e-mail. Tasks are in the same calendars, for apps that show
those too, such as Thunderbird, or Tasks.org next to DAVx⁵.

## Keeping a folder in step

![A folder on a computer and the files on the server at home, joined by two veins, one each way](docs/sync.webp)

`venacava sync` keeps a folder on a Linux computer and your files on the server the same, both ways, for as
long as it runs:

```sh
venacava sync https://cloud.example.com ~/Cloud --user emma
```

It asks for the password once. Better than your own is one for this device alone, which you make in the
settings and can take back there at any time. If the server uses `--https home`, copy its
`https/authority.pem` and add `--authority authority.pem`.

- If a file changed on both sides, both versions stay. The one from this computer becomes
  `report (conflict, laptop, 2026-12-29).txt`.
- If a program still has a file open while a newer version takes its place, what it writes into the old one
  is kept in the same way. On the server's own computer it goes to the trash.
- What was deleted here goes to the trash on the server. What was deleted there stays here for 30 days, in
  `~/.local/state/venacava`.
- Folders that others share with you are there too. In one that you may only look at, what you change stays on
  your computer, and what you delete comes back.
- If the folder is missing, or most of the files are gone on one side, it stops and deletes nothing. More
  often than not, a disk isn't connected. `--allow-deletions` says that it was meant.
- It can be stopped at any moment and goes on where it was. When the server is away, it waits.
- `--once` does one round and ends. `--every SECONDS` sets how often it looks for changes (20).
  `venacava sync --help` shows the rest.
- Files go one after the other, and one that was cut off starts again from the beginning. Links, devices and
  names with a backslash are left alone.

To have it run whenever you are logged in, start it once by hand for the password. Then save this as
`~/.config/systemd/user/venacava-sync.service` and run `systemctl --user enable --now venacava-sync`:

```ini
[Service]
ExecStart=%h/venacava sync https://cloud.example.com %h/Cloud --user emma
Restart=on-failure

[Install]
WantedBy=default.target
```

## HTTPS

![HTTPS included: MitralS is inside. A drop passes through a valve that opens one way only](docs/https.webp)

`--https home` encrypts the connections within your home, with certificates from an authority that belongs
to your server alone. Install `venacava-data/https/authority.pem` once on each device, and browsers trust
it. The file is also at the address `/authority.pem`, and in the settings of whoever manages the accounts. Open
Vena Cava by name or by the address that is printed. With a certificate that you already have:

```sh
./venacava --https cloud.example.com --cert chain.pem --key key.pem
```

Or let it get one from Let's Encrypt, and renew it, all by itself:

```sh
./venacava --port 443 --https cloud.example.com --email you@example.com
```

The name has to lead to your home, and port 443 of your router to this one. Until the certificate is there,
browsers warn about a temporary one, and the settings show how it goes. With `--email` you agree to the
terms of Let's Encrypt. This was only tried with its test server, Pebble, so far.

Old browsers get in with TLS 1.2, and whoever types `http://` is sent to `https://`. All of this comes from
[MitralS](https://github.com/anartz/MitralS), a library of its own.

## From outside your home

Don't open the port to the internet for now, not even with a certificate from Let's Encrypt: nobody has
audited the encryption of Blood's library and of MitralS. Put one of these in front of Vena Cava:

- **Tailscale:** `tailscale serve --bg 8400` gives you an address with HTTPS that only your devices reach.
- **Caddy**, with a domain of yours: `cloud.example.com { reverse_proxy localhost:8400 }`

Start Vena Cava with `--local` then, so that nobody gets around it. Windows opens WebDAV disks only with
HTTPS, also at home.

## What to know before you trust it

- This is version 0.2.4, and Blood itself is still a preview. Keep a copy of your files somewhere else.
- Nobody has audited its security, nor the cryptography of Blood's library and of MitralS.
- It has no office documents, as Nextcloud does, and no apps of its own for phones.
- The synchroniser is new. It was stopped by force hundreds of times while files were changing on both sides,
  and lost nothing, but it was never used over a slow connection or for days on end. It runs on Linux only.
- Blood calls its support for Windows experimental. The server passed all its checks there, but nobody has used
  it for days yet.
- The calendar and the contacts were tried with vdirsyncer and the `caldav` library, but not yet with a
  real iPhone, a Mac, DAVx5 or Thunderbird.
- iPhone photos in HEIC are kept and shown among the photos, but without a preview. So are pictures of more than
  67 megapixels, or 32 if they aren't JPEG.
- WebDAV passes the `litmus` tests except those that store properties of their own with a file, which
  Vena Cava refuses.

## Building it

With Blood 0.0.30:

```sh
blood test
blood build venacava.main --opt s -o venacava
```

For a PC from before 2013, put `BLOOD_CPU=x86-64` in front of the second line. On Windows, Blood also needs LLVM
and the Build Tools of Visual Studio, and the program is called `venacava.exe`.

## Licence

Copyright (C) 2026 anartz. Free software under the [GPL](LICENSE), version 3 or later, with no warranty.
[MitralS](https://github.com/anartz/MitralS) in `pkg/MitralS` is under the [MIT licence](licenses/MitralS.txt), and so are the
parts of [Blood](licenses/blood.txt) that end up in the program.
