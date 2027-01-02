import { createClient } from "jsr:@supabase/supabase-js@2";
// GaiaSpeak: пазачът. Буди се на 5 минути, гледа света и звъни на хората, дори апът им да е затворен.
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const APP = "https://gaia-app.akashaasgi.workers.dev", te = new TextEncoder(), UA = { "user-agent": "GaiaSpeak/1.0 info@gaiaspeakecosystem.com" };
const b64u = (b: ArrayBuffer | Uint8Array) => btoa(String.fromCharCode(...new Uint8Array(b as ArrayBuffer))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const ub64 = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const cat = (...a: Uint8Array[]) => { const o = new Uint8Array(a.reduce((s, x) => s + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
const cfg = async (k: string) => (await db.from("app_config").select("v").eq("k", k).maybeSingle()).data?.v;
const get = async (u: string, t = 20000) => { const r = await fetch(u, { headers: UA, signal: AbortSignal.timeout(t) }); if (!r.ok) throw new Error(u.split("/")[2] + " " + r.status); return r; };
async function vapid() {
  let v = await cfg("vapid");
  if (!v) { const k = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]); await db.from("app_config").upsert({ k: "vapid", v: { priv: await crypto.subtle.exportKey("jwk", k.privateKey), pub: b64u(await crypto.subtle.exportKey("raw", k.publicKey)) } }, { onConflict: "k", ignoreDuplicates: true }); v = await cfg("vapid"); }
  return v as { priv: JsonWebKey; pub: string };
}
const hk = async (salt: Uint8Array, ikm: Uint8Array, info: Uint8Array, n: number) => new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]), n * 8));
// RFC 8291: съобщението се заключва така, че само браузърът на човека го чете
export async function seal(p256: string, auth: string, text: string) {
  const ua = ub64(p256), as = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]), pub = new Uint8Array(await crypto.subtle.exportKey("raw", as.publicKey));
  const sh = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: await crypto.subtle.importKey("raw", ua, { name: "ECDH", namedCurve: "P-256" }, false, []) }, as.privateKey, 256));
  const ikm = await hk(ub64(auth), sh, cat(te.encode("WebPush: info\0"), ua, pub), 32), salt = crypto.getRandomValues(new Uint8Array(16));
  const key = await hk(salt, ikm, te.encode("Content-Encoding: aes128gcm\0"), 16), iv = await hk(salt, ikm, te.encode("Content-Encoding: nonce\0"), 12);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await crypto.subtle.importKey("raw", key, "AES-GCM", false, ["encrypt"]), cat(te.encode(text), new Uint8Array([2]))));
  return cat(salt, new Uint8Array([0, 0, 16, 0, 65]), pub, ct);
}
async function push(s: any, v: any, o: any) {
  const aud = new URL(s.endpoint).origin, h = b64u(te.encode(JSON.stringify({ typ: "JWT", alg: "ES256" }))) + "." + b64u(te.encode(JSON.stringify({ aud, exp: Math.floor(Date.now() / 1e3) + 43200, sub: "mailto:info@gaiaspeakecosystem.com" })));
  const sg = await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, await crypto.subtle.importKey("jwk", v.priv, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]), te.encode(h));
  const r = await fetch(s.endpoint, { method: "POST", redirect: "error", signal: AbortSignal.timeout(15000), headers: { authorization: `vapid t=${h}.${b64u(sg)}, k=${v.pub}`, "content-encoding": "aes128gcm", "content-type": "application/octet-stream", ttl: "21600", urgency: "high" }, body: await seal(s.p256dh, s.auth, JSON.stringify(o)) });
  await r.body?.cancel(); return r.status;
}
const HOST = /^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|web\.push\.apple\.com|[a-z0-9.-]+\.notify\.windows\.com|[a-z0-9.-]+\.push\.apple\.com)$/;
const LG = ["en", "bg", "es", "sw"], KN: Record<string, string[]> = { nukefar: ["A nuclear explosion was recorded", "Засечен е ядрен взрив", "Se registró una explosión nuclear", "Mlipuko wa nyuklia umerekodiwa"], nuke: ["Nuclear alarm", "Ядрена тревога", "Alarma nuclear", "Tahadhari ya nyuklia"], tsunami: ["Tsunami", "Цунами", "Tsunami", "Tsunami"], flood: ["Flood", "Наводнение", "Inundación", "Mafuriko"], storm: ["Hurricane", "Ураган", "Huracán", "Kimbunga"], quake: ["Earthquake", "Земетресение", "Terremoto", "Tetemeko"], volcano: ["Volcano", "Вулкан", "Volcán", "Volkano"], fire: ["Wildfire", "Горски пожар", "Incendio", "Moto wa msitu"], war: ["Attack or fighting", "Нападение или бой", "Ataque o combate", "Shambulio au mapigano"], power: ["Power cut", "Спрян ток", "Corte de luz", "Umeme umekatika"], net: ["Internet outage", "Спрян интернет", "Corte de internet", "Intaneti imekatika"], wind: ["Strong wind", "Силен вятър", "Viento fuerte", "Upepo mkali"], rain: ["Heavy rain", "Силен дъжд", "Lluvia fuerte", "Mvua kubwa"], heat: ["Great heat", "Голяма жега", "Mucho calor", "Joto kali"], cold: ["Great cold", "Голям студ", "Mucho frío", "Baridi kali"], thunder: ["Thunderstorm", "Гръмотевична буря", "Tormenta eléctrica", "Radi na ngurumo"], solar: ["Magnetic storm", "Магнитна буря", "Tormenta magnética", "Dhoruba ya sumaku"] };
const WD = { km: [(n: number) => `${n} km from you`, (n: number) => `на ${n} км от теб`, (n: number) => `a ${n} km de ti`, (n: number) => `km ${n} kutoka kwako`], area: ["in your area", "в твоя район", "en tu zona", "katika eneo lako"], tap: ["Touch to see why and what to do.", "Докосни и виж защо и какво да направиш.", "Toca para ver por qué y qué hacer.", "Gusa uone kwa nini na ufanye nini."], t1: ["It works", "Работи", "Funciona", "Inafanya kazi"], t2: ["Gaia will call you like this even when the app is closed.", "Гая ще те вика така и когато апът е затворен.", "Gaia te llamará así aunque la app esté cerrada.", "Gaia atakuita hivi hata programu ikiwa imefungwa."] };
const km = (a: number, b: number, c: number, d: number) => { const r = Math.PI / 180, x = Math.sin((c - a) * r / 2) ** 2 + Math.cos(a * r) * Math.cos(c * r) * Math.sin((d - b) * r / 2) ** 2; return 12742 * Math.asin(Math.sqrt(x)); };
function near(s: any, ev: any[], at: any, g: number) {
  const o: any[] = [];
  for (const e of ev) {
    const d = km(s.la, s.lo, e.la, e.lo); let r = 0;
    if (e.k === "nuke") r = e.w === "blast" ? (Date.now() - e.t < 864e5 ? 20100 : 0) : 300; else if (e.k === "tsunami") r = 1500; else if (e.k === "storm") r = 600; else if (e.k === "flood") r = 200; else if (e.k === "quake") r = 60 * 3 ** (e.m - 4.5); else if (e.k === "volcano") r = 100; else if (e.k === "fire") r = 40; else if (e.k === "war") r = (e.so || e.c) >= 2 ? 60 : 0; else if (e.k === "power") r = e.cc?.[0] === "US" ? (e.p >= 1000 ? 30 : 0) : e.pl || !e.p ? 0 : e.p >= 100 ? 8 : 0;
    if (e.k === "net" ? e.on && e.lv > 1 && (e.rg ? at?.rg === e.rg : at?.cc === e.cc?.[0]) : r && d < r) o.push({ k: e.k === "nuke" && e.w === "blast" && d > 3000 ? "nukefar" : e.k, id: e.k + e.id, lv: e.k === "nuke" && e.w === "blast" ? (d > 3000 ? 1 : 2) : e.k === "tsunami" ? 2 : e.lv, d: e.k === "net" ? null : Math.round(d), n: e.n, m: e.m });
  }
  if (at?.h?.length) { const day = new Date().toISOString().slice(0, 10), h = at.h.filter((x: any) => x[0] > Date.now() - 36e5 && x[0] < Date.now() + 12 * 36e5); if (h.length) { const mx = (i: number) => Math.max(...h.map((x: any) => x[i])), mn = Math.min(...h.map((x: any) => x[1])); let b = 0; h.forEach((_: any, i: number) => b = Math.max(b, h.slice(i, i + 6).reduce((a: number, x: any) => a + x[3], 0)));
    const w = mx(2), t = mx(1), A = (k: string, v: string, lv: number) => o.push({ k, id: k + day, lv, v }); if (w >= 17) A("wind", Math.round(w * 3.6) + " km/h", w >= 25 ? 2 : 1); if (b >= 30) A("rain", Math.round(b) + " mm / 6 h", b >= 60 ? 2 : 1); if (t >= 38) A("heat", Math.round(t) + "°", t >= 42 ? 2 : 1); if (mn <= -15) A("cold", Math.round(mn) + "°", 1); if (h.slice(0, 4).some((x: any) => /thunder/.test(x[4]))) A("thunder", "", 1); } }
  if (g >= 3) o.push({ k: "solar", id: "solar" + new Date().toISOString().slice(0, 10), lv: g >= 4 ? 2 : 1, v: "G" + g });
  return o.sort((a, b) => b.lv - a.lv);
}
const note = (a: any, l: number) => ({ t: (a.lv > 1 ? "⚠ " : "") + KN[a.k][l] + (a.m ? " " + a.m : ""), b: [a.v, a.d != null ? WD.km[l](Math.max(1, a.d)) : a.v ? "" : WD.area[l], WD.tap[l]].filter(Boolean).join(". ").replace("..", "."), id: a.id, k: a.k, lv: a.lv });
async function tecAt(u: string) { const j = await (await get("https://services.swpc.noaa.gov" + u)).json(), g = new Array(5184).fill(0), a = new Array(5184).fill(0); for (const f of j.features) { const [x, y] = f.geometry.coordinates, i = Math.round((y + 88.75) / 2.5) * 72 + Math.round((x + 177.5) / 5); g[i] = Math.round(f.properties.tec * 10) / 10; a[i] = Math.round(f.properties.anomaly * 10) / 10; } return { t: Date.parse(j.time_tag), g, a }; }
// последните 24 часа: по една картина на час; липсващите се дотеглят по няколко наведнъж
async function day(l: any[]) { const f = ((await db.from("app_feed").select("body").eq("key", "tec24").maybeSingle()).data?.body?.f ?? []) as any[], keep = f.filter((x) => x.t > Date.now() - 26 * 36e5), have = new Set(keep.map((x) => Math.round(x.t / 36e5))); const want = l.slice(-150).filter((x) => /:(55|05):00Z$/.test(x.time_tag) && Date.parse(x.time_tag) > Date.now() - 25.5 * 36e5).reverse(); let n = 0;
  for (const x of want) { const h = Math.round(Date.parse(x.time_tag) / 36e5); if (have.has(h)) continue; have.add(h); const q = await tecAt(x.url); let b = ""; for (const v of q.g) b += String.fromCharCode(Math.min(255, Math.round(v * 2.5))); keep.push({ t: q.t, g: btoa(b) }); if (++n >= 5) break; }
  if (n) await db.from("app_feed").upsert({ key: "tec24", at: new Date().toISOString(), body: { f: keep.sort((a, b) => a.t - b.t) } }); }
// енергията на Земята: йоносфера (NOAA GloTEC), слънчев вятър, магнитен индекс, Шуман (Томск), магнитни станции (USGS)
async function energy() {
  const o: any = { at: Date.now(), er: {} }, S = "https://services.swpc.noaa.gov/", T = async (k: string, f: () => Promise<any>) => { try { o[k] = await f(); } catch (e) { o.er[k] = String((e as Error).message).slice(0, 80); } };
  await Promise.all([
    T("tec", async () => { const l = await (await get(S + "products/glotec/geojson_2d_urt.json")).json(), q = await tecAt(l[l.length - 1].url); try { await day(l); } catch (e) { o.er.day = String((e as Error).message).slice(0, 80); } return q; }),
    T("kp", async () => { const j = await (await get(S + "json/planetary_k_index_1m.json")).json(), x = j[j.length - 1]; return { t: Date.parse(x.time_tag + "Z"), v: x.estimated_kp ?? x.kp_index }; }),
    T("wind", async () => { const [p, m] = await Promise.all([get(S + "products/summary/solar-wind-speed.json").then((r) => r.json()), get(S + "products/summary/solar-wind-mag-field.json").then((r) => r.json())]), a = Array.isArray(p) ? p[0] : p, b = Array.isArray(m) ? m[0] : m; return { v: +(a.proton_speed ?? a.WindSpeed), bz: +(b.bz_gsm ?? b.Bz), bt: +(b.bt ?? b.Bt), t: Date.parse((a.time_tag ?? a.TimeStamp) + "Z") }; }),
    T("sch", async () => { const j = await (await get("https://schumannresonancelive.com/realtime/api.php?f=all")).json(); return { s: j.activity.score, h: j.activity.series, t: Date.parse(j.activity.updated), im: Date.parse(j.latest.lastModified) }; }),
    T("mag", async () => { const st = ["BOU", "BRW", "BSL", "CMO", "DED", "FRD", "FRN", "GUA", "HON", "NEW", "SHU", "SIT", "SJG", "TUC"], s = new Date(Date.now() - 90 * 6e4).toISOString().slice(0, 19) + "Z"; return (await Promise.all(st.map(async (id) => { try { const j = await (await get(`https://geomag.usgs.gov/ws/data/?id=${id}&elements=H,F&format=json&sampling_period=60&starttime=${s}`, 15000)).json(), c = j.metadata.intermagnet.imo, H = j.values[0].values, F = j.values[1].values; let i = H.length - 1; while (i >= 0 && H[i] == null) i--; if (i < 5) return null; const v = H.slice(Math.max(0, i - 59), i + 1).filter((x: any) => x != null); let f = F.length - 1; while (f >= 0 && F[f] == null) f--; return { id, n: c.iaga_code && c.name, lo: c.coordinates[0] > 180 ? c.coordinates[0] - 360 : c.coordinates[0], la: c.coordinates[1], r: Math.round((Math.max(...v) - Math.min(...v)) * 10) / 10, f: f >= 0 ? Math.round(F[f]) : null, w: v.filter((_: any, k: number) => k % 2 === 0).map((x: number) => Math.round((x - v[0]) * 10) / 10), t: Date.parse(j.times[i]) }; } catch { return null; } }))).filter(Boolean); }),
  ]);
  const old = (await db.from("app_feed").select("body").eq("key", "energy").maybeSingle()).data?.body ?? {}; for (const k of ["tec", "kp", "wind", "sch", "mag"]) if (!o[k] || (k === "mag" && !o.mag.length)) o[k] = old[k] ?? null;
  await db.from("app_feed").upsert({ key: "energy", at: new Date().toISOString(), body: o }); return o;
}
async function tick() {
  const last = (await db.from("app_feed").select("at").eq("key", "energy").maybeSingle()).data?.at, out: any = {};
  if (!last || Date.now() - Date.parse(last) > 9 * 6e4) out.energy = (await energy()).er;
  const { data: subs } = await db.from("app_push").select("*").limit(1000); out.subs = subs?.length ?? 0; if (!subs?.length) return out;
  const [ev, au] = await Promise.all([get(APP + "/live/events.json", 60000).then((r) => r.json()), get(APP + "/live/aurora.json", 30000).then((r) => r.json()).catch(() => ({ g: 0 }))]), v = await vapid(), W = new Map<string, any>();
  for (const k of new Set(subs.filter((s) => s.la != null).map((s) => s.la + "," + s.lo))) { const [la, lo] = k.split(",").map(Number); try { W.set(k, await (await fetch(APP + "/live/at", { method: "POST", headers: { "content-type": "application/json", origin: APP }, body: JSON.stringify({ la, lo }), signal: AbortSignal.timeout(20000) })).json()); } catch { /* без прогноза този път */ } }
  out.sent = 0;
  for (const s of subs) {
    const seen: string[] = s.seen ?? [], a = (s.la == null ? ev.ev.filter((e: any) => e.k === "nuke" && e.w === "blast" && Date.now() - e.t < 864e5).map((e: any) => ({ k: "nukefar", id: "nuke" + e.id, lv: 1, n: e.n, m: e.m, d: null })) : near(s, ev.ev, W.get(s.la + "," + s.lo), au.g)).filter((x: any) => !seen.includes(x.id)).slice(0, 3); let fail = 0;
    for (const x of a) { let st = 0; try { st = await push(s, v, note(x, Math.max(0, LG.indexOf(s.lang)))); } catch { st = 0; } if (st === 404 || st === 410) { await db.from("app_push").delete().eq("id", s.id); fail = 2; break; } if (st >= 200 && st < 300) { seen.push(x.id); out.sent++; } else { fail = 1; break; } }
    if (fail < 2 && a.length) await db.from("app_push").update({ seen: seen.slice(-200), fails: fail ? (s.fails ?? 0) + 1 : 0, sent_at: new Date().toISOString() }).eq("id", s.id);
  }
  return out;
}
Deno.serve(async (r) => {
  const H = { "content-type": "application/json", "cache-control": "no-store" }, J = (o: unknown, c = 200) => new Response(JSON.stringify(o), { status: c, headers: H });
  try {
    if (r.method !== "POST") return J({ error: "method" }, 405); const b = await r.json().catch(() => ({}));
    if (b.do === "tick") { const k = await cfg("tick"); if (!k || r.headers.get("x-tick") !== k.s) return J({ error: "no" }, 403); return J(await tick()); }
    if (r.headers.get("origin") !== APP) return J({ error: "origin" }, 403);
    if (b.do === "key") return J({ key: (await vapid()).pub });
    const ip = (r.headers.get("x-gaia-ip") ?? "").slice(0, 60), kh = b64u(await crypto.subtle.digest("SHA-256", te.encode("gp" + ip))).slice(0, 24), hit = async (k: string, s: number, m: number) => (await db.rpc("app_hit", { p_k: k, p_sec: s, p_max: m })).data;
    if (!await hit("push:" + kh, 3600, 40)) return J({ error: "slow" }, 429);
    const e = typeof b.sub?.endpoint === "string" ? b.sub.endpoint : "", u = (() => { try { return new URL(e); } catch { return null; } })(); if (!u || u.protocol !== "https:" || !HOST.test(u.hostname) || e.length > 1000) return J({ error: "sub" }, 400);
    if (b.do === "unsub") { await db.from("app_push").delete().eq("endpoint", e); return J({ ok: 1 }); }
    if (b.do === "sub") {
      const p = b.sub.keys?.p256dh, a = b.sub.keys?.auth; if (!/^[\w-]{80,100}$/.test(p ?? "") || !/^[\w-]{16,40}$/.test(a ?? "")) return J({ error: "keys" }, 400);
      const la = b.la == null ? null : Math.round(+b.la * 10) / 10, lo = b.lo == null ? null : Math.round(+b.lo * 10) / 10; if (la != null && !(Math.abs(la) <= 90 && Math.abs(lo!) <= 180)) return J({ error: "place" }, 400);
      if (!await hit("push:all", 86400, 3000)) return J({ error: "slow" }, 429);
      const { error } = await db.from("app_push").upsert({ endpoint: e, p256dh: p, auth: a, la, lo, lang: LG.includes(b.lang) ? b.lang : "en" }, { onConflict: "endpoint" }); if (error) throw error;
      // проба при затворен ап: звъни след 20 секунди, веднъж
      if (b.later) { const i = Math.max(0, LG.indexOf(b.lang)), v = await vapid(); (globalThis as any).EdgeRuntime.waitUntil((async () => { await new Promise((y) => setTimeout(y, 20000)); const st = await push({ endpoint: e, p256dh: p, auth: a }, v, { t: ["Gaia is calling you. This is a test", "Гая те вика. Това е проба", "Gaia te llama. Es una prueba", "Gaia anakuita. Hili ni jaribio"][i], b: WD.t2[i], id: "test" + Date.now(), k: "hello", lv: 2 }); await db.from("app_push").update({ sent_at: new Date().toISOString(), fails: st >= 200 && st < 300 ? 0 : 1 }).eq("endpoint", e); })().catch(console.error)); return J({ ok: 1, later: 20 }); }
      const l = Math.max(0, LG.indexOf(b.lang)), st = b.quiet ? 0 : await push({ endpoint: e, p256dh: p, auth: a }, await vapid(), { t: WD.t1[l], b: WD.t2[l], id: "hello", k: "hello", lv: 0 }); return J({ ok: 1, st });
    }
    return J({ error: "do" }, 400);
  } catch (e) { console.error(e); return J({ error: "server" }, 500); }
});
