// Buduje wielostronicową stronę pod GitHub Pages:  _work/notatki_src/*.md  ->  site/
const fs = require("fs");
const path = require("path");
const { processFile, srtToVtt, warnings, SRC, ROOT, ANIM } = require("./build.js");

const OUT = process.env.SITE_OUT || path.join(ROOT, "site");
const KD = path.join(__dirname, "node_modules", "katex", "dist");
const DATE = new Date().toISOString().slice(0, 10);
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const strip = (h) => h.replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim();

function main() {
  fs.mkdirSync(path.join(OUT, "assets", "fonts"), { recursive: true });
  fs.mkdirSync(path.join(OUT, "animacje"), { recursive: true });
  srtToVtt();

  // assets
  fs.copyFileSync(path.join(KD, "katex.min.css"), path.join(OUT, "assets", "katex.min.css"));
  for (const f of fs.readdirSync(path.join(KD, "fonts")))
    if (f.endsWith(".woff2")) fs.copyFileSync(path.join(KD, "fonts", f), path.join(OUT, "assets", "fonts", f));
  fs.copyFileSync(path.join(__dirname, "style.css"), path.join(OUT, "assets", "style.css"));
  fs.copyFileSync(path.join(__dirname, "app.js"), path.join(OUT, "assets", "app.js"));
  fs.writeFileSync(path.join(OUT, ".nojekyll"), "");

  // rozdziały
  const files = fs.readdirSync(SRC).filter((f) => f.endsWith(".md")).sort();
  const chs = files.map((f) => {
    const id = f.replace(/\.md$/, "");
    const html = processFile(f, { imgDir: path.join(OUT, "img") });
    const h1 = /<h1 id="([^"]+)"[^>]*>([\s\S]*?)<\/h1>/.exec(html);
    const title = h1 ? strip(h1[2]) : id;
    const h2s = [];
    const re = /<h2 id="([^"]+)"[^>]*>([\s\S]*?)<\/h2>/g;
    let m;
    while ((m = re.exec(html))) h2s.push({ id: m[1], txt: strip(m[2]) });
    const afterH1 = h1 ? html.slice(h1.index + h1[0].length) : html;
    const p = /<p>([\s\S]*?)<\/p>/.exec(afterH1);
    let desc = p ? strip(p[1].replace(/<span class="katex">[\s\S]*?<\/annotation>/g, "")) : "";
    if (desc.length > 170) desc = desc.slice(0, 167).replace(/\s+\S*$/, "") + "…";
    const videos = [...html.matchAll(/<video [^>]*src="animacje\/([^"]+)"/g)].map((x) => x[1]);
    return { id, file: id + ".html", title, h2s, html, desc, videos };
  });

  // odnośniki #id do innych rozdziałów -> plik.html#id
  const owner = {};
  for (const c of chs) for (const m of c.html.matchAll(/ id="([^"]+)"/g)) owner[m[1]] ??= c;
  for (const c of chs)
    c.html = c.html.replace(/href="#([^"]+)"/g, (m, id) => {
      const o = owner[id];
      if (!o) { warnings.push(`${c.id}: odnośnik do nieistniejącego #${id}`); return m; }
      return o === c ? m : `href="${o.file}#${id}"`;
    });

  // wideo + napisy
  for (const c of chs)
    for (const v of c.videos) {
      const base = v.replace(/\.mp4$/, "");
      for (const ext of [".mp4", ".vtt"]) {
        const src = path.join(ANIM, base + ext);
        if (fs.existsSync(src)) fs.copyFileSync(src, path.join(OUT, "animacje", base + ext));
        else warnings.push(`brak ${base + ext}`);
      }
    }

  const tpl = fs.readFileSync(path.join(__dirname, "page.html"), "utf8");
  const chapList = `<script>window.MD_CHAPTERS=${JSON.stringify(chs.map((c) => c.id))};</script>\n`;

  function toc(current) {
    return chs.map((c) => {
      const cur = c.id === current;
      const href = (h) => (cur ? "" : c.file) + "#" + h;
      const sub = c.h2s.map((h) => `<li class="t2"><a href="${href(h.id)}">${esc(h.txt)}</a></li>`).join("");
      return `<li class="t1${cur ? " current open" : ""}" data-ch="${c.id}"><a href="${c.file}">${esc(c.title)}</a><ul>${sub}</ul></li>`;
    }).join("");
  }

  function page(id, title, body, pager) {
    return tpl.replace("{{TITLE}}", () => esc(title)).replace("{{PAGE}}", id).replace("{{DATE}}", DATE)
      .replace("{{TOC}}", () => toc(id)).replace("{{BODY}}", () => body).replace("{{PAGER}}", () => pager)
      .replace('<script src="assets/app.js">', () => chapList + '<script src="assets/app.js">');
  }

  chs.forEach((c, i) => {
    const prev = chs[i - 1], next = chs[i + 1];
    const pager = `<nav class="pager">` +
      (prev ? `<a class="prev" href="${prev.file}"><small>← Poprzedni</small>${esc(prev.title)}</a>` : `<a class="prev" href="index.html"><small>←</small>Strona główna</a>`) +
      (next ? `<a class="next" href="${next.file}"><small>Następny →</small>${esc(next.title)}</a>` : `<a class="next" href="index.html"><small>→</small>Strona główna</a>`) +
      `</nav>`;
    const body = `<section class="chapter" id="ch-${c.id}">\n${c.html}\n</section>`;
    fs.writeFileSync(path.join(OUT, c.file), page(c.id, `${c.title} — WDI`, body, pager));
  });

  // strona główna
  const prio = new Set(["03-asembler", "04-podprogramy-stos", "08-metody-numeryczne", "09-przetwarzanie-tekstu", "02-uklady-cyfrowe", "07-zlozonosc", "99-dawne-testy"]);
  const cards = chs.map((c) => {
    const num = /^\d+/.exec(c.id)[0];
    const label = num === "00" ? "START" : num === "99" ? "DAWNE TESTY" : num === "98" ? "ARKUSZE PRÓBNE" : "ROZDZIAŁ " + (+num);
    const ttl = c.title.replace(/^\d+\.\s*/, "");
    const meta = [c.videos.length ? `🎬 ${c.videos.length === 1 ? "animacja" : c.videos.length + " animacje"}` : "",
      prio.has(c.id) ? "⭐ pewne zadanie na teście" : ""].filter(Boolean).join(" · ");
    return `<a class="card${prio.has(c.id) ? " prio" : ""}" data-ch="${c.id}" href="${c.file}">` +
      `<span class="done">✓</span><span class="num">${label}</span><span class="ttl">${esc(ttl)}</span>` +
      `<span class="home-note">${esc(c.desc)}</span><span class="meta">${meta}</span></a>`;
  }).join("\n");
  const home = `<div class="hero"><h1>Wprowadzenie do informatyki</h1>
<p>Notatki na test z WDI (tematy 1–10): teoria od zera, przepisy krok po kroku, wszystkie dawne testy z rozwiązaniami, arkusze próbne, ściągi i animacje z lektorem.</p>
<div class="home-progress"><div></div></div></div>
<p class="home-note">Zacznij od rozdziału 0 (jak się uczyć), potem idź po kolei. Zaznaczaj „Rozdział przerobiony” na dole każdej strony — postęp zapisuje się w przeglądarce.</p>
<div class="cards">${cards}</div>`;
  fs.writeFileSync(path.join(OUT, "index.html"), page("index", "Wprowadzenie do informatyki — notatki na test", home, ""));

  console.log(`OK: ${OUT}  (${chs.length} rozdziałów + index)`);
  if (warnings.length) { console.log(`OSTRZEŻENIA (${warnings.length}):`); for (const w of warnings) console.log("  - " + w); }
}

main();
