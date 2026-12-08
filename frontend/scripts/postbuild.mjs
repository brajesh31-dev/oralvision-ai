// Runs after `vite build`. Generates files Netlify reads from the publish dir:
//   _redirects  API proxy (when ORALAID_API_ORIGIN is set) + SPA fallback
//   sitemap.xml with the public routes, stamped with the build date
// Keeping this in a script lets the backend origin come from an env var,
// which netlify.toml redirects cannot read.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

const dist = new URL("../dist/", import.meta.url);
const site = (process.env.SITE_URL || process.env.URL || "").replace(/\/$/, "");
const api = (process.env.ORALAID_API_ORIGIN || "").replace(/\/$/, "");

const redirects = [];
if (api) {
  // 200 = rewrite (proxy). The browser only ever talks to the Netlify domain,
  // so there is no CORS and the backend origin stays private.
  redirects.push(`/api/*    ${api}/api/:splat    200!`);
  redirects.push(`/files/*  ${api}/files/:splat  200!`);
} else {
  console.info("[postbuild] no external API rewrite configured");
}
redirects.push("/*  /index.html  200");
writeFileSync(new URL("_redirects", dist), redirects.join("\n") + "\n");

const routes = [
  ["/", "1.0", "weekly"], ["/platform", "0.9", "monthly"], ["/models", "0.9", "monthly"],
  ["/deployment", "0.8", "monthly"], ["/pricing", "0.8", "monthly"], ["/roadmap", "0.7", "weekly"],
  ["/docs", "0.7", "monthly"], ["/security", "0.6", "monthly"], ["/about", "0.5", "yearly"],
  ["/contact", "0.5", "yearly"], ["/support", "0.5", "monthly"], ["/case-study", "0.8", "monthly"], ["/privacy", "0.2", "yearly"], ["/terms", "0.2", "yearly"],
];
const today = new Date().toISOString().slice(0, 10);
const sitemap = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${routes.map(([p, pr, f]) => `  <url><loc>${site}${p}</loc><lastmod>${today}</lastmod><changefreq>${f}</changefreq><priority>${pr}</priority></url>`).join("\n")}
</urlset>
`;
if (site) writeFileSync(new URL("sitemap.xml", dist), sitemap);
console.log(`[postbuild] wrote _redirects${site ? " and sitemap.xml" : ""}`);

if (process.env.VITE_PUBLIC_BASE && process.env.VITE_PUBLIC_BASE !== "/") {
  const index = readFileSync(new URL("index.html", dist), "utf8");
  const publicRoutes = routes.map(([route]) => route).filter((route) => route !== "/");
  const privateRoutes = new Set(["/login", "/register", "/app", "/app/new", "/app/cases", "/app/patients", "/app/settings"]);
  const privateIndex = index.replace("</head>", '<meta name="robots" content="noindex">\n</head>');
  for (const route of [...publicRoutes, ...privateRoutes]) {
    const directory = new URL(`.${route}/`, dist);
    mkdirSync(directory, { recursive: true });
    writeFileSync(new URL("index.html", directory), (privateRoutes.has(route) ? privateIndex : index).replaceAll(
      `${site}/"`, `${site}${route}/"`,
    ));
  }
  writeFileSync(new URL("404.html", dist), privateIndex);
  const manifest = new URL("site.webmanifest", dist);
  const metadata = JSON.parse(readFileSync(manifest, "utf8"));
  metadata.start_url = "./";
  metadata.icons.forEach((icon) => { icon.src = icon.src.replace(/^\//, "./"); });
  writeFileSync(manifest, JSON.stringify(metadata, null, 2));
}
