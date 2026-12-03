// Joins every post in content/posts/ into one posts.json that the home page reads.
// Netlify runs this automatically each time you publish from the /admin panel.
const fs = require("fs");
const path = require("path");

const dir = path.join(__dirname, "content", "posts");
const posts = fs.readdirSync(dir)
  .filter(f => f.endsWith(".json"))
  .map(f => {
    try {
      const data = JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"));
      return { id: f.replace(/\.json$/, ""), ...data };
    } catch (e) {
      console.warn("Skipping " + f + ": " + e.message);
      return null;
    }
  })
  .filter(Boolean);

fs.writeFileSync(path.join(__dirname, "posts.json"), JSON.stringify(posts));
console.log("posts.json written with " + posts.length + " posts");

// sitemap.xml + robots.txt so Google can find every page of the site
const site = "https://slp-prep-room.netlify.app";
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e =>
  e.isDirectory() ? walk(path.join(d, e.name)) : e.name.endsWith(".html") ? [path.join(d, e.name)] : []);
const pages = ["/", ...["activities", "writeright"].flatMap(d => walk(path.join(__dirname, d))).map(f => "/" + path.relative(__dirname, f).split(path.sep).join("/").replace(/index\.html$/, ""))];
fs.writeFileSync(path.join(__dirname, "sitemap.xml"),
  '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  pages.map(u => `  <url><loc>${site}${u}</loc></url>`).join("\n") + "\n</urlset>\n");
fs.writeFileSync(path.join(__dirname, "robots.txt"), `User-agent: *\nDisallow: /admin/\nDisallow: /tools/\nSitemap: ${site}/sitemap.xml\n`);
console.log("sitemap.xml written with " + pages.length + " pages");
