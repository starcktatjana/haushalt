import re,sys
s=open('proto.html',encoding='utf8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,('missing',a[:60])
    s=s.replace(a,b,cnt)
URL='https://ojewbedqwisioaxtbyvv.supabase.co'
KEY='sb_publishable_RUo_51S7BBnz1dCHuB6rPQ_STNxypsn'
rep('<title>Haushalts-App Prototyp</title>','''<title>Haushalt</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<script src="vendor/supabase.js"></script>''')
# auth overlay css
rep('</style>\n</head>','''#auth{position:fixed;inset:0;z-index:50;background:var(--bg);overflow:auto;padding:calc(24px + env(safe-area-inset-top)) 20px 40px}
#auth .in{max-width:420px;margin:0 auto}#auth h1{font-size:34px;margin:8px 0 4px;color:var(--tom)}#auth label{display:block;font-weight:700;margin:14px 0 4px}
#auth .err{color:var(--tom);font-weight:700;min-height:1.4em;margin-top:10px}.mono{font-family:ui-monospace,Menlo,monospace;font-size:14px;word-break:break-all;background:var(--card);border-radius:10px;padding:8px 10px;display:block;margin:6px 0}
</style>
</head>''')
rep('<div class="app">','''<div id="auth" hidden><div class="in"><h1>Haushalt</h1><p class="meta">Rezepte, Woche, Vorrat und Einkauf für eure Familie.</p>
<div class="seg" style="display:flex;gap:8px;margin-top:16px"><button class="chip on" data-m="in" type="button">Anmelden</button><button class="chip" data-m="join" type="button">Beitreten</button><button class="chip" data-m="create" type="button">Neu anlegen</button></div>
<form id="authf" autocomplete="on"><div id="af-name"><label for="au-name">Dein Name</label><input id="au-name" autocomplete="given-name"></div>
<label for="au-mail">E-Mail</label><input id="au-mail" type="email" autocomplete="username" inputmode="email" required>
<label for="au-pw">Passwort</label><input id="au-pw" type="password" autocomplete="current-password" required minlength="8">
<div id="af-code"><label for="au-code">Einladungscode</label><input id="au-code" autocapitalize="characters" autocomplete="off" placeholder="z. B. K7QM2X"></div>
<button class="btn wide" id="au-go" style="margin-top:18px">Anmelden</button><p class="err" id="au-err" role="alert"></p>
<p class="meta" id="au-hint"></p></form></div></div>
<div class="app">''')
# remove reset button + replace about section
i=s.find('<h2>Über diesen Prototyp</h2>');j=s.find('`;',i)
about=s[i:j]
lis=re.findall(r'<li>(.*?)</li>',about)
keep=[l for l in lis if not l.startswith(('Schnelleingabe','Gemeinsame Daten','Der Familienkalender','Im Kochmodus'))]
keep=[l.replace('kennt der Prototyp noch nicht','kennt die App noch nicht') for l in keep]
new='${acctHtml()}<h2>Gut zu wissen</h2><ul class="simp"><li>Schnelleingabe: Sprechen klappt über die Mikrofon-Taste der iPhone-Tastatur oder per Siri-Kurzbefehl (siehe oben). Mengen und Packungen rechnet die App grob um.</li><li>Gemeinsame Daten: Ihr seht beide dieselbe Woche, denselben Vorrat und dieselben Listen. Ändert ihr im selben Moment denselben Bereich, gewinnt die letzte Änderung. Ohne Internet bleiben Änderungen auf dem Gerät und werden nachgereicht.</li><li>Den Familienkalender könnt ihr im iPhone-Kalender abonnieren (siehe oben). Eure iPhone-Termine liest die App nicht selbst.</li>'+''.join('<li>'+l+'</li>' for l in keep)+'</ul>'
s=s[:i]+new+s[j:]
s=s.replace('Hinweise zum Auftauen sind Faustregeln aus den Zutaten, der Entwurf weiß nicht','Hinweise zum Auftauen sind Faustregeln aus den Zutaten, die App weiß nicht')
s=s.replace('Entwurf grob in Gramm','App grob in Gramm')
rep("'<p class=\"meta\">Kassenbon-Fotos lesen kann dieser Entwurf nur, wenn er in Claude geöffnet ist und Bilder erlaubt sind. Die echte App liest den Bon direkt mit der iPhone-Kamera.</p>'","'<p class=\"meta\">Kassenbon-Fotos lesen kann die App noch nicht. Tipp: Bon anschauen und die Sachen einfach diktieren.</p>'")
# replace sync section
i=s.find('// ---- Gemeinsame Daten');j=s.find("if(document.readyState==='complete')",i);k=s.find('\n',j)
sync=open('sync.js',encoding='utf8').read().replace('%URL%',URL).replace('%KEY%',KEY)
s=s[:i]+sync+s[k+1:]
s=s.replace('<p id="sync" style="font-size:13px;opacity:.85;margin-top:2px">Nur auf diesem Gerät</p>','<p id="sync" style="font-size:13px;opacity:.85;margin-top:2px">Verbinde …</p>')
assert 'Entwurf' not in s, [s[m.start()-80:m.start()+40] for m in re.finditer('Entwurf',s)]
open('app/index.html','w',encoding='utf8').write(s)
print('ok',len(s))

# ---- Kalender-Bereich entfernen (Wunsch 09.12.)
s=open('app/index.html',encoding='utf8').read()
i=s.find('<button data-tab="kalender"');j=s.find('</button>',i)+len('</button>\n')
assert i>0; s=s[:i]+s[j:]
s=s.replace("['heute','rezepte','woche','vorrat','einkauf','kalender','todo']","['heute','rezepte','woche','vorrat','einkauf','todo']")
i=s.find(' <h3>Termine heute</h3>');j=s.find('<h3>',i+10)
assert i>0 and j>i; s=s[:i]+' '+s[j:]
assert 'tmE=evOn(tm)' in s; s=s.replace('tmE=evOn(tm)','tmE=[]')
s=s.replace('<h3>Namen im Kalender</h3>','<h3>Eure Namen</h3>')
s=s.replace('<li>Den Familienkalender könnt ihr im iPhone-Kalender abonnieren (siehe oben). Eure iPhone-Termine liest die App nicht selbst.</li>','')
a=s.find(' <h3>Familienkalender im iPhone-Kalender</h3>');b=s.find(' <h3>Siri-Kurzbefehle</h3>')
assert 0<a<b; s=s[:a]+s[b:]
assert 'Familienkalender im iPhone' not in s
open('app/index.html','w',encoding='utf8').write(s)
h=open('app/hilfe.html',encoding='utf8').read()
a=h.find('<h2 id="kalender">');b=h.find('<h2 id="siri">')
if a>0:
    h=h[:a]+h[b:].replace('4. Siri:','3. Siri:',1)
open('app/hilfe.html','w',encoding='utf8').write(h)
print('nocal ok')
