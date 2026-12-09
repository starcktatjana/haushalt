s=open('app/index.html',encoding='utf8').read()
def rep(a,b):
    global s; assert a in s,a[:60]; s=s.replace(a,b,1)
rep('<div class="panel" role="dialog" aria-modal="true"><div class="grab"></div>','<div class="panel" role="dialog" aria-modal="true"><div class="phead"><div class="grab"></div><button class="xclose" data-a="close" aria-label="Schließen"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>')
rep('</style>\n</head>','''.panel{max-height:78vh;max-height:78dvh;padding-top:0}
.phead{position:sticky;top:0;z-index:2;background:var(--bg);margin:0 -18px;padding:8px 18px 4px;display:flex;justify-content:center;align-items:center;min-height:52px}
.phead .grab{margin:0}
.xclose{position:absolute;right:12px;top:6px;width:40px;height:40px;border-radius:20px;border:0;background:var(--card);color:var(--ink);display:grid;place-items:center;cursor:pointer}
</style>
</head>''')
open('app/index.html','w',encoding='utf8').write(s);print('sheet ok')
