import re
s=open('app/index.html',encoding='utf8').read()
def rep(a,b):
    global s; assert a in s,a[:60]; s=s.replace(a,b,1)
# Startseite Heute entfernen
i=s.find('<button data-tab="heute"');j=s.find('</button>',i)+len('</button>\n');assert i>0;s=s[:i]+s[j:]
rep("tab='heute'","tab='rezepte'")
rep("['heute','rezepte','woche','vorrat','einkauf','todo'].includes(h)?h:'heute'","['rezepte','woche','vorrat','einkauf','todo'].includes(h)?h:'rezepte'")
s=s.replace('<li>Startseite: Hinweise zum Auftauen und Einweichen sind Faustregeln aus den Zutaten.</li>','')
# Kassenbon entfernen
i=s.find(' <h3>Kassenbon</h3>');j=s.find("}`}`}",i)
assert i>0 and j>i, j
s=s[:i]+s[j+1:]
rep('+ Schnell eintragen: sprechen, tippen oder Kassenbon','+ Schnell eintragen: sprechen oder tippen')
open('app/index.html','w',encoding='utf8').write(s)
print('heute/bon ok')
