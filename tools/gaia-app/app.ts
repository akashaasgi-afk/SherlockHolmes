import { createClient } from "jsr:@supabase/supabase-js@2";
// GaiaSpeak: задна част. Сървърът вижда кой на кого пише и кога, но не и текста: той идва вече заключен.
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const OK = new Set(["https://gaia-app.akashaasgi.workers.dev"]), te = new TextEncoder(), UU = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const hex = (b: ArrayBuffer) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join("");
const sha = async (t: string) => hex(await crypto.subtle.digest("SHA-256", te.encode(t)));
const b64 = (s: string) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const str = (v: unknown, n: number) => typeof v === "string" ? v.replace(/[\u0000-\u001f\u007f\u202a-\u202e\u2066-\u2069]/g, " ").trim().slice(0, n) : "";
class E extends Error { constructor(public code: number, m: string) { super(m); } }
const q = async <T>(p: PromiseLike<{ data: T; error: unknown }>) => { const { data, error } = await p; if (error) { console.error(error); throw new E(500, "server"); } return data; };
const hit = async (k: string, sec: number, max: number) => { if (!await q(db.rpc("app_hit", { p_k: k, p_sec: sec, p_max: max }))) throw new E(429, "slow"); };
const jwk = (k: any) => { if (!k || k.kty !== "EC" || k.crv !== "P-256" || !/^[\w-]{43}$/.test(k.x) || !/^[\w-]{43}$/.test(k.y)) throw new E(400, "key"); return { kty: "EC", crv: "P-256", x: k.x, y: k.y }; };
const LG = ["en", "bg", "es", "sw"], LI = ["red", "white", "green", "blue"], uid = (v: unknown) => { if (typeof v !== "string" || !UU.test(v)) throw new E(400, "id"); return v; };
const GE = ["m", "f", "o"], GO = ["love", "friend", "travel", "build"], ageOf = (y: number, m: number) => { const d = new Date(); return d.getUTCFullYear() - y - (d.getUTCMonth() + 1 > m ? 0 : 1); };
const YT = /^https:\/\/(www\.)?(youtube\.com\/(watch\?v=|live\/|shorts\/)|youtu\.be\/)[\w-]{6,20}([?&][\w=&.-]{0,80})?$/, TX = /^https:\/\/polygonscan\.com\/tx\/0x[0-9a-fA-F]{64}$/;
const token = () => hex(crypto.getRandomValues(new Uint8Array(20)).buffer);
async function link(me: string, o: string) { const [a, b] = me < o ? [me, o] : [o, me]; return await q(db.from("app_links").select("a,b,blocked_by").eq("a", a).eq("b", b).maybeSingle()) as any; }

async function join(b: any, ip: string) {
  await hit("join:all", 600, 200); await hit("join:" + (await sha("gaia" + ip)).slice(0, 24), 600, 10);
  const t = str(b.token, 64), name = str(b.name, 40); if (!/^[0-9a-f]{40}$/.test(t) || !name || b.adult !== true) throw new E(400, "input");
  const sign = jwk(b.sign), box = jwk(b.box); await crypto.subtle.importKey("jwk", sign, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]); await crypto.subtle.importKey("jwk", box, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const r = await q(db.rpc("app_join", { p_hash: await sha(t), p_name: name, p_lang: LG.includes(b.lang) ? b.lang : "en", p_sign: sign, p_box: box })); if (!r) throw new E(403, "invite"); return r;
}
const ACT: Record<string, (me: string, dev: string, b: any) => Promise<unknown>> = {
  async sync(me, dev, b) {
    const after = Number.isSafeInteger(b.after) && b.after >= 0 ? b.after : 0, mine = (Array.isArray(b.mine) ? b.mine : []).filter((x: unknown) => typeof x === "string" && UU.test(x)).slice(0, 100);
    await q(db.from("app_people").update({ seen_at: new Date().toISOString() }).eq("id", me));
    const ls = await q(db.from("app_links").select("a,b,blocked_by,via").or(`a.eq.${me},b.eq.${me}`).limit(300)) as any[], ids = ls.map((l) => l.a === me ? l.b : l.a);
    const [ps, ds, ms, rs] = await Promise.all([q(db.from("app_people").select("id,name,light,area,lang,seen_at").in("id", [me, ...ids])), q(db.from("app_devices").select("id,person,box_key").eq("active", true).in("person", [me, ...ids])),
      q(db.from("app_msgs").select("id,n,s,s_dev,iv,body,created_at").eq("d", me).eq("d_dev", dev).gt("n", after).order("n").limit(100)), mine.length ? q(db.from("app_msgs").select("id,got_at").eq("s", me).in("id", mine).not("got_at", "is", null)) : []]) as any[];
    if (ms.length) await q(db.from("app_msgs").update({ got_at: new Date().toISOString() }).eq("d", me).eq("d_dev", dev).is("got_at", null).lte("n", ms[ms.length - 1].n));
    if (Math.random() < .01) { await db.from("app_msgs").delete().lt("got_at", new Date(Date.now() - 30 * 864e5).toISOString()); await db.from("app_msgs").delete().lt("created_at", new Date(Date.now() - 90 * 864e5).toISOString()); await db.from("app_outs").delete().lt("at", new Date(Date.now() - 864e5).toISOString()); }
    const dn = ls.some((l) => l.via === "date") ? new Map((await q(db.from("app_dates").select("person,nick").in("person", ls.filter((l) => l.via === "date").map((l) => l.a === me ? l.b : l.a))) as any[]).map((x) => [x.person, x.nick])) : new Map(), viaD = new Set(ls.filter((l) => l.via === "date").map((l) => l.a === me ? l.b : l.a)); for (const p of ps) if (viaD.has(p.id)) { p.name = dn.get(p.id) ?? "♥"; p.area = ""; }
    const dv = new Map(ds.map((d: any) => [d.person, d])), by = new Map(ls.map((l) => [l.a === me ? l.b : l.a, l.blocked_by]));
    const out = (p: any) => { const d: any = dv.get(p.id), bl = by.get(p.id); return bl && bl !== me ? { id: p.id, name: p.name, off: 1 } : { id: p.id, name: p.name, light: p.light, area: p.area, lang: p.lang, seen: p.seen_at, dev: d?.id, key: d?.box_key, blocked: bl === me ? 1 : 0 }; };
    const old = [...new Set(ms.map((m: any) => m.s_dev).filter((x: any) => x && !ds.some((d: any) => d.id === x)))] as string[], ok = old.length ? await q(db.from("app_devices").select("id,person,box_key").in("id", old)) as any[] : [];
    const os = await q(db.rpc("app_outs_now"));
    return { outs: os, keys: ok.map((d) => ({ dev: d.id, who: d.person, key: d.box_key })), me: out(ps.find((p: any) => p.id === me)), people: ps.filter((p: any) => p.id !== me).map(out), msgs: ms, got: rs.map((r: any) => r.id) };
  },
  async send(me, dev, b) {
    await hit("send:" + me, 60, 40); const d = uid(b.d), dd = uid(b.dev), id = uid(b.id); if (d === me) throw new E(400, "self");
    if (typeof b.iv !== "string" || !/^[A-Za-z0-9+/]{16}$/.test(b.iv) || typeof b.body !== "string" || !/^[A-Za-z0-9+/]{24,6000}={0,2}$/.test(b.body)) throw new E(400, "body");
    const l = await link(me, d); if (!l || l.blocked_by) throw new E(403, "circle");
    const cur = await q(db.from("app_devices").select("id").eq("person", d).eq("active", true).maybeSingle()) as any; if (cur?.id !== dd) throw new E(409, "device");
    const { error } = await db.from("app_msgs").insert({ id, s: me, d, s_dev: dev, d_dev: dd, iv: b.iv, body: b.body });
    if (error && (error as any).code !== "23505") throw new E(500, "server");
    if (error) { const o = await q(db.from("app_msgs").select("s,d").eq("id", id).maybeSingle()) as any; if (o?.s !== me || o?.d !== d) throw new E(409, "id"); }
    return { ok: 1 };
  },
  async invite(me, _d, b) { await hit("inv:" + me, 86400, 10); const t = token(); await q(db.from("app_invites").insert({ hash: await sha(t), made_by: me, label: str(b.label, 40) })); return { token: t }; },
  async move(me) { await hit("move:" + me, 3600, 5); const t = token(); await q(db.from("app_invites").insert({ hash: await sha(t), made_by: me, for_person: me, expires_at: new Date(Date.now() + 15 * 6e4).toISOString() })); return { token: t }; },
  async me(me, _d, b) { const u: any = {}; if (b.name !== undefined) { u.name = str(b.name, 40); if (!u.name) throw new E(400, "name"); } if (LI.includes(b.light)) u.light = b.light; if (b.area !== undefined) u.area = str(b.area, 60); if (LG.includes(b.lang)) u.lang = b.lang; if (Object.keys(u).length) await q(db.from("app_people").update(u).eq("id", me)); return { ok: 1 }; },
  async block(me, _d, b) { const o = uid(b.who), l = await link(me, o); if (!l) throw new E(404, "circle"); if (l.blocked_by && l.blocked_by !== me) throw new E(403, "circle"); await q(db.from("app_links").update({ blocked_by: b.on ? me : null }).eq("a", l.a).eq("b", l.b)); return { ok: 1 }; },
  async report(me, _d, b) { await hit("rep:" + me, 86400, 10); const o = uid(b.who), why = str(b.why, 500); if (!why || !await link(me, o)) throw new E(400, "input"); await q(db.from("app_reports").insert({ by_person: me, about: o, why })); return { ok: 1 }; },
  async out(me, _d, b) { await hit("out:" + me, 3600, 6); const la = Math.round(Number(b.la) * 10) / 10, lo = Math.round(Number(b.lo) * 10) / 10; if (!["power", "net"].includes(b.k) || !(Math.abs(la) <= 90 && Math.abs(lo) <= 180)) throw new E(400, "input"); await q(db.from("app_outs").upsert({ person: me, k: b.k, la, lo, at: new Date().toISOString() }, { onConflict: "person,k" })); return { ok: 1 }; },
  // запознанства: само пълнолетни, само с изрично съгласие; другите виждат прякор, възраст, зодия и отговори, никога името или мястото
  async date_get(me) { return { p: await q(db.from("app_dates").select("nick,by,bm,z,cz,life,g,seek,amin,amax,goal,about,ans,on").eq("person", me).maybeSingle()) }; },
  async date_save(me, _d, b) {
    await hit("ds:" + me, 3600, 30); const n = (v: unknown, a: number, z: number) => { const x = Number(v); if (!Number.isInteger(x) || x < a || x > z) throw new E(400, "input"); return x; };
    if (b.consent !== true) throw new E(400, "consent"); const by = n(b.by, 1910, 2100), bm = n(b.bm, 1, 12); if (ageOf(by, bm) < 18) throw new E(403, "adult");
    const nick = str(b.nick, 24), seek = [...new Set((Array.isArray(b.seek) ? b.seek : []).filter((x: unknown) => GE.includes(x as string)))]; if (!nick || !GE.includes(b.g) || !seek.length || !GO.includes(b.goal)) throw new E(400, "input");
    if (!Array.isArray(b.ans) || b.ans.length !== 12) throw new E(400, "input"); const ans = b.ans.map((x: unknown) => n(x, 0, 3)), amin = n(b.amin, 18, 99), amax = n(b.amax, amin, 99);
    await q(db.from("app_dates").upsert({ person: me, nick, by, bm, z: n(b.z, 0, 11), cz: n(b.cz, 0, 11), life: n(b.life, 1, 33), g: b.g, seek, amin, amax, goal: b.goal, about: str(b.about, 300), ans, on: true, consent_at: new Date().toISOString(), at: new Date().toISOString() }, { onConflict: "person" })); return { ok: 1 };
  },
  async date_off(me, _d, b) { if (b.sure !== true) throw new E(400, "sure"); await q(db.from("app_dates").delete().eq("person", me)); return { ok: 1 }; },
  async date_next(me) {
    await hit("dn:" + me, 3600, 120); const m = await q(db.from("app_dates").select("*").eq("person", me).maybeSingle()) as any; if (!m) throw new E(404, "profile"); const my = ageOf(m.by, m.bm);
    const [c, sw, ls] = await Promise.all([q(db.from("app_dates").select("*").eq("on", true).neq("person", me).in("g", m.seek).contains("seek", [m.g]).order("at", { ascending: false }).limit(500)), q(db.from("app_swipes").select("b").eq("a", me).limit(5000)), q(db.from("app_links").select("a,b").or(`a.eq.${me},b.eq.${me}`).limit(500))]) as any[];
    const no = new Set([...sw.map((x: any) => x.b), ...ls.map((l: any) => l.a === me ? l.b : l.a)]);
    return { l: c.filter((x: any) => { const a = ageOf(x.by, x.bm); return !no.has(x.person) && a >= 18 && a >= m.amin && a <= m.amax && my >= x.amin && my <= x.amax; }).map((x: any) => { const same = x.ans.map((v: number, i: number) => v === m.ans[i] ? i : -1).filter((i: number) => i >= 0), e = (z: number) => z % 4, h = e(x.z) === e(m.z) ? 12 : (e(x.z) + e(m.z)) % 2 === 0 ? 9 : 3; return { pid: x.pid, nick: x.nick, age: ageOf(x.by, x.bm), z: x.z, cz: x.cz, life: x.life, goal: x.goal, about: x.about, ans: x.ans, same, pc: Math.min(99, Math.round(same.length / 12 * 74 + h + (x.goal === m.goal ? 13 : 0))) }; }).sort((a: any, b: any) => b.pc - a.pc).slice(0, 12) };
  },
  async date_swipe(me, _d, b) {
    await hit("sw:" + me, 86400, 200); const mine = await q(db.from("app_dates").select("person,g,seek").eq("person", me).maybeSingle()) as any, o = await q(db.from("app_dates").select("person,nick,on,g,seek").eq("pid", uid(b.pid)).maybeSingle()) as any; if (!mine || !o?.on || o.person === me || !mine.seek.includes(o.g) || !o.seek.includes(mine.g)) throw new E(404, "gone");
    await q(db.from("app_swipes").upsert({ a: me, b: o.person, yes: b.yes === true }, { onConflict: "a,b" })); if (b.yes !== true) return { ok: 1 };
    const back = await q(db.from("app_swipes").select("yes").eq("a", o.person).eq("b", me).maybeSingle()) as any; if (!back?.yes) return { ok: 1 };
    const [x, y] = me < o.person ? [me, o.person] : [o.person, me]; await q(db.from("app_links").upsert({ a: x, b: y, via: "date" }, { onConflict: "a,b", ignoreDuplicates: true })); return { ok: 1, match: o.person, nick: o.nick };
  },
  async date_report(me, _d, b) { await hit("rep:" + me, 86400, 10); const o = await q(db.from("app_dates").select("person").eq("pid", uid(b.pid)).maybeSingle()) as any, why = str(b.why, 500); if (!o || !why) throw new E(400, "input"); await q(db.from("app_reports").insert({ by_person: me, about: o.person, why })); await q(db.from("app_swipes").upsert({ a: me, b: o.person, yes: false }, { onConflict: "a,b" })); return { ok: 1 }; },
  // творби: файлът отива в кофата works, Гая го оценява на сървъра; видео и съмнителното чакат човек
  async work_new(me, _d, b) {
    await hit("wn:" + me, 86400, 15); const by = str(b.by, 40), title = str(b.title, 80), ext = str(b.ext, 4), kind = ext === "jpg" ? "img" : "vid"; if (b.consent !== true || !by || !title || !["jpg", "mp4", "webm", "mov"].includes(ext) || !/^[0-9a-f]{64}$/.test(b.sha)) throw new E(400, "input");
    if (await q(db.from("app_works").select("id").eq("sha", b.sha).in("st", ["wait", "shown"]).maybeSingle())) throw new E(409, "same");
    const w = await q(db.from("app_works").insert({ person: me, by_name: by, title, story: str(b.story, 600), kind, ext, sha: b.sha }).select("id").single()) as any, up: Record<string, string> = {};
    for (const f of kind === "img" ? [w.id + ".jpg"] : [w.id + "." + ext, w.id + "-t.jpg"]) { const { data, error } = await db.storage.from("works").createSignedUploadUrl(f); if (error) throw new E(500, "server"); up[f] = data.token; } return { id: w.id, up };
  },
  async work_done(me, _d, b) {
    await hit("wd:" + me, 86400, 30); const id = uid(b.id), w = await q(db.from("app_works").select("*").eq("id", id).eq("person", me).maybeSingle()) as any; if (!w) throw new E(404, "work"); if (w.st !== "new") return { st: w.st, rate: w.rate, why: w.why, no: w.no };
    const get = async (f: string) => { const { data } = await db.storage.from("works").download(f); return data; }, main = await get(w.id + "." + w.ext), pic = w.kind === "img" ? main : await get(w.id + "-t.jpg"); if (!main || !pic || pic.size > 1500000) throw new E(400, "file");
    if (hex(await crypto.subtle.digest("SHA-256", await main.arrayBuffer())) !== w.sha) throw new E(400, "sha"); const u8 = new Uint8Array(await pic.arrayBuffer()); let s = ""; for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode(...u8.subarray(i, i + 32768));
    const r = await fetch("https://gaia-app.akashaasgi.workers.dev/ai/rate", { method: "POST", headers: { "content-type": "application/json", origin: "https://gaia-app.akashaasgi.workers.dev" }, body: JSON.stringify({ img: btoa(s), title: w.title, story: w.story, kind: w.kind }), signal: AbortSignal.timeout(60000) }); if (!r.ok) throw new E(503, "ai"); const a = await r.json();
    const st = !a.ok || a.rate < 3 ? "own" : w.kind === "vid" ? "wait" : "shown", o = { st, rate: a.rate, why: a.why, no: a.ok ? null : str(a.no, 20) }; await q(db.from("app_works").update({ ...o, shown_at: st === "shown" ? new Date().toISOString() : null }).eq("id", id)); return o;
  },
  async works(me) { const p = await q(db.from("app_people").select("owner").eq("id", me).single()) as any, f = "id,by_name,title,story,kind,ext,sha,st,rate,why,no,at"; return { mine: await q(db.from("app_works").select(f).eq("person", me).neq("st", "new").order("at", { ascending: false }).limit(200)), wait: p.owner ? await q(db.from("app_works").select(f).eq("st", "wait").order("at").limit(50)) : [] }; },
  async work_ok(me, _d, b) { const p = await q(db.from("app_people").select("owner").eq("id", me).single()) as any; if (!p.owner) throw new E(403, "owner"); await q(db.from("app_works").update(b.on === true ? { st: "shown", shown_at: new Date().toISOString() } : { st: "off" }).eq("id", uid(b.id)).in("st", ["wait", "shown"])); return { ok: 1 }; },
  async work_del(me, _d, b) { if (b.sure !== true) throw new E(400, "sure"); const id = uid(b.id), w = await q(db.from("app_works").select("id,ext").eq("id", id).eq("person", me).maybeSingle()) as any; if (!w) throw new E(404, "work"); const { error } = await db.storage.from("works").remove([id + "." + w.ext, id + "-t.jpg"]); if (error) throw new E(500, "server"); await q(db.from("app_works").delete().eq("id", id)); return { ok: 1 }; },
  async work_rep(me, _d, b) { await hit("rep:" + me, 86400, 10); const w = await q(db.from("app_works").select("id,person").eq("id", uid(b.id)).eq("st", "shown").maybeSingle()) as any, why = str(b.why, 400); if (!w || !why) throw new E(400, "input"); await q(db.from("app_reports").insert({ by_person: me, about: w.person, why: "work " + w.id + ": " + why })); return { ok: 1 }; },
  // общи каузи: предложение, човешка проверка, 7 дни гласуване, дневник. Парите ги записва само собственикът, с линк към блокчейна
  async causes(me) { const p = await q(db.from("app_people").select("owner").eq("id", me).single()) as any, f = "id,by_name,kind,title,story,area,goal,cam,st,at"; const [m, v, w] = await Promise.all([q(db.from("app_causes").select(f).eq("person", me).limit(50)), q(db.from("app_cause_votes").select("cause,yes").eq("person", me).limit(500)), p.owner ? q(db.from("app_causes").select(f).eq("st", "new").order("at").limit(50)) : []]); return { owner: p.owner ? 1 : 0, mine: m, votes: v, wait: w }; },
  async cause_new(me, _d, b) {
    await hit("cn:" + me, 86400, 3); const by = str(b.by, 40), title = str(b.title, 80), story = str(b.story, 1500), goal = Number(b.goal), cam = str(b.cam, 200); if (b.consent !== true || !by || !title || story.length < 20 || !["one", "org"].includes(b.kind) || !Number.isInteger(goal) || goal < 1 || goal > 1e8) throw new E(400, "input"); if (cam && !YT.test(cam)) throw new E(400, "cam");
    await q(db.from("app_causes").insert({ person: me, by_name: by, kind: b.kind, title, story, area: str(b.area, 60), goal, cam: cam || null })); return { ok: 1 };
  },
  async cause_vote(me, _d, b) { await hit("cv:" + me, 3600, 60); const id = uid(b.id), c = await q(db.from("app_causes").select("person,st,vote_till").eq("id", id).maybeSingle()) as any; if (c?.st !== "vote" || Date.parse(c.vote_till) < Date.now()) throw new E(409, "closed"); if (c.person === me) throw new E(403, "own"); await q(db.from("app_cause_votes").upsert({ cause: id, person: me, yes: b.yes === true }, { onConflict: "cause,person" })); return { ok: 1 }; },
  async cause_log(me, _d, b) {
    await hit("cl:" + me, 86400, 40); const id = uid(b.id), t = str(b.t, 500), u = str(b.u, 200), [c, p] = await Promise.all([q(db.from("app_causes").select("person,st").eq("id", id).maybeSingle()), q(db.from("app_people").select("owner").eq("id", me).single())]) as any[]; if (!c || !["vote", "go", "done"].includes(c.st)) throw new E(404, "cause"); const pay = b.k === "in" || b.k === "out"; if (pay ? !p.owner : c.person !== me && !p.owner) throw new E(403, "owner");
    if (!t || !["note", "film", "paper", "in", "out"].includes(b.k) || (pay ? !TX.test(u) : u && !YT.test(u) && !TX.test(u))) throw new E(400, "input"); const a = pay ? Number(b.a) : null; if (pay && (!(a! > 0 && a! < 1e12) || !["GSG", "GSS", "USDC", "POL"].includes(b.c))) throw new E(400, "input"); if (pay && await q(db.from("app_cause_log").select("id").eq("u", u).eq("cause", id).maybeSingle())) throw new E(409, "same");
    await q(db.from("app_cause_log").insert({ cause: id, person: me, kind: b.k, t, u: u || null, amount: a, cur: pay ? b.c : null })); return { ok: 1 };
  },
  async cause_st(me, _d, b) {
    const p = await q(db.from("app_people").select("owner").eq("id", me).single()) as any; if (!p.owner) throw new E(403, "owner"); const id = uid(b.id), c = await q(db.from("app_causes").select("st,vote_till").eq("id", id).maybeSingle()) as any; if (!c) throw new E(404, "cause"); const ok: Record<string, string[]> = { new: ["vote", "off"], vote: ["go", "off"], go: ["done", "off"], done: [], off: [] }; if (!ok[c.st].includes(b.st)) throw new E(409, "order");
    if (b.st === "go") { const v = await q(db.from("app_cause_votes").select("yes").eq("cause", id).limit(10000)) as any[], y = v.filter((x) => x.yes).length; if (Date.parse(c.vote_till) > Date.now() || v.length < 10 || y / v.length < .6) throw new E(409, "votes"); }
    await q(db.from("app_causes").update({ st: b.st, ...(b.st === "vote" ? { vote_till: new Date(Date.now() + 7 * 864e5).toISOString() } : {}) }).eq("id", id)); return { ok: 1 };
  },
  // размяна: обяви само между членове, 30 дни; „Пиши му“ прави връзка за чат, защото обявата е съгласие да те потърсят
  async ads(me) { const r = await q(db.from("app_ads").select("id,person,kind,title,story,area,at,till,app_people(name)").eq("off", false).gt("till", new Date().toISOString()).order("at", { ascending: false }).limit(300)) as any[], ls = await q(db.from("app_links").select("a,b,blocked_by").or(`a.eq.${me},b.eq.${me}`).limit(500)) as any[], bl = new Set(ls.filter((l) => l.blocked_by).map((l) => l.a === me ? l.b : l.a)); return { ads: r.filter((x) => !bl.has(x.person)).map(({ person, app_people: p, ...x }) => ({ ...x, by: p?.name ?? "", mine: person === me ? 1 : 0 })) }; },
  async ad_new(me, _d, b) { await hit("an:" + me, 86400, 10); const title = str(b.title, 80), area = str(b.area, 60); if (b.ok !== true || !title || !area || !["give", "seek", "hour"].includes(b.kind)) throw new E(400, "input"); await q(db.from("app_ads").delete().lt("till", new Date().toISOString())); await q(db.from("app_ads").insert({ person: me, kind: b.kind, title, story: str(b.story, 600), area })); return { ok: 1 }; },
  async ad_del(me, _d, b) { await q(db.from("app_ads").delete().eq("id", uid(b.id)).eq("person", me)); return { ok: 1 }; },
  async ad_ask(me, _d, b) { await hit("aa:" + me, 86400, 20); const w = await q(db.from("app_ads").select("person").eq("id", uid(b.id)).eq("off", false).gt("till", new Date().toISOString()).maybeSingle()) as any; if (!w || w.person === me) throw new E(404, "ad"); const l = await link(me, w.person); if (l?.blocked_by) throw new E(403, "circle"); if (!l) { const [x, y] = me < w.person ? [me, w.person] : [w.person, me]; await q(db.from("app_links").upsert({ a: x, b: y, via: "ad" }, { onConflict: "a,b", ignoreDuplicates: true })); } return { who: w.person }; },
  async ad_rep(me, _d, b) { await hit("rep:" + me, 86400, 10); const w = await q(db.from("app_ads").select("id,person").eq("id", uid(b.id)).maybeSingle()) as any; if (!w) throw new E(404, "ad"); await q(db.from("app_reports").insert({ by_person: me, about: w.person, why: "ad " + w.id })); return { ok: 1 }; },
  // общ интернет: цената се дели по дни между тези, които са в групата в този ден; парите минават направо от човек на човек, ние не ги пипаме
  async nets(me) {
    const mm = await q(db.from("app_net_m").select("net").eq("person", me).limit(50)) as any[], ids = mm.map((x) => x.net); if (!ids.length) return { nets: [] };
    const [ns, ms, ps] = await Promise.all([q(db.from("app_nets").select("*").in("id", ids)), q(db.from("app_net_m").select("net,person,ok,from_at,to_at,app_people(name)").in("net", ids)), q(db.from("app_net_pay").select("id,net,person,amount,at,ok").in("net", ids).order("at", { ascending: false }).limit(500))]) as any[];
    return { nets: ns.map((n: any) => { const M = ms.filter((m: any) => m.net === n.id), P = ps.filter((p: any) => p.net === n.id), me1 = M.find((m: any) => m.person === me), own = n.owner === me, z = (v: any) => v ? Date.parse(v) : Infinity;
      if (!me1.ok) return { id: n.id, title: n.title, kind: n.kind, price: +n.price, cur: n.cur, days: n.days, ask: 1, by: M.find((m: any) => m.person === n.owner)?.app_people?.name ?? "", n: M.filter((m: any) => m.ok && !m.to_at).length + 1 };
      const t0 = Date.parse(n.start_at), end = t0 + n.days * 864e5, now = Math.min(Date.now(), end, z(n.off_at)), due = new Map(M.map((m: any) => [m.person, 0])), cut = [...new Set([t0, now, ...M.flatMap((m: any) => [m.from_at, m.to_at]).filter(Boolean).map((x: any) => Date.parse(x))])].filter((x) => x >= t0 && x <= now).sort((x, y) => x - y), rate = +n.price / (end - t0); let today = 0;
      for (let i = 0; i < cut.length - 1; i++) { const A = M.filter((m: any) => m.ok && Date.parse(m.from_at) <= cut[i] && z(m.to_at) >= cut[i + 1]); for (const m of A) due.set(m.person, (due.get(m.person) as number) + rate * (cut[i + 1] - cut[i]) / A.length); }
      const act = M.filter((m: any) => m.ok && !m.to_at).length; if (!n.off_at && Date.now() < end && !me1.to_at) today = +n.price / n.days / Math.max(1, act);
      const row = (m: any) => ({ who: m.person, name: m.app_people?.name ?? "", ok: m.ok, out: !!m.to_at, due: Math.round((due.get(m.person) as number) * 100) / 100, paid: P.filter((p: any) => p.person === m.person && p.ok).reduce((a: number, p: any) => a + +p.amount, 0) });
      return { id: n.id, title: n.title, kind: n.kind, price: +n.price, cur: n.cur, days: n.days, how: n.how, own: own ? 1 : 0, off: n.off_at || Date.now() > end ? 1 : 0, left: Math.max(0, Math.ceil((end - Date.now()) / 864e5)), today: Math.round(today * 1000) / 1000, me: row(me1), all: M.map(row), pays: P.filter((p: any) => own || p.person === me).slice(0, 30).map((p: any) => ({ id: p.id, who: p.person, amount: +p.amount, at: p.at, ok: p.ok })) }; }) };
  },
  async net_new(me, _d, b) { await hit("nn:" + me, 86400, 10); const title = str(b.title, 60), price = Math.round(Number(b.price) * 100) / 100, days = Number(b.days), cur = str(b.cur, 6).toUpperCase(); if (!title || !["sat", "sim", "wifi"].includes(b.kind) || !(price >= 0 && price <= 5000) || !Number.isInteger(days) || days < 1 || days > 366 || !/^[A-Z]{2,6}$/.test(cur) || b.ok !== true) throw new E(400, "input"); const r = await q(db.from("app_nets").insert({ owner: me, title, kind: b.kind, price, days, cur, how: str(b.how, 160) }).select("id,start_at").single()) as any; await q(db.from("app_net_m").insert({ net: r.id, person: me, ok: true, from_at: r.start_at })); return { id: r.id }; },
  async net_add(me, _d, b) { const id = uid(b.id), o = uid(b.who), n = await q(db.from("app_nets").select("owner,off_at").eq("id", id).maybeSingle()) as any, l = await link(me, o); if (n?.owner !== me || n.off_at) throw new E(403, "net"); if (!l || l.blocked_by) throw new E(403, "circle"); await hit("na:" + me, 86400, 60); if (((await q(db.from("app_net_m").select("person").eq("net", id))) as any[]).length >= 40) throw new E(400, "full"); await q(db.from("app_net_m").upsert({ net: id, person: o }, { onConflict: "net,person", ignoreDuplicates: true })); return { ok: 1 }; },
  async net_join(me, _d, b) { const id = uid(b.id); await q(b.on === true ? db.from("app_net_m").update({ ok: true, from_at: new Date().toISOString(), to_at: null }).eq("net", id).eq("person", me).eq("ok", false) : db.from("app_net_m").delete().eq("net", id).eq("person", me).eq("ok", false)); return { ok: 1 }; },
  async net_leave(me, _d, b) { const id = uid(b.id), n = await q(db.from("app_nets").select("owner").eq("id", id).maybeSingle()) as any, at = new Date().toISOString(); if (!n) throw new E(404, "net"); if (n.owner === me) await q(db.from("app_nets").update({ off_at: at }).eq("id", id).is("off_at", null)); else await q(db.from("app_net_m").update({ to_at: at }).eq("net", id).eq("person", me).eq("ok", true).is("to_at", null)); return { ok: 1 }; },
  async net_pay(me, _d, b) { await hit("np:" + me, 86400, 40); const id = uid(b.id), amount = Math.round(Number(b.amount) * 100) / 100, m = await q(db.from("app_net_m").select("ok").eq("net", id).eq("person", me).maybeSingle()) as any; if (!m?.ok || !(amount > 0 && amount <= 5000)) throw new E(400, "input"); await q(db.from("app_net_pay").insert({ net: id, person: me, amount })); return { ok: 1 }; },
  async net_ok(me, _d, b) { const id = uid(b.pay), p = await q(db.from("app_net_pay").select("id,app_nets(owner)").eq("id", id).maybeSingle()) as any; if (p?.app_nets?.owner !== me) throw new E(403, "net"); await q(b.on === true ? db.from("app_net_pay").update({ ok: true }).eq("id", id) : db.from("app_net_pay").delete().eq("id", id).eq("ok", false)); return { ok: 1 }; },
  async leave(me, _d, b) { if (b.sure !== true) throw new E(400, "sure"); const ws = await q(db.from("app_works").select("id,ext").eq("person", me)) as any[]; if (ws.length) { const { error } = await db.storage.from("works").remove(ws.flatMap((w) => [w.id + "." + w.ext, w.id + "-t.jpg"])); if (error) throw new E(500, "server"); } await q(db.from("app_people").delete().eq("id", me)); return { ok: 1 }; },
};
Deno.serve(async (r) => {
  const o = r.headers.get("origin") ?? "", H: Record<string, string> = { "content-type": "application/json", "cache-control": "no-store", vary: "origin", "x-content-type-options": "nosniff" };
  if (OK.has(o)) { H["access-control-allow-origin"] = o; H["access-control-allow-headers"] = "content-type,x-dev,x-seq,x-sig"; H["access-control-max-age"] = "86400"; }
  if (r.method === "OPTIONS") return new Response(null, { status: 204, headers: H });
  try {
    if (r.method !== "POST" || (o && !OK.has(o))) throw new E(403, "origin");
    if (Number(r.headers.get("content-length") ?? 0) > 20000) throw new E(413, "big"); const raw = await r.text(); if (raw.length > 20000) throw new E(413, "big");
    let b: any; try { b = JSON.parse(raw); } catch { throw new E(400, "json"); } if (!b || typeof b !== "object") throw new E(400, "json");
    if (b.do === "join") return new Response(JSON.stringify(await join(b, r.headers.get("x-gaia-ip") ?? (r.headers.get("x-forwarded-for") ?? "").split(",")[0])), { headers: H });
    // пощальон: чужд телефон носи подписано писмо; подписът е на изпращача, носачът не може да го промени или прочете
    if (b.do === "carry") {
      await hit("carry:" + (await sha("gaia" + (r.headers.get("x-gaia-ip") ?? ""))).slice(0, 24), 60, 60); const sq = Number(b.seq); if (!UU.test(b.dev ?? "") || !Number.isSafeInteger(sq) || sq > Date.now() + 864e5 || sq < Date.now() - 3 * 864e5 || typeof b.b !== "string" || b.b.length > 9000 || !/^[A-Za-z0-9+/]{86}==$/.test(b.sig ?? "")) throw new E(400, "input");
      const w = await q(db.from("app_devices").select("person,sign_key,active").eq("id", b.dev).maybeSingle()) as any; if (!w?.active) throw new E(410, "gone"); const wk = await crypto.subtle.importKey("jwk", w.sign_key, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
      if (!await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, wk, b64(b.sig), te.encode("mesh." + b.dev + "." + sq + "." + b.b))) throw new E(410, "sign"); let x: any; try { x = JSON.parse(b.b); } catch { throw new E(410, "json"); } if (x?.do !== "send") throw new E(410, "do"); return new Response(JSON.stringify(await ACT.send(w.person, b.dev, x)), { headers: H });
    }
    const dev = r.headers.get("x-dev") ?? "", seq = Number(r.headers.get("x-seq")), sig = r.headers.get("x-sig") ?? ""; if (!UU.test(dev) || !Number.isSafeInteger(seq) || seq < 1 || !/^[A-Za-z0-9+/]{86}==$/.test(sig)) throw new E(401, "sign");
    const d = await q(db.from("app_devices").select("person,sign_key,active").eq("id", dev).maybeSingle()) as any; if (!d?.active) throw new E(401, "gone");
    const k = await crypto.subtle.importKey("jwk", d.sign_key, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
    if (!await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, k, b64(sig), te.encode(dev + "." + seq + "." + raw))) throw new E(401, "sign");
    if (seq > Date.now() + 864e5 || !await q(db.rpc("app_seq", { p_dev: dev, p_seq: seq }))) throw new E(401, "replay");
    await hit("all:" + dev, 60, 120); const f = Object.hasOwn(ACT, b.do) ? ACT[b.do] : null; if (!f) throw new E(404, "do");
    return new Response(JSON.stringify(await f(d.person, dev, b)), { headers: H });
  } catch (e) { const c = e instanceof E ? e.code : 500; if (c === 500) console.error(e instanceof Error ? e.message : "?"); return new Response(JSON.stringify({ error: e instanceof E ? e.message : "server" }), { status: c, headers: H }); }
});
