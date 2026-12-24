# ColenA Hub

The public home of **ColenA**, a hobby operating system written from scratch in Rust.
ColenA releases, official apps and community apps are published here.

![ColenA desktop and app menu](About/screenshots/menu.png)

**Website:** https://ahmetemiresaribiyik-design.github.io/ColenA-hub/

> **Status: early development (0.5.0).** There is no public download yet. The store has its first apps.
> The first public release is planned as **ColenA 27**.

## What's here

| Folder | Contents |
|---|---|
| [`About/`](About/) | What ColenA is, screenshots and roadmap |
| [`Updates/`](Updates/) | ColenA version information and release notes |
| [`Store/`](Store/) | Official apps |
| [`Community/`](Community/) | Apps made by other people |

Want to make an app? Read [CONTRIBUTING.md](CONTRIBUTING.md).

## How it works

ColenA has no server of its own. It reads this repository directly:

1. Apps and updates are listed in signed files.
2. The files are signed offline with a private key that is never stored on GitHub.
3. ColenA checks the signature and the SHA-256 of every package, and refuses to install anything that does not match.

## License

**ColenA is proprietary, closed source software, released under the ColenA Standard License.**

- ColenA is free of charge to use.
- Its source code is not published, and this repository does not contain it.
- This repository being public does not make ColenA open source. All rights to ColenA, its name, logo and screenshots are reserved.
- ColenA comes with no warranty.

The full license text will be published with the first public release.

The license above covers ColenA only. Each app in `Store/` and `Community/` has its own license, in its own folder,
and the open source libraries used by ColenA keep their own licenses.
