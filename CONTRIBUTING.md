# Submitting an app

> ColenA has no public release yet, so you cannot test an app today.
> These rules are published early and may change before the first release.

## 1. Create a folder

Fork this repository and add one folder under `Community/`. Use lowercase English letters, digits and hyphens for its name:

```
Community/my-app/
├── app.set
├── icon.png          square PNG, 64 to 256 pixels
├── screenshot.png    optional, shown on the app's page; at most 1920x1200 pixels
├── My App.rhai
└── LICENSE
```

## 2. Fill in `app.set`

```
name = My App
version = 1.0
author = Your name or nickname
github = your-github-username
description = One sentence about what the app does.
category = Tools
file = My App.rhai
license = MIT
```

- `category` is one of `Tools`, `Games`, `Graphics`, `Sound`, `Education`, `Internet`, `Other`.
- `version` uses numbers and dots, for example `1.0` or `1.2.1`.
- If the app needs other apps from the catalog, add `requires = First App, Second App`.
- `author` and `github` are public. You do not have to use your real name.

## 3. Open a pull request

Send one app per pull request. An automatic check looks at the folder, then a person reviews the code.
The app appears in ColenA only after it is approved and the catalog is signed.

## Rules

- Only `.rhai` apps are accepted here, because their code can be read and reviewed. Compiled `.ex` programs are limited to the official apps in `Store/`.
- The app must do what its description says. No hidden behavior, no collecting of personal data.
- Only include code, images and sounds you have the right to share.
- The whole folder must be 5 MB or smaller.

## Updating your app

Change the files, increase `version`, and open a new pull request from the same GitHub account.
The check marks updates that come from a different account.

## Removing an app

Open an issue. Apps that turn out to be harmful are withdrawn: they can no longer be installed,
and ColenA stops running copies that are already installed.
