#!/usr/bin/env node
"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");
const { pathToFileURL } = require("url");

const FONT_SPECS = [
  { file: "LiberationSans-Regular.ttf", family: "Liberation Sans", weight: 400, style: "normal" },
  { file: "LiberationSans-Bold.ttf", family: "Liberation Sans", weight: 700, style: "normal" },
  { file: "LiberationSans-Italic.ttf", family: "Liberation Sans", weight: 400, style: "italic" },
  { file: "LiberationSans-BoldItalic.ttf", family: "Liberation Sans", weight: 700, style: "italic" },
  { file: "DejaVuSansMono.ttf", family: "DejaVu Sans Mono", weight: 400, style: "normal" },
];

const BANNED_SVG_PATTERNS = [
  { name: "feDropShadow", re: /<\s*feDropShadow\b/i },
  { name: "linearGradient", re: /<\s*linearGradient\b/i },
  { name: "LinBiolinum", re: /LinBiolinum|Linux\s+Biolinum/i },
  { name: "Inconsolata", re: /Inconsolata/i },
];

function loadPlaywright() {
  let err;
  for (const name of ["playwright", "playwright-core"]) {
    try {
      return require(name);
    } catch (e) {
      err = e;
    }
  }
  {
    const nodePaths = (process.env.NODE_PATH || "").split(path.delimiter).filter(Boolean);
    for (const dir of nodePaths) {
      const candidate = path.join(dir, "playwright");
      if (fs.existsSync(candidate)) {
        return require(candidate);
      }
    }
    throw new Error(
      `Cannot load 'playwright'. Run 'npm install' in this scripts folder or set NODE_PATH. Original error: ${err.message}`
    );
  }
}

function discoverChromeBin() {
  if (process.env.CHROME_BIN && fs.existsSync(process.env.CHROME_BIN)) {
    return process.env.CHROME_BIN;
  }
  const installed = [
    [process.env.PROGRAMFILES, "Google/Chrome/Application/chrome.exe"],
    [process.env["PROGRAMFILES(X86)"], "Microsoft/Edge/Application/msedge.exe"],
    ["/Applications", "Google Chrome.app/Contents/MacOS/Google Chrome"],
    ["/usr/bin", "google-chrome"],
    ["/usr/bin", "chromium"],
  ]
    .filter(([root]) => root)
    .map(([root, rel]) => path.join(root, rel))
    .find((full) => fs.existsSync(full));
  const roots = [
    process.env.PLAYWRIGHT_BROWSERS_PATH,
    process.env.TMPDIR ? path.join(process.env.TMPDIR, "playwright-browsers") : null,
  ].filter(Boolean);
  for (const root of roots) {
    if (!fs.existsSync(root)) continue;
    try {
      const entries = fs.readdirSync(root).filter((e) => e.startsWith("chromium"));
      for (const rel of ["chrome-linux/headless_shell", "chrome-linux/chrome", "chrome-linux64/chrome"]) {
        for (const entry of entries) {
          const full = path.join(root, entry, rel);
          if (fs.existsSync(full)) return full;
        }
      }
    } catch (_) {
      // Ignore unreadable directories and fall through to Playwright default.
    }
  }
  return installed;
}

function buildFontCss(extraDirs, svgPath) {
  const searchDirs = [
    ...extraDirs,
    ...(process.env.FIGURE_FONTS_DIR
      ? process.env.FIGURE_FONTS_DIR.split(path.delimiter).filter(Boolean)
      : []),
    path.join(__dirname, "fonts"),
    path.join(path.dirname(svgPath), "fonts"),
    path.join(path.dirname(svgPath), "..", "fonts"),
    path.join(path.dirname(svgPath), "..", "scripts", "fonts"),
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/liberation2",
    "/usr/share/fonts/liberation",
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/dejavu",
    "/Library/Fonts",
    "/System/Library/Fonts/Supplemental",
  ].map((d) => path.resolve(d));

  const seen = new Set();
  const uniqueDirs = searchDirs.filter((d) => {
    if (seen.has(d)) return false;
    seen.add(d);
    return fs.existsSync(d);
  });

  const rules = [];
  for (const spec of FONT_SPECS) {
    for (const dir of uniqueDirs) {
      const full = path.join(dir, spec.file);
      if (fs.existsSync(full)) {
        const fileUrl = pathToFileURL(full).href;
        rules.push(
          `@font-face {\n` +
            `  font-family: '${spec.family}';\n` +
            `  src: url('${fileUrl}') format('truetype');\n` +
            `  font-weight: ${spec.weight};\n` +
            `  font-style: ${spec.style};\n` +
            `}`
        );
        break;
      }
    }
  }
  return rules.join("\n");
}

function parseSvgSizePt(svg) {
  const openTagMatch = svg.match(/<svg\b[^>]*>/i);
  const tag = openTagMatch ? openTagMatch[0] : "";
  const parseDim = (attr) => {
    const m = tag.match(new RegExp(`${attr}="([0-9.]+)(pt|px)?"`, "i"));
    if (!m) return null;
    const val = Number(m[1]);
    const unit = (m[2] || "pt").toLowerCase();
    return unit === "px" ? val * 0.75 : val;
  };
  let wPt = parseDim("width");
  let hPt = parseDim("height");
  if (!wPt || !hPt) {
    const vb = tag.match(/viewBox="[\s]*[0-9.-]+[\s,]+[0-9.-]+[\s,]+([0-9.]+)[\s,]+([0-9.]+)[\s]*"/i);
    if (vb) {
      wPt = wPt || Number(vb[1]);
      hPt = hPt || Number(vb[2]);
    }
  }
  if (!wPt || !hPt || Number.isNaN(wPt) || Number.isNaN(hPt)) {
    throw new Error("Could not determine SVG width/height in pt from <svg> attributes or viewBox.");
  }
  return { wPt, hPt };
}

function parseArgs(argv) {
  const pairs = [];
  const fontDirs = [];
  let strict = false;
  let quiet = false;
  let allowBannedSvg = false;

  for (let i = 0; i < argv.length; i++) {
    const tok = argv[i];
    if (tok === "--svg" && argv[i + 2] === "--pdf") {
      const svgPath = path.resolve(argv[i + 1]);
      const pdfPath = path.resolve(argv[i + 3]);
      pairs.push({ name: path.basename(pdfPath, ".pdf"), svgPath, pdfPath });
      i += 3;
    } else if (tok === "--fonts-dir" && argv[i + 1]) {
      fontDirs.push(argv[++i]);
    } else if (tok === "--strict") {
      strict = true;
    } else if (tok === "--quiet") {
      quiet = true;
    } else if (tok === "--allow-banned-svg") {
      allowBannedSvg = true;
    } else if (tok === "-h" || tok === "--help") {
      console.log(
        "Usage: node render_svg_to_pdf.cjs --svg <in.svg> --pdf <out.pdf> [--svg ... --pdf ...]\n" +
          "  --fonts-dir <dir>    Additional directory to search for Liberation Sans / DejaVu Sans Mono TTFs\n" +
          "  --strict             Exit non-zero if any text overflow, text overlap, or banned SVG tag occurs\n" +
          "  --allow-banned-svg   Skip static check for feDropShadow / linearGradient / LinBiolinum\n" +
          "  --quiet              Suppress per-element bounding-box dump"
      );
      process.exit(0);
    } else {
      throw new Error(`Unrecognized argument: ${tok}`);
    }
  }
  if (!pairs.length) {
    throw new Error("Usage: node render_svg_to_pdf.cjs --svg <in.svg> --pdf <out.pdf> [--strict]");
  }
  return { pairs, fontDirs, strict, quiet, allowBannedSvg };
}

(async () => {
  const { pairs, fontDirs, strict, quiet, allowBannedSvg } = parseArgs(process.argv.slice(2));
  const { chromium } = loadPlaywright();

  const launchOpts = {
    headless: true,
    args: [
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--disable-background-networking",
      "--allow-file-access-from-files",
    ],
  };
  const chromeBin = discoverChromeBin();
  if (chromeBin) {
    launchOpts.executablePath = chromeBin;
  }

  let hadFailure = false;
  const browser = await chromium.launch(launchOpts);
  try {
    const page = await browser.newPage();
    for (const { name, svgPath, pdfPath } of pairs) {
      const svg = fs.readFileSync(svgPath, "utf-8");
      const bannedHits = allowBannedSvg
        ? []
        : BANNED_SVG_PATTERNS.filter((p) => p.re.test(svg)).map((p) => p.name);

      const { wPt, hPt } = parseSvgSizePt(svg);
      const fontCss = buildFontCss(fontDirs, svgPath);
      const html = `<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
${fontCss}
@page { size: ${wPt}pt ${hPt}pt; margin: 0; }
html, body { margin: 0; padding: 0; width: ${wPt}pt; height: ${hPt}pt; background: #fff; }
svg { display: block; width: ${wPt}pt; height: ${hPt}pt; }
</style>
</head>
<body>${svg}</body>
</html>`;

      const tmpDir = process.env.TMPDIR || os.tmpdir();
      fs.mkdirSync(tmpDir, { recursive: true });
      const tmpHtml = path.join(tmpDir, `${name}_${process.pid}_${Date.now()}_render.html`);
      fs.writeFileSync(tmpHtml, html, "utf-8");

      try {
        await page.goto(pathToFileURL(tmpHtml).href, { waitUntil: "networkidle" });
        await page.evaluate(() => document.fonts.ready);

        const report = await page.evaluate(({ wPt, hPt }) => {
          const svgEl = document.querySelector("svg");
          const svgRect = svgEl.getBoundingClientRect();
          const scale = wPt / svgRect.width;
          const texts = [...document.querySelectorAll("svg text")]
            .map((el) => {
              const r = el.getBoundingClientRect();
              return {
                text: (el.textContent || "").trim(),
                x1: Number(((r.left - svgRect.left) * scale).toFixed(1)),
                y1: Number(((r.top - svgRect.top) * scale).toFixed(1)),
                x2: Number(((r.right - svgRect.left) * scale).toFixed(1)),
                y2: Number(((r.bottom - svgRect.top) * scale).toFixed(1)),
                size: Number(el.getAttribute("font-size") || 0),
              };
            })
            .filter((t) => t.text.length > 0 && t.x2 > t.x1 && t.y2 > t.y1);

          const overflows = texts.filter((t) => t.x1 < 0 || t.x2 > wPt || t.y1 < 0 || t.y2 > hPt);
          const overlaps = [];
          for (let i = 0; i < texts.length; i++) {
            for (let j = i + 1; j < texts.length; j++) {
              const a = texts[i];
              const b = texts[j];
              const ox = Math.min(a.x2, b.x2) - Math.max(a.x1, b.x1);
              const oy = Math.min(a.y2, b.y2) - Math.max(a.y1, b.y1);
              if (ox > 0.5 && oy > 0.5) {
                overlaps.push([a.text, b.text, Number(ox.toFixed(1)), Number(oy.toFixed(1))]);
              }
            }
          }
          const loadedFonts = [...document.fonts]
            .filter((f) => f.status === "loaded")
            .map((f) => `${f.family}:${f.weight}:${f.style}`);
          return { loadedFonts, textCount: texts.length, overflows, overlaps, texts };
        }, { wPt, hPt });

        console.log(`=== ${name} (${wPt}pt x ${hPt}pt) ===`);
        console.log("Loaded fonts:", [...new Set(report.loadedFonts)].join(", ") || "(system fallback)");
        console.log("Banned SVG tags:", JSON.stringify(bannedHits));
        console.log("Overflows:", JSON.stringify(report.overflows));
        console.log("Text overlaps:", JSON.stringify(report.overlaps));
        if (!quiet) {
          for (const t of report.texts) {
            console.log(`  [${t.x1}..${t.x2}, ${t.y1}..${t.y2}] (${t.size}pt) "${t.text}"`);
          }
        }

        fs.mkdirSync(path.dirname(pdfPath), { recursive: true });
        await page.pdf({
          path: pdfPath,
          preferCSSPageSize: true,
          printBackground: true,
        });

        if (strict && (bannedHits.length || report.overflows.length || report.overlaps.length)) {
          hadFailure = true;
        }
      } finally {
        try {
          fs.unlinkSync(tmpHtml);
        } catch (_) {}
      }
    }
  } finally {
    await browser.close();
  }

  if (hadFailure) {
    process.exitCode = 1;
  }
})().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
