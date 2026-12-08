import { createClient } from "npm:@supabase/supabase-js@2";
const esc = (s: string) => String(s || "").replace(/\\/g, "\\\\").replace(/;/g, "\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n");
const fold = (l: string) => { const e = new TextEncoder(); if (e.encode(l).length <= 74) return l; let o = "", cur = ""; for (const ch of l) { if (e.encode(cur + ch).length > 73) { o += cur + "\r\n "; cur = ""; } cur += ch; } return o + cur; };
const d8 = (d: string) => d.replace(/-/g, "");
const nextDay = (d: string) => { const [y, m, x] = d.split("-").map(Number); const t = new Date(Date.UTC(y, m - 1, x + 1)); return t.toISOString().slice(0, 10); };
const hm = (s: string) => (s || "").replace(":", "").padEnd(4, "0").slice(0, 4) + "00";
const VTZ = ["BEGIN:VTIMEZONE","TZID:Europe/Berlin","BEGIN:DAYLIGHT","TZOFFSETFROM:+0100","TZOFFSETTO:+0200","TZNAME:CEST","DTSTART:19700329T020000","RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU","END:DAYLIGHT","BEGIN:STANDARD","TZOFFSETFROM:+0200","TZOFFSETTO:+0100","TZNAME:CET","DTSTART:19701025T030000","RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU","END:STANDARD","END:VTIMEZONE"];
Deno.serve(async (req) => {
  const u = new URL(req.url), t = u.searchParams.get("t") || "";
  if (!t) return new Response("Schlüssel fehlt", { status: 401 });
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
  const { data: h } = await sb.from("households").select("id").eq("token", t).maybeSingle();
  if (!h) return new Response("Schlüssel passt nicht", { status: 403 });
  const { data: docs } = await sb.from("docs").select("k,j").eq("household_id", h.id).in("k", ["cal", "todo"]);
  const get = (k: string) => { try { return JSON.parse(docs?.find((x) => x.k === k)?.j || "{}"); } catch { return {}; } };
  const cal = get("cal"), td = get("todo"), names = cal.names || { a: "Ich", b: "Partner", k: "Kind" };
  const who = (w: string[]) => (w || []).map((x) => names[x] || x).join(", ");
  const stamp = new Date().toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z";
  const L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Haushalt//DE", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Familie (Haushalt)", "X-WR-TIMEZONE:Europe/Berlin", "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H", ...VTZ];
  for (const e of (cal.ev || [])) {
    if (!e || !e.d || !/^\d{4}-\d{2}-\d{2}$/.test(e.d)) continue;
    const w = who(e.w), miss = e.miss ? `${names[e.miss] || e.miss} isst nicht mit` : "";
    L.push("BEGIN:VEVENT", `UID:${e.id}@haushalt`, `DTSTAMP:${stamp}`);
    if (e.all || !e.f) L.push(`DTSTART;VALUE=DATE:${d8(e.d)}`, `DTEND;VALUE=DATE:${d8(nextDay(e.d))}`);
    else { L.push(`DTSTART;TZID=Europe/Berlin:${d8(e.d)}T${hm(e.f)}`); L.push(`DTEND;TZID=Europe/Berlin:${d8(e.d)}T${hm(e.to && e.to > e.f ? e.to : (String(Math.min(23, +e.f.slice(0, 2) + 1)).padStart(2, "0") + e.f.slice(2)))}`); }
    if (e.rep === "w") L.push("RRULE:FREQ=WEEKLY");
    L.push(fold(`SUMMARY:${esc(e.t)}${w ? " (" + esc(w) + ")" : ""}`));
    if (miss) L.push(fold(`DESCRIPTION:${esc(miss)}`));
    L.push("END:VEVENT");
  }
  for (const x of (td.todo || [])) {
    if (!x || !x.d || x.done || !/^\d{4}-\d{2}-\d{2}$/.test(x.d)) continue;
    const w = who(x.w);
    L.push("BEGIN:VEVENT", `UID:${x.id}@haushalt-todo`, `DTSTAMP:${stamp}`, `DTSTART;VALUE=DATE:${d8(x.d)}`, `DTEND;VALUE=DATE:${d8(nextDay(x.d))}`, fold(`SUMMARY:☐ ${esc(x.t)}${w ? " (" + esc(w) + ")" : ""}`), "TRANSP:TRANSPARENT", "END:VEVENT");
  }
  L.push("END:VCALENDAR");
  return new Response(L.join("\r\n") + "\r\n", { headers: { "Content-Type": "text/calendar; charset=utf-8", "Cache-Control": "no-cache" } });
});
