<!--
How to publish ColenA X.Y
1. Releases > Draft a new release. Tag: vX.Y   Title: ColenA X.Y
2. Attach colena.iso. Always use this exact name: the website and
   /releases/latest/download/colena.iso depend on it.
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

1. Write `colena.iso` to a USB drive with Rufus or balenaEtcher. **Everything on the drive is erased.**
2. Back up your important files, turn off Secure Boot and start the computer from the USB drive.
3. Follow the setup. ColenA is installed in its own partition; Windows partitions are not touched.

Already using ColenA? Open Settings > Update instead.

## Known problems

- 

## Check your download

SHA-256 of `colena.iso`:

```
(paste the hash here)
```

Windows: `certutil -hashfile colena.iso SHA256`
Linux and macOS: `shasum -a 256 colena.iso`

ColenA is free to use and closed source (ColenA Standard License). It comes with no warranty.
