K_SALZ='Kinderportion vor dem Salzen abnehmen, salzarme Brühe nehmen.'
R=[]
def r(id,n,t,c,z,tm,st,k=K_SALZ,**f):
    R.append(dict(id=id,n=n,t=t,c=c,z=z,tm=tm,st=st,k=k,**f))

# ---------- Hülsenfrüchte & Eintöpfe ----------
r('kichercurry','Kichererbsen-Spinat-Curry mit Reis',30,'#c98a2b',
 [['Basmatireis',250,'g'],['Kichererbsen',800,'g'],['Blattspinat (TK)',300,'g'],['Kokosmilch',400,'ml'],['Gehackte Tomaten',400,'g'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Ingwer',10,'g'],['Olivenöl',15,'ml']],
 ['Zwiebel, Knoblauch und Ingwer [5 Sek./Stufe 5], Öl zugeben, [3 Min./120°C/Stufe 1].','1 TL Curry und ½ TL Kurkuma zugeben, [1 Min./100°C/Stufe 1].','Tomaten, Kokosmilch, abgetropfte Kichererbsen und gefrorenen Spinat zugeben, [15 Min./100°C/Linkslauf/Sanftrührstufe].','Inzwischen den Reis im Topf kochen. Curry abschmecken und mit Reis servieren.'],
 ['Reis nach Packung kochen.','Zwiebel, Knoblauch und Ingwer fein hacken, in Öl 3 Minuten andünsten, Curry und Kurkuma 1 Minute mitrösten.','Tomaten, Kokosmilch, Kichererbsen und Spinat zugeben, 15 Minuten köcheln.','Abschmecken und mit Reis servieren.'],
 k='Mild würzen (kein Chili), Kinderportion vor dem Salzen abnehmen.',eo=1)
r('linsenbolo','Linsen-Bolognese',35,'#a5442c',
 [['Spaghetti',400,'g'],['Rote Linsen',150,'g'],['Passierte Tomaten',500,'g'],['Tomatenmark',30,'g'],['Karotte',2,'Stk'],['Zwiebel',1,'Stk'],['Knoblauch',1,'Zehe'],['Olivenöl',15,'ml'],['Gemüsebrühe',300,'ml']],
 ['Zwiebel, Knoblauch und Karotten in Stücken [5 Sek./Stufe 5], Öl zugeben, [3 Min./120°C/Stufe 1].','Tomatenmark zugeben, [1 Min./120°C/Stufe 1].','Linsen, passierte Tomaten und Brühe zugeben, Garkörbchen auf den Deckel, [18 Min./100°C/Linkslauf/Stufe 1].','Spaghetti im Topf kochen, abschmecken und servieren.'],
 ['Zwiebel, Knoblauch und Karotten fein würfeln, in Öl andünsten, Tomatenmark kurz mitrösten.','Linsen, passierte Tomaten und Brühe zugeben, 18 Minuten köcheln, bis die Linsen zerfallen.','Spaghetti kochen.','Soße abschmecken und mit den Nudeln servieren.'],
 k='Nudeln klein schneiden, Kinderportion vor dem Salzen abnehmen.',eo=1,fz=1)
r('linsensuppe','Rote-Linsen-Suppe mit Karotte',30,'#d56f2e',
 [['Rote Linsen',250,'g'],['Karotte',3,'Stk'],['Kartoffeln',200,'g'],['Zwiebel',1,'Stk'],['Kokosmilch',200,'ml'],['Gemüsebrühe',1000,'ml'],['Olivenöl',15,'ml'],['Zitrone',1,'Stk']],
 ['Zwiebel [5 Sek./Stufe 5], Öl zugeben, [2 Min./120°C/Stufe 1].','Karotten und Kartoffeln in Stücken [5 Sek./Stufe 5].','Linsen und Brühe zugeben, [20 Min./100°C/Stufe 1].','Kokosmilch zugeben, [1 Min./Stufe 4–8] pürieren, mit Zitronensaft abschmecken.'],
 ['Zwiebel würfeln, in Öl andünsten.','Karotten und Kartoffeln würfeln, mit Linsen und Brühe zugeben, 20 Minuten köcheln.','Kokosmilch zugeben, pürieren und mit Zitronensaft abschmecken.'],
 eo=1,fz=1,p=6)
r('minestrone','Minestrone mit weißen Bohnen',40,'#8f9a3a',
 [['Cannellinibohnen',400,'g'],['Nudeln',100,'g'],['Karotte',2,'Stk'],['Zucchini',1,'Stk'],['Lauch',1,'Stk'],['Kartoffeln',200,'g'],['Gehackte Tomaten',400,'g'],['Gemüsebrühe',1200,'ml'],['Olivenöl',15,'ml'],['Parmesan',40,'g']],
 ['Parmesan [10 Sek./Stufe 10], umfüllen.','Karotten, Lauch und Kartoffeln in kleinen Würfeln mit Öl in den Mixtopf, [4 Min./120°C/Linkslauf/Stufe 1].','Tomaten und Brühe zugeben, [12 Min./100°C/Linkslauf/Sanftrührstufe].','Zucchiniwürfel, Bohnen und Nudeln zugeben, [10 Min./100°C/Linkslauf/Sanftrührstufe]. Mit Parmesan servieren.'],
 ['Gemüse klein würfeln, Karotten, Lauch und Kartoffeln in Öl andünsten.','Tomaten und Brühe zugeben, 12 Minuten köcheln.','Zucchini, Bohnen und Nudeln zugeben, 10 Minuten weiterköcheln.','Mit geriebenem Parmesan servieren.'],
 k='Parmesan sparsam (salzig), Kinderportion vor dem Salzen abnehmen.',eo=1,fz=1,p=6)
r('bohneneintopf','Weißer Bohneneintopf mit Tomaten',35,'#b8863b',
 [['Cannellinibohnen',800,'g'],['Kartoffeln',400,'g'],['Karotte',2,'Stk'],['Zwiebel',1,'Stk'],['Knoblauch',1,'Zehe'],['Gehackte Tomaten',400,'g'],['Gemüsebrühe',800,'ml'],['Olivenöl',15,'ml']],
 ['Zwiebel, Knoblauch und Karotten [5 Sek./Stufe 5], Öl zugeben, [3 Min./120°C/Stufe 1].','Kartoffeln in Würfeln, Tomaten und Brühe zugeben, [18 Min./100°C/Linkslauf/Sanftrührstufe].','Abgetropfte Bohnen zugeben, [5 Min./100°C/Linkslauf/Sanftrührstufe], abschmecken.'],
 ['Zwiebel, Knoblauch und Karotten würfeln, in Öl andünsten.','Kartoffelwürfel, Tomaten und Brühe zugeben, 18 Minuten köcheln.','Bohnen zugeben, 5 Minuten weiterköcheln und abschmecken.'],
 eo=1,fz=1,p=6)
r('linsencurry','Linsen-Süßkartoffel-Curry',35,'#cf7a2b',
 [['Rote Linsen',200,'g'],['Süßkartoffel',600,'g'],['Kokosmilch',400,'ml'],['Blattspinat (TK)',200,'g'],['Zwiebel',1,'Stk'],['Ingwer',10,'g'],['Gemüsebrühe',500,'ml'],['Olivenöl',15,'ml'],['Basmatireis',200,'g']],
 ['Zwiebel und Ingwer [5 Sek./Stufe 5], Öl zugeben, [3 Min./120°C/Stufe 1]. 1 TL Curry zugeben.','Süßkartoffel in Würfeln, Linsen, Brühe und Kokosmilch zugeben, [18 Min./100°C/Linkslauf/Sanftrührstufe].','Spinat zugeben, [4 Min./100°C/Linkslauf/Sanftrührstufe]. Mit Reis servieren.'],
 ['Reis kochen.','Zwiebel und Ingwer hacken, in Öl andünsten, Curry kurz mitrösten.','Süßkartoffelwürfel, Linsen, Brühe und Kokosmilch zugeben, 18 Minuten köcheln.','Spinat unterrühren, 4 Minuten ziehen lassen, mit Reis servieren.'],
 k='Mild würzen, Kinderportion vor dem Salzen abnehmen.',eo=1,fz=1)
r('linsenspaetzle','Linsen mit Spätzle',40,'#7d5a35',
 [['Tellerlinsen',250,'g'],['Spätzle (frisch)',500,'g'],['Karotte',1,'Stk'],['Zwiebel',1,'Stk'],['Gemüsebrühe',800,'ml'],['Mehl',20,'g'],['Butter',20,'g']],
 ['Zwiebel und Karotte [5 Sek./Stufe 5], Butter zugeben, [3 Min./120°C/Stufe 1].','Mehl zugeben, [1 Min./100°C/Stufe 1].','Linsen und Brühe zugeben, [30 Min./100°C/Linkslauf/Sanftrührstufe], mit einem Schuss Essig abschmecken.','Spätzle in der Pfanne erwärmen und dazu servieren.'],
 ['Zwiebel und Karotte würfeln, in Butter andünsten, Mehl darüberstäuben.','Linsen und Brühe zugeben, 30 Minuten köcheln, bis die Linsen weich sind.','Mit einem Schuss Essig abschmecken.','Spätzle erwärmen und dazu servieren.'],
 k='Das Ei steckt in den Spätzle und ist durchgegart. Kinderportion vor dem Salzen abnehmen.',eb=1,eo=1)
r('kichereintopf','Kichererbsen-Gemüse-Eintopf mit Couscous',30,'#c19a3f',
 [['Kichererbsen',800,'g'],['Couscous',200,'g'],['Karotte',2,'Stk'],['Zucchini',1,'Stk'],['Paprika',1,'Stk'],['Zwiebel',1,'Stk'],['Passierte Tomaten',500,'g'],['Gemüsebrühe',600,'ml'],['Olivenöl',15,'ml']],
 ['Zwiebel und Karotten [5 Sek./Stufe 5], Öl zugeben, [3 Min./120°C/Stufe 1]. Je ½ TL Kreuzkümmel und Zimt zugeben.','Paprika und Zucchini in Würfeln, Tomaten, Brühe und Kichererbsen zugeben, [15 Min./100°C/Linkslauf/Sanftrührstufe].','Couscous mit gleicher Menge kochendem Wasser übergießen, 5 Minuten quellen lassen, dazu servieren.'],
 ['Zwiebel und Karotten würfeln, in Öl andünsten, Gewürze kurz mitrösten.','Restliches Gemüse, Tomaten, Brühe und Kichererbsen zugeben, 15 Minuten köcheln.','Couscous mit kochendem Wasser übergießen, 5 Minuten quellen lassen, dazu servieren.'],
 eo=1,fz=1)
r('mujaddara','Reis mit Linsen und Röstzwiebeln',35,'#94693c',
 [['Basmatireis',200,'g'],['Tellerlinsen',150,'g'],['Zwiebel',3,'Stk'],['Olivenöl',40,'ml'],['Naturjoghurt',250,'g'],['Gurke',1,'Stk']],
 ['Linsen mit 800 g Wasser in den Mixtopf, Garkörbchen mit gewaschenem Reis einhängen, [20 Min./100°C/Stufe 1]. Linsen abgießen.','Zwiebeln in Ringen in der Pfanne in Öl goldbraun braten.','Reis und Linsen mischen, mit ½ TL Kreuzkümmel würzen.','Gurke raspeln, mit Joghurt verrühren und dazu servieren, Zwiebeln obendrauf.'],
 ['Linsen 20 Minuten in Wasser kochen, abgießen.','Reis kochen.','Zwiebelringe in Öl langsam goldbraun braten.','Reis, Linsen und Kreuzkümmel mischen, mit Zwiebeln und Gurken-Joghurt servieren.'],
 k='Ungesalzene Portion abnehmen, Röstzwiebeln weich lassen.')
r('erbsensuppe','Grüne Erbsensuppe mit Frischkäse',20,'#78a63c',
 [['Erbsen (TK)',600,'g'],['Kartoffeln',200,'g'],['Zwiebel',1,'Stk'],['Gemüsebrühe',800,'ml'],['Frischkäse',100,'g'],['Butter',15,'g']],
 ['Zwiebel [5 Sek./Stufe 5], Butter zugeben, [2 Min./120°C/Stufe 1].','Kartoffeln in Stücken, Erbsen und Brühe zugeben, [15 Min./100°C/Stufe 1].','Frischkäse zugeben, [1 Min./Stufe 4–8] pürieren und abschmecken.'],
 ['Zwiebel würfeln, in Butter andünsten.','Kartoffelwürfel, Erbsen und Brühe zugeben, 15 Minuten köcheln.','Frischkäse zugeben, fein pürieren und abschmecken.'],
 eo=1)
r('kartoffelsuppe','Kartoffel-Lauch-Suppe',30,'#c9b25a',
 [['Kartoffeln',800,'g'],['Lauch',2,'Stk'],['Karotte',1,'Stk'],['Zwiebel',1,'Stk'],['Gemüsebrühe',1000,'ml'],['Sahne',100,'ml'],['Butter',15,'g']],
 ['Zwiebel und Karotte [5 Sek./Stufe 5], Butter zugeben, [2 Min./120°C/Stufe 1].','Lauch in Ringen und Kartoffeln in Würfeln zugeben, Brühe angießen, [20 Min./100°C/Stufe 1].','Sahne zugeben, [1 Min./Stufe 4–8] pürieren oder stückig lassen, mit Muskat abschmecken.'],
 ['Zwiebel und Karotte würfeln, in Butter andünsten.','Lauch und Kartoffeln zugeben, mit Brühe aufgießen, 20 Minuten köcheln.','Sahne zugeben, ganz oder halb pürieren, mit Muskat abschmecken.'],
 eo=1,fz=1,p=6)
r('pastinakensuppe','Pastinaken-Karotten-Suppe',30,'#e0a24a',
 [['Pastinake',3,'Stk'],['Karotte',3,'Stk'],['Kartoffeln',200,'g'],['Zwiebel',1,'Stk'],['Gemüsebrühe',900,'ml'],['Sahne',100,'ml'],['Olivenöl',15,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], Öl zugeben, [2 Min./120°C/Stufe 1].','Pastinaken, Karotten und Kartoffeln in Stücken [6 Sek./Stufe 5].','Brühe zugeben, [20 Min./100°C/Stufe 1].','Sahne zugeben, [1 Min./Stufe 4–10] fein pürieren.'],
 ['Zwiebel würfeln und in Öl andünsten.','Gemüse schälen, würfeln, mit Brühe 20 Minuten köcheln.','Sahne zugeben und fein pürieren.'],
 eo=1,fz=1)
r('tomatensuppe','Tomatensuppe mit Reis',30,'#d1402e',
 [['Passierte Tomaten',1000,'g'],['Basmatireis',80,'g'],['Karotte',1,'Stk'],['Zwiebel',1,'Stk'],['Gemüsebrühe',500,'ml'],['Sahne',100,'ml'],['Olivenöl',15,'ml']],
 ['Zwiebel und Karotte [5 Sek./Stufe 5], Öl zugeben, [3 Min./120°C/Stufe 1].','Tomaten und Brühe zugeben, [10 Min./100°C/Stufe 1], dann [30 Sek./Stufe 8] pürieren.','Reis und Sahne zugeben, [15 Min./100°C/Linkslauf/Sanftrührstufe].'],
 ['Zwiebel und Karotte fein würfeln, in Öl andünsten.','Tomaten und Brühe zugeben, 10 Minuten köcheln, pürieren.','Reis zugeben, 15 Minuten garen, Sahne unterrühren.'],
 eo=1)
r('huehnersuppe','Hühnersuppe mit Nudeln',40,'#d9b45a',
 [['Hähnchenbrust',400,'g'],['Nudeln',120,'g'],['Karotte',3,'Stk'],['Lauch',1,'Stk'],['Knollensellerie',1,'Stk'],['Gemüsebrühe',1500,'ml']],
 ['Brühe in den Mixtopf, Hähnchen im Ganzen in den Varoma, Karotten-, Sellerie- und Lauchstücke in den Gareinsatz, [25 Min./Varoma/Stufe 1].','Gemüse und Hähnchen klein schneiden, Brühe in einen Topf geben.','Nudeln in der Brühe 8 Minuten kochen, Gemüse und Fleisch zurückgeben.'],
 ['Hähnchen in der Brühe 15 Minuten leise köcheln, herausnehmen und zerzupfen.','Karotten, Sellerie und Lauch klein schneiden, 10 Minuten in der Brühe garen.','Nudeln zugeben, 8 Minuten kochen, Fleisch zurückgeben.'],
 eo=1,fz=1,p=6)
r('kokossuppe','Kokos-Suppe mit Hähnchen und Reis',30,'#e3b04a',
 [['Hähnchenbrust',300,'g'],['Basmatireis',120,'g'],['Kokosmilch',400,'ml'],['Karotte',2,'Stk'],['Paprika',1,'Stk'],['Ingwer',10,'g'],['Gemüsebrühe',700,'ml'],['Zitrone',1,'Stk']],
 ['Ingwer [3 Sek./Stufe 7]. Brühe, Kokosmilch und Karotten in Scheiben zugeben, [8 Min./100°C/Stufe 1].','Hähnchen in feinen Streifen und Paprika zugeben, [8 Min./90°C/Linkslauf/Sanftrührstufe].','Reis separat kochen, in Schalen geben, Suppe darüber, mit Zitronensaft abschmecken.'],
 ['Reis kochen.','Ingwer fein reiben, mit Brühe, Kokosmilch und Karottenscheiben 8 Minuten köcheln.','Hähnchenstreifen und Paprika zugeben, 8 Minuten leise garen.','Mit Zitronensaft abschmecken, über den Reis geben.'],
 k='Ohne Chili kochen, Kinderportion vor dem Salzen abnehmen.')
# ---------- Reis ----------
r('gemuesereis','Bunter Gemüsereis mit Erbsen und Mais',25,'#e0b33a',
 [['Basmatireis',300,'g'],['Erbsen (TK)',150,'g'],['Mais',150,'g'],['Karotte',2,'Stk'],['Paprika',1,'Stk'],['Zwiebel',1,'Stk'],['Gemüsebrühe',600,'ml'],['Butter',20,'g']],
 ['Zwiebel und Karotten [5 Sek./Stufe 5], Butter zugeben, [3 Min./120°C/Stufe 1].','Reis zugeben, [2 Min./100°C/Linkslauf/Stufe 1].','Brühe zugeben, Paprikawürfel, Erbsen und Mais in den Varoma, aufsetzen, [16 Min./Varoma/Linkslauf/Stufe 1].','Gemüse unter den Reis heben.'],
 ['Zwiebel und Karotten würfeln, in Butter andünsten, Reis kurz mitdünsten.','Brühe angießen, zugedeckt 12 Minuten garen.','Paprika, Erbsen und Mais zugeben, 5 Minuten fertig garen.'])
r('frikassee','Hühnerfrikassee mit Reis',35,'#e8c56a',
 [['Hähnchenbrust',500,'g'],['Basmatireis',250,'g'],['Champignons',250,'g'],['Erbsen (TK)',150,'g'],['Karotte',2,'Stk'],['Gemüsebrühe',500,'ml'],['Sahne',100,'ml'],['Mehl',30,'g'],['Butter',30,'g'],['Zitrone',1,'Stk']],
 ['Brühe in den Mixtopf, Hähnchen im Ganzen und Karottenscheiben in den Varoma, [20 Min./Varoma/Stufe 1]. Reis im Garkörbchen mitgaren geht auch (dann 600 g Brühe).','Hähnchen in Würfel schneiden, Brühe abmessen (400 g).','Butter, Mehl, Brühe und Sahne in den Mixtopf, [6 Min./90°C/Stufe 3].','Champignons, Erbsen, Karotten und Hähnchen zugeben, [4 Min./90°C/Linkslauf/Sanftrührstufe], mit Zitronensaft abschmecken.'],
 ['Hähnchen in Brühe 15 Minuten garen, herausnehmen, würfeln.','Reis kochen.','Butter schmelzen, Mehl einrühren, mit 400 ml Brühe und Sahne aufgießen, 5 Minuten köcheln.','Pilze, Erbsen, Karotten und Hähnchen zugeben, 5 Minuten ziehen lassen, mit Zitronensaft abschmecken.'],
 k='Ohne Eigelb gekocht. Kinderportion vor dem Salzen abnehmen.')
r('putengeschn','Putengeschnetzeltes mit Champignons und Reis',25,'#c98a5a',
 [['Putenbrust',500,'g'],['Basmatireis',250,'g'],['Champignons',250,'g'],['Zwiebel',1,'Stk'],['Sahne',200,'ml'],['Gemüsebrühe',150,'ml'],['Olivenöl',15,'ml']],
 ['Reis im Topf kochen.','Zwiebel [5 Sek./Stufe 5], Öl zugeben, [2 Min./120°C/Stufe 1].','Pute in Streifen zugeben, ohne Messbecher [4 Min./120°C/Linkslauf/Sanftrührstufe].','Champignons in Scheiben, Sahne und Brühe zugeben, [8 Min./100°C/Linkslauf/Sanftrührstufe], abschmecken.'],
 ['Reis kochen.','Pute in Streifen in Öl anbraten, herausnehmen.','Zwiebel und Champignons in derselben Pfanne braten.','Sahne und Brühe zugeben, Fleisch zurück in die Pfanne, 5 Minuten köcheln, abschmecken.'])
r('paella','Hähnchen-Paella-Reis mit Erbsen',35,'#e39a2b',
 [['Basmatireis',300,'g'],['Hähnchenbrust',400,'g'],['Erbsen (TK)',150,'g'],['Paprika',2,'Stk'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Gehackte Tomaten',400,'g'],['Gemüsebrühe',600,'ml'],['Olivenöl',20,'ml']],
 None,
 ['Hähnchen würfeln, in einer großen Pfanne in Öl anbraten, herausnehmen.','Zwiebel, Knoblauch und Paprika würfeln und andünsten, 1 TL Paprikapulver und etwas Kurkuma zugeben.','Reis, Tomaten und Brühe zugeben, zugedeckt 15 Minuten garen.','Hähnchen und Erbsen zugeben, 5 Minuten fertig garen.'])
r('tofureis','Gebratener Reis mit Tofu und Gemüse',25,'#c7a04a',
 [['Basmatireis',250,'g'],['Tofu',200,'g'],['Erbsen (TK)',150,'g'],['Karotte',2,'Stk'],['Frühlingszwiebeln',1,'Bund'],['Sojasauce',30,'ml'],['Olivenöl',30,'ml']],
 None,
 ['Reis kochen und abkühlen lassen (am besten vom Vortag).','Tofu würfeln und in Öl knusprig braten, herausnehmen.','Karotten fein würfeln und mit den Erbsen 4 Minuten braten.','Reis zugeben, 5 Minuten mitbraten, Tofu, Frühlingszwiebeln und Sojasauce untermischen.'],
 k='Kinderportion vor der Sojasauce abnehmen, die ist sehr salzig.')
r('hackreis','Spitzkohl-Hack-Pfanne mit Reis',30,'#8daa4a',
 [['Rinderhack',400,'g'],['Spitzkohl',1,'Stk'],['Basmatireis',250,'g'],['Zwiebel',1,'Stk'],['Tomatenmark',30,'g'],['Gemüsebrühe',150,'ml'],['Olivenöl',15,'ml']],
 None,
 ['Reis kochen.','Hackfleisch in Öl krümelig braten, Zwiebel zugeben.','Tomatenmark kurz mitrösten, Spitzkohl in feinen Streifen zugeben, Brühe angießen, 8 Minuten schmoren.','Abschmecken und mit Reis servieren.'])
r('paprikagefuellt','Gefüllte Paprika mit Reis und Hack',55,'#c83f2c',
 [['Paprika',4,'Stk'],['Rinderhack',300,'g'],['Basmatireis',100,'g'],['Zwiebel',1,'Stk'],['Passierte Tomaten',500,'g'],['Geriebener Käse',80,'g']],
 ['Reis mit 300 g Wasser in den Mixtopf, [12 Min./100°C/Linkslauf/Stufe 1], umfüllen.','Zwiebel [5 Sek./Stufe 5], Hack zugeben, [5 Min./120°C/Linkslauf/Stufe 1]. Mit dem Reis mischen.','Paprika halbieren, füllen, in eine Form mit den passierten Tomaten setzen.','Mit Käse bestreuen, 30 Minuten bei 190°C backen.'],
 ['Reis vorkochen.','Zwiebel würfeln, mit dem Hack anbraten, mit dem Reis mischen.','Paprika halbieren, füllen, in eine Form mit den passierten Tomaten setzen.','Mit Käse bestreuen, 30 Minuten bei 190°C backen.'])
r('onepotreis','One-Pot Hähnchen-Reis mit Paprika',30,'#d26a2c',
 [['Hähnchenbrust',400,'g'],['Basmatireis',250,'g'],['Paprika',2,'Stk'],['Zucchini',1,'Stk'],['Zwiebel',1,'Stk'],['Passierte Tomaten',500,'g'],['Gemüsebrühe',400,'ml'],['Olivenöl',15,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], Öl zugeben, [2 Min./120°C/Stufe 1].','Hähnchen in Würfeln, [4 Min./120°C/Linkslauf/Sanftrührstufe].','Reis, Tomaten, Brühe, Paprika- und Zucchiniwürfel zugeben, [18 Min./100°C/Linkslauf/Sanftrührstufe], 5 Minuten ruhen lassen.'],
 ['Zwiebel und Hähnchen in einem breiten Topf anbraten.','Reis, Tomaten, Brühe und Gemüsewürfel zugeben.','Zugedeckt 18 Minuten leise köcheln, gelegentlich umrühren, kurz ruhen lassen.'])
r('kuerbisrisotto','Kürbis-Risotto',35,'#e6872a',
 [['Risottoreis',300,'g'],['Hokkaido-Kürbis',400,'g'],['Zwiebel',1,'Stk'],['Gemüsebrühe',900,'ml'],['Parmesan',50,'g'],['Butter',20,'g'],['Olivenöl',15,'ml']],
 ['Parmesan [10 Sek./Stufe 10], umfüllen. Kürbis in Stücken [4 Sek./Stufe 5], umfüllen.','Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1]. Reis zugeben, [2 Min./120°C/Linkslauf/Stufe 1].','Kürbis und Brühe zugeben, [16 Min./100°C/Linkslauf/Stufe 1].','Butter und Parmesan unterrühren, 2 Minuten ruhen lassen.'],
 ['Kürbis fein würfeln, Zwiebel hacken und in Öl andünsten.','Reis und Kürbis kurz mitdünsten, nach und nach Brühe angießen und rühren (ca. 18 Minuten).','Butter und Parmesan unterrühren.'],
 k='Parmesan sparsam, Kinderportion vor dem Salzen abnehmen.')
r('pilzrisotto','Champignon-Risotto',35,'#9b7c5a',
 [['Risottoreis',300,'g'],['Champignons',400,'g'],['Zwiebel',1,'Stk'],['Gemüsebrühe',900,'ml'],['Parmesan',50,'g'],['Butter',20,'g'],['Olivenöl',15,'ml']],
 ['Parmesan [10 Sek./Stufe 10], umfüllen.','Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1]. Reis zugeben, [2 Min./120°C/Linkslauf/Stufe 1].','Brühe zugeben, [16 Min./100°C/Linkslauf/Stufe 1].','Champignons in der Pfanne braten, mit Butter und Parmesan unterheben.'],
 ['Champignons in Scheiben braten, beiseitestellen.','Zwiebel in Öl andünsten, Reis mitdünsten, nach und nach Brühe angießen und rühren (ca. 18 Minuten).','Pilze, Butter und Parmesan unterrühren.'],
 k='Pilze klein schneiden, Kinderportion vor dem Salzen abnehmen.')
r('rotebeterisotto','Rote-Bete-Risotto',35,'#a3284a',
 [['Risottoreis',300,'g'],['Rote Bete (vorgegart)',400,'g'],['Zwiebel',1,'Stk'],['Gemüsebrühe',900,'ml'],['Frischkäse',100,'g'],['Olivenöl',15,'ml']],
 ['Rote Bete in Stücken [5 Sek./Stufe 5], umfüllen.','Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1]. Reis zugeben, [2 Min./120°C/Linkslauf/Stufe 1].','Rote Bete und Brühe zugeben, [16 Min./100°C/Linkslauf/Stufe 1].','Frischkäse unterrühren.'],
 ['Rote Bete fein würfeln.','Zwiebel in Öl andünsten, Reis mitdünsten, Rote Bete zugeben, nach und nach Brühe angießen und rühren (ca. 18 Minuten).','Frischkäse unterrühren.'])
r('milchreis','Milchreis mit Apfelmus',35,'#efd9a0',
 [['Milchreis',250,'g'],['Milch',1000,'ml'],['Zucker',30,'g'],['Äpfel',3,'Stk']],
 ['Milch, Milchreis und Zucker in den Mixtopf, [35 Min./90°C/Linkslauf/Stufe 1].','Inzwischen Äpfel klein schneiden, mit etwas Wasser 10 Minuten weich kochen und zerdrücken.','Mit Zimt servieren.'],
 ['Milch aufkochen, Milchreis und Zucker zugeben, zugedeckt bei kleiner Hitze 30 Minuten quellen lassen, öfter umrühren.','Äpfel klein schneiden, mit wenig Wasser weich kochen und zerdrücken.','Mit Zimt servieren.'],
 k='Zucker weglassen, das Apfelmus süßt genug.',sw=1)
r('lachsbowl','Lachs-Reis-Bowl mit Gurke',25,'#e47b62',
 [['Lachsfilet',2,'Stk'],['Basmatireis',250,'g'],['Gurke',1,'Stk'],['Karotte',2,'Stk'],['Mais',150,'g'],['Naturjoghurt',150,'g'],['Sojasauce',20,'ml']],
 ['500 g Wasser in den Mixtopf, Reis im Garkörbchen einhängen, Lachs auf Backpapier in den Varoma, [20 Min./Varoma/Stufe 1].','Gurke und Karotten in feine Stifte schneiden.','Reis, Lachs in Stücken und Gemüse in Schalen anrichten, mit Joghurt und etwas Sojasauce servieren.'],
 ['Reis kochen.','Lachs in einer Pfanne von jeder Seite 4 Minuten braten.','Gurke und Karotten in Stifte schneiden.','Alles in Schalen anrichten, mit Joghurt und etwas Sojasauce.'],
 k='Lachs gut auf Gräten prüfen, Kinderportion ohne Sojasauce.')
# ---------- Nudeln ----------
r('versteckgemuese','Nudeln mit versteckter Gemüse-Tomatensoße',30,'#d4502f',
 [['Nudeln',400,'g'],['Passierte Tomaten',500,'g'],['Karotte',2,'Stk'],['Zucchini',1,'Stk'],['Paprika',1,'Stk'],['Zwiebel',1,'Stk'],['Olivenöl',15,'ml'],['Parmesan',30,'g']],
 ['Zwiebel, Karotten, Zucchini und Paprika in Stücken [6 Sek./Stufe 5], Öl zugeben, [5 Min./120°C/Stufe 1].','Tomaten zugeben, [12 Min./100°C/Stufe 1], dann [30 Sek./Stufe 8] fein pürieren.','Nudeln im Topf kochen, mit Soße und Parmesan servieren.'],
 ['Gemüse fein würfeln, in Öl 5 Minuten andünsten.','Tomaten zugeben, 12 Minuten köcheln, fein pürieren.','Nudeln kochen, mit Soße und Parmesan servieren.'],
 fz=1,eo=1)
r('brokkolinudeln','Nudeln mit Brokkoli-Frischkäse-Soße',20,'#5e9a3e',
 [['Nudeln',400,'g'],['Brokkoli',500,'g'],['Frischkäse',150,'g'],['Milch',150,'ml'],['Knoblauch',1,'Zehe'],['Parmesan',30,'g']],
 ['500 g Wasser in den Mixtopf, Brokkoli in den Varoma, [12 Min./Varoma/Stufe 1]. Nudeln im Topf kochen.','Mixtopf leeren. Ein Drittel des Brokkolis, Knoblauch, Frischkäse, Milch und Parmesan [20 Sek./Stufe 8] pürieren, [3 Min./90°C/Stufe 2].','Nudeln, Soße und restlichen Brokkoli mischen.'],
 ['Nudeln kochen, Brokkoli die letzten 5 Minuten mitgaren, abgießen.','Frischkäse, Milch, gepressten Knoblauch und Parmesan in der Pfanne erwärmen.','Alles mischen, ein paar Röschen mit der Gabel zerdrücken.'])
r('lachsnudeln','Lachs-Spinat-Nudeln',25,'#e07a5f',
 [['Nudeln',400,'g'],['Lachsfilet',2,'Stk'],['Blattspinat (TK)',300,'g'],['Frischkäse',150,'g'],['Milch',150,'ml'],['Zwiebel',1,'Stk'],['Zitrone',1,'Stk']],
 ['Zwiebel [5 Sek./Stufe 5], [2 Min./120°C/Stufe 1] mit etwas Öl.','Spinat, Frischkäse und Milch zugeben, [6 Min./100°C/Linkslauf/Stufe 1].','Lachs in Würfeln zugeben, [4 Min./90°C/Linkslauf/Sanftrührstufe]. Nudeln im Topf kochen, mischen, mit Zitrone abschmecken.'],
 ['Nudeln kochen.','Zwiebel andünsten, Spinat zugeben und auftauen lassen.','Frischkäse und Milch einrühren, Lachswürfel darin 4 Minuten gar ziehen lassen.','Mit den Nudeln mischen und mit Zitrone abschmecken.'],
 k='Lachs auf Gräten prüfen, Kinderportion vor dem Salzen abnehmen.')
r('gnocchipfanne','Gnocchi-Pfanne mit Zucchini und Tomaten',20,'#c9a23a',
 [['Gnocchi',800,'g'],['Zucchini',2,'Stk'],['Tomaten',4,'Stk'],['Mozzarella',125,'g'],['Olivenöl',30,'ml'],['Knoblauch',1,'Zehe']],
 None,
 ['Gnocchi in Öl goldbraun braten, herausnehmen.','Zucchiniwürfel und Knoblauch 5 Minuten braten, Tomatenwürfel zugeben.','Gnocchi zurückgeben, Mozzarella in Stücken darauf schmelzen lassen.'],
 k='Gnocchi für das Kind halbieren, Kinderportion vor dem Salzen abnehmen.')
r('kaesespaetzle','Käsespätzle mit Röstzwiebeln',25,'#e5b84a',
 [['Spätzle (frisch)',800,'g'],['Geriebener Käse',200,'g'],['Zwiebel',3,'Stk'],['Butter',30,'g'],['Salat',1,'Stk']],
 None,
 ['Zwiebeln in Ringen in Butter langsam goldbraun braten.','Spätzle in einer Pfanne erwärmen, Käse unterheben und schmelzen lassen.','Mit Zwiebeln bestreuen, Salat dazu.'],
 k='Das Ei steckt in den Spätzle und ist durchgegart. Käse ist salzig, die Kinderportion mit weniger Käse.',eb=1)
r('kaesemakkaroni','Käse-Makkaroni mit Erbsen',25,'#f0c24a',
 [['Nudeln',400,'g'],['Erbsen (TK)',200,'g'],['Milch',500,'ml'],['Geriebener Käse',150,'g'],['Mehl',30,'g'],['Butter',30,'g']],
 ['Butter, Mehl und Milch in den Mixtopf, [7 Min./90°C/Stufe 3].','Käse zugeben, [1 Min./Stufe 3] schmelzen lassen.','Nudeln im Topf kochen, Erbsen 3 Minuten mitkochen, abgießen, mit der Soße mischen.'],
 ['Butter schmelzen, Mehl einrühren, Milch nach und nach zugeben, 5 Minuten köcheln.','Käse einrühren.','Nudeln kochen, Erbsen 3 Minuten mitkochen, mit der Soße mischen.'])
r('lasagne','Lasagne mit Hack',75,'#c1442d',
 [['Lasagneplatten',250,'g'],['Rinderhack',500,'g'],['Passierte Tomaten',700,'g'],['Karotte',1,'Stk'],['Zwiebel',1,'Stk'],['Milch',600,'ml'],['Mehl',40,'g'],['Butter',40,'g'],['Geriebener Käse',150,'g']],
 ['Zwiebel und Karotte [5 Sek./Stufe 5], Hack zugeben, [6 Min./120°C/Linkslauf/Stufe 1]. Tomaten zugeben, [15 Min./100°C/Linkslauf/Stufe 1], umfüllen.','Butter, Mehl, Milch und Muskat [8 Min./90°C/Stufe 3] zu Béchamel kochen.','Soße, Platten und Béchamel in eine Form schichten, mit Käse abschließen.','40 Minuten bei 180°C backen.'],
 ['Zwiebel und Karotte fein würfeln, mit dem Hack braten, Tomaten zugeben, 15 Minuten köcheln.','Butter schmelzen, Mehl einrühren, Milch zugeben, 5 Minuten zu Béchamel köcheln.','Soße, Platten und Béchamel schichten, mit Käse abschließen.','40 Minuten bei 180°C backen.'],
 fz=1,p=6)
r('gemueselasagne','Gemüse-Lasagne mit Ricotta',75,'#7f9e3c',
 [['Lasagneplatten',250,'g'],['Zucchini',2,'Stk'],['Karotte',2,'Stk'],['Blattspinat (TK)',300,'g'],['Passierte Tomaten',700,'g'],['Ricotta',250,'g'],['Mozzarella',125,'g'],['Olivenöl',15,'ml']],
 ['Karotten und Zucchini in Stücken [5 Sek./Stufe 5], Öl, [5 Min./120°C/Stufe 1]. Tomaten zugeben, [10 Min./100°C/Stufe 1].','Spinat auftauen lassen, ausdrücken und mit Ricotta mischen.','Tomatensoße, Platten und Ricotta-Spinat schichten, mit Mozzarella abschließen.','40 Minuten bei 180°C backen.'],
 ['Karotten und Zucchini fein würfeln, in Öl andünsten, Tomaten zugeben, 10 Minuten köcheln.','Spinat auftauen, ausdrücken, mit Ricotta mischen.','Schichten wie bei Lasagne, mit Mozzarella abschließen.','40 Minuten bei 180°C backen.'],
 fz=1,p=6)
r('garnelennudeln','Garnelen-Zucchini-Nudeln',20,'#e8866a',
 [['Spaghetti',400,'g'],['Garnelen (TK)',250,'g'],['Zucchini',2,'Stk'],['Tomaten',4,'Stk'],['Knoblauch',2,'Zehe'],['Olivenöl',30,'ml'],['Zitrone',1,'Stk']],
 None,
 ['Spaghetti kochen.','Garnelen auftauen, trocken tupfen, in Öl mit Knoblauch 3 Minuten braten.','Zucchini- und Tomatenwürfel zugeben, 4 Minuten braten.','Mit den Nudeln mischen, mit Zitrone abschmecken.'],
 k='Garnelen gut durchgaren und klein schneiden, Kinderportion vor dem Salzen abnehmen.')
# ---------- Fisch ----------
r('seelachsofen','Seelachs aus dem Ofen mit Kartoffeln und Karotten',40,'#e2a77a',
 [['Seelachsfilet (TK)',600,'g'],['Kartoffeln',800,'g'],['Karotte',4,'Stk'],['Olivenöl',30,'ml'],['Zitrone',1,'Stk'],['Crème fraîche',150,'g']],
 ['500 g Wasser in den Mixtopf, Kartoffeln im Garkörbchen, Karotten und Fisch (aufgetaut, mit Zitrone) im Varoma, [25 Min./Varoma/Stufe 1].','Crème fraîche mit Zitronenabrieb verrühren und dazu servieren.'],
 ['Kartoffeln und Karotten in Spalten schneiden, mit Öl auf ein Blech, 20 Minuten bei 200°C backen.','Fisch (aufgetaut) dazulegen, mit Zitrone beträufeln, 15 Minuten weiterbacken.','Crème fraîche mit Zitronenabrieb dazu reichen.'],
 k='Fisch auf Gräten prüfen, Kinderportion ungesalzen.')
r('fischcurry','Mildes Fisch-Kokos-Curry mit Reis',30,'#e6a83a',
 [['Seelachsfilet (TK)',500,'g'],['Basmatireis',250,'g'],['Kokosmilch',400,'ml'],['Paprika',1,'Stk'],['Erbsen (TK)',150,'g'],['Zwiebel',1,'Stk'],['Ingwer',10,'g'],['Olivenöl',15,'ml']],
 ['Zwiebel und Ingwer [5 Sek./Stufe 5], Öl, [3 Min./120°C/Stufe 1], 1 TL Curry zugeben.','Kokosmilch, Paprikawürfel und Erbsen zugeben, [6 Min./100°C/Linkslauf/Sanftrührstufe].','Fisch in Würfeln zugeben, [6 Min./90°C/Linkslauf/Sanftrührstufe]. Mit Reis servieren.'],
 ['Reis kochen.','Zwiebel und Ingwer andünsten, Curry mitrösten.','Kokosmilch, Paprika und Erbsen zugeben, 6 Minuten köcheln.','Fischwürfel darin 6 Minuten gar ziehen lassen.'],
 k='Mild würzen, Fisch auf Gräten prüfen, Kinderportion vor dem Salzen abnehmen.')
r('lachsofengemuese','Lachs mit Ofen-Süßkartoffeln',35,'#e6784a',
 [['Lachsfilet',4,'Stk'],['Süßkartoffel',800,'g'],['Brokkoli',400,'g'],['Olivenöl',30,'ml'],['Naturjoghurt',150,'g'],['Zitrone',1,'Stk']],
 None,
 ['Süßkartoffeln in Spalten schneiden, mit Öl auf ein Blech, 15 Minuten bei 200°C backen.','Lachs und Brokkoliröschen dazulegen, 15 Minuten weiterbacken.','Joghurt mit Zitronensaft verrühren und dazu servieren.'],
 k='Lachs auf Gräten prüfen, Kinderportion ungesalzen.')
r('fischfrikadellen','Lachs-Kartoffel-Taler',35,'#e59a6a',
 [['Lachsfilet',2,'Stk'],['Kartoffeln',600,'g'],['Haferflocken',40,'g'],['Frühlingszwiebeln',1,'Bund'],['Olivenöl',30,'ml'],['Naturjoghurt',150,'g'],['Gurke',1,'Stk']],
 ['500 g Wasser in den Mixtopf, Kartoffeln im Garkörbchen, Lachs im Varoma, [25 Min./Varoma/Stufe 1].','Kartoffeln zerstampfen, mit Lachs, Haferflocken und Frühlingszwiebeln mischen, Taler formen.','In Öl von jeder Seite 3 Minuten braten. Mit Gurken-Joghurt servieren.'],
 ['Kartoffeln kochen und zerstampfen, Lachs dämpfen oder braten und zerzupfen.','Mit Haferflocken und Frühlingszwiebeln mischen, Taler formen (ohne Ei, die Kartoffel bindet).','In Öl von jeder Seite 3 Minuten braten, mit Gurken-Joghurt servieren.'],
 k='Ohne Ei gebunden, Kinderportion ungesalzen. Gut zum Mitnehmen.')
# ---------- Fleisch ----------
r('chiliconcarne','Chili con Carne mit Reis',40,'#a63a28',
 [['Rinderhack',400,'g'],['Kidneybohnen',400,'g'],['Mais',150,'g'],['Paprika',1,'Stk'],['Zwiebel',1,'Stk'],['Passierte Tomaten',500,'g'],['Tomatenmark',30,'g'],['Basmatireis',250,'g'],['Olivenöl',15,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1]. Hack zugeben, [5 Min./120°C/Linkslauf/Stufe 1].','Tomatenmark, Tomaten, Paprikawürfel, 1 TL Kreuzkümmel und Paprikapulver zugeben, [15 Min./100°C/Linkslauf/Sanftrührstufe].','Bohnen und Mais zugeben, [5 Min./100°C/Linkslauf/Sanftrührstufe]. Mit Reis servieren.'],
 ['Reis kochen.','Zwiebel und Hack anbraten, Tomatenmark und Gewürze kurz mitrösten.','Tomaten und Paprika zugeben, 15 Minuten köcheln.','Bohnen und Mais zugeben, 5 Minuten weiterköcheln.'],
 k='Ohne Chili kochen und erst am Tisch nachschärfen. Kinderportion vor dem Salzen abnehmen.',eo=1,fz=1,p=6)
r('gulasch','Rindergulasch mit Nudeln',100,'#8a3424',
 [['Rindergulasch',800,'g'],['Zwiebel',3,'Stk'],['Paprika',1,'Stk'],['Tomatenmark',30,'g'],['Gemüsebrühe',500,'ml'],['Olivenöl',20,'ml'],['Nudeln',400,'g']],
 ['Zwiebeln [5 Sek./Stufe 5], Öl, [5 Min./120°C/Stufe 1].','Fleisch, Tomatenmark und 1 EL Paprika edelsüß zugeben, ohne Messbecher [5 Min./120°C/Linkslauf/Sanftrührstufe].','Brühe und Paprikawürfel zugeben, Garkörbchen auf den Deckel, [80 Min./98°C/Linkslauf/Sanftrührstufe].','Nudeln im Topf kochen und dazu servieren.'],
 ['Fleisch portionsweise scharf anbraten, Zwiebeln zugeben und mitbraten.','Tomatenmark und Paprikapulver kurz mitrösten, mit Brühe ablöschen.','Zugedeckt 80 Minuten schmoren, Paprika die letzten 20 Minuten mitgaren.','Mit Nudeln servieren.'],
 k='Fleisch für das Kind sehr klein schneiden, Kinderportion vor dem Salzen abnehmen.',eo=1,fz=1,p=6)
r('hackbaellchen','Hackbällchen in Tomatensoße mit Reis',40,'#c4492f',
 [['Rinderhack',500,'g'],['Haferflocken',40,'g'],['Zwiebel',1,'Stk'],['Passierte Tomaten',700,'g'],['Basmatireis',250,'g'],['Olivenöl',15,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], umfüllen. Hack mit Haferflocken, der Hälfte der Zwiebel und 3 EL Wasser verkneten, kleine Bällchen formen.','Restliche Zwiebel mit Öl [2 Min./120°C/Stufe 1], Tomaten zugeben. Bällchen in den Varoma, aufsetzen, [20 Min./Varoma/Stufe 1].','Bällchen in die Soße geben. Mit Reis servieren.'],
 ['Hack, Haferflocken, halbe gehackte Zwiebel und 3 EL Wasser verkneten, kleine Bällchen formen.','Bällchen in Öl rundum anbraten.','Restliche Zwiebel und Tomaten zugeben, 15 Minuten köcheln.','Mit Reis servieren.'],
 k='Ohne Ei, die Haferflocken binden. Kinderportion vor dem Salzen abnehmen.',fz=1)
r('hirtenauflauf','Hack-Kartoffelpüree-Auflauf',60,'#b9773f',
 [['Rinderhack',500,'g'],['Kartoffeln',1000,'g'],['Karotte',2,'Stk'],['Erbsen (TK)',150,'g'],['Zwiebel',1,'Stk'],['Tomatenmark',30,'g'],['Gemüsebrühe',200,'ml'],['Milch',200,'ml'],['Butter',30,'g']],
 ['Kartoffeln mit Wasser in den Mixtopf, [22 Min./100°C/Stufe 1], abgießen, mit Butter und warmer Milch [20 Sek./Stufe 3] zu Püree, umfüllen.','Zwiebel und Karotten [5 Sek./Stufe 5], Hack zugeben, [6 Min./120°C/Linkslauf/Stufe 1].','Tomatenmark, Brühe und Erbsen zugeben, [8 Min./100°C/Linkslauf/Stufe 1].','In eine Form geben, Püree darauf, 20 Minuten bei 200°C überbacken.'],
 ['Kartoffeln kochen und mit Butter und Milch zu Püree stampfen.','Zwiebel und Karotten würfeln, mit dem Hack anbraten, Tomatenmark, Brühe und Erbsen zugeben, 8 Minuten köcheln.','In eine Form geben, Püree darauf verteilen.','20 Minuten bei 200°C überbacken.'],
 fz=1,p=6)
r('ofenhaehnchen','Ofen-Hähnchen mit Kartoffeln und Karotten',50,'#d6893a',
 [['Hähnchenbrust',600,'g'],['Kartoffeln',1000,'g'],['Karotte',4,'Stk'],['Zwiebel',2,'Stk'],['Olivenöl',40,'ml'],['Naturjoghurt',150,'g']],
 None,
 ['Kartoffeln, Karotten und Zwiebeln in Spalten schneiden, mit Öl, Paprikapulver und Rosmarin mischen, 25 Minuten bei 200°C backen.','Hähnchen in großen Stücken dazulegen, 20 Minuten weiterbacken.','Mit Joghurt servieren.'],
 k='Kinderportion vor dem Salzen abnehmen, Hähnchen klein schneiden.')
r('wraps','Hähnchen-Wraps mit Gemüse',20,'#e2a14a',
 [['Weizentortillas',8,'Stk'],['Hähnchenbrust',400,'g'],['Paprika',1,'Stk'],['Mais',150,'g'],['Gurke',1,'Stk'],['Naturjoghurt',150,'g'],['Salat',1,'Stk'],['Olivenöl',15,'ml']],
 None,
 ['Hähnchen in Streifen in Öl braten, mit Paprikapulver würzen.','Paprika und Gurke in Streifen schneiden, Salat zupfen.','Tortillas kurz erwärmen, mit Joghurt bestreichen, füllen und einrollen.'],
 k='Für das Kind als Fingerfood auseinandernehmen, Hähnchen ungesalzen.')
r('couscoushaehnchen','Hähnchen-Couscous-Pfanne',25,'#d9a64a',
 [['Hähnchenbrust',400,'g'],['Couscous',250,'g'],['Zucchini',1,'Stk'],['Paprika',1,'Stk'],['Zwiebel',1,'Stk'],['Gemüsebrühe',300,'ml'],['Olivenöl',20,'ml'],['Naturjoghurt',150,'g']],
 None,
 ['Hähnchen würfeln und in Öl anbraten, Zwiebel, Zucchini und Paprika zugeben, 5 Minuten braten.','Brühe angießen, aufkochen, Couscous einrühren.','Vom Herd nehmen, 5 Minuten quellen lassen, auflockern und mit Joghurt servieren.'])
# ---------- Gemüse, Kartoffeln, Ofen ----------
r('bulgurfeta','Bulgur-Pfanne mit Paprika und Feta',25,'#c58e3a',
 [['Bulgur',250,'g'],['Paprika',2,'Stk'],['Zucchini',1,'Stk'],['Zwiebel',1,'Stk'],['Tomatenmark',30,'g'],['Gemüsebrühe',500,'ml'],['Feta',150,'g'],['Olivenöl',20,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1], Tomatenmark zugeben, [1 Min./120°C/Stufe 1].','Bulgur, Brühe, Paprika- und Zucchiniwürfel zugeben, [12 Min./100°C/Linkslauf/Sanftrührstufe], 5 Minuten quellen lassen.','Mit zerbröseltem Feta servieren.'],
 ['Zwiebel andünsten, Tomatenmark kurz mitrösten.','Gemüsewürfel, Bulgur und Brühe zugeben, zugedeckt 12 Minuten garen, 5 Minuten quellen lassen.','Mit zerbröseltem Feta servieren.'],
 k='Feta sparsam, er ist salzig. Kinderportion vor dem Salzen abnehmen.')
r('suesskartoffelofen','Ofen-Süßkartoffel mit Kichererbsen und Joghurt',40,'#e17a3a',
 [['Süßkartoffel',1000,'g'],['Kichererbsen',400,'g'],['Paprika',1,'Stk'],['Olivenöl',30,'ml'],['Naturjoghurt',250,'g'],['Zitrone',1,'Stk']],
 None,
 ['Süßkartoffeln in Spalten, Paprika in Streifen schneiden, mit abgetropften Kichererbsen, Öl und Paprikapulver mischen.','Auf einem Blech 30 Minuten bei 200°C backen.','Joghurt mit Zitronensaft verrühren und dazu servieren.'])
r('blumenkohlcurry','Blumenkohl-Kartoffel-Curry',35,'#e0b84a',
 [['Blumenkohl',1,'Stk'],['Kartoffeln',500,'g'],['Erbsen (TK)',150,'g'],['Kokosmilch',400,'ml'],['Zwiebel',1,'Stk'],['Ingwer',10,'g'],['Gehackte Tomaten',400,'g'],['Olivenöl',15,'ml'],['Basmatireis',200,'g']],
 ['Zwiebel und Ingwer [5 Sek./Stufe 5], Öl, [3 Min./120°C/Stufe 1], 1 TL Curry und Kurkuma zugeben.','Kartoffelwürfel, Blumenkohlröschen, Tomaten und Kokosmilch zugeben, [20 Min./100°C/Linkslauf/Sanftrührstufe].','Erbsen zugeben, [3 Min./100°C/Linkslauf/Sanftrührstufe]. Mit Reis servieren.'],
 ['Reis kochen.','Zwiebel und Ingwer andünsten, Gewürze kurz mitrösten.','Kartoffeln, Blumenkohl, Tomaten und Kokosmilch zugeben, 20 Minuten köcheln.','Erbsen zugeben, 3 Minuten fertig garen.'],
 k='Mild würzen, Kinderportion vor dem Salzen abnehmen.',eo=1)
r('saagaloo','Spinat-Kartoffel-Curry',30,'#4f7f3a',
 [['Kartoffeln',800,'g'],['Blattspinat (TK)',450,'g'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Ingwer',10,'g'],['Gehackte Tomaten',400,'g'],['Naturjoghurt',150,'g'],['Olivenöl',20,'ml']],
 ['Zwiebel, Knoblauch und Ingwer [5 Sek./Stufe 5], Öl, [3 Min./120°C/Stufe 1], 1 TL Garam Masala zugeben.','Kartoffelwürfel und Tomaten zugeben, [18 Min./100°C/Linkslauf/Sanftrührstufe].','Spinat zugeben, [5 Min./100°C/Linkslauf/Sanftrührstufe]. Mit Joghurt servieren.'],
 ['Zwiebel, Knoblauch und Ingwer andünsten, Gewürz kurz mitrösten.','Kartoffelwürfel und Tomaten zugeben, zugedeckt 18 Minuten garen.','Spinat zugeben, 5 Minuten weitergaren, mit Joghurt servieren.'],
 k='Mild würzen, Kinderportion vor dem Salzen abnehmen.')
r('gratin','Kartoffelgratin mit Brokkoli',60,'#e6c36a',
 [['Kartoffeln',1000,'g'],['Brokkoli',400,'g'],['Sahne',200,'ml'],['Milch',200,'ml'],['Knoblauch',1,'Zehe'],['Geriebener Käse',100,'g']],
 ['Kartoffeln geschält in Stücken in den Mixtopf, [3 Sek./Stufe 4] in Scheiben – oder von Hand hobeln.','Sahne, Milch, Knoblauch und Muskat [4 Min./90°C/Stufe 2] erwärmen.','Kartoffeln und Brokkoliröschen in eine Form, Sahnemilch darüber, mit Käse bestreuen.','45 Minuten bei 190°C backen.'],
 ['Kartoffeln in dünne Scheiben hobeln, mit Brokkoli in eine Form schichten.','Sahne, Milch, Knoblauch und Muskat erwärmen und darübergießen.','Mit Käse bestreuen, 45 Minuten bei 190°C backen.'])
r('ofenkartoffelquark','Ofenkartoffeln mit Kräuterquark',40,'#a9b55a',
 [['Kartoffeln',1200,'g'],['Magerquark',500,'g'],['Naturjoghurt',150,'g'],['Gurke',1,'Stk'],['Frühlingszwiebeln',1,'Bund'],['Olivenöl',30,'ml']],
 None,
 ['Kartoffeln halbieren, mit Öl auf ein Blech, 35 Minuten bei 200°C backen.','Quark, Joghurt, fein geschnittene Frühlingszwiebeln und Kräuter verrühren.','Gurke in Sticks schneiden und alles zusammen servieren.'],
 k='Quark ungesalzen lassen, Kinderportion vor dem Salzen abnehmen.')
r('kohlrabirahm','Kohlrabi-Rahmgemüse mit Kartoffeln',30,'#b3c76a',
 [['Kohlrabi',2,'Stk'],['Karotte',2,'Stk'],['Kartoffeln',800,'g'],['Sahne',100,'ml'],['Gemüsebrühe',200,'ml'],['Butter',20,'g'],['Mehl',15,'g']],
 ['500 g Wasser in den Mixtopf, Kartoffeln im Garkörbchen, Kohlrabi- und Karottenstifte im Varoma, [25 Min./Varoma/Stufe 1].','Mixtopf leeren, Butter, Mehl, Brühe und Sahne [5 Min./90°C/Stufe 3].','Gemüse mit der Soße mischen, mit Muskat abschmecken.'],
 ['Kartoffeln kochen.','Kohlrabi und Karotten in Stifte schneiden, in Butter andünsten, Mehl darüberstäuben.','Brühe und Sahne zugeben, 10 Minuten köcheln, mit Muskat abschmecken.'])
r('rosenkohlpfanne','Rosenkohl-Kartoffel-Pfanne',35,'#5f8f3a',
 [['Rosenkohl',500,'g'],['Kartoffeln',800,'g'],['Zwiebel',1,'Stk'],['Crème fraîche',150,'g'],['Olivenöl',30,'ml']],
 None,
 ['Kartoffeln würfeln, 10 Minuten in Salzwasser vorkochen, abgießen.','Rosenkohl halbieren, 6 Minuten mitkochen oder dämpfen.','Kartoffeln und Rosenkohl in Öl goldbraun braten, Zwiebel zugeben.','Mit Crème fraîche servieren.'],
 k='Rosenkohl für das Kind gut weich garen und vierteln.')
r('gemuesemuffins','Herzhafte Gemüse-Muffins',40,'#d1a24a',
 [['Mehl',250,'g'],['Backpulver',1,'Päckchen'],['Eier',2,'Stk'],['Milch',200,'ml'],['Olivenöl',60,'ml'],['Zucchini',1,'Stk'],['Karotte',1,'Stk'],['Geriebener Käse',100,'g']],
 ['Zucchini und Karotte in Stücken [4 Sek./Stufe 5].','Mehl, Backpulver, Eier, Milch, Öl und Käse zugeben, [20 Sek./Linkslauf/Stufe 4].','In 12 Muffinförmchen füllen, 25 Minuten bei 180°C backen.'],
 ['Zucchini und Karotte fein raspeln.','Mit Mehl, Backpulver, Eiern, Milch, Öl und Käse verrühren.','In 12 Förmchen füllen, 25 Minuten bei 180°C backen.'],
 k='Ei ist 25 Minuten durchgebacken. Gut für unterwegs.',eb=1,fx=1,p=12)
r('tortillapizza','Blitz-Pizza auf Tortilla',20,'#d84a32',
 [['Weizentortillas',4,'Stk'],['Passierte Tomaten',200,'g'],['Mozzarella',250,'g'],['Paprika',1,'Stk'],['Mais',150,'g'],['Champignons',150,'g']],
 None,
 ['Tortillas auf Backbleche legen, dünn mit Tomaten bestreichen, mit Oregano würzen.','Mit Paprika, Mais, Pilzen und Mozzarella belegen.','8 bis 10 Minuten bei 220°C backen.'])
r('quesadillas','Bohnen-Quesadillas',20,'#b8582f',
 [['Weizentortillas',8,'Stk'],['Kidneybohnen',400,'g'],['Mais',150,'g'],['Geriebener Käse',150,'g'],['Paprika',1,'Stk'],['Naturjoghurt',150,'g']],
 None,
 ['Bohnen grob zerdrücken, mit Mais und gewürfelter Paprika mischen.','Auf 4 Tortillas verteilen, Käse darüber, mit den übrigen Tortillas abdecken.','In einer Pfanne ohne Fett von jeder Seite 3 Minuten braten, in Stücke schneiden, mit Joghurt servieren.'])
r('griessbrei','Grießbrei mit Beeren',15,'#ecd7a6',
 [['Weichweizengrieß',100,'g'],['Milch',800,'ml'],['Zucker',20,'g'],['Beeren (TK)',300,'g']],
 ['Milch, Grieß und Zucker in den Mixtopf, [8 Min./90°C/Stufe 3].','Beeren in einem kleinen Topf auftauen und kurz aufkochen.','Grießbrei mit Beeren servieren.'],
 ['Milch aufkochen, Grieß einrühren, unter Rühren 5 Minuten quellen lassen, Zucker zugeben.','Beeren kurz erhitzen.','Zusammen servieren.'],
 k='Zucker weglassen, die Beeren süßen.',sw=1)
# ---------- 09.12. nachmittags: 20 weitere (Hähnchenbrust / Rinderhack), keine Suppen ----------
r('haehnchenbrokkolireis','Hähnchen-Brokkoli-Reispfanne',25,'#6f9a3e',
 [['Hähnchenbrust',400,'g'],['Basmatireis',250,'g'],['Brokkoli',400,'g'],['Karotte',1,'Stk'],['Frühlingszwiebeln',1,'Bund'],['Sojasauce',20,'ml'],['Olivenöl',20,'ml']],
 ['500 g Wasser in den Mixtopf, Reis im Garkörbchen einhängen, Brokkoliröschen und Karottenscheiben in den Varoma, [20 Min./Varoma/Stufe 1].','Hähnchen in Streifen in einer Pfanne in Öl goldbraun braten.','Reis und Gemüse zugeben, mit Frühlingszwiebeln und etwas Sojasauce mischen.'],
 ['Reis kochen.','Hähnchenstreifen in Öl braten, Brokkoli und Karotte zugeben, mit etwas Wasser 5 Minuten zugedeckt garen.','Reis untermischen, mit Frühlingszwiebeln und Sojasauce abschmecken.'],
 k='Kinderportion vor der Sojasauce abnehmen, Brokkoli weich garen.')
r('haehnchenparika','Paprika-Rahm-Hähnchen mit Nudeln',30,'#d0502f',
 [['Hähnchenbrust',500,'g'],['Nudeln',400,'g'],['Paprika',2,'Stk'],['Zwiebel',1,'Stk'],['Sahne',200,'ml'],['Tomatenmark',20,'g'],['Gemüsebrühe',150,'ml'],['Olivenöl',15,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1]. Tomatenmark und 1 TL Paprika edelsüß zugeben, [1 Min./120°C/Stufe 1].','Hähnchen in Würfeln und Paprikastreifen zugeben, [5 Min./120°C/Linkslauf/Sanftrührstufe].','Sahne und Brühe zugeben, [8 Min./100°C/Linkslauf/Sanftrührstufe]. Nudeln im Topf kochen.'],
 ['Nudeln kochen.','Hähnchenwürfel in Öl anbraten, Zwiebel und Paprika zugeben.','Tomatenmark und Paprikapulver kurz mitrösten, Sahne und Brühe angießen, 8 Minuten köcheln.'])
r('haehnchenspinatcreme','Hähnchen in Spinat-Frischkäse-Soße mit Reis',25,'#4f8a4a',
 [['Hähnchenbrust',500,'g'],['Basmatireis',250,'g'],['Blattspinat (TK)',300,'g'],['Frischkäse',150,'g'],['Milch',150,'ml'],['Knoblauch',1,'Zehe'],['Olivenöl',15,'ml']],
 None,
 ['Reis kochen.','Hähnchen in Stücken in Öl rundum anbraten, Knoblauch kurz mitbraten.','Spinat zugeben und zusammenfallen lassen, Frischkäse und Milch einrühren, 6 Minuten köcheln.','Mit Muskat abschmecken und mit Reis servieren.'])
r('haehnchenkartoffelblech','Hähnchen-Zucchini-Kartoffeln vom Blech',45,'#d79a3a',
 [['Hähnchenbrust',500,'g'],['Kartoffeln',900,'g'],['Zucchini',2,'Stk'],['Paprika',1,'Stk'],['Olivenöl',40,'ml'],['Naturjoghurt',150,'g'],['Knoblauch',1,'Zehe']],
 None,
 ['Kartoffeln in Spalten mit Öl und Paprikapulver mischen, 20 Minuten bei 200°C backen.','Hähnchenwürfel, Zucchini und Paprika in Stücken dazugeben, 20 Minuten weiterbacken.','Joghurt mit gepresstem Knoblauch verrühren und dazu servieren.'],
 k='Kinderportion vor dem Salzen abnehmen, Knoblauch-Joghurt für das Kind ohne Knoblauch.')
r('haehnchengyros','Hähnchen-Gyros-Pfanne mit Reis und Tzatziki',30,'#c9873a',
 [['Hähnchenbrust',500,'g'],['Basmatireis',250,'g'],['Zwiebel',2,'Stk'],['Paprika',1,'Stk'],['Naturjoghurt',300,'g'],['Gurke',1,'Stk'],['Knoblauch',1,'Zehe'],['Olivenöl',20,'ml']],
 ['Gurke [3 Sek./Stufe 5], ausdrücken, mit Joghurt und Knoblauch verrühren, kaltstellen.','500 g Wasser in den Mixtopf, Reis im Garkörbchen, [20 Min./100°C/Stufe 1].','Hähnchen in dünnen Streifen mit Zwiebeln, Paprika und Gyros-Gewürz in der Pfanne kräftig braten.'],
 ['Gurke raspeln, ausdrücken, mit Joghurt und Knoblauch verrühren.','Reis kochen.','Hähnchenstreifen mit Zwiebelringen und Paprika in Öl kräftig braten, mit Oregano, Paprika und etwas Kreuzkümmel würzen.','Mit Reis und Tzatziki servieren.'],
 k='Selbst würzen statt fertiger Gyros-Mischung (die ist salzig).')
r('haehnchennuggets','Knusprige Hähnchen-Nuggets ohne Ei mit Ofengemüse',40,'#e0b04a',
 [['Hähnchenbrust',500,'g'],['Naturjoghurt',150,'g'],['Cornflakes (ungezuckert)',100,'g'],['Kartoffeln',800,'g'],['Karotte',3,'Stk'],['Olivenöl',30,'ml']],
 ['Cornflakes [5 Sek./Stufe 5] grob zerbröseln, umfüllen.','Hähnchen in Stücke schneiden, erst in Joghurt, dann in Bröseln wenden.','Mit Kartoffel- und Karottenspalten und Öl auf ein Blech, 25 Minuten bei 200°C backen.'],
 ['Cornflakes im Gefrierbeutel zerbröseln.','Hähnchenstücke in Joghurt und dann in den Bröseln wenden.','Mit Kartoffel- und Karottenspalten und Öl 25 Minuten bei 200°C backen.'],
 k='Ohne Ei paniert, der Joghurt hält die Brösel. Gut als Fingerfood.')
r('haehnchenpestonudeln','Hähnchen-Nudeln mit Tomaten-Mozzarella',25,'#c8483a',
 [['Hähnchenbrust',400,'g'],['Nudeln',400,'g'],['Tomaten',4,'Stk'],['Mozzarella',125,'g'],['Zucchini',1,'Stk'],['Olivenöl',20,'ml'],['Knoblauch',1,'Zehe']],
 None,
 ['Nudeln kochen.','Hähnchen in Streifen in Öl braten, Zucchiniwürfel und Knoblauch zugeben.','Tomatenwürfel kurz mitbraten, Nudeln untermischen, Mozzarella in Stücken darauf schmelzen lassen, mit Basilikum servieren.'])
r('haehnchenerdnuss','Mildes Hähnchen-Erdnuss-Curry mit Reis',30,'#b97a3a',
 [['Hähnchenbrust',500,'g'],['Basmatireis',250,'g'],['Erdnussmus',60,'g'],['Kokosmilch',400,'ml'],['Karotte',2,'Stk'],['Brokkoli',300,'g'],['Ingwer',10,'g'],['Olivenöl',15,'ml']],
 ['Ingwer [3 Sek./Stufe 7], Öl, [2 Min./120°C/Stufe 1].','Kokosmilch, Erdnussmus und Karottenscheiben zugeben, [6 Min./100°C/Stufe 1].','Hähnchen in Würfeln und Brokkoliröschen zugeben, [10 Min./95°C/Linkslauf/Sanftrührstufe]. Mit Reis servieren.'],
 ['Reis kochen.','Ingwer in Öl andünsten, Kokosmilch und Erdnussmus einrühren.','Karotten, Hähnchenwürfel und Brokkoli zugeben, 10 Minuten leise köcheln.'],
 k='Nur cremiges Erdnussmus, keine ganzen Nüsse. Erdnuss nur geben, wenn das Kind sie schon verträgt.')
r('haehnchensuesskartoffel','Hähnchen mit Süßkartoffelpüree und Erbsen',35,'#e2873a',
 [['Hähnchenbrust',500,'g'],['Süßkartoffel',800,'g'],['Erbsen (TK)',300,'g'],['Butter',30,'g'],['Milch',100,'ml'],['Olivenöl',15,'ml']],
 ['Süßkartoffel in Stücken mit Wasser in den Mixtopf, Hähnchen im Ganzen und Erbsen in den Varoma, [25 Min./Varoma/Stufe 1].','Wasser abgießen, Butter und Milch zugeben, [20 Sek./Stufe 4] pürieren.','Hähnchen in Scheiben schneiden und in der Pfanne kurz anbräunen.'],
 ['Süßkartoffeln würfeln, 15 Minuten kochen, mit Butter und Milch zerstampfen.','Hähnchen in Öl von beiden Seiten je 6 Minuten braten, in Scheiben schneiden.','Erbsen 4 Minuten kochen und alles zusammen servieren.'])
r('haehnchenbulgur','Orientalische Hähnchen-Bulgur-Pfanne',30,'#c99440',
 [['Hähnchenbrust',400,'g'],['Bulgur',250,'g'],['Karotte',2,'Stk'],['Zucchini',1,'Stk'],['Zwiebel',1,'Stk'],['Gemüsebrühe',500,'ml'],['Naturjoghurt',150,'g'],['Olivenöl',20,'ml']],
 None,
 ['Hähnchenwürfel in Öl anbraten, Zwiebel und Karottenwürfel zugeben, mit ½ TL Kreuzkümmel und Zimt würzen.','Bulgur und Brühe zugeben, zugedeckt 10 Minuten garen.','Zucchiniwürfel zugeben, 5 Minuten fertig garen und quellen lassen, mit Joghurt servieren.'])
# --- Rinderhack ---
r('hackfrikadellen','Frikadellen ohne Ei mit Kartoffelpüree und Möhren',40,'#b56a3a',
 [['Rinderhack',500,'g'],['Haferflocken',40,'g'],['Zwiebel',1,'Stk'],['Kartoffeln',900,'g'],['Karotte',4,'Stk'],['Milch',200,'ml'],['Butter',30,'g'],['Olivenöl',20,'ml']],
 ['Kartoffeln mit Wasser in den Mixtopf, Karottenscheiben in den Varoma, [25 Min./Varoma/Stufe 1]. Abgießen, mit Butter und warmer Milch [20 Sek./Stufe 3] pürieren.','Inzwischen Hack mit Haferflocken, fein gehackter Zwiebel und 3 EL Wasser verkneten, kleine Frikadellen formen.','In Öl von jeder Seite 4 bis 5 Minuten braten.'],
 ['Kartoffeln kochen und mit Butter und Milch zu Püree stampfen, Karotten in Scheiben garen.','Hack, Haferflocken, gehackte Zwiebel und 3 EL Wasser verkneten, kleine Frikadellen formen.','In Öl von jeder Seite 4 bis 5 Minuten braten.'],
 k='Ohne Ei, die Haferflocken binden. Kinderportion vor dem Salzen abnehmen.',fz=1)
r('hackzucchininudeln','Nudeln mit Hack-Zucchini-Soße',30,'#a94a30',
 [['Rinderhack',400,'g'],['Nudeln',400,'g'],['Zucchini',2,'Stk'],['Zwiebel',1,'Stk'],['Gehackte Tomaten',400,'g'],['Frischkäse',100,'g'],['Olivenöl',15,'ml']],
 ['Zwiebel [5 Sek./Stufe 5], Öl, [2 Min./120°C/Stufe 1]. Hack zugeben, [5 Min./120°C/Linkslauf/Stufe 1].','Zucchiniwürfel und Tomaten zugeben, [12 Min./100°C/Linkslauf/Stufe 1].','Frischkäse unterrühren. Nudeln im Topf kochen und mischen.'],
 ['Nudeln kochen.','Hack mit Zwiebel krümelig braten.','Zucchiniwürfel und Tomaten zugeben, 12 Minuten köcheln, Frischkäse unterrühren.'],
 fz=1)
r('hacktacos','Hack-Tacos mit Gemüse',25,'#c4632f',
 [['Rinderhack',400,'g'],['Weizentortillas',8,'Stk'],['Kidneybohnen',400,'g'],['Mais',150,'g'],['Paprika',1,'Stk'],['Tomaten',3,'Stk'],['Geriebener Käse',100,'g'],['Naturjoghurt',150,'g']],
 None,
 ['Hack krümelig braten, mit Paprikapulver und Kreuzkümmel würzen, Bohnen und Mais zugeben und erhitzen.','Paprika und Tomaten würfeln.','Tortillas erwärmen und am Tisch selbst füllen, mit Käse und Joghurt.'],
 k='Ohne Chili, Kinderportion vor dem Salzen abnehmen. Als Fingerfood servieren.')
r('hackkartoffelpfanne','Hack-Kartoffel-Pfanne mit Paprika',35,'#b9643a',
 [['Rinderhack',400,'g'],['Kartoffeln',800,'g'],['Paprika',2,'Stk'],['Zwiebel',1,'Stk'],['Crème fraîche',150,'g'],['Olivenöl',20,'ml']],
 None,
 ['Kartoffeln würfeln, 8 Minuten vorkochen, abgießen.','Hack krümelig braten, Zwiebel und Paprika zugeben.','Kartoffeln zugeben und goldbraun mitbraten, mit Crème fraîche servieren.'])
r('hackcannelloni','Hack-Spinat-Lasagnerollen',60,'#9f4a35',
 [['Rinderhack',400,'g'],['Lasagneplatten',250,'g'],['Blattspinat (TK)',300,'g'],['Ricotta',250,'g'],['Passierte Tomaten',700,'g'],['Mozzarella',125,'g'],['Zwiebel',1,'Stk']],
 ['Zwiebel [5 Sek./Stufe 5], Hack zugeben, [6 Min./120°C/Linkslauf/Stufe 1]. Aufgetauten, ausgedrückten Spinat und Ricotta unterrühren [20 Sek./Linkslauf/Stufe 3].','Lasagneplatten kurz in heißes Wasser legen, Füllung darauf, aufrollen.','Rollen in eine Form auf die passierten Tomaten legen, mit Mozzarella belegen, 30 Minuten bei 190°C backen.'],
 ['Zwiebel und Hack braten, Spinat und Ricotta unterrühren.','Lasagneplatten kurz einweichen, füllen und aufrollen.','In eine Form auf die Tomaten legen, mit Mozzarella belegen, 30 Minuten bei 190°C backen.'],
 fz=1,p=6)
r('hackreisauflauf','Hack-Reis-Auflauf mit Gemüse',55,'#a85a3a',
 [['Rinderhack',400,'g'],['Basmatireis',200,'g'],['Zucchini',1,'Stk'],['Paprika',1,'Stk'],['Passierte Tomaten',500,'g'],['Gemüsebrühe',400,'ml'],['Geriebener Käse',100,'g'],['Zwiebel',1,'Stk']],
 ['Zwiebel [5 Sek./Stufe 5], Hack zugeben, [5 Min./120°C/Linkslauf/Stufe 1].','Reis, Gemüsewürfel, Tomaten und Brühe zugeben, [5 Min./100°C/Linkslauf/Stufe 1].','In eine Form geben, mit Käse bestreuen, abgedeckt 25 Minuten, dann offen 10 Minuten bei 190°C backen.'],
 ['Zwiebel und Hack anbraten.','Reis, Gemüsewürfel, Tomaten und Brühe zugeben und aufkochen.','In eine Form, mit Käse bestreuen, abgedeckt 25 Minuten, dann offen 10 Minuten bei 190°C backen.'],
 fz=1)
r('hacksuesskartoffel','Süßkartoffel-Hack-Pfanne mit Spinat',30,'#d0703a',
 [['Rinderhack',400,'g'],['Süßkartoffel',600,'g'],['Blattspinat (TK)',300,'g'],['Zwiebel',1,'Stk'],['Feta',100,'g'],['Olivenöl',20,'ml']],
 None,
 ['Süßkartoffeln würfeln und in Öl 10 Minuten braten.','Hack und Zwiebel zugeben und krümelig braten.','Spinat zugeben und zusammenfallen lassen, mit zerbröseltem Feta servieren.'],
 k='Feta sparsam (salzig), Kinderportion vor dem Salzen abnehmen.')
r('koettbullar','Hackbällchen in Rahmsoße mit Kartoffeln',40,'#9c6a45',
 [['Rinderhack',500,'g'],['Haferflocken',40,'g'],['Zwiebel',1,'Stk'],['Kartoffeln',900,'g'],['Sahne',200,'ml'],['Gemüsebrühe',200,'ml'],['Erbsen (TK)',200,'g'],['Olivenöl',20,'ml']],
 ['Kartoffeln mit Wasser in den Mixtopf, Erbsen in den Varoma, [25 Min./Varoma/Stufe 1].','Hack, Haferflocken, gehackte Zwiebel und 3 EL Wasser verkneten, kleine Bällchen formen, in Öl rundum braten.','Sahne und Brühe in die Pfanne geben, 5 Minuten einköcheln lassen.'],
 ['Kartoffeln kochen, Erbsen garen.','Hack, Haferflocken, gehackte Zwiebel und Wasser verkneten, kleine Bällchen formen und in Öl rundum braten.','Sahne und Brühe zugeben, 5 Minuten einköcheln lassen.'],
 k='Ohne Ei, die Haferflocken binden. Kinderportion vor dem Salzen abnehmen.',fz=1)
r('hackzucchini','Gefüllte Zucchini mit Hack und Reis',50,'#7c9a3f',
 [['Rinderhack',300,'g'],['Zucchini',4,'Stk'],['Basmatireis',100,'g'],['Zwiebel',1,'Stk'],['Passierte Tomaten',500,'g'],['Mozzarella',125,'g']],
 ['Reis mit 300 g Wasser [12 Min./100°C/Linkslauf/Stufe 1], umfüllen.','Zwiebel [5 Sek./Stufe 5], Hack zugeben, [5 Min./120°C/Linkslauf/Stufe 1], mit Reis mischen.','Zucchini längs halbieren, aushöhlen, füllen, auf die Tomaten in eine Form setzen, mit Mozzarella belegen, 25 Minuten bei 190°C backen.'],
 ['Reis vorkochen.','Zwiebel und Hack braten, mit Reis und dem gehackten Zucchini-Fruchtfleisch mischen.','Zucchinihälften füllen, auf die Tomaten in eine Form setzen, mit Mozzarella 25 Minuten bei 190°C backen.'])
r('hackbrokkolinudeln','Hack-Brokkoli-Nudeln in Käsesoße',25,'#8a8a3a',
 [['Rinderhack',300,'g'],['Nudeln',400,'g'],['Brokkoli',400,'g'],['Milch',400,'ml'],['Geriebener Käse',100,'g'],['Mehl',25,'g'],['Butter',25,'g']],
 ['Butter, Mehl und Milch in den Mixtopf, [7 Min./90°C/Stufe 3], Käse zugeben, [1 Min./Stufe 3].','Hack in der Pfanne krümelig braten.','Nudeln kochen, Brokkoli die letzten 5 Minuten mitkochen, abgießen, mit Hack und Soße mischen.'],
 ['Hack krümelig braten.','Nudeln kochen, Brokkoli die letzten 5 Minuten mitkochen.','Butter schmelzen, Mehl einrühren, Milch zugeben, 5 Minuten köcheln, Käse einrühren, alles mischen.'])
# ---------- 10.12.: Rezepte aus Tatjanas Instagram-Screenshots ----------
r('champignonpasta','Cremige Champignon-Pasta aus einem Topf',25,'#9a7b5a',
 [['Champignons',250,'g'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Nudeln',300,'g'],['Gemüsebrühe',700,'ml'],['Sahne',200,'ml'],['Parmesan',40,'g'],['Butter',15,'g']],
 None,
 ['Champignons in Scheiben schneiden und in Butter goldbraun braten.','Rote Zwiebel und Knoblauch fein würfeln und kurz mitbraten.','Brühe angießen, Vollkornnudeln zugeben und mit Deckel bei mittlerer Hitze garen, bis die Nudeln fast fertig sind. Ab und zu umrühren.','Sahne und Parmesan einrühren, kurz cremig einköcheln lassen, mit Pfeffer, Salz und etwas Petersilie abschmecken.'],
 k='Kinderportion vor dem Salzen abnehmen, salzarme Brühe nehmen (im Original Rinderbrühe).')
r('pilzorzo','Pilz-Orzo-Topf',30,'#a88b62',
 [['Orzo',300,'g'],['Champignons',400,'g'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Gemüsebrühe',750,'ml'],['Sahne',150,'ml'],['Parmesan',50,'g'],['Olivenöl',15,'ml']],
 None,
 ['Champignons in Scheiben in Öl kräftig anbraten.','Zwiebel und Knoblauch fein würfeln, 2 Minuten mitdünsten.','Orzo und 1 TL Thymian zugeben, kurz anrösten.','Brühe angießen und 10–12 Minuten offen köcheln, dabei öfter rühren, damit nichts ansetzt.','Sahne einrühren, 2–3 Minuten weiterköcheln, vom Herd nehmen, Parmesan unterrühren und mit Petersilie bestreuen.'])
r('paprikahaehnchenofen','Paprika-Rahm-Hähnchen aus dem Ofen',50,'#c94a2e',
 [['Hähnchenbrust',600,'g'],['Paprika',4,'Stk'],['Zwiebel',1,'Stk'],['Knoblauch',1,'Zehe'],['Olivenöl',15,'ml'],['Tomatenmark',30,'g'],['Sahne',500,'ml'],['Crème fraîche',200,'g']],
 None,
 ['Ofen auf 200°C vorheizen. Hähnchenbrustfilets in eine Auflaufform legen, Spitzpaprika in Streifen darum verteilen.','Zwiebel und Knoblauch würfeln, in Öl glasig dünsten, Tomatenmark kurz mitrösten.','Sahne und Crème fraîche einrühren, mit 2 EL Paprika edelsüß, italienischen Kräutern, Salz, Pfeffer und nach Wunsch etwas Cayenne würzen.','Soße über Hähnchen und Paprika gießen und 30–40 Minuten backen, bis das Fleisch durch ist. Dazu passen Reis oder Nudeln.'],
 k='Kinderportion ohne Cayenne und vor dem Salzen abnehmen.')
r('orzohaehnchenkaiser','Orzo-Pfanne mit Hähnchen und Kaisergemüse',30,'#d39a3e',
 [['Hähnchenbrust',500,'g'],['Orzo',400,'g'],['Kaisergemüse (TK)',300,'g'],['Zwiebel',1,'Stk'],['Sahne',200,'ml'],['Gemüsebrühe',600,'ml'],['Senf',15,'g'],['Olivenöl',15,'ml']],
 None,
 ['Hähnchen in Streifen schneiden, in Öl rundum anbraten, mit Paprika, Pfeffer und etwas Salz würzen und herausnehmen.','Zwiebel würfeln und mit dem Kaisergemüse in der Pfanne 3–4 Minuten anbraten, Senf einrühren.','Orzo, Sahne und Brühe zugeben, das Hähnchen zurück in die Pfanne geben.','Mit Deckel etwa 12 Minuten leise köcheln, zwischendurch umrühren, bis der Orzo weich ist.'],
 k='Kinderportion vor dem Salzen abnehmen, salzarme Brühe nehmen (im Original Rinderbrühe).')
r('bratensauce','Braune Bratensoße',20,'#6b4226',
 [['Butter',30,'g'],['Zwiebel',1,'Stk'],['Mehl',20,'g'],['Gemüsebrühe',500,'ml'],['Tomatenmark',10,'g']],
 None,
 ['Kleine Zwiebel fein würfeln und in Butter goldbraun anbraten.','Mehl darüberstäuben und unter Rühren hellbraun rösten, Tomatenmark kurz mitrösten.','Nach Wunsch mit einem Schuss Rotwein ablöschen, dann nach und nach die Brühe einrühren, damit keine Klümpchen entstehen.','10 Minuten leise köcheln lassen, nach Wunsch durch ein Sieb geben und mit Pfeffer und etwas Salz abschmecken.'],
 k='Mit salzarmer Brühe und ohne Rotwein auch fürs Kind.',sa=1,fx=1,p=4)
r('pfefferrahmhaehnchen','Hähnchen in Pfeffer-Sahnesoße mit Nudeln',30,'#b98a52',
 [['Hähnchenbrust',400,'g'],['Nudeln',300,'g'],['Sahne',250,'ml'],['Gemüsebrühe',100,'ml'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Olivenöl',15,'ml']],
 None,
 ['Penne in Salzwasser bissfest kochen.','Hähnchen in Stücke schneiden, mit 1 TL Paprika würzen und in Öl goldbraun braten, herausnehmen.','Zwiebel und Knoblauch würfeln, in der Pfanne andünsten, mit Brühe ablöschen.','Sahne und ½–1 TL frisch gemahlenen Pfeffer einrühren, kurz einköcheln, Hähnchen und Nudeln untermischen, mit Petersilie servieren.'],
 k='Kinderportion vor dem Pfeffern und Salzen abnehmen.')
r('weisskohlhack','Weißkohl-Hack-Pfanne',30,'#8a9a5b',
 [['Weißkohl',1,'Stk'],['Rinderhack',500,'g'],['Zwiebel',1,'Stk'],['Tomatenmark',60,'g'],['Gemüsebrühe',500,'ml'],['Crème fraîche',200,'g'],['Olivenöl',20,'ml']],
 None,
 ['Weißkohl vierteln, Strunk entfernen und den Kohl in feine Streifen schneiden.','Zwiebel würfeln, mit dem Hack in Öl krümelig braten.','Tomatenmark, 1 TL Paprika und 1 TL Zucker kurz mitrösten.','Kohl und Brühe zugeben und zugedeckt 15–20 Minuten schmoren, bis der Kohl weich ist.','Crème fraîche oder Schmand einrühren, abschmecken. Dazu passt Kartoffelbrei.'],
 eo=1)
r('vinaigrette','Vinaigrette (Grundrezept)',5,'#b5a03a',
 [['Olivenöl',60,'ml'],['Weißweinessig',30,'ml']],
 None,
 ['Öl und Essig im Verhältnis 2 zu 1 mischen, statt Essig geht auch Zitronensaft.','Mit Salz, Pfeffer und frischen oder getrockneten Kräutern abschmecken und kräftig verquirlen.','Varianten: etwas Fruchtsaft dazu, oder 1 TL Honig und 1 TL Senf für eine Honig-Senf-Vinaigrette.'],
 k='Fürs Kind ohne Salz anmachen. Honig erst ab dem 1. Geburtstag, also ok.',sa=1,fx=1,p=4)
r('italiandressing','Italian Dressing',5,'#7a9a3a',
 [['Olivenöl',60,'ml'],['Rotweinessig',30,'ml'],['Senf',5,'g'],['Knoblauch',1,'Zehe']],
 None,
 ['Knoblauch fein pressen.','Mit Rotweinessig, mildem Senf und italienischen Kräutern verrühren.','Olivenöl langsam unterschlagen, mit Pfeffer und wenig Salz abschmecken.'],
 k='Fürs Kind ohne Salz, Knoblauch nur wenig.',sa=1,fx=1,p=4)
r('frenchdressing','French Dressing',10,'#e0c46a',
 [['Eier',1,'Stk'],['Weißweinessig',30,'ml'],['Knoblauch',1,'Zehe'],['Senf',5,'g'],['Rapsöl',100,'ml'],['Sahne',20,'ml'],['Gemüsebrühe',30,'ml']],
 None,
 ['Eigelb vom Eiweiß trennen. Eigelb mit Essig, gepresstem Knoblauch und Senf verrühren.','Öl in dünnem Strahl unter ständigem Rühren zugeben, bis es cremig wird.','Mit etwas Sahne und Brühe glatt rühren und mit Pfeffer abschmecken.'],
 k='Enthält rohes Eigelb, nicht fürs Kind.',sa=1,fx=1,p=4)
r('joghurtdressing','Joghurt-Zitronen-Dressing',5,'#e8e2c0',
 [['Naturjoghurt',150,'g'],['Zitrone',1,'Stk']],
 None,
 ['Saft einer Zitrone mit einem kleinen Becher Naturjoghurt glatt rühren.','Mit Pfeffer, wenig Salz und nach Wunsch frischen Kräutern abschmecken.'],
 k='Fürs Kind ohne Salz gut geeignet.',sa=1,fx=1,p=4)
r('americandressing','American Dressing mit Tomate und Orange',25,'#d8603a',
 [['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Paprika',1,'Stk'],['Tomaten',6,'Stk'],['Tomatenmark',15,'g'],['Naturjoghurt',50,'g'],['Orange',1,'Stk'],['Leinöl',10,'ml'],['Apfelessig',20,'ml'],['Senf',15,'g']],
 None,
 ['Zwiebel, Knoblauch, Spitzpaprika und Tomaten klein würfeln und in einer Pfanne ohne viel Fett weich dünsten.','Tomatenmark kurz mitrösten, mit etwas Fruchtessig ablöschen und abkühlen lassen.','Joghurt mit Orangenschale und -saft, Leinöl, restlichem Essig, körnigem Senf und Schnittlauch verrühren.','Beides vermischen, abschmecken und mit Dill bestreuen.'],
 k='Fürs Kind ohne Salz anmachen.',sa=1,fx=1,p=2)
r('salatsauce','Cremige Salatsoße auf Vorrat',20,'#efe6c8',
 [['Heller Balsamico',220,'ml'],['Zucker',50,'g'],['Gemüsebrühe',750,'ml'],['Schmand',220,'g'],['Naturjoghurt',350,'g'],['Senf',70,'g'],['Rapsöl',250,'ml']],
 None,
 ['Balsamico, 300 ml Wasser, Zucker, 15 g Salz und gekörnte Brühe aufkochen und 5–10 Minuten köcheln, dann ganz abkühlen lassen.','Saure Sahne oder Schmand, Joghurt, Senf, Öl, ¼ TL Pfeffer und Salatkräuter zugeben und mit dem Pürierstab cremig mixen.','In saubere Flaschen füllen und im Kühlschrank aufbewahren, vor Gebrauch schütteln.'],
 k='Recht salzig, fürs Kind nur sehr sparsam.',sa=1,fx=1,p=20)
r('himbeerkaesekuchen','Himbeer-Käsekuchen (leicht)',75,'#d9567a',
 [['Magerquark',500,'g'],['Frischkäse',200,'g'],['Sahne',100,'ml'],['Rapsöl',50,'ml'],['Zucker',100,'g'],['Vanillepuddingpulver',1,'Päckchen'],['Eier',2,'Stk'],['Beeren (TK)',150,'g']],
 ['Ofen auf 180°C Umluft vorheizen, eine 20er Springform mit Backpapier auslegen.','Quark, Frischkäse, Sahne, Öl, Erythrit oder Zucker, Puddingpulver, Eier und nach Wunsch etwas Vanille in den Mixtopf geben, [40 Sek./Stufe 4,5].','Masse in die Form füllen und die gefrorenen Himbeeren darauf verteilen.','Etwa 60 Minuten backen, bei leicht geöffneter Tür im Ofen abkühlen lassen und über Nacht in den Kühlschrank stellen.'],
 ['Ofen auf 180°C Umluft vorheizen, eine 20er Springform mit Backpapier auslegen.','Alle Zutaten außer den Himbeeren mit dem Handrührgerät glatt rühren.','In die Form füllen, Himbeeren darauf verteilen und etwa 60 Minuten backen.','Im Ofen abkühlen lassen und über Nacht kühlen.'],
 k='Ei ist lange durchgebacken, also ok. Fürs Kind mit wenig Zucker statt Erythrit.',sw=1,eb=1,fx=1,p=12)
r('spitzkohlreis','One-Pot-Spitzkohl-Reispfanne',35,'#9ab85a',
 [['Zwiebel',1,'Stk'],['Olivenöl',20,'ml'],['Spitzkohl',1,'Stk'],['Basmatireis',250,'g'],['Tomatenmark',15,'g'],['Gemüsebrühe',800,'ml'],['Crème fraîche',100,'g'],['Frühlingszwiebeln',1,'Bund']],
 None,
 ['Zwiebel würfeln und in Öl glasig dünsten.','Spitzkohl in Streifen zugeben und 5 Minuten mitbraten.','Reis und Tomatenmark kurz mitrösten, mit Paprika edelsüß und etwas Kümmel würzen.','700–850 ml Brühe angießen und zugedeckt etwa 20 Minuten köcheln, bis der Reis weich ist. Nach Wunsch Crème fraîche unterrühren und mit Frühlingszwiebeln bestreuen.'])
r('hackspaghetti','Cremige Hackfleisch-Spaghetti',15,'#b84a32',
 [['Spaghetti',300,'g'],['Rinderhack',500,'g'],['Zwiebel',1,'Stk'],['Knoblauch',2,'Zehe'],['Tomatenmark',30,'g'],['Sahne',200,'ml'],['Parmesan',60,'g'],['Olivenöl',15,'ml']],
 None,
 ['Spaghetti kochen, 2 Kellen Nudelwasser aufheben.','Hack in Öl krümelig braten, Zwiebel und Knoblauch fein gewürfelt mitbraten.','Tomatenmark kurz mitrösten, mit Basilikum, Thymian, Oregano und Paprika würzen.','Sahne und Nudelwasser zugeben, Parmesan einrühren und die Spaghetti darin schwenken.'])
r('reishaehnchenpesto','Reis-Hähnchen-Pesto-Auflauf',55,'#c8533a',
 [['Basmatireis',200,'g'],['Brokkoli',200,'g'],['Hähnchenbrust',450,'g'],['Cherrytomaten',300,'g'],['Pesto',50,'g'],['Gemüsebrühe',430,'ml'],['Geriebener Käse',150,'g']],
 None,
 ['Ofen auf 190°C Ober-/Unterhitze vorheizen.','Ungekochten Reis in eine Auflaufform geben, Brokkoliröschen, Hähnchenwürfel und Cherrytomaten darauf verteilen.','Pesto mit der heißen Brühe verrühren, mit Paprika und Pfeffer würzen und darübergießen.','Mit Alufolie abdecken und etwa 45 Minuten backen. Folie abnehmen, Käse darüberstreuen und 5 Minuten offen überbacken.'],
 k='Kinderportion: salzarme Brühe nehmen, Pesto ist salzig, also sparsam.',p=3)
r('huehnersuppebuchstaben','Hühnersuppe mit Buchstabennudeln',45,'#e3b04b',
 [['Hähnchenbrust',400,'g'],['Staudensellerie',3,'Stange'],['Karotte',3,'Stk'],['Zwiebel',1,'Stk'],['Knoblauch',1,'Zehe'],['Mehl',20,'g'],['Butter',30,'g'],['Gemüsebrühe',1500,'ml'],['Sahne',200,'ml'],['Suppennudeln',80,'g']],
 None,
 ['Sellerie und Möhren klein schneiden, Zwiebel und Knoblauch fein würfeln.','Butter in einem großen Topf erhitzen, Zwiebel und Knoblauch andünsten, dann Sellerie und Möhren zugeben und 5 Minuten mitbraten.','1 TL Thymian, Pfeffer und Mehl darübergeben und unter Rühren kurz anrösten.','Brühe angießen, die ganzen Hähnchenbrüste, 1 Lorbeerblatt und, falls vorhanden, ein Stück Parmesanrinde zugeben und 25 Minuten köcheln.','Hähnchen herausnehmen, mit zwei Gabeln zerzupfen und zurück in den Topf geben. Lorbeer und Rinde entfernen.','Eine Tasse Buchstabennudeln zugeben und etwa 10 Minuten garen. Sahne (oder eine Tasse Milch) und gehackte Petersilie einrühren, kurz ziehen lassen und abschmecken.'],
 k='Kinderportion vor dem Salzen abnehmen, salzarme Brühe nehmen. Buchstabennudeln mögen Kinder gern.',fz=1)
