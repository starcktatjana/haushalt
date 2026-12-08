import { createClient } from "npm:@supabase/supabase-js@2";
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const out = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });
const TEST = "MAG76U"; // alter Test-Haushalt, zählt nicht
const code6 = () => { const a = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; let s = ""; const b = crypto.getRandomValues(new Uint8Array(6)); for (const x of b) s += a[x % a.length]; return s; };
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return out({ error: "Nur POST" }, 405);
  let b: any; try { b = await req.json(); } catch { return out({ error: "Ungültige Anfrage" }, 400); }
  const email = String(b.email || "").trim().toLowerCase(), password = String(b.password || ""), name = String(b.name || "").trim().slice(0, 40), action = b.action;
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return out({ error: "Bitte eine gültige E-Mail-Adresse eingeben." }, 400);
  if (password.length < 8) return out({ error: "Das Passwort braucht mindestens 8 Zeichen." }, 400);
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
  let hid: string;
  if (action === "create") {
    const { count } = await sb.from("households").select("id", { count: "exact", head: true }).neq("code", TEST);
    if ((count ?? 0) > 0) return out({ error: "Es gibt schon einen Haushalt. Bitte mit dem Einladungscode beitreten." }, 409);
    const { data, error } = await sb.from("households").insert({ code: code6() }).select("id").single();
    if (error) return out({ error: "Haushalt konnte nicht angelegt werden." }, 500);
    hid = data.id;
  } else if (action === "join") {
    const code = String(b.code || "").trim().toUpperCase();
    if (code === TEST) return out({ error: "Dieser Einladungscode passt nicht." }, 403);
    const { data } = await sb.from("households").select("id").eq("code", code).maybeSingle();
    if (!data) return out({ error: "Dieser Einladungscode passt nicht." }, 403);
    const { count } = await sb.from("members").select("user_id", { count: "exact", head: true }).eq("household_id", data.id);
    if ((count ?? 0) >= 6) return out({ error: "Der Haushalt ist voll." }, 403);
    hid = data.id;
  } else return out({ error: "Unbekannte Aktion" }, 400);
  const { data: u, error: ue } = await sb.auth.admin.createUser({ email, password, email_confirm: true, user_metadata: { name } });
  if (ue || !u?.user) {
    if (action === "create") await sb.from("households").delete().eq("id", hid);
    const msg = /already|exists|registered/i.test(ue?.message || "") ? "Diese E-Mail hat schon ein Konto. Bitte anmelden." : "Konto konnte nicht angelegt werden.";
    return out({ error: msg }, 400);
  }
  const { error: me } = await sb.from("members").insert({ user_id: u.user.id, household_id: hid, name });
  if (me) return out({ error: "Konto angelegt, aber Haushalt nicht verbunden." }, 500);
  return out({ ok: true });
});
