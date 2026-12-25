<!--
How to publish ColenA X.Y
1. Releases > Draft a new release. Tag: vX.Y   Title: ColenA X.Y
2. Attach colena.zip. Always use this exact name: the website and
   /releases/latest/download/colena.zip depend on it.
3. Paste the text below and fill it in. Keep the headings "What's new" and
   "Yenilikler": the website shows the lists under them.
4. Choose "Set as the latest release" and publish. The website updates by itself.

Releases that only hold packages use the tag packages-YYYY-MM-DD and must not be
set as the latest release. Never replace a file of a published release.
-->

## What's new

- 

## Yenilikler

- 

## Install

1. Unzip `colena.zip`. You get `colena.img`.
2. Write the image to a USB drive with Rufus or balenaEtcher. **Everything on the drive is erased.**
3. Turn off Secure Boot and start the computer from the USB drive.

Already using ColenA? Open Settings > Update instead.

## Known problems

- 

## Check your download

SHA-256 of `colena.zip`:

```
(paste the hash here)
```

Windows: `certutil -hashfile colena.zip SHA256`
Linux and macOS: `shasum -a 256 colena.zip`

ColenA is free to use and closed source (ColenA Standard License). It comes with no warranty.
