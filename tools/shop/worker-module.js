/* MUSIC SHOP v1, 31 December 2026 (tools/shop in GitHub). Prices of the Architect: 1.50 dollars a song, 15 dollars a year. The year is one payment and never renews by itself.
   Stripe Managed Payments (Sold through Link, LLC) is the merchant of record, our company is the seller of record: it works out, collects and pays the tax. Without it nothing is sold: the shop says "Opening soon" and opens by itself on the day he switches it on. */
const SHOP_SITE = "https://sherlock.gaiaspeakecosystem.com/radio/", SHOP_PRICE = { song: 150, year: 1500 }, SHOP_YEAR = 366 * 864e5;
let shopSeen = { at: 0, open: false }, shopList = { at: 0, songs: [] };
async function shopStripe(env, method, path, params) {
  let out = { ok: false, data: null };
  for (const key of [env.STRIPE_SECRET_KEY, env.STRIPE_LEGAL_KEY]) {
    if (!key) continue;
    const r = await fetch("https://api.stripe.com/v1" + path, { method, headers: { "Authorization": "Bearer " + key, "Stripe-Version": "2025-03-31.basil", "Content-Type": "application/x-www-form-urlencoded" }, body: params ? new URLSearchParams(params).toString() : void 0 });
    out = { ok: r.ok, data: await r.json().catch(() => null) };
    if (r.ok) return out;
  }
  return out;
}
async function shopSongs() {
  if (Date.now() - shopList.at < 6e5 && shopList.songs.length) return shopList.songs;
  const names = ["minimal", "techhouse", "deep", "afro", "progressive", "breaks", "electro", "garage", "acid", "trance", "techno", "dnb", "world-India", "world-Tanzania", "world-Japan", "world-Ireland", "world-Egypt", "world-Turkey", "world-Greece"], all = [];
  await Promise.all(names.map(async (n) => { const l = await fetch(SHOP_SITE + "t/" + n + ".json").then((r) => r.ok ? r.json() : []).catch(() => []);
    // only our own finished songs: never a song that a listener has sent
    if (Array.isArray(l)) for (const t of l) if (t.ok === true && /^[\w-]{3,80}$/.test(t.id) && !t.by && !t.guest && !t.artist) all.push({ id: t.id, title: String(t.title || t.id).slice(0, 100), style: n.replace("world-", ""), sec: Math.round(t.sec) }); }));
  if (all.length) shopList = { at: Date.now(), songs: all.sort((a, b) => a.style.localeCompare(b.style) || a.title.localeCompare(b.title)) };
  return all.length ? shopList.songs : [];
}
function shopParams(plan, song) {
  return { mode: "payment", "managed_payments[enabled]": "true", "line_items[0][quantity]": "1", "line_items[0][price_data][currency]": "usd", "line_items[0][price_data][unit_amount]": String(SHOP_PRICE[plan]), "line_items[0][price_data][tax_behavior]": "inclusive",
    "line_items[0][price_data][product_data][name]": plan === "year" ? "GaiaSpeak in Sound Waves: one year of downloads" : "Song: " + song.title + " (DJ Gaia)",
    "line_items[0][price_data][product_data][description]": plan === "year" ? "Download every song of DJ Gaia for 12 months, for your own listening. One payment, no renewal. The songs stay yours." : "One MP3 for your own listening. Not for business use.",
    "line_items[0][price_data][product_data][tax_code]": "txcd_10401100", "metadata[shop]": "music", "metadata[plan]": plan, "metadata[song]": song ? song.id : "", "metadata[agreed]": "terms of 31 December 2026; full refund within 14 days",
    success_url: SHOP_SITE + "shop.html?s={CHECKOUT_SESSION_ID}", cancel_url: SHOP_SITE + "shop.html" };
}
async function shopOpen(env) {
  if (Date.now() - shopSeen.at < (shopSeen.open ? 6e4 : 2e4)) return shopSeen.open;
  // the door: table shop_settings, id 1. Closed there = nothing is sold
  const door = await sbFetch(env, "GET", "/shop_settings?id=eq.1&select=open");
  if (!door.ok || door.data?.[0]?.open !== true) { shopSeen = { at: Date.now(), open: false }; return false; }
  const r = await shopStripe(env, "POST", "/checkout/sessions", shopParams("year", null));
  if (r.ok && r.data?.id) await shopStripe(env, "POST", "/checkout/sessions/" + r.data.id + "/expire", {});
  else console.log("shop closed:", String(r.data?.error?.message || "").slice(0, 200));
  const mor = r.data?.managed_payments?.enabled === true;
  if (r.ok && !mor) console.log("shop closed: Stripe is not the seller of record", JSON.stringify(r.data?.managed_payments ?? null));
  shopSeen = { at: Date.now(), open: !!(r.ok && r.data?.url && mor), tax: r.data?.automatic_tax || null };
  return shopSeen.open;
}
async function shopOrder(env, s) {
  if (!/^cs_live_[A-Za-z0-9]{20,200}$/.test(String(s || ""))) return null;
  const r = await shopStripe(env, "GET", "/checkout/sessions/" + s + "?expand[]=payment_intent.latest_charge"), d = r.data;
  if (!r.ok || d?.metadata?.shop !== "music" || d.payment_status !== "paid" || d.payment_intent?.latest_charge?.refunded) return null;
  return { id: d.id, plan: d.metadata.plan === "year" ? "year" : "song", song: d.metadata.song || "", from: d.created * 1e3, until: d.created * 1e3 + SHOP_YEAR, email: d.customer_details?.email || "" };
}
// a small label inside the file: who made it, whose it is and what is allowed
function shopTag(t) {
  const enc = (x) => { const b = new Uint8Array(2 + x.length * 2); b[0] = 255; b[1] = 254; for (let i = 0; i < x.length; i++) { b[2 + i * 2] = x.charCodeAt(i) & 255; b[3 + i * 2] = x.charCodeAt(i) >> 8; } return b; };
  const frame = (id, parts) => { const n = parts.reduce((a, p) => a + p.length, 0), b = new Uint8Array(10 + n); for (let i = 0; i < 4; i++) b[i] = id.charCodeAt(i); new DataView(b.buffer).setUint32(4, n); let o = 10; for (const p of parts) { b.set(p, o); o += p.length; } return b; };
  const text = (id, v) => frame(id, [Uint8Array.of(1), enc(v)]), F = [text("TIT2", t.title), text("TPE1", "DJ Gaia"), text("TALB", "GaiaSpeak in Sound Waves"), text("TPUB", "GaiaSpeak Ecosystem LLC"), text("TCOP", "2026 GaiaSpeak Ecosystem LLC. Produced by Mr. B. Bogdanov. Made with AI"),
    frame("COMM", [Uint8Array.of(1), new TextEncoder().encode("eng"), enc("licence"), Uint8Array.of(0, 0), enc("For personal listening. Shops, venues, videos and adverts need a licence: " + SHOP_SITE + "licence.html")])];
  const n = F.reduce((a, f) => a + f.length, 0), out = new Uint8Array(10 + n); out.set([73, 68, 51, 3, 0, 0, n >> 21 & 127, n >> 14 & 127, n >> 7 & 127, n & 127]); let o = 10; for (const f of F) { out.set(f, o); o += f.length; } return out;
}
async function shopRoute(request, url, env) {
  const p = url.pathname, q = url.searchParams;
  if (p === "/shop/status") { const [open, songs] = await Promise.all([shopOpen(env), shopSongs()]); return jsonResponse({ open, tax: shopSeen.tax || null, price: SHOP_PRICE, songs }); }
  if (p === "/shop/buy" && request.method === "POST") {
    const b = await request.json().catch(() => ({})), plan = b.plan === "year" ? "year" : b.plan === "song" ? "song" : "";
    if (!plan || b.agree !== true) return jsonResponse({ error: "agree" }, 400);
    if (!await shopOpen(env)) return jsonResponse({ error: "closed" }, 503);
    const song = plan === "song" ? (await shopSongs()).find((t) => t.id === b.song) : null;
    if (plan === "song" && !song) return jsonResponse({ error: "song" }, 404);
    const r = await shopStripe(env, "POST", "/checkout/sessions", shopParams(plan, song));
    if (!r.ok || !r.data?.url || r.data.managed_payments?.enabled !== true) { console.log("shop buy:", String(r.data?.error?.message || "").slice(0, 200)); return jsonResponse({ error: "closed" }, 503); }
    return jsonResponse({ url: r.data.url });
  }
  const o = await shopOrder(env, q.get("s"));
  if (!o) return jsonResponse({ error: "order" }, 404);
  if (p === "/shop/mine") {
    const songs = await shopSongs(), mine = o.plan === "year" ? songs : songs.filter((t) => t.id === o.song);
    const saved = await sbFetch(env, "POST", "/music_orders", { session: o.id, plan: o.plan, song: o.song || null }, { "Prefer": "return=minimal" });
    if (saved.ok && o.email) await sendEmail(env, { to: o.email, subject: "Your music from DJ Gaia", html: `<p>Thank you. Your personal page for the download, please keep this email:</p><p><a href="${SHOP_SITE}shop.html?s=${o.id}">Open my music</a></p><p>${o.plan === "year" ? "You can download every song until " + new Date(o.until).toISOString().slice(0, 10) + ". It was one payment and does not renew." : "Your song is on that page."}</p><p>If you change your mind within 14 days of paying, answer this email and you get all your money back. A faulty file we repair or refund at any time.</p><p>The music is for your own listening. Shops, venues, videos and adverts need a licence: ${SHOP_SITE}licence.html</p>` });
    return jsonResponse({ plan: o.plan, until: o.plan === "year" ? o.until : 0, songs: mine });
  }
  if (p === "/shop/get") {
    const t = (await shopSongs()).find((x) => x.id === q.get("id"));
    if (!t || o.plan === "song" && o.song !== t.id || o.plan === "year" && Date.now() > o.until) return jsonResponse({ error: "song" }, 403);
    const f = await fetch(SHOP_SITE + "t/" + t.id + ".mp3"); if (!f.ok) return jsonResponse({ error: "file" }, 502);
    let a = new Uint8Array(await f.arrayBuffer()); if (a[0] === 73 && a[1] === 68 && a[2] === 51) a = a.subarray(10 + (a[6] << 21 | a[7] << 14 | a[8] << 7 | a[9]));
    return new Response(new Blob([shopTag(t), a]), { headers: { ...CORS, "Content-Type": "audio/mpeg", "Cache-Control": "private, no-store", "Content-Disposition": `attachment; filename="DJ Gaia - ${t.title.normalize("NFKD").replace(/[^\w .-]/g, "").trim() || t.id}.mp3"` } });
  }
  return jsonResponse({ error: "no" }, 404);
}
/* END MUSIC SHOP */
