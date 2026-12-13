// Buduje notatki: _work/notatki_src/*.md  ->  ../../Notatki - WDI.html
const fs = require("fs");
const path = require("path");
const MarkdownIt = require("markdown-it");
const anchor = require("markdown-it-anchor");
const katex = require("katex");
const hljs = require("highlight.js/lib/core");
hljs.registerLanguage("c", require("highlight.js/lib/languages/c"));
hljs.registerLanguage("cpp", require("highlight.js/lib/languages/cpp"));
hljs.registerLanguage("python", require("highlight.js/lib/languages/python"));
hljs.registerLanguage("x86asm", require("highlight.js/lib/languages/x86asm"));
hljs.registerLanguage("awk", require("highlight.js/lib/languages/awk"));
hljs.registerLanguage("bash", require("highlight.js/lib/languages/bash"));
hljs.registerLanguage("plaintext", require("highlight.js/lib/languages/plaintext"));
const LANG_ALIAS = { asm: "x86asm", nasm: "x86asm", py: "python", "c++": "cpp", sh: "bash", text: "plaintext", txt: "plaintext", regex: "plaintext" };
const escHtml = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

const ROOT = path.resolve(__dirname, "..", "..");
const SRC = process.env.NOTES_SRC || path.resolve(__dirname, "..", "notatki_src");
const OUT = process.env.NOTES_OUT || path.join(ROOT, "Notatki - WDI.html");
const ASSETS = path.join(ROOT, "notatki_assets");
const ANIM = path.join(ROOT, "animacje");

const slugify = (s) =>
  s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/ł/g, "l").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

const md = new MarkdownIt({
  html: true, linkify: false, typographer: false,
  highlight: (str, lang) => {
    const l = LANG_ALIAS[(lang || "").toLowerCase()] || (lang || "").toLowerCase();
    if (l && hljs.getLanguage(l)) {
      try { return `<pre class="hljs lang-${l}"><code>` + hljs.highlight(str, { language: l, ignoreIllegals: true }).value + "</code></pre>"; } catch (e) {}
    }
    return `<pre class="hljs"><code>` + escHtml(str) + "</code></pre>";
  },
})
  .use(anchor, { slugify, level: [1, 2, 3] });

const warnings = [];

function renderMath(src, display, file) {
  try {
    return katex.renderToString(src, { displayMode: display, throwOnError: true, strict: "ignore", output: "html" });
  } catch (e) {
    warnings.push(`${file}: KaTeX: ${e.message.split("\n")[0]}  ::  ${src.slice(0, 80)}`);
    return `<span class="katex-error">${src}</span>`;
  }
}

function processFile(file, opts = {}) {
  let text = fs.readFileSync(path.join(SRC, file), "utf8").replace(/\r\n/g, "\n");
  const store = [];
  const ph = (html) => { store.push(html); return `MATHPH${store.length - 1}X`; };
  // chroń bloki kodu
  const code = [];
  text = text.replace(/```[\s\S]*?```/g, (m) => { code.push(m); return `CODEPH${code.length - 1}X`; });
  // chroń też kod inline (`...` i ``...``) — w AWK/regex są znaki $
  text = text.replace(/(``?)(?!`)([^`\n]+?)\1(?!`)/g, (m) => { code.push(m); return `CODEPH${code.length - 1}X`; });
  // $$ ... $$
  text = text.replace(/\$\$([\s\S]+?)\$\$/g, (m, t) => ph(`<div class="mathblock">${renderMath(t.trim(), true, file)}</div>`));
  // $ ... $ (inline, jednolinijkowe)
  text = text.replace(/(^|[^\\$])\$([^\s$](?:[^$\n]*?[^\s$])?)\$(?!\d)/g, (m, pre, t) => pre + ph(renderMath(t, false, file)));
  text = text.replace(/\\\$/g, "$");
  text = text.replace(/CODEPH(\d+)X/g, (m, i) => code[+i]);
  // wideo
  text = text.replace(/^@\[video\]\(([^)]+)\)\s*$/gm, (m, f) => {
    const base = f.replace(/\.mp4$/, "");
    if (!fs.existsSync(path.join(ANIM, f))) warnings.push(`${file}: brak pliku wideo ${f}`);
    return `<figure class="video"><video controls preload="metadata" src="animacje/${f}">` +
      `<track kind="subtitles" src="animacje/${base}.vtt" srclang="pl" label="Polski"></video>` +
      `<figcaption>🎬 Animacja: ${base}</figcaption></figure>`;
  });
  let html = md.render(text);
  // MATHPH wewnątrz atrybutów id (z nagłówków) -> usuń
  html = html.replace(/id="([^"]*)"/g, (m, id) => `id="${id.replace(/mathph\d+x/gi, "m")}"`);
  html = html.replace(/MATHPH(\d+)X/g, (m, i) => store[+i]);
  // callouty
  const kinds = [
    [/^Definicja/, "def"], [/^Intuicja/, "int"], [/^Uwaga/, "warn"], [/^Pułapka/, "warn"],
    [/^Wzór/, "formula"], [/^Wzory/, "formula"], [/^Przykład/, "ex"], [/^Na kolosie/, "exam"], [/^Na teście/, "exam"], [/^Na egzaminie/, "exam"], [/^Zadanie z testu/, "exam"],
    [/^Twierdzenie/, "def"], [/^Zapamiętaj/, "formula"], [/^Ściąga/, "formula"], [/^Wskazówka/, "int"],
  ];
  html = html.replace(/<blockquote>\s*<p><strong>([^<]*)/g, (m, label) => {
    let cls = "note";
    for (const [re, c] of kinds) if (re.test(label.trim())) { cls = c; break; }
    return `<blockquote class="callout c-${cls}"><p><strong>${label}`;
  });
  // obrazki -> data URI (strona ma być jednym przenośnym plikiem)
  html = html.replace(/<img src="([^"]+)"/g, (m, src) => {
    if (/^data:|^https?:/.test(src)) return m;
    const s = decodeURIComponent(src);
    const cand = [path.join(SRC, s), path.join(ROOT, s), path.join(ANIM, s)];
    const f = cand.find((c) => fs.existsSync(c));
    if (!f) { warnings.push(`${file}: brak obrazka ${src}`); return m; }
    if (opts.imgDir) {
      fs.mkdirSync(opts.imgDir, { recursive: true });
      fs.copyFileSync(f, path.join(opts.imgDir, path.basename(f)));
      return `<img loading="lazy" src="img/${path.basename(f)}"`;
    }
    const ext = path.extname(f).slice(1).toLowerCase().replace("jpg", "jpeg");
    return `<img loading="lazy" src="data:image/${ext};base64,${fs.readFileSync(f).toString("base64")}"`;
  });
  // tabele w przewijanym kontenerze
  html = html.replace(/<table>/g, '<div class="tablewrap"><table>').replace(/<\/table>/g, "</table></div>");
  return html;
}

function srtToVtt() {
  if (!fs.existsSync(ANIM)) return;
  for (const f of fs.readdirSync(ANIM)) {
    if (!f.endsWith(".srt")) continue;
    const s = fs.readFileSync(path.join(ANIM, f), "utf8").replace(/\r\n/g, "\n");
    const v = "WEBVTT\n\n" + s.replace(/(\d\d:\d\d:\d\d),(\d\d\d)/g, "$1.$2");
    fs.writeFileSync(path.join(ANIM, f.replace(/\.srt$/, ".vtt")), v);
  }
}

function copyAssets() {
  fs.mkdirSync(path.join(ASSETS, "fonts"), { recursive: true });
  const kd = path.join(__dirname, "node_modules", "katex", "dist");
  fs.copyFileSync(path.join(kd, "katex.min.css"), path.join(ASSETS, "katex.min.css"));
  for (const f of fs.readdirSync(path.join(kd, "fonts")))
    if (f.endsWith(".woff2")) fs.copyFileSync(path.join(kd, "fonts", f), path.join(ASSETS, "fonts", f));
}

function build() {
  srtToVtt();
  const files = fs.readdirSync(SRC).filter((f) => f.endsWith(".md")).sort();
  let body = "";
  const toc = [];
  for (const f of files) {
    const html = processFile(f);
    const chapId = "ch-" + f.replace(/\.md$/, "");
    body += `<section class="chapter" id="${chapId}">\n${html}\n</section>\n`;
    // spis treści: h1 i h2
    const re = /<h([12]) id="([^"]+)"[^>]*>([\s\S]*?)<\/h\1>/g;
    let m;
    while ((m = re.exec(html))) {
      const txt = m[3].replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim();
      toc.push({ lvl: +m[1], id: m[2], txt });
    }
  }
  let tocHtml = "";
  let open = false;
  for (const t of toc) {
    if (t.lvl === 1) {
      if (open) tocHtml += "</ul></li>";
      tocHtml += `<li class="t1"><a href="#${t.id}">${t.txt}</a><ul>`;
      open = true;
    } else tocHtml += `<li class="t2"><a href="#${t.id}">${t.txt}</a></li>`;
  }
  if (open) tocHtml += "</ul></li>";
  const tpl = fs.readFileSync(path.join(__dirname, "template.html"), "utf8");
  const kd = path.join(__dirname, "node_modules", "katex", "dist");
  let kcss = fs.readFileSync(path.join(kd, "katex.min.css"), "utf8");
  kcss = kcss.replace(/src:([^;}]*)/g, (m, list) => {
    const w = /url\((fonts\/[^)]+\.woff2)\)/.exec(list);
    if (!w) return m;
    const b64 = fs.readFileSync(path.join(kd, w[1])).toString("base64");
    return `src:url(data:font/woff2;base64,${b64}) format("woff2")`;
  });
  const out = tpl.replace('<link rel="stylesheet" href="notatki_assets/katex.min.css">', () => `<style>${kcss}</style>`)
    .replace("{{TOC}}", tocHtml).replace("{{BODY}}", body)
    .replace("{{DATE}}", new Date().toISOString().slice(0, 10));
  fs.writeFileSync(OUT, out);
  console.log(`OK: ${OUT}  (${files.length} rozdziałów, ${Math.round(out.length / 1024)} KB)`);
  if (warnings.length) {
    console.log(`OSTRZEŻENIA (${warnings.length}):`);
    for (const w of warnings) console.log("  - " + w);
  }
}

if (require.main === module) build();
module.exports = { processFile, srtToVtt, warnings, SRC, ROOT, ANIM, slugify };
