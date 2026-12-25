// Shows the download once a ColenA release is published on GitHub.
// Until then, or if GitHub cannot be reached, the page stays as it is.
(async function () {
  const repo = "ahmetemiresaribiyik-design/ColenA-hub";
  const answer = await fetch("https://api.github.com/repos/" + repo + "/releases?per_page=30", {
    headers: { Accept: "application/vnd.github+json" },
  });
  if (!answer.ok) return;
  // System releases are tagged v27.0; other tags hold packages
  const file = (r) => (r.assets || []).find((a) => a.name === "colena.zip");
  const r = (await answer.json()).find((r) => !r.draft && !r.prerelease && /^v\d+(\.\d+)+$/.test(r.tag_name) && file(r));
  if (!r) return;
  const zip = file(r);
  const home = "https://github.com/" + repo + "/releases/";
  if (!zip.browser_download_url.toLowerCase().startsWith((home + "download/").toLowerCase())) return;

  const id = (x) => document.getElementById(x);
  const version = r.tag_name.slice(1);
  document.querySelectorAll("[data-version]").forEach((e) => { e.textContent = version; });
  id("zip").href = zip.browser_download_url;
  id("notes").href = home + "tag/" + r.tag_name;
  const day = new Date(r.published_at);
  const megabytes = zip.size / 1048576;
  for (const lang of ["en", "tr"]) {
    const date = day.toLocaleDateString(lang === "tr" ? "tr-TR" : "en-GB", { day: "numeric", month: "long", year: "numeric" });
    const size = megabytes.toLocaleString(lang, { maximumFractionDigits: megabytes < 10 ? 1 : 0 });
    id("facts-" + lang).textContent = date + " · " + size + " MB";
    // The bullet list under this heading of the release notes, as plain text
    const title = lang === "tr" ? "Yenilikler" : "What's new";
    const part = (r.body || "").replace(/\r/g, "").split(/^## /m).find((p) => p.split("\n")[0].trim() === title);
    for (const line of (part || "").split("\n")) {
      const item = line.match(/^[-*] +(.+)/);
      if (!item) continue;
      const li = document.createElement("li");
      li.textContent = item[1].replace(/\*\*|`/g, "");
      id("new-" + lang).append(li);
    }
  }
  const sum = /^sha256:([0-9a-f]{64})$/.exec(zip.digest || "");
  if (sum) id("sum").textContent = sum[1];
  else id("sum-row").hidden = true;
  id("soon").hidden = true;
  id("release").hidden = false;
  document.querySelectorAll("[data-soon]").forEach((e) => { e.hidden = true; });
  document.querySelectorAll("[data-out]").forEach((e) => { e.hidden = false; });
})().catch(() => {});
