// Builds the app list from the same catalog ColenA reads.
(async function () {
  const answer = await fetch("catalog.set", { cache: "no-cache" });
  if (!answer.ok) return;
  const apps = [];
  for (const raw of (await answer.text()).split("\n")) {
    const line = raw.trim();
    const head = line.match(/^\[(.+)\]$/);
    if (head) apps.push({ name: head[1] });
    else if (apps.length && line.includes("=")) {
      const i = line.indexOf("=");
      apps[apps.length - 1][line.slice(0, i).trim()] = line.slice(i + 1).trim();
    }
  }
  const el = (tag, text, cls) => {
    const e = document.createElement(tag);
    if (text) e.textContent = text;
    if (cls) e.className = cls;
    return e;
  };
  const list = document.getElementById("list");
  for (const a of apps) {
    // Only app folders of this repository
    if (!/^(Store|Community)\/[a-z0-9-]+$/.test(a.folder || "")) continue;
    const li = el("li");
    const icon = el("img");
    icon.src = a.folder + "/icon.png";
    icon.alt = "";
    icon.width = icon.height = 56;
    icon.loading = "lazy";
    const box = el("div");
    box.append(el("h3", a.name), el("p", a.description), el("small", a.author + " · " + a.version));
    box.lang = "tr";
    box.className = "app";
    li.append(icon, box);
    list.append(li);
  }
  if (list.children.length) document.getElementById("fallback").hidden = true;
})().catch(() => {});
