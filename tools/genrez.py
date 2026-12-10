import json,re
exec(open('rez.py').read())
for x in R:
    for z in x['z']:
        if z[0]=='Kichererbsen': z[0]='Kichererbsen (Dose)'
NEW_C={'Obst & Gemüse':'Süßkartoffel,Pastinake,Knollensellerie,Frühlingszwiebeln,Spitzkohl,Blumenkohl,Kohlrabi,Rosenkohl,Rote Bete (vorgegart)',
'Kühlregal':'Tofu,Gnocchi,Frischkäse,Naturjoghurt,Mozzarella,Ricotta,Magerquark',
'Trockenware':'Erdnussmus,Cornflakes (ungezuckert),Couscous,Bulgur,Milchreis,Haferflocken,Lasagneplatten,Weichweizengrieß,Weizentortillas',
'Konserven':'Kichererbsen (Dose),Cannellinibohnen','Fleisch & Fisch':'Putenbrust',
'Tiefkühl':'Blattspinat (TK),Seelachsfilet (TK),Garnelen (TK),Beeren (TK),Kaisergemüse (TK)',
'Obst & Gemüse ':'Weißkohl,Cherrytomaten,Orange,Staudensellerie',
'Kühlregal ':'Schmand',
'Trockenware ':'Suppennudeln,Orzo,Heller Balsamico,Weißweinessig,Rotweinessig,Apfelessig,Rapsöl,Leinöl',
'Konserven ':'Senf,Pesto','Backen':'Vanillepuddingpulver'}
PK={'Erdnussmus':[250,'Glas'],'Cornflakes (ungezuckert)':[375,'Packung'],'Kichererbsen (Dose)':[400,'Dose'],'Cannellinibohnen':[400,'Dose'],'Blattspinat (TK)':[450,'Packung'],'Rosenkohl':[500,'Packung'],'Rote Bete (vorgegart)':[500,'Packung'],'Tofu':[200,'Packung'],'Couscous':[500,'Packung'],'Bulgur':[500,'Packung'],'Milchreis':[500,'Packung'],'Haferflocken':[500,'Packung'],'Gnocchi':[500,'Packung'],'Lasagneplatten':[250,'Packung'],'Weizentortillas':[8,'Packung'],'Frischkäse':[200,'Packung'],'Naturjoghurt':[500,'Becher'],'Mozzarella':[125,'Packung'],'Ricotta':[250,'Becher'],'Magerquark':[500,'Becher'],'Putenbrust':[400,'Packung'],'Seelachsfilet (TK)':[400,'Packung'],'Garnelen (TK)':[250,'Packung'],'Weichweizengrieß':[500,'Packung'],'Beeren (TK)':[300,'Packung'],'Champignons':[250,'Packung'],'Orzo':[500,'Packung'],'Kaisergemüse (TK)':[750,'Packung'],'Senf':[200,'Tube'],'Cherrytomaten':[250,'Schale'],'Pesto':[190,'Glas'],'Schmand':[200,'Becher'],'Heller Balsamico':[500,'Flasche'],'Weißweinessig':[500,'Flasche'],'Rotweinessig':[500,'Flasche'],'Apfelessig':[500,'Flasche'],'Rapsöl':[1000,'Flasche'],'Leinöl':[250,'Flasche'],'Vanillepuddingpulver':[1,'Päckchen'],'Suppennudeln':[250,'Packung']}
PRP={'Erdnussmus':2.49,'Cornflakes (ungezuckert)':1.99,'Kichererbsen (Dose)':.99,'Cannellinibohnen':.89,'Blattspinat (TK)':1.49,'Rosenkohl':2.49,'Rote Bete (vorgegart)':1.29,'Tofu':1.99,'Couscous':1.49,'Bulgur':1.69,'Milchreis':1.29,'Haferflocken':.79,'Gnocchi':1.49,'Lasagneplatten':1.29,'Weizentortillas':1.69,'Frischkäse':1.19,'Naturjoghurt':.99,'Mozzarella':.89,'Ricotta':1.49,'Magerquark':1.09,'Putenbrust':5.49,'Seelachsfilet (TK)':3.99,'Garnelen (TK)':4.99,'Weichweizengrieß':.79,'Beeren (TK)':2.49,'Champignons':1.69,'Orzo':1.49,'Kaisergemüse (TK)':1.99,'Senf':.79,'Cherrytomaten':1.49,'Pesto':2.29,'Schmand':.79,'Heller Balsamico':1.49,'Weißweinessig':.99,'Rotweinessig':.99,'Apfelessig':.99,'Rapsöl':2.49,'Leinöl':2.99,'Vanillepuddingpulver':.39,'Suppennudeln':.99}
PRS={'Pastinake':.45,'Knollensellerie':1.49,'Frühlingszwiebeln':.79,'Spitzkohl':1.49,'Blumenkohl':1.99,'Kohlrabi':.89,'Äpfel':.35,'Salat':.99,'Weißkohl':1.29,'Orange':.45,'Staudensellerie':1.49}
PRK={'Süßkartoffel':2.99}
SZ={'Pastinake':[10,11,12,1,2,3],'Knollensellerie':[9,10,11,12,1,2,3],'Spitzkohl':[5,6,7,8,9,10,11],'Blumenkohl':[6,7,8,9,10],'Kohlrabi':[5,6,7,8,9,10],'Rosenkohl':[10,11,12,1,2],'Frühlingszwiebeln':[4,5,6,7,8,9,10],'Äpfel':[8,9,10,11,12,1,2,3,4],'Weißkohl':[7,8,9,10,11,12,1,2,3]}
def js(v): return json.dumps(v,ensure_ascii=False)
def rec(x):
    keys=['id']+[k for k in ['eo','eb','sw','fx','fz','sa'] if x.get(k)]
    o='{id:'+js(x['id'])
    for k in keys[1:]: o+=f',{k}:1'
    if x.get('k'): o+=',k:'+js(x['k'])
    o+=f",n:{js(x['n'])},t:{x['t']},p:{x.get('p',4)},c:{js(x['c'])},z:{js(x['z'])},\ntm:{js(x['tm'])},\nst:{js(x['st'])}}}"
    return o
s=open('app/index.html',encoding='utf8').read()
i=s.find('const R=[');j=s.find('\n];',i)
# existing names to avoid dup
s=s[:j]+',\n// weitere Rezepte (09.12.)\n'+',\n'.join(rec(x) for x in R)+s[j:]
# categories
a="cg('Backen','Backpulver');"
assert a in s
s=s.replace(a,''.join(f"cg('{c.strip()}','{l}');" for c,l in NEW_C.items())+a,1)
# PK, prices, season: insert after definitions
def addobj(name,d):
    global s
    m=re.search(r'const '+name+r'=\{',s); assert m,name
    k=s.find('};',m.start())
    s=s[:k]+','+','.join(f'{js(n)}:{js(v)}' for n,v in d.items())+s[k:]
addobj('PK',PK);addobj('PRP',PRP);addobj('PRS',PRS);addobj('PRK',PRK);addobj('SZ',SZ)
s=s.replace("['Hülsenfrüchte',/linsen|schälerbsen|bohnen/i],['Fisch',/lachs|fisch/i],['Fleisch',/hack|hähnchen|gulasch|schwein|speck/i]","['Hülsenfrüchte',/linsen|schälerbsen|bohnen|kichererbsen/i],['Fisch',/lachs|fisch|garnele/i],['Fleisch',/hack|hähnchen|gulasch|schwein|speck|pute/i]",1)
assert 'kichererbsen/i]' in s
s=s.replace("SOAK=/schälerbsen|kichererbsen|getrocknet|weiße bohnen/i","SOAK=/schälerbsen|kichererbsen(?! \\(dose)|getrocknet|weiße bohnen/i",1)
assert 'dose)|getrocknet' in s
open('app/index.html','w',encoding='utf8').write(s)
# check vocabulary coverage
names={z[0] for x in R for z in x['z']}
C=set()
for m in re.finditer(r"cg\('[^']+','([^']+)'\)",s): C|=set(m.group(1).split(','))
print('ohne Kategorie:',sorted(names-C))
