import { createClient } from "npm:@supabase/supabase-js@2";
const txt = (s: string, st = 200) => new Response(s, { status: st, headers: { "Content-Type": "text/plain; charset=utf-8", "Access-Control-Allow-Origin": "*" } });
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "content-type", "Access-Control-Allow-Methods": "GET, POST, OPTIONS" } });
  const u = new URL(req.url);
  let b: Record<string, unknown> = {};
  if (req.method === "POST") { const ct = req.headers.get("content-type") || ""; try { b = ct.includes("json") ? await req.json() : Object.fromEntries(await req.formData()); } catch { b = {}; } }
  const g = (k: string) => String(b[k] ?? u.searchParams.get(k) ?? "").trim();
  const t = g("t"), text = g("text").slice(0, 500), ziel = g("ziel").toLowerCase();
  if (!t) return txt("Schlüssel fehlt.", 401);
  if (!text) return txt("Ich habe nichts verstanden.", 400);
  const target = /todo|aufgab|erledig/.test(ziel) ? "todo" : /vorrat|haben/.test(ziel) ? "pan" : "list";
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
  const { data: h } = await sb.from("households").select("id").eq("token", t).maybeSingle();
  if (!h) return txt("Schlüssel passt nicht.", 403);
  const { error } = await sb.from("inbox").insert({ household_id: h.id, txt: text, target });
  if (error) return txt("Konnte nicht gespeichert werden.", 500);
  const nice = text.replace(/\s+/g, " ").replace(/[.!?]+$/, "");
  return txt(target === "todo" ? `${nice} steht auf den To-dos.` : target === "pan" ? `${nice} ist im Vorrat eingetragen.` : `${nice} steht auf der Einkaufsliste.`);
});
