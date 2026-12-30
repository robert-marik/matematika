# Parita, parciální derivace a rovnice vedení tepla

https://youtu.be/va5-0hR4tdQ

## Parita funkce

https://youtu.be/5vRoVfXUbvE

V následující definici se budeme zajímat o to, jestli existuje nějaký
vztah mezi funkční hodnotou v bodě $x$ z definičního oboru a v bodě
opačném.

```{prf:definition} Parita funkce
:nonumber:
   Nechť je pro funkci $f$ a libovolný bod $x$ definičního oboru definována kromě $f(x)$ i hodnota $f(-x)$.

* Řekneme, že funkce $f$ je *sudá*
pokud platí $f(-x)=f(x)$.
* Řekneme, že funkce $f$ je *lichá*
pokud platí $f(-x)=-f(x)$.
* Řekneme, že funkce $f$ má *paritu*, je-li
sudá nebo lichá.
```


\iffalse

<div class='obtekat'>

```{figure} teplotni_modifikace.jpg
Tepelná modifikace dřeva ve VCJR Útěchov. Úloha je symetrická, teplo prostupuje do dřeva stejným způsobem shora jako zespoda. Díky tomu je složitost úlohy poloviční. Zdroj: J. Dömény.
```

</div>

\fi

Graf sudé funkce je osově souměrný podle osy $y$.  Graf liché funkce
je středově souměrný podle bodu $[0,0]$.

U sudé funkce stačí mít algoritmus nebo tabulky pro kladné argumenty. Například kosinus je sudá funkce a platí $$\cos(-x)=\cos(x).$$ Analogicky pro funkci sinus jako pro lichou funkci platí $$\sin(-x)=-\sin (x).$$

```{prf:remark} Využití sudosti v materiálovém inženýrství
:nonumber:
 Funkční hodnoty sudé funkce jsou rozloženy symetricky podle osy $y$. Pokud víme, že úloha bude mít osově symetrické řešení, můžeme tuto znalost použít a hledat řešení mezi sudými funkcemi. Například při řešení prostupu tepla deskou, kdy stejný fyzikální proces probíhá na obou stranách desky, je přirozené modelovat jenom polovinu desky a uprostřed nastavit podmínku, která umožní sudé prodloužení do druhé poloviny. Většinou to bývá nulovost derivace. Proto se například při nestacionární difuzi používá v definici bezrozměrného času, který charakterizuje fyzikální proces, polovina tloušťky materiálu. Viz P. Horáček, Fyzikální a mechanické vlastnosti dřeva I nebo odpovídající [e-opora](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9180).
```


Sudé a liché funkce jsou, díky svým vlastnostem, v jistém smyslu
pěkné. V matematice se často snažíme zapsat nějaký objekt pomocí
podobných pěkných objektů. Uvidíme to později například při popisu
deformace. Jako ukázku přístupu si můžeme už teď ukázat následující
snadnou větu. Věta je teď asi málo užitečná, ale naučíme se na ní
trik, kterým později rozdělíme složitější objekt (matici) na součet
dvou jiných a šikovnějších objektů (součet symetrické a antisymetrické
matice).

```{prf:theorem} O rozkladu funkce na součet sudé a liché funkce
:nonumber:
 Platí $$f(x)=\frac{f(x)+f(-x)}2 + \frac{f(x)-f(-x)}2.$$
Každou funkci definovanou na $(-\infty,\infty)$ je možné takto rozložit na součet sudé a liché funkce.
```


**Příklad.** Pro funkci $f(x)=e^x$ dostáváme
$$e^x=\frac{e^x+e^{-x}}2+\frac{e^x-e^{-x}}2.$$ Dvě funkce na pravé
straně mají význam v aplikacích a nazývají se hyperbolický kosinus,
$\cosh x$, a hyperbolický sinus, $\sinh x$.

**Příklad.** Je-li funkce $f(x)$ polynom, potom rozkladem na sudou a lichou část dostaneme polynomy, které jsou tvořeny členy původního polynomu tak, že sudá část obsahuje právě členy se sudým exponentem a lichá část právě členy s lichým exponentem.

### Využití parity při technických výpočtech

<div class='obtekat'>

```{figure} nosnik_3bodovy.png
Tříbodový ohyb nosníku. Sleduje se veličina symetricky rozložená vzhledem ke středu (napětí ve směru nosníku).
```

```{figure} nosnik_ctvrtina.png
Tříbodový ohyb nosníku s využitím symetrie. Počítá se jenom čtvrtina tělesa.
```

```{figure} beam_smyk.png
Tříbodový ohyb nosníku. Sledovaná veličina (smykové napětí v rovině boční stěny) je symetrická, ale vlevo i vpravo se liší znaménkem.
```

</div>

Model tříbodového namáhání nosníku vykazuje dvě roviny symetrie: uprostřed (levá půlka je zrcadlem pravé) a uprostřed podélně podle svislé osy. Stačí tedy modelovat jenom čtvrtinu nosníku. To je výhoda. Protože dřevo je anizotropní materiál s nelineárními materiálovými vlastnostmi, trvá řešení modelu i na nejrychlejších počítačích dlouho a využití symetrie dokáže značně zkrátit čas výpočtu. Na obrázku nahoře je tříbodové namáhání nosníku modelované i s podporami použitými pro deformaci. Dole je zjednodušená situace, kdy nás zajímá jenom část mezi levou dolní a prostřední horní čelistí zkušebního stroje. Protože se jedná jenom o výřez, končí pravá strana poněkud nepřirozeně. Po zrcadlovém doplnění chybějící části nosníku se však obě poloviny spojí a výsledek bude odpovídat modelování celého nosníku. 

Na dvou obrázcích je barevně napětí ve vodorovném směru. Pokud bychom na přední stranu nakreslili vodorovné čárečky, souvisí toto napětí se silou, která se snaží tyto čárečky natáhnout (kladná hodnota, červená barva) nebo stlačit (záporná hodnota, modrá barva). Z popisu je jasné, že situace je symetrická. Z obrázku například vyčteme, která část je podél nosníku namáhána tahem a která tlakem a jak velká jsou tato tahová a tlaková napětí. Co je však důležité, pravá polovina je zrcadlovou kopií levé poloviny a proto není nutné zde výpočty opakovat. Výsledná funkce bude sudou funkcí proměnné $x$, pokud počátek soustavy umístíme do středu nosníku a osu $x$ orientujeme ve směru nosníku. 

Třetí obrázek znázorňuje smykové napětí v rovině $xz$, tj. v rovině boční stěny. Pokud bychom si na boční stěně nakreslili čtverečky, sledujeme tímto sílu, snažící se tyto čtverečky deformovat. Situace je opět symetrická, jako v zrcadle. Ale v tomto případě platí, že co se zkosí doprava se v zrcadle zkosí doleva a naopak. Proto se sledovaná veličina liší v levé a pravé půlce znaménkem. Bude popsána funkcí, která je lichou funkcí proměnné $x$. Stačí vypočítat levou půlku a podle ní doplnit půlku pravou.

Pro zajímavost: u dřeva jako nelineárního anizotropního materiálu je nutné před výpočtem rozhodnout, na kolik elementů se během výpočtu těleso rozdělí a při výpočtu postupně zvyšovat zatížení, sledovat poměry v každém kousku tělesa a rozhodovat, kdy se dostaneme mimo platnost Hookova zákona pro deformaci a přepneme v daném místě na nelineární chování. Proto výpočet trvá cca 20 minut nebo 40 minut (podle velikosti elementů, na které se těleso rozdělí). Oproti tomu výpočet například s ocelí trvá řádově vteřiny, protože úloha je lineární, izotropní, dá se vypočítat hned konečný stav a je možné během výpočtu zmenšovat velikost elementů jenom v místech, kde to je nutné. U dřeva výpočet jedné čtvrtiny modelu výrazně pomůže, závislost doby výpočtu na složitosti dokonce není lineární. Výpočet čtvrtinového modelu trvá výrazně kratší dobu než je čtvrtina doby pro výpočet celého modelu.

## Funkce více proměnných

https://youtu.be/ewpboJPe-Dc

Funkce má na vstupu více proměnných, na výstupu reálné číslo. Některé pojmy ztrácejí ve světě funkcí více proměnných smysl, například monotonie nebo inverzní funkce. Proměnné značíme pomocí jejich fyzikálního označení. Bez fyzikálního kontextu zpravidla používáme funkce dvou, tří, nebo $n$ proměnných v následujícím tvaru.

* $f:\mathbb R^2\to\mathbb R$, $f(x,y)$ Geometricky můžeme chápat jako výšku přiřazenou bodu v rovině a výsledkem je [plocha ve 3D](https://sagecell.sagemath.org/?z=eJxNzc0OwiAQBOA7Ce-wN34CPbTxyM34HqhUm4AQQN19e1tTEy-Tb-YyL1-lIKE4m2tO0CgVGkrMvS-PGyyp5Nph69OVM87as87-EqYjuH2VB42adMAiLWo9WlpDGZBo7Gi-op8w-nOITqAwQLtpdbvntzv52IL6uxi2WaoP-CUxIw==&lang=python&interacts=eJyLjgUAARUAuQ==), nebo barvu přiřazenou bodu v rovině a výsledkem je [obarvená rovina](https://sagecell.sagemath.org/?z=eJw1iksKhDAQBfeCd-hdEmw3jtvcwrUSRZmBHlvaD-nbG_wsHlUFL6KChyOINRHVuDybbBLnY6FtVcY0bT95NvC88S7dQrxZuD-AkFjWWF-qtyJMPyLfyD4iUOhHWp8YmFj6IG_-w-LNdz2MOwFGSShb&lang=sage&interacts=eJyLjgUAARUAuQ==).
* $f:\mathbb R^3\to\mathbb R$, $f(x,y,z)$ Geometricky můžeme chápat jako barvu přiřazenou bodu v prostoru a výsledkem je obarvený prostor.
* $f:\mathbb R^n\to\mathbb R$, $f(x_1,x_2,\dots,x_n)$ Geometrická představa zde není možná, chápeme čistě abstraktně. 

\iffalse

### Myšlenka na zavedení derivace funkce více proměnných

<div class='obtekat'>

```{figure} termowood.jpg
Teplotní modifikace dřeva ve VCJR v Útěchově. Jak rychle uvnitř roste teplota? Jak dlouho musíme tepelně opracovávat, aby se teplota dostatečně zvýšila v celém objemu? Zdroj: J. Dömény.
```

</div>

Derivace je vhodná ke studiu fyzikálních procesů na makroskopické
úrovni těles. Pro vyjadřování procesů jako jsou rychlost změny teploty
tělesa nebo množství tekutiny v daném objemu jsou vhodné (obyčejné)
derivace.

Například při studiu tepelného
pole v materiálech rozlišujeme (pomocí takzvaného Biotova čísla) na
jednu stranu případy, kdy vedení tepla není podstatné a těleso lze
uvažovat jako celek mající ve všech částech stejnou teplotu, a na
druhou stranu případy, kdy je nutné pracovat s prostorovým rozložením
tepla v tělese. Druhá varianta typicky nastává například u úloh na
tepelnou modifikaci dřeva, kdy teplo prostupuje do vzorku a musíme být
schopni modelovat tento proces. Teplota se mění s časem i s
polohou. Skutečně, v jeden okamžik mohou mít různé body různou teplotu
a proto teplota závisí na poloze. Podobně, v daném místě se teplota
může zvyšovat i snižovat a proto teplota závisí i na čase.  Při modelování
takového procesu již musíme znát teplotu nejen jako funkci času, ale i
jako funkci prostorových souřadnic.  Musíme tedy být schopni pracovat
modelem, kdy teplota, nebo obecně nějaká stavová veličina, závisí na
více faktorech. To si vynucuje práci s funkcemi více proměnných a
studium toho, jak se mění vzhledem k jednotlivým proměnným. To je
přesně úkol pro diferenciální počet funkcí více proměnných a
*parciální derivace*.

Výsledkem tohoto přístupu je formulace zákonů v diferenciálním
tvaru. Tento tvar říká, co se děje v konkrétním místě a dává lepší
náhled na fyzikální podstatu. Tento přístup používáme, pokud není
možný makroskopický pohled na těleso jako na jeden celek.

\fi

## Parciální derivace

Změna funkce více proměnných může být způsobena změnou libovolné
nezávislé proměnné. Pokud sledujeme například ve stěně měnící se
teplotní profil, zajímá nás, jak se teplota v jednotlivých místech
stěny mění v čase a jak se teplota mění v řezu stěnou. Zdá se býti
rozumné oddělit obě změny a studovat každou samostatně. Buď v daném
bodě fixovat polohu a sledovat časový vývoj v tomto bodě, nebo v daném
čase udělat něco jako teplotní snímek a srovnávat teplotu ve vybraném
bodě s okolními teplotami ve stejném čase. To vede k následujícímu
přístupu, kdy u funkce více proměnných sledujeme reakci na změnu jedné
jediné veličiny.

Následující definice výše uvedenou myšlenku odděleného sledování změny funkce (závislé veličiny) jako reakce na změnu jedné jediné vstupní informace (jedné nezávislé veličiny) uvádí v život. Definice je stejná jako u derivace funkce jedné proměnné, změna je pouze v tom, že je přítomna i další proměnná.

```{prf:definition} Parciální derivace
:nonumber:
 Buď $f\colon \mathbb R^2\to\mathbb R$ funkce dvou proměnných,  $x$ a $y$, tj. $f(x,y)$. Výraz
$$\frac{\partial f}{\partial x}:=\lim_{h\to 0}\frac{f(x+h,y)-f(x,y)}h$$ se nazývá *parciální derivace funkce $f$ podle $x$*. Podobně,
$$\frac{\partial f}{\partial y}:=\lim_{h\to 0}\frac{f(x,y+h)-f(x,y)}h$$ je *parciální derivace funkce $f$ podle $y$*.
```


Podobně můžeme definovat parciální derivaci pro funkce libovolného
konečného počtu proměnných. V těchto parciálních derivacích vlastně
sledujeme, jak reaguje veličina $f$ na změny jenom v jedné
proměnné. Proměnná, přes kterou se nederivuje, má vlastně roli
parametru, nijak se nemění.

Podobně je možné pracovat s parciálními derivacemi parciálních derivací. Například $$\frac{\partial ^2 f}{\partial x^2}:=\frac{\partial }{\partial x}\left(\frac{\partial f}{\partial x}\right)$$
$$\frac{\partial ^2 f}{\partial y^2}:=\frac{\partial }{\partial y}\left(\frac{\partial f}{\partial y}\right)$$
nebo 
$$\frac{\partial ^2 f}{\partial x\partial y}:=\frac{\partial }{\partial y}\left(\frac{\partial f}{\partial x}\right).$$

## Rovnice vedení tepla  v 1D

https://youtu.be/22F5frFRI60

Studujme vedení tepla v jednorozměrné tyči. Teplota je funkcí dvou
proměnných, polohy a času. Tedy $T=T(t,x).$ Parciální derivace $\frac{\partial T}{\partial t}$ udává jak rychle (například ve stupních Celsia za hodinu) roste v daném místě teplota. V různých částech tyče může být tato veličina jiná a vždy se vztahuje k danému bodu. Přirozeně se mění i v čase, například  v prostředí s konstantní teplotou postupně systém dospěje do stavu se stacionárním rozložením teploty, kdy teplota v žádném místě ani neroste ani neklesá a parciální derivace podle času je nulová. Derivace $\frac{\partial T}{\partial x}$ udává jak prudce (například ve stupních Celsia na centimetr) roste teplota ve směru osy $x$. 

```{prf:remark} Poznámka
:nonumber:
Potřebujeme fyzikální zákony řídící vedení tepla.  Bez nich matematika
model vedení tepla nemá jak naformulovat. Tyto zákony je potřeba matematice dodat "zvenku", z aplikované vědy. Tou je v tomto případě fyzika, jindy může být biologie nebo geologie. Jakmile jsou potřebné zákony a případně materiálové vztahy k dispozici, stává se problém čistě matematickým a fyzika přijde ke slovu při závěrečné interpretaci. Použijeme následující fyzikální fakta. 

* Rozdílem teplot je způsoben tok tepla. Velikost toku tepla je úměrná
teplotnímu rozdílu a teplo teče z místa s větší teplotou do místa s menší teplotou.
* Teplota se zvyšuje dodáním tepla. Změna teploty je úměrná dodanému teplu.
```

### Odvození rovnice vedení tepla

manim:Heat|1tbe5YUvoqg|Rovnice vedení tepla. Animace jak se chová teplo při jednorozměrném transportu a odvození rovnice vedení tepla.

\iffalse

<div class='obtekat'>

```{figure} domek.png
Jednorozměrná je například úloha, kde tok v jednom směru je dominantní a toky jiným směrem zanedbatelné. Například okno nebo stěna domu. Zdroj: Cengel, Ghajar: Heat and Mass Transfer.
```

```{figure} octave.png
Ukázka možného výstupu z rovnice vedení tepla. Vodorovně je poloha v tyči, svisle čas, barva označuje teplotu. Dole je počáteční stav, nulová teplota podél celé tyče. Po ohřátí pravého konce na 100 stupňů a udržování levého konce na nulové teplotě se postupně nastolí rovnováha s lineárním teplotním profilem (teplota rovnoměrně roste doprava). Časový průběh toho, jak se od pravého konce postupně ohřívají jednotlivé části tyče, získáme řešením rovnice vedení tepla. Teplotní profily pro jednotlivé časy získáme na vodorovných řezech v obrázku. Vývoj teploty v pevně sledovaných bodech získáme na svislých řezech.
```

</div>

\fi

V dalším už nastupuje matematický popis a ve vhodných chvílích vždy
použijeme výše uvedené fyzikální zákony. Mluvíme o teple, ale jako
mechanický model si můžeme představit proudění tekutiny (pro
jednoduchou představu) nebo proudění vlhkosti (pro odvození rovnice
difuze namísto rovnice vedení tepla). Budeme uvažovat libovolné místo materiálu a budeme matematicky vyjadřovat děje, které přispívají ke změně teploty.

* Rychlost s jakou v daném místě roste teplota (v čase) je $$\frac{\partial T}{\partial t}$$ a měříme ji například ve stupních Celsia za minutu. Tato rychlost je úměrná rychlosti s jakou do daného místa dodáváme teplo. Proto v dalším budeme hledat rychlost dodávání tepla do daného místa a poté se sem vrátíme a dáme tuto rychlost do souvislosti s rychlostí růstu teploty.
  * Je-li například parciální derivace $\frac{\partial T}{\partial t}$ rovna $2^{\circ}\mathrm{C}/\mathrm{min}$, znamená to, že v daném místě roste teplota v čase rychlostí dva stupně Celsia za minutu. 
  * Pokud je parciální derivace záporná a rovna například hodnotě $-2^{\circ}\mathrm{C}/\mathrm{min}$, znamená to, že teplota v tomto místě klesá rychlostí dva stupně Celsia za minutu.
* Rychlost s jakou v daném místě roste teplota jako funkce polohy je $\frac{\partial T}{\partial x}$ a měříme ji například ve stupních Celsia na centimetr. 
  * Je-li například parciální derivace $\frac{\partial T}{\partial x}$ rovna $2^{\circ}\mathrm{C}/\mathrm{cm}$, znamená to, že v daném místě roste teplota ve směru osy $x$ tak, že na každém centimetru naroste o dva stupně Celsia. 
  * Pokud je parciální derivace záporná a rovna například hodnotě $-2^{\circ}\mathrm{C}/\mathrm{cm}$, znamená to, že ve směru osy $x$ teplota klesá a na každém centimetru klesne o dva stupně Celsia.
* Pro přepočet nerovnoměrného rozložení teploty na tok tepla nás zajímá nikoliv jak teplota v prostoru roste, ale jak klesá. Proto musíme vzít derivaci podle prostorové proměnné záporně, abychom dostali pokles teploty. Tento pokles vynásobíme konstantou, která převede spád teploty na tok tepla. Tuto konstantu označíme $k$ (nazývá se součinitel tepelné vodivosti a dodá nám ji fyzika, přesněji Fourierův zákon) a tok tepla $q$ ve směru osy $x$ je $$q=-k\frac{\partial T}{\partial x}.$$ To je veličina, která udává, kolik joulů tepla proteče průřezem za jednotku času. 
  * Je-li $q$ rovno $7\,\mathrm{J}/\mathrm{min}$ znamená to, že průřezem proteče ve směru osy $x$ sedm joulů za minutu. 
  * Je-li $q$ záporné a rovno $-7\,\mathrm{J}/\mathrm{min}$, znamená to, že sedm joulů za minutu proteče v daném místě proti směru osy $x$.
* Pokud do daného místa přitéká teplo stejnou rychlostí jako odtéká, teplota se nemění a dané místo se ani neohřívá ani neochlazuje. Intenzita ochlazování je dána bilancí mezi přítokem a odtokem. Můžeme si to představit tak, že z tepla které do daného bodu přiteče, se část "oddělí" a přispěje k navýšení teploty a zbytek teče dál. Pro zjištění, kolik tepla se z toku "oddělí" a způsobí v daném místě navýšení teploty potřebujeme vědět, jak rychle v daném místě tok klesá jako funkce proměnné $x$. Nárůst určíme derivací podle $x$ a pokles z nárůstu uděláme změnou znaménka. Pokles toku tepla je tedy $$-\frac{\partial q}{\partial x}= -\frac{\partial }{\partial x}\left(-k\frac{\partial T}{\partial x}\right)= \frac{\partial }{\partial x}\left(k\frac{\partial T}{\partial x}\right).
$$ 
  * Například pokles $-\frac{\partial q}{\partial x}=2\,\mathrm{J}/(\mathrm{min}\,\mathrm{cm})$ toku $q=10\,\mathrm{J}/\mathrm{min}$ znamená, že o centimetr dál ve směru osy $x$ proteče průřezem směrem doprava už nikoliv deset, ale pouze osm joulů za minutu. 
  * Stejný pokles u toku $q=-10\,\mathrm{J}/\mathrm{min}$ znamená, že v daném místě proteče směrem doleva deset joulů za minutu, ale o centimetr více vpravo je o $2$ méně, tj. $-10-2=-12$ a směrem doleva teče dvanáct joulů za minutu. 
  * V obou případech intenzita toku klesá podél tohoto toku. Tok slábne.
* Pokles toku vypočtený v předchozím bodě je úměrný rychlosti růstu teploty. Příslušné konstanty úměrnosti dodá fyzika a platí
$$\frac{\partial}{\partial x}\left(k\frac{\partial T}{\partial x}\right)=\rho c\frac{\partial T}{\partial t},$$
kde $c$ je měrná tepelná kapacita a $\rho$ je hustota. (V tomto případě je hustota vztažena ne k jednotce objemu, jak jsme zvyklí, ale k jednotce délky. Jedná se tedy o lineární hustotu, tj. v gramech na centimetr. Měrná tepelná kapacita je jako obvykle vztažena k jednotce hmotnosti.) 
  * Například pokles $-\frac{\partial q}{\partial x}=2\,\mathrm{J}/(\mathrm{min}\,\mathrm{cm})$ toku $q=10\,\mathrm{J}/\mathrm{min}$ znamená, že o centimetr dál ve směru osy $x$ proteče průřezem směrem doprava už nikoliv deset, ale pouze osm joulů za minutu. Tedy každou minutu se v jednom centimetru délky od toku "odpojí" energie o velikosti dva jouly a ta se "uloží" do materiálu. Navenek se to projeví ohřevem, přičemž hrají roli fyzikální vlastnosti materiálu.
* Rovnice odvozená v předchozím kroku se nazývá **rovnice vedení tepla** a dokáže modelovat například prostup tepla stěnou domu. Tato rovnice zachycuje matematicky to, jak funguje vedení tepla. 

**Shrnutí.** V odvození vidíme, že rovnice vedení tepla je vlastně
bilance toku tepla. Hodnota o kolik se v daném místě snižuje tok tepla
udává, kolik tepla se v daném místě spotřebovalo. Tato spotřeba tepla
se projeví zvýšením teploty v daném bodě.

|Část rovnice vedení tepla|Slovní interpretace|
|:---|:---|
|$\color{red}\displaystyle\frac{\partial T}{\partial t}$|Rychlost s jakou roste v daném místě teplota jako funkce času.|
|$\displaystyle\frac{\partial T}{\partial x}$|Rychlost s jakou roste v daném okamžiku teplota podél tyče.|
|$\displaystyle-\frac{\partial T}{\partial x}$|Rychlost s jakou klesá v daném okamžiku teplota podél tyče. Záporně  vzatá rychlost růstu.|
|$\displaystyle-k\frac{\partial T}{\partial x}$|Tok tepla. Podle Fourierova zákona je úměrný rychlosti s jakou klesá teplota.|
|$\displaystyle\frac{\partial}{\partial x}\left(-k\frac{\partial T}{\partial x}\right)$|Rychlost s jakou roste tok tepla podél tyče.|
|$\displaystyle-\frac{\partial}{\partial x}\left(-k\frac{\partial T}{\partial x}\right)$|Rychlost s jakou klesá tok tepla podél tyče. Toto teplo zůstává v daném místě tyče a projeví se nárůstem teploty v tomto místě.|
|$\color{red}\displaystyle\frac{\partial}{\partial x}\left(k\frac{\partial T}{\partial x}\right)$|Upravený výraz z předchozího řádku. Rychlost s jakou klesá tok tepla podél tyče.|
|Rovnice vedení tepla|Červené výrazy jsou si úměrné.|

```{prf:remark}
:nonumber:
Vyřešit rovnici vedení tepla je bohužel možné jenom v poměrně speciálních případech, které jsou z praktického hlediska málo významné. Existuje však řada numerických metod jak tuto rovnici vyřešit přibližnými metodami. Tato rovnice je potom "schována" například v softwarech umožňujících vizualizovat tepelné namáhání v okolí kritických prvků staveb, jako jsou okna. Všimněte si univerzálnosti této rovnice. Stejná rovnice, jakou můžeme použít pro posouzení teplotního komfortu ve stavbě, dokáže modelovat například vliv stromu na tepelnou pohodu v městském prostředí nebo prostup tepla do dřeva při jeho tepelné modifikaci.
```

### Jak dlouho se deska prohřívá

Rovnici vedení tepla umíme použít i bez řešení. Odhadneme, jak doba prohřátí závisí na tloušťce desky.

Uvažujme desku tloušťky $L$ z homogenního materiálu s konstantní tepelnou vodivostí $k$. Konstantu můžeme vytknout před derivaci a po vydělení $\rho c$ má rovnice tvar
$$\frac{\partial T}{\partial t}=\alpha\frac{\partial^2T}{\partial x^2},\qquad \alpha=\frac{k}{\rho c}.$$
Veličina $\alpha$ se nazývá *součinitel teplotní vodivosti* a má jednotku $\mathrm m^2/\mathrm s$. 

Polohu budeme měřit v násobcích tloušťky, $X=\frac xL$. Povrchy každé desky, tenké i silné, jsou potom v bodech $X=0$ a $X=1$ a střed v bodě $X=\frac12$. Podle pravidla pro derivaci složené funkce je
$$\frac{\partial T}{\partial x}=\frac1L\frac{\partial T}{\partial X},\qquad \frac{\partial^2T}{\partial x^2}=\frac1{L^2}\frac{\partial^2T}{\partial X^2}.$$
Po dosazení a vynásobení $\frac{L^2}{\alpha}$ dostáváme
$$\frac{L^2}{\alpha}\frac{\partial T}{\partial t}=\frac{\partial^2T}{\partial X^2}.$$
Zbylé konstanty odstraníme volbou jednotky času. Zavedeme $\tau=\frac{\alpha t}{L^2}$ a rovnice má tvar
$$\frac{\partial T}{\partial \tau}=\frac{\partial^2T}{\partial X^2}.$$
Veličiny $X$ a $\tau$ nemají fyzikální jednotku. Postup se nazývá *nondimenzionalizace*, $\tau$ je *bezrozměrný čas* neboli *Fourierovo číslo*. Zobecnění tohoto postupu uvidíme v následující části o Buckinghamově $\Pi$-teorému.

V nové rovnici není ani tloušťka, ani materiál. Mají-li dvě desky stejnou počáteční teplotu a stejnou teplotu povrchů, mají ve stejném bezrozměrném čase stejné rozložení teploty. Skutečný čas je
$$t=\tau\,\frac{L^2}{\alpha},$$
doba prohřátí tedy roste s *druhou mocninou* tloušťky.

**Příklad (dvojnásobná tloušťka).** Deska tloušťky $2L$ ze stejného materiálu potřebuje čas
$$\tau\,\frac{(2L)^2}{\alpha}=4\,\tau\,\frac{L^2}{\alpha}.$$
**Dvojnásobně široká deska se uvnitř prohřívá čtyřikrát pomaleji.** Názorně: teplo má do středu dvakrát delší cestu a při stejném rozdílu teplot je spád teploty poloviční, takže teče dvakrát pomaleji. Navíc musí ohřát dvakrát více materiálu.

**Příklad (dřevo).** Pro dřevo s $k=0{,}12\,\mathrm{W/(m\,K)}$, $\rho=450\,\mathrm{kg/m^3}$ a $c=1600\,\mathrm{J/(kg\,K)}$ je $\alpha\approx1{,}7\cdot10^{-7}\,\mathrm{m^2/s}$. Z řešení rovnice plyne, že teplota uprostřed urazí $90\,\%$ cesty k teplotě povrchu při $\tau\approx0{,}26$. U desky tloušťky $20\,\mathrm{mm}$ je to asi $10$ minut, u desky tloušťky $40\,\mathrm{mm}$ asi $41$ minut.

**Poznámka (kdy odhad platí).** Předpokládáme stejný materiál s konstantními vlastnostmi, ohřev z obou stran a předepsanou teplotu povrchu. Pokud teplo na povrch přechází ze vzduchu pomalu, je závislost na tloušťce slabší. Někdy se v definici $\tau$ používá polovina tloušťky (viz poznámka o sudosti na začátku přednášky). Změní se tím hodnota $\tau$, závěr o čtyřnásobném čase ne.

## Buckinghamův $\Pi$-teorém

https://youtu.be/C4_3IbbLpiI

\iffalse

<div class='obtekat'>

```{figure} trinity.jpg
Nejslavnější aplikace rozměrové analýzy a Buckinghamova $\Pi$-teorému je odhad energie atomové bomby Trinity. Energie (20kt TNT) byla přísně tajná, ale pomocí rozměrové analýzy a veřejně publikované fotky v časopise Life ji G. I. Taylor odhadl na 22kt TNT bez složitých výpočtů. Zdroj: http://chalkdustmagazine.com/features/the-buckingham-pi-theorem-and-the-atomic-bomb/
```

</div>

\fi

Naučíme se, že některé vztahy mezi veličinami se dají určit z
fyzikálních jednotek těchto veličin.

U prohřívání desky jsme sloučili čas, tloušťku a materiálovou konstantu do jediné bezrozměrné veličiny $\tau=\frac{\alpha t}{L^2}$. Vycházeli jsme přitom z rovnice vedení tepla. Buckinghamův $\Pi$-teorém tento postup zobecňuje: počet bezrozměrných veličin určíme jenom z fyzikálních jednotek, i když rovnici popisující děj neznáme.

Existují tělesa, která jsou závislá jenom na jednom délkovém parametru
a pokud tento délkový parametr zvětšíme $k$-krát, povrchy a obsahy na
tomto tělese se zvětšují $k^2$-krát a objemy $k^3$-krát. To je princip
známý z elementární matematiky jako podobnost. Proto objem koule o
poloměru $r$ je objem koule o jednotkovém poloměru vynásobený faktorem
$r^3$ a analogické tvrzení platí i pro krychli. Podobnost nacházíme i
v živé přírodě. Výrazná je například u ryb, kdy velká ryba je často
tvarově blízká zvětšené malé rybě (viz S. Vogel, Comparative
biomechanics, kap. 3). V technických aplikacích najdeme stejný princip
u skladování sypkého materiálu (písek nasypaný na hromadu zaujme tvar
kužele, úhel u vrcholu je daný vlastnostmi písku) nebo vyprazdňování
nádrže ve tvaru trychtýře (tekutina má tvar kužele s úhlem u vrcholu
daným trychtýřem).

Rozšíření myšlenky podobnosti je rozměrová analýza. Ta je založená na poznatku,
že fyzikální zákony je možno vyjadřovat v různých jednotkách. Formální
postup umožňuje například následující věta.

```{prf:theorem} Buckinghamův Pi-teorém
:nonumber:
 Rovnici $$F_0(x_1,x_2,\dots,x_n)=0,$$ resp. $$x_1=F(x_2,\dots,x_n),$$ která vyjadřuje fyzikální zákon a obsahuje
$n$ veličin (včetně fyzikálních a materiálových konstant) vyjádřených pomocí $m$ základních
jednotek je možno zapsat jako rovnici vyjádřenou pomocí $(n-m)$
bezrozměrných parametrů, tj. $$f_0(\pi_1,\pi_2,\dots,\pi_{n-m})=0,$$
nebo
$$\pi_1=f(\pi_2,\dots,\pi_{n-m}).$$
```


Formální tvar a metoda výběru bezrozměrných parametrů jsou v tuto
chvíli pro nás poměrně komplikované a proto bude nejjednodušší si
problematiku ukázat na příkladech. Jejich hlavním smyslem je to, že
vztah mezi veličinami odhalíme (až na detaily typu multiplikativní
konstanta) jenom z fyzikálních jednotek, bez hlubší znalosti
fyzikálního pozadí. Stačí identifikovat relevantní parametry.

**Příklad (vztah mezi rychlostí, dráhou a dobou u pohybu konstantní rychlostí).** U pohybu konstantní rychlostí jsou relevantní parametry rychlost $v$ v kilometrech za hodinu, doba $t$ v hodinách a dráha $s$ v kilometrech. To jsou tři veličiny vyjádřené pomocí dvou základních jednotek. Existuje tedy jediná bezrozměrná veličina, pomocí které je možno zapsat souvislost mezi parametry pohybu. Tu je možno sestavit jediným možným způsobem (až na případné mocniny) a to ve tvaru $$\pi_1=\frac{vt}{s}.$$ Podle Buckinghamova teorému tato veličina musí být konstantní, tj. musí platit $\frac{vt}{s}=k$ pro nějakou konstantu $k$. Prozkoumáním modelového případu, kdy rychlost, dráha i čas jsou jednotkové, vidíme, že konstanta musí být rovna jedné a proto platí $$\frac{vt}{s}=1.$$ Odsud již snadno nalezneme $v=\frac{s}{t}$ a další variace vzorce pro rovnoměrný pohyb tak jak je známe ze základní školy.

**Příklad (doba prohřátí desky).** Vraťme se k době $t$, za kterou teplota uprostřed desky urazí $90\,\%$ cesty k teplotě povrchu. Relevantní parametry jsou doba $t$ v sekundách, tloušťka $L$ v metrech a součinitel teplotní vodivosti $\alpha$ v metrech čtverečních za sekundu. To jsou tři veličiny a dvě základní jednotky. Existuje tedy opět jediná bezrozměrná veličina, $$\pi_1=\frac{\alpha t}{L^2},$$ a ta musí být konstantní. Odsud $$t=k\frac{L^2}{\alpha}$$ pro nějakou konstantu $k$. Dostali jsme stejný závěr jako z rovnice vedení tepla: doba prohřátí roste s druhou mocninou tloušťky. Samotnou hodnotu $k\approx 0{,}26$ rozměrová analýza neprozradí, k tomu je nutné rovnici vyřešit.

**Příklad (vztah mezi objemem a povrchem koule).** Pro nalezení
přepočtu mezi objemem koule $V$ (v metrech krychlových) a povrchem
koule $S$ (v metrech čtverečních) máme $n=2$ (veličiny $S$ a $V$) a
$m=1$ (jediná základní jednotka metr). Tedy platí $n-m=1$ a vztah se
dá zapsat pomocí jedné bezrozměrné veličiny. Pro tuto veličinu
existuje jenom jediná možná varianta: $\pi_1=V^2 S^{-3}$. Potom je
funkce $f$ konstantní a pro nějakou hodnotu $k$ platí $$V^2 S^{-3}=k$$
a odsud $$V^2=k S^{3}.$$ Tedy vhodné mocniny objemu a obsahu jsou si
úměrné. Tento výsledek je možné získat i kombinací vzorců $V=\frac 43
\pi r^3$ a $S=4\pi r^2$, ovšem je nutná znalost těchto vzorců a
provedení netriviálního množství matematických výpočtů. Jako výsledek
takové detailnější analýzy bychom navíc věděli, jaká je hodnota
konstanty úměrnosti $k$. My jsme si však chtěli ukázat dosažení
výsledku s minimální námahou a s minimálními vstupními znalostmi,
abychom podobný postup mohli používat i v jiných případech, kdy
alternativní postup nemáme k dispozici.

\iffalse

<div class='obtekat'>

```{figure} strom_praha_2019.jpg
Vánoční strom pro Prahu v prosinci 2019. Ořezání průměru kmene na polovinu sníží tuhost kmene cca 16-krát (za předpokladu homogenity, ve skutečnosti je to ještě výraznější). Vánoční strom v Praze proto musí držet ocelová lana. Zdroj: Pražský deník
```

```{figure} nosniky_unod.jpg
Nosníky obdélníkového průřezu. Trojnásobný nosník má devětkrát větší tuhost než nosníky tři. Slepením tří nosníků k sobě zvýšíme tuhost devětkrát ve srovnání s případem, kdy bychom je na sebe volně položili.
```

</div>

\fi

**Příklad (tuhost nosníků čtvercového a kruhového průřezu).** Veličinou ovlivňující tuhost nosníku při
daném materiálovém složení je kvadratický moment průřezu $I$ v
jednotkách metr na čtvrtou. Pokud je průřez nosníku daný jenom jedním
délkovým parametrem $a$ (například čtvercový nebo kruhový průřez),
máme stejný případ jako výše, kdy počet parametrů o jedničku převyšuje počet základních jednotek: $n=2$ a $m=1$. Vztah mezi
kvadratickým momentem průřezu $I$ a rozměrem $a$ se dá vyjádřit pomocí jedné bezrozměrné veličiny a  máme vlastně jenom jedinou možnost jak tuto veličinu sestavit: $$\pi_1=\frac {I}{a^4}.$$ Stejně jako v předchozím
příkladě existuje konstanta $k$ taková, že $\frac I{a^4}=k,$ tj. $$I=ka^4.$$ Po seznámení se
s dvojným integrálem uvidíme, že pro čtvercový průřez o straně čtverce
$a$ je $k=\frac 1{12}.$

**Příklad (tuhost nosníků obdélníkového průřezu).** Budeme pokračovat
v předchozím příkladě. Pro obdélníkový průřez o rozměrech $w$ krát $h$
je $n=3$ (tři veličiny $w$, $h$, $I$) a $m=1$ (jediná základní
jednotka metr). Pokud však víme, že dva nosníky vedle sebe se
prohýbají stejně, jako by byly spojeny, víme, že mezi $I$ a $w$ musí
být přímá úměrnost. Proto můžeme místo kvadratického momentu průřezu
pracovat s kvadratickým momentem na jednotku šířky $\frac Iw$ v
jednotkách metr na třetí a potom stejně jako v minulém případě
existuje konstanta $k$ taková, že $\frac Iw=kh^3,$ tj. $$I=kwh^3.$$ To
je přesně v souladu s tvrzením, které jsme použili v příkladu s
maximalizací tuhosti nosníku obdélníkového průřezu, kdy jsme tvrdili,
že mírou tuhosti je součin $wh^3$.

Pokud více nosníků pokládáme na sebe nebo vedle sebe, tuhost se
sčítá. Pokud nosníky vedle sebe slepíme bočními hranami, nic se
nezmění, protože na spoji není žádné tahové napětí. Tuhost tedy roste
lineárně s šířkou. Pokud tři nosníky položíme na sebe, vzroste tuhost
na trojnásobek jednoho nosníku.  Tuhost nosníku však také roste se
třetí mocninou výšky.  Nosníky položené na sebe a slepené se chovají
jako jediný nosník. Pokud tři nosníky slepíme nebo spojíme hřebíky,
vzroste tuhost $3^3$-krát, tj. 27-krát v porovnání s jediným
nosníkem. Tři spojené nosníky mají tedy devítinásobnou tuhost v
porovnání se třemi na sobě volně položenými.

## Vektorové funkce, gradient

https://youtu.be/trdMQ6WOGlk

Výstupem vektorové funkce je vektor. Vstupem je buď reálné číslo (funkce jedné proměnné), nebo vektor. V prvním případě se jedná o parametrickou křivku v [rovině](https://sagecell.sagemath.org/?z=eJxTVghILErMTS0pykzOrlSoSkxJzEtUyC7KLMtO5OXi5SqxLUss0lAvUdfk5SqAq4wvyMkv0YhOzi_WKNHUUSjOzAPSsToKGgY6BZmamgDCkhs_&lang=sage&interacts=eJyLjgUAARUAuQ==) nebo v [prostoru](https://sagecell.sagemath.org/?z=eJxTVghILErMTS0pykzOrlSoSkxJzEtUyC7KLMtO5OXi5SqxLUss0lAvUdfk5SqAq4wvyMkvMU7RiC7RSs4v1ijR1FEo0SrOzAOxSmJ1FDQMdMy0CjI1NQHngx4S&lang=sage&interacts=eJyLjgUAARUAuQ==), ve druhém případě bývá zpravidla na vstupu stejný počet veličin jako na výstupu a jedná se o vektorové pole (každému bodu v rovině je přiřazen [rovinný vektor](https://sagecell.sagemath.org/?z=eJyr0KnUqbItSyzSUK9QqFSoUtfk5SrIyS-JL0tNLskvik_LTM1J0dDQrdSp0NRR0KjQ0TXUMQSxKqGsxOICoMr4osSSzHxbQ00A7BcYPA==&lang=sage&interacts=eJyLjgUAARUAuQ==) nebo každému bodu v prostoru je přiřazen prostorový vektor). Vektory zapisujeme pomocí jejich komponent následovně.
$$\vec F=(P,Q,R)=P\vec i+Q\vec j+R\vec k = P\vec e_1+Q\vec e_2+R\vec e_3$$

### Gradient

Pokud nerovnoměrnost v prostorovém rozložení skalární veličiny iniciuje nějaký děj, je nutné znát směr, ve kterém tato veličina roste nebo klesá. To jsme viděli například u rovnice vedení tepla, kde nerovnoměrnost v prostorovém rozložení teploty dává vznik toku tepla. V jednorozměrném případě byla situace jednoduchá a stačí se řídit znaménkem derivace. Ve dvourozměrném nebo trojrozměrném případě je bohužel situace složitější ale i zde máme nástroj pro detekci směrů ve kterých veličina roste nebo klesá a také intenzity tohoto růstu nebo poklesu.

```{prf:definition} Gradient
:nonumber:
 Buď $f(x,y)$ funkce dvou proměnných, která má
parciální derivace. *Gradientem* funkce $f$ rozumíme
vektor
$$\nabla f:=\left(\frac{\partial f}{\partial
    x},\frac{\partial f}{\partial y}\right).$$
```


**Poznámka.** Formálně též často píšeme
$$\left(\frac{\partial}{\partial x},\frac\partial{\partial y}\right)f,$$
kde
$\nabla=\left(\frac{\partial}{\partial x},\frac\partial{\partial
    y}\right)$ je operátor, se kterým pracujeme jako s
vektorem. Nazývá se *nabla* nebo *Hamiltonův operátor*. 

```{prf:remark} Fyzikální význam gradientu
:nonumber:
 Gradient skalární veličiny $f$ je vektorová veličina, která vyjadřuje směr a intenzitu maximálního růstu veličiny $f$. Přesněji, výsledkem gradientu je vektor ve směru maximálního růstu veličiny $f$. Délka tohoto vektoru je nárůst veličiny $f$ na intervalu jednotkové délky. Pro rovnoměrně rozloženou veličinu  v prostoru (konstantní) je gradient nulový. Proto je možné gradient chápat jako míru nerovnoměrného rozložení veličiny v prostoru. Řada fyzikálních dějů probíhá tak, že tato nerovnoměrnost vyvolá proudění, které se snaží tuto nerovnoměrnost vyrovnat, například vedení tepla nebo difuze. V praxi nás proto většinou zajímá směr maximálního poklesu, tj. záporně vzatý gradient, $-\nabla f$.
```

````{prf:algorithm} Lineární aproximace rovinné transformace
:class: dropdown

```{rubric} Lineární aproximace rovinné transformace
:heading-level: 3
```

Následující pasáže jsou motivací pro tematický celek, kterému se
začneme věnovat na další přednášce.

<div class='obtekat'>

```{figure} deformace.png
Působením síly se element materiálu může posunout, rotovat, deformovat. Tuto změnu potřebujeme zachytit. Zdroj: https://physics.stackexchange.com/questions/311716/geometric-derivation-of-the-infinitesimal-strain-tensor/311744
```

</div>

Rozšiřují lineární aproximaci na případ, kdy chceme
popsat transformaci roviny. Protože v tomto případě pracujeme se dvěma
souřadnicemi, je nutno uvažovat dvě funkce (pro každou souřadnici
jednu funkci) a každá funkce závisí na dvou proměnných (na obou
souřadnicích). Popis, který si představíme, využijeme při popisu
mechanického namáhání při odvození veličin, na nichž je založen obecný
Hookův zákon dávající do souvislosti deformaci materiálu a působení
vnější síly.

Lineární aproximaci funkce jedné proměnné můžeme zapsat ve tvaru
$$f(x+\Delta x)\approx f+\frac{\mathrm df}{\mathrm dx}\Delta x,$$
kde na pravé straně pro stručnost nevypisujeme závislost na
$x$. Podobně můžeme zapsat lineární aproximaci pro funkci dvou
proměnných $x_{1}$ a $x_{2}$ ve tvaru
$$
f(x_{1}+\Delta x_{1}, x_{2})\approx f +\frac{\partial f}{\partial x_{1}}\Delta x_{1},\qquad
f(x_{1}, x_{2}+\Delta x_{2})\approx f +\frac{\partial f}{\partial x_{2}}\Delta x_{2}.
$$

Uvažujme nyní mechanické namáhání, kdy se těleso posunuje, rotuje a
deformuje vlivem působení vnější síly a bod $(x_{1}, x_{2})$ se
posune o $(u_{1}(x_{1},x_{2}),u_{2}(x_{1},x_{2})).$
Pomocí lineárních
aproximací
$$
\begin{aligned}
  u_{1}(x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2})&\approx u_{1}+\frac{\partial u_{1}}{\partial x_{1}}\Delta x_{1}+\frac{\partial u_{1}}{\partial x_{2}}\Delta x_{2}\\
  u_{2}(x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2})&\approx u_{2}+\frac{\partial u_{2}}{\partial x_{1}}\Delta x_{1}+\frac{\partial u_{2}}{\partial x_{2}}\Delta x_{2}
  \end{aligned}
$$
dostáváme aproximace této transformace. Při
transformaci ve $3D$ je situace podobná, jenom jsou zde další členy
od třetích souřadnic. Aby se situace nestala nepřehlednou, je klasický
způsob zápisu neudržitelný. Nástroj pro přehlednou formulaci lineární
aproximace dostaneme k dispozici později po probrání maticového počtu
a maticového násobení. Poté budeme díky lineární aproximaci schopni
zformulovat souvislost mezi deformací a působením vnější síly.

Za výše uvedenou lineární aproximaci však platíme jistou daň. Lineární
zobrazení mimo jiné transformuje přímky na přímky, rovnoběžky na
rovnoběžky, střed úsečky na střed úsečky. Deformaci, která tyto
podmínky nesplňuje, tím pádem nemůžeme podchytit. Lineární aproximace
je přesná jenom pro relativně malé deformace. Proto se také výsledný
produkt, ke kterému se v průběhu semestru dopracujeme, nazývá tenzor
malých deformací.

````

## Shrnutí, hlavní myšlenky

\iffalse

<div class='obtekat'>

```{figure} ../message.jpg
A jaká je hlavní message? Zdroj: pixabay.com
```

</div>

\fi

* V případě nutnosti umíme rozšířit derivace i do světa funkcí více proměnných. Děláme to tak, že sledujeme rychlost změny způsobenou vždy změnou jenom jedné veličiny. Proto příslušné derivace nazýváme parciální. (Parciální znamená v tomto smyslu částečný.)
* Rovnice vedení tepla je bilance: teplo, které se z toku ztratí, zvýší v daném místě teplotu. I bez řešení z ní vhodnou volbou jednotek zjistíme, že doba prohřátí roste s druhou mocninou tloušťky. Dvojnásobně široká deska se prohřívá čtyřikrát pomaleji.
* Silným nástrojem dokáží být i jednodušší postupy, jako například rozměrová analýza reprezentovaná Buckinghamovým $\Pi$ teorémem.

