s=open('app/index.html',encoding='utf8').read()
def rep(a,b):
    global s; assert a in s,a[:60]; s=s.replace(a,b,1)
i=s.find('<button data-tab="einkauf"');j=s.find('</button>',i)+len('</button>\n')
btn=s[i:j];s=s[:i]+s[j:]
k=s.find('<button data-tab="rezepte"');s=s[:k]+btn+s[k:]
rep("tab='rezepte'","tab='einkauf'")
rep("['rezepte','woche','vorrat','einkauf','todo'].includes(h)?h:'rezepte'","['einkauf','rezepte','woche','vorrat','todo'].includes(h)?h:'einkauf'")
open('app/index.html','w',encoding='utf8').write(s);print('einkauf ok')
