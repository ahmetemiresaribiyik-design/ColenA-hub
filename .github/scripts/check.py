"""Checks the app folders changed by a pull request.

    check.py <base folder> <new folder> <pull request author> <repository owner>

Files are only read, never run.
"""
import os
import re
import struct
import sys

CATEGORIES = {"Tools", "Games", "Graphics", "Sound", "Education", "Internet", "Other"}
FIELDS = ["name", "version", "author", "github", "description", "category", "file", "license"]
LIMIT = 5 * 1024 * 1024
SCREENSHOT = (1920, 1200)


def files(root):
    """Relative path -> content; links are reported as None."""
    out = {}
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not (folder == root and d == ".git")]
        for n in names + [d for d in dirs if os.path.islink(os.path.join(folder, d))]:
            p = os.path.join(folder, n)
            if os.path.islink(p):
                out[os.path.relpath(p, root)] = None
            else:
                with open(p, "rb") as f:
                    out[os.path.relpath(p, root)] = f.read()
    return out


def settings(data):
    out = {}
    for line in data.decode("utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def number(v):
    parts = [int(p) for p in v.split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return parts


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) < 24:
        return None
    return struct.unpack(">II", data[16:24])


def colena_program(data):
    """A 64-bit x86 executable with no interpreter: the only kind ColenA loads as .ex."""
    if len(data) < 64 or data[:7] != b"\x7fELF\x02\x01\x01":
        return False
    kind, machine = struct.unpack("<HH", data[16:20])
    table, = struct.unpack("<Q", data[32:40])
    size, count = struct.unpack("<HH", data[54:58])
    if kind != 2 or machine != 62 or size != 56 or table + size * count > len(data):
        return False
    return all(struct.unpack("<I", data[table + i * size:][:4])[0] != 3 for i in range(count))


def check_app(path, old, new, author, owner):
    errors = []
    official = path.split(os.sep)[0] == "Store" and author == owner
    app = {p[len(path) + 1:]: d for p, d in new.items() if p.startswith(path + os.sep)}
    before = {p[len(path) + 1:]: d for p, d in old.items() if p.startswith(path + os.sep)}

    previous = {}
    if "app.set" in before:
        previous = settings(before["app.set"])
        if previous.get("github", "").lower() != author.lower() and author != owner:
            errors.append(f"this app belongs to {previous.get('github')}, not to {author}")
    if not app:
        return errors  # removed

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", os.path.basename(path)):
        errors.append("the folder name must use lowercase English letters, digits and hyphens")
    for n, d in app.items():
        if d is None:
            errors.append(f"{n}: links are not allowed")
    if any(d is None for d in app.values()):
        return errors
    if sum(map(len, app.values())) > LIMIT:
        errors.append("the folder is larger than 5 MB")
    for n in ("app.set", "icon.png", "LICENSE"):
        if n not in app:
            errors.append(f"{n} is missing")
    if "app.set" not in app:
        return errors

    try:
        s = settings(app["app.set"])
    except UnicodeDecodeError:
        return errors + ["app.set is not UTF-8 text"]
    errors += [f"app.set: '{f}' is missing" for f in FIELDS if not s.get(f)]
    if s.get("category") and s["category"] not in CATEGORIES:
        errors.append(f"app.set: unknown category '{s['category']}'")
    if not previous and s.get("github") and s["github"].lower() != author.lower() and author != owner:
        errors.append("app.set: 'github' must be the account that opened the pull request")

    version = s.get("version", "")
    if version and not re.fullmatch(r"[0-9]{1,6}(\.[0-9]{1,6}){1,3}", version):
        errors.append("app.set: 'version' must look like 1.0 or 1.2.1")
    elif version and previous.get("version") and number(version) <= number(previous["version"]):
        errors.append(f"app.set: 'version' must be higher than {previous['version']}")

    program = s.get("file", "")
    if program:
        kinds = (".ex", ".rhai") if official else (".rhai",)
        if "/" in program or "\\" in program or not program.endswith(kinds):
            errors.append(f"app.set: 'file' must be a {' or '.join(kinds)} file in the app folder")
        elif program not in app:
            errors.append(f"{program} is missing")
        elif program.endswith(".ex") and not colena_program(app[program]):
            errors.append(f"{program} is not a ColenA program")
    for n, d in app.items():
        if n.endswith(".rhai"):
            try:
                d.decode("utf-8")
            except UnicodeDecodeError:
                errors.append(f"{n} is not UTF-8 text")
        if official and n == program and n.endswith(".ex"):
            continue
        if n.lower().endswith((".ex", ".exe", ".dll", ".so", ".elf")) or d[:4] == b"\x7fELF" or d[:2] == b"MZ":
            errors.append(f"{n}: compiled programs are not accepted")
    if "icon.png" in app:
        size = png_size(app["icon.png"])
        if not size or size[0] != size[1] or not 64 <= size[0] <= 256:
            errors.append("icon.png must be a square PNG, 64 to 256 pixels")
    if "screenshot.png" in app:
        size = png_size(app["screenshot.png"])
        if not size or not (0 < size[0] <= SCREENSHOT[0] and 0 < size[1] <= SCREENSHOT[1]):
            errors.append(f"screenshot.png must be a PNG, at most {SCREENSHOT[0]}x{SCREENSHOT[1]} pixels")

    if s.get("name"):
        for p, d in new.items():
            other = os.path.dirname(p)
            if os.path.basename(p) == "app.set" and other != path and d is not None:
                try:
                    if settings(d).get("name", "").casefold() == s["name"].casefold():
                        errors.append(f"the name '{s['name']}' is already used by {other}")
                except UnicodeDecodeError:
                    pass
    return errors


def main():
    base, fresh, author, owner = sys.argv[1:]
    old, new = files(base), files(fresh)
    changed = sorted(p for p in old.keys() | new.keys() if p not in old or p not in new or old[p] != new[p])
    apps, errors = set(), []
    for p in changed:
        parts = p.split(os.sep)
        if parts[0] in ("Store", "Community") and len(parts) > 2:
            apps.add(os.path.join(parts[0], parts[1]))
        elif author != owner:
            errors.append(f"{p}: only files inside an app folder can be changed")
    if author != owner:
        errors += [f"{a}: Store is for official apps, use Community" for a in sorted(apps) if a.startswith("Store")]
        if len(apps) > 1:
            errors.append("send one app per pull request")
    for a in sorted(apps):
        errors += [f"{a}: {e}" for e in check_app(a, old, new, author, owner)]
    for e in errors:
        print("ERROR", ascii(e))
    print(f"{len(apps)} app(s) checked, {len(errors)} problem(s)")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
