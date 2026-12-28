# Citlivost a lineární aproximace

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Police má mít tloušťku $18\,\mathrm{mm}$, ale výrobce dodal desku o tři desetiny milimetru tenčí. Vadí to? A který rozměr je třeba hlídat nejpřísněji?

Po této přednášce budete umět

* odhadnout pomocí derivace, co způsobí malá změna vstupní veličiny,
* poznat, kdy takový odhad přestává stačit,
* porovnat vliv několika veličin najednou a určit, která rozhoduje,
* vysvětlit, co znamená druhá derivace a k čemu slouží Newtonova metoda.
```

```{admonition} Připomenutí derivací z ptačí perspektivy

S využitím aparátu derivací jsme v minulé přednášce poznali a naučili nebo naučíme se ve cvičení řešit úlohy tří základních různých typů:

1. *K funkci najdi její derivaci, tj. rychlost změny.* Toto je klasické derivování, případně doplněné o slovní interpretaci derivace. Použijeme vzorce a jedná se o čistě manuální dovednost. Vstupem je funkce, výstupem její derivace a případně slovní interpretace této derivace. Příkladů je spousta na webu i v učebnicích.
1. *Ze zadaného vztahu mezi dvěma veličinami najdi vztah mezi rychlostmi změn těchto veličin.* Jako vedlejší produkt mimo jiné využíváme dovednosti derivování z předchozího bodu a vždy derivujeme složenou funkci: vzorec vyjadřující jednu veličinu pomocí druhé je vnější složka a druhá veličina, resp. její závislost na čase, je složka vnitřní. Vstupem je vztah mezi veličinami a rychlost, s jakou se jedna z veličin mění, výstupem je rychlost, s jakou se mění veličina druhá.
1. *Ze zadaného slovního popisu nějakého děje sestav matematický model.* Ve slovním modelu je zmíněna rychlost, tu matematicky přepisujeme jako derivaci a tato rychlost je v nějaké relaci s ostatními veličinami. Odsud sestavujeme rovnici. Vstupem je mechanismus popisující vývoj systému, výstupem matematický model ve formě rovnice obsahující neznámou funkci popisující stav systému a její derivaci. V průběhu semestru se takovéto rovnice naučíme řešit, nejprve se však detailněji koukneme na to, abychom poznali i další role derivace.
```

## Jak citlivě? Reakce na změnu vstupu

https://youtu.be/uKO6IZwraOQ

manimp:Chyby|Derivace ukazuje, jak citlivě funkční hodnoty reagují na změny ve vstupních datech. Pokud jsou například vstupní data pro funkci produktem nějakého měření, zjistíme, jak se nepřesnosti v tomto měření projeví na nepřesnostech vypočtených funkčních hodnot.

V minulé přednášce jsme derivaci četli jako rychlost. Nahlížíme-li derivaci v bodě z hlediska citlivosti reakce funkce na změnu vstupních dat, udává, jaký vliv má jednotková změna ve vstupních datech na změnu funkční hodnoty. Pokud změna ve vstupních datech není jednotková, ale násobek jednotkové změny, je i odezva násobná.

```{prf:remark} Derivace jako měřítko citlivosti
:nonumber:
Změní-li se $x$ z hodnoty $x_0$ o malou hodnotu $\Delta x$, změní se funkce přibližně o
$$\Delta f\approx f'(x_0)\,\Delta x.$$
Tato aproximace je použitelná pro malé hodnoty $\Delta x$.
```

Co se rozumí malou hodnotou $\Delta x$, závisí na více faktorech, například i na tom, jak se funkce „vzpírá“ tomu, být aproximována výrazem úměrným $\Delta x$. Na konkrétních číslech to uvidíme níže u police.

Celým semestrem nás bude provázet jednoduchá police.

```{admonition} Police
Deska délky $L=800\,\mathrm{mm}$, šířky $b=250\,\mathrm{mm}$ a tloušťky $h=18\,\mathrm{mm}$ leží na koncích na podpěrách. Je z materiálu s modulem pružnosti $E=2500\,\mathrm{MPa}$, což řádově odpovídá dřevotřísce. Nese rovnoměrné zatížení $q=0{,}3\,\mathrm{N}/\mathrm{mm}$, asi $24\,\mathrm{kg}$ knih. Největší průhyb je uprostřed a mechanika pro něj dává vzorec

$$w=\frac{5qL^4}{32Ebh^3}.$$ (police-pruhyb)
```

Odkud vzorec pochází, uvidíme v přednáškách o integrálu. Zatím ho použijeme hotový. Nezapočítává *dotvarování*, tedy to, že průhyb desek na bázi dřeva při trvalém zatížení postupně roste.

(pr-derivace-ii-pruhyb-police-z-tenci-desky)=
**Příklad (tenčí deska).** Jak se změní průhyb police, bude-li deska o $0{,}3\,\mathrm{mm}$ tenčí?

**Řešení.** Všechny veličiny kromě $h$ jsou konstantní. Po dosazení
$$w(h)=\frac{30\,720}{h^3}=30\,720\,h^{-3},\qquad w(18)\approx 5{,}27\,\mathrm{mm},$$
kde $h$ i $w$ jsou v milimetrech. Derivace je
$$\frac{\mathrm dw}{\mathrm dh}=30\,720\cdot(-3)h^{-4}=-\frac{92\,160}{h^4},\qquad w'(18)\approx-0{,}88.$$
Každý milimetr tloušťky navíc tedy sníží průhyb zhruba o $0{,}88\,\mathrm{mm}$. Pro $\Delta h=-0{,}3\,\mathrm{mm}$ vychází
$$\Delta w\approx-0{,}88\cdot(-0{,}3)\approx 0{,}26\,\mathrm{mm}.$$
Průhyb vzroste z $5{,}27$ na $5{,}53\,\mathrm{mm}$. Přesný výpočet dává $w(17{,}7)=5{,}54\,\mathrm{mm}$.

```{prf:remark} Smysl předchozího příkladu
:nonumber:
Proč nepočítáme přesně? Stačila by selská logika a změna funkce $w=\frac k{h^3}$ by byla

$$\Delta w=\frac k{(h+\Delta h)^3}-\frac k{h^3}.$$ (2.2)

Odpověď je překvapivá: pomocí derivací je vyjádření změny v naprosté většině případů jednodušší. V tomto našem případě máme
$$\Delta w\approx -\frac{3k}{h^4}\Delta h,$$
což je na další práci mnohem příjemnější výraz než rozdíl dvou zlomků {eq}`2.2`. Změna průhybu je přímo úměrná změně tloušťky a číslo $-0{,}88$ milimetru na milimetr platí pro všechny malé odchylky najednou.

Skutečnost, že vzorec platí pouze pro malé $\Delta h$, nás nijak neomezuje. Většinou se tento aparát používá tam, kde se chyba limitním přechodem „stáhne na nulu“. Navíc ukazujeme koncept. *Důležité je si z příkladu odnést, že derivace umožní analyzovat, jak vypočítané veličiny reagují na změny ve vstupních datech. Výsledkem může být například maximální teoretická přesnost, se kterou je možné vypočítat výslednou veličinu při vstupních datech zatížených chybou nebo nějakým způsobem nejistých (zákon šíření chyb).*
```

(pr-derivace-ii-rust-stromu-a-pruhyb-nosniku)=
````{prf:algorithm} Další příklady: průhyb nosníku a růst stromu
:class: dropdown

**Příklad.** Nosník výšky $h$, šířky $a$ a délky $L$ je uprostřed
  zatížený silou $F$. Průhyb $s$ uprostřed nosníku je dán vztahem
  
  $$s=\frac {F L^3}{4Eah^3},$$  (2.1)
  
  kde $E$ je materiálová
  konstanta. Pro $h=20\,\mathrm{cm}$ je průhyb
  $s=10\,\mathrm{cm}$. Zjistěte, jak se průhyb mění při změnách výšky nosníku. Odhadněte, jak se průhyb změní, pokud se $h$ sníží na
  $18\,\mathrm{cm}$?

**Řešení.** Relevantními veličinami jsou $s$ a $h$ a vzorec je tedy
možno shrnout do tvaru $$s=\frac k{h^3},$$ kde $k$ je konstanta
charakterizující danou situaci. Pro zadané hodnoty výšky a průhybu
vychází konstanta $$k=s h^3=10\times 20^3=80\,000.$$ Vzorec {eq}`2.1` tedy
redukujeme na $$s={80\,000}{h^{-3}}.$$ Derivováním obdržíme
$$\frac{\mathrm ds}{\mathrm dh}=80\,000\times(-3)
h^{-4}=-\frac{3\times 80\,000}{h^4}.$$ Změna výšky nosníku je $$\Delta
h=18-20=-2\,\mathrm{cm}$$ a tomu odpovídá změna průhybu $$\Delta
s=-\frac{3\times 80\,000}{(20)^4}(-2)=3\,\mathrm{cm}.$$ Průhyb se tedy
zvětší o $3\,\mathrm{cm}$.

**Příklad (růst stromu).** Strom má v roce 2019 výšku 3 metry a roste
  rychlostí 0.5 metru za rok. V roce $x$ je jeho výška dána vzorcem
  $$h(x)=3+0.5(x-2019).$$

````

## Lineární aproximace

https://youtu.be/-3h53Ivl_Pc

V následujících pasážích se budeme věnovat lineární aproximaci funkce. To je nahrazení funkce s jakkoli složitým funkčním předpisem funkcí s tím nejjednodušším možným předpisem: lineární funkcí. Tím se pochopitelně dopouštíme jisté nepřesnosti a je to něco za něco: k popisu úlohy máme poté k dispozici jednodušší funkce, ale výpočty jsou zatíženy chybou. Někdy tato chyba může být tak velká, že je idea lineární aproximace naprosto nepoužitelná. Ale jindy se jedná o nástroj, který prakticky neřešitelnou úlohu převede na úlohu snadno zvládnutelnou. Linearizace nelineárních úloh je jedním ze základních inženýrských postupů. V mnoha případech dává samotná dobré výsledky a řeší zadaný problém, v jiných případech slouží jako odrazový můstek ke zvládnutí nelineárního problému.

Princip je neuvěřitelně jednoduchý: odhad změny z předchozího odstavce přičteme k funkční hodnotě a tím máme odhad funkční hodnoty po změně.

```{prf:theorem} Lineární aproximace
:nonumber:
Buď $f$ funkce, která má v bodě $x_0$ derivaci. Pro $x$ blízké k $x_0$ platí přibližný vzorec
$$f(x)\approx f(x_0)+f'(x_0)(x-x_0),$$
neboli
$$f(x+\Delta x)\approx f(x)+f'(x)\,\Delta x.$$
```

```{prf:remark} Slovní interpretace vzorce pro lineární aproximaci
:nonumber:
 Výše uvedený vzorec není těžké rozšifrovat.

* Veličina $f(x)$ je funkční hodnota v bodě $x$, tu chceme odhadnout.
* Veličina $f(x_0)$ je známá funkční hodnota v bodě $x_0$, to je
výchozí bod pro odhad.
* Veličina $f'(x_0)$ je rychlost změny, tedy odhad změny veličiny $f$ způsobený jednotkovou změnou vstupních dat (zvýšení hodnoty $x_0$ o jednotku). Tento faktor ještě v dalším kroku musíme přizpůsobit tomu, že změna vstupních dat není jednotková, což uděláme s využitím přímé úměrnosti.
* Veličina $f'(x_0)(x-x_0)$ je odhad změny veličiny $f$ vyvolané
změnou veličiny $x$ z $x_0$ o $\Delta x=x-x_0$ tak, jak jsme jej
používali výše.
```

```{prf:remark} Význam vzorce pro lineární aproximaci
:nonumber:

* Vzorec umožňuje nahradit složitý funkční předpis předpisem jednodušším (lineární funkce jsou jedny z nejtriviálnějších). 
* K použití vzorce stačí znát jeden bod grafu a funkční hodnotu a hodnotu derivace v tomto bodě.
* Aproximace je pouze lokální, použitelná pouze v určitém okolí uvažovaného bodu. Jak velké toto okolí může být a jaké chyby se dopouštíme při lineární aproximaci je různé pro různé funkce. Obecně platí, že čím blíže jsme k bodu $x_0$, tím je tato aproximace přesnější.

```

**Aproximace platí jen v okolí výchozího bodu.** Ukažme si to na polici.

|Tloušťka $h$|Lineární odhad průhybu|Přesný průhyb|
|---:|---:|---:|
|17,7 mm|5,53 mm|5,54 mm|
|20 mm|3,51 mm|3,84 mm|
|25 mm|−0,88 mm|1,97 mm|

Pro tři desetiny milimetru je odhad výborný a pro dva milimetry ještě použitelný. Pro sedm milimetrů dává nesmysl, protože police se nemůže prohnout nahoru.

```{figure} police_tecna.png
Průhyb police v závislosti na tloušťce desky a jeho lineární aproximace v bodě $h=18\,\mathrm{mm}$. V blízkosti bodu dotyku obě čáry splývají, dál se rozcházejí.
```

\iffalse

<div class='obtekat'>

```{figure} linapprox.svg
Následující obrázek demonstruje skutečnost, že lineární aproximace je pouze lokální. Funkce sinus má nelineární graf a žádná lineární funkce ji nemůže aproximovat na celém definičním oboru. Pokud se však zaměříme na malý kousek grafu (žlutý obdélník), je lineární aproximace možná a použitelná.
```

</div>

\fi

Lineární aproximace funkce je vlastně aproximace tečnou. Protože 
pojem tečna ze střední školy chápeme jenom intuitivně, můžeme nyní pomocí
derivace tečnu dokonce definovat. Z geometrického pohledu je tečna přímka
bodem $[x_0,f(x_0)]$, která má směrnici $f'(x_0)$. Proto se o derivaci
často mluví jako o směrnici tečny.

```{prf:definition} Tečna
:nonumber:
 Nechť $f$ je funkce, která má v bodě $x_0$ derivaci $f'(x_0)$. Přímka $$y=f(x_0)+f'(x_0)(x-x_0)$$ se nazývá *tečna ke grafu funkce* $f$ v bodě $x_0$.
```

Derivace je tedy směrnice tečny a tečna udává směr křivky v daném bodě. Díky souvislosti derivace s tečnou je derivace jedinečným nástrojem při popisu vlastností křivek. Příslušná oblast se nazývá diferenciální geometrie a je to jakási oblast mezi geometrií a diferenciálním počtem.

**Příklad (užitečné aproximace pro malá $x$).** Pro výchozí bod $x_0=0$ dostáváme
$$\sin x\approx x,\qquad \cos x\approx 1,\qquad (1+x)^n\approx 1+nx.$$
Odvodíme třetí z nich. Pro $f(x)=(1+x)^n$ je $f'(x)=n(1+x)^{n-1}$, takže $f(0)=1$ a $f'(0)=n$. První dva vzorce platí pro úhly v radiánech a použijeme je u malých pootočení.

manim:Linearni_aproximace|aOvVJzeWy3o|Lineární aproximace může pomoci zjednodušit komplikované funkční vztahy v případě, kdy vstupní data nejsou příliš variabilní.

(pr-derivace-ii-gravitace-a-kineticka-energie)=
````{prf:algorithm} Lineární aproximace ve fyzikálních zákonech: gravitace a kinetická energie
:class: dropdown

Mnoho důležitých aplikací vzorců pro malá $x$ ve fyzice je na webu [fyzikální olympiády](http://fyzikalniolympiada.cz/studijni-texty) v dokumentu [Aproximace ve fyzikálních úlohách](http://fyzikalniolympiada.cz/texty/aproxim.pdf).

\iffalse

<div class='obtekat'>

```{figure} chimborazo.jpg
Vrcholek hory Chimborazo je místo nejvzdálenější od středu  Země. Roli hraje nadmořská výška a zploštění Země. Gravitační  zrychlení zde je nejmenší.  Zdroj: pixabay.com
```

</div>

\fi

**Příklad (gravitační potenciál v malých výškách nad zemí).**
Gravitační potenciál $V$ ve vzdálenosti $r$ od středu koule
o hmotnosti $M$ je dán vztahem $$V(r)=-G\frac Mr=-GMr^{-1},$$ kde $G$
je gravitační konstanta. Najdeme lineární aproximaci v bodě $R$.

Dosazením obdržíme $$V(R)=-GMR^{-1}$$ a derivováním $$\frac{\mathrm
dV}{\mathrm dr}=GMr^{-2}, \quad \frac{\mathrm dV(R)}{\mathrm
dr}=GMR^{-2}.  $$ Odsud poté získáme lineární aproximaci $$V(r)\approx
-GMR^{-1}+GMR^{-2}(r-R)$$ Pro Zemi jako kouli o poloměru $R$ je $r-R$
výška nad Zemí $h$ a aproximaci je možno po přeznačení napsat ve tvaru
$$V(r)\approx V_0 +gh.$$ V tomto označení je $V_0=-GMR^{-1}$ konstanta
související s volbou nulové hladiny potenciálu a vzhledem
k libovolnosti volby nulové hladiny je tato hodnota
nepodstatná. Veličina $g=GMR^{-2}$ je tíhové zrychlení vyjádřené
pomocí gravitační konstanty $G$ a parametrů Země. Veličina $gh$ je
potenciál v tíhovém poli Země. Tuto veličinu známe lépe ze vzorce pro
potenciální energii tělesa o hmotnosti $m$, který má tvar $$E=mgh.$$

[Online výpočet tíhového zrychlení](https://sagecell.sagemath.org/?z=eJxNjrEKgzAUAPdA_uFBB6Ngmlir7fDGji4OjoVHRQ22Rp6p31916nhwHDfSPBMWuihzc0usearU2hjgBD3T6oLzE73h5acl0BSkqLG4lNYYsytMrfsu4Dt4EIdBigqv-l5mRyfLj8yHln-DcSVWEUexFI3iGNNxP0iq8wYgRY-Nbl3XbaQY683qf4UjLIo=&lang=sage)

**Příklad (potenciální a [kinetická](https://cs.wikipedia.org/wiki/Kinetick%C3%A1_energie) energie).**
V předchozím příkladě je možné využít vztah 
$$(1\pm x)^n\approx 1\pm nx
,\quad \text{pro malé }x.$$
Přepsáním gravitačního potenciálu $V$ do tvaru obsahujícího výšku nad zemí $h$
a využitím lineární aproximace získáme
\dm $$V = -G \frac{M}{R+h} =-G \frac{M}{R}\left (1+\frac hR\right)^{-1} \approx -G \frac MR\left(1+(-1)\frac hR\right) =-G \frac{M}{R} + G \frac{M}{R^2} h$$
a po zavedení nových konstant
$$ V\approx V_0+ g h,$$
kde $g=G \frac{M}{R^2}$.

Podobně
aproximací přesných vztahů plynoucích z Einsteinovy teorie relativity získáme složku energie související s pohybem, tj. kinetickou energii
\dm $$E=\frac{m_0c^2}{\sqrt{1-\frac {v^2}{c^2}}} =m_0 c^2 \left(1-\frac {v^2}{c^2}\right)^{-1/2} \approx m_0 c^2 \left(1+\left(-\frac 12\right)\left(-\frac {v^2}{c^2}\right)\right)=m_0c^2+\frac 12 m_0v^2 $$
pro $v$ mnohem menší než $c$. Snadno rozšifrujeme, že s rychlostí souvisí jenom druhý sčítanec a že se jedná o klasický vzorec pro kinetickou energii $\frac 12 mv^2$.

Ač se jedná "jenom" o lineární aproximaci, je  vzorec $E=\frac 12 mv^2$ dokonce mnohem použitelnější, protože výpočet kinetické energie pomocí univerzálně platného relativistického vzorce při malých rychlostech v praxi obvykle zhavaruje na [zaokrouhlovacích chybách](https://gist.github.com/robert-marik/40a475b8a566bb1dc9ef58da2766228a).

````

### Procentní změny

U vzorců, které jsou součinem mocnin, se výsledek dá zapamatovat velmi snadno. Zvětšíme-li $h$ o malou část $p$, změní se $h^n$ podle posledního vzorce na
$$\bigl(h(1+p)\bigr)^n=h^n(1+p)^n\approx h^n(1+np).$$

```{prf:remark} Pravidlo pro mocniny
:nonumber:
Změní-li se veličina o malé procento, změní se její $n$-tá mocnina přibližně o $n$-násobek tohoto procenta.
```

Ze vzorce {eq}`police-pruhyb` tak můžeme číst vliv všech veličin bez počítání.

|Veličina|Exponent|Zvětšení o 1 % změní průhyb přibližně o|
|:---|---:|---:|
|rozpětí $L$|4|+4 %|
|zatížení $q$|1|+1 %|
|šířka $b$|−1|−1 %|
|modul pružnosti $E$|−1|−1 %|
|tloušťka $h$|−3|−3 %|

Průhyb nejcitlivěji reaguje na rozpětí, potom na tloušťku. U procent nesmíme zapomenout, že jde o malé změny. Tuhost desky, tedy podíl zatížení a průhybu, je úměrná $bh^3$. Zvětšíme-li tloušťku o $10\,\%$, odhadneme nárůst tuhosti o $30\,\%$. Přesně je to $1{,}1^3-1\approx 33\,\%$.

```{admonition} Otázka
:class: tip
Dvě desky tloušťky $18\,\mathrm{mm}$ položíme volně na sebe, nebo je slepíme v jednu. Kolikrát se zvětší tuhost proti jedné desce?
```

````{admonition} Odpověď
:class: dropdown
Volně položené desky si zatížení rozdělí a tuhost je dvojnásobná. Slepené se chovají jako jedna deska dvojnásobné tloušťky a tuhost je $2^3=8$krát větší. Slepení tedy znamená čtyřikrát vyšší tuhost ze stejného množství materiálu. Změna tloušťky na dvojnásobek už není malá, a proto pravidlo o trojnásobku procent použít nelze.

\iffalse

```{figure} ../derivace_III/nosniky_unod.jpg
:width: 60%
Stejný pokus se třemi lištami. Tři volně položené lišty mají třikrát větší tuhost než jedna. Kdybychom je slepili, byla by tuhost $3^3=27$krát větší. Slepením se tedy tuhost zvětší devětkrát.
```

\fi
````

## Více vstupů najednou: parciální derivace

https://youtu.be/ewpboJPe-Dc

Průhyb police nezávisí na jedné veličině, ale na pěti. Taková závislost je *funkce více proměnných*. Má na vstupu více proměnných, na výstupu reálné číslo.

Změna funkce více proměnných může být způsobena změnou libovolné nezávislé proměnné. Pokud sledujeme například ve stěně měnící se teplotní profil, zajímá nás, jak se teplota v jednotlivých místech stěny mění v čase a jak se teplota mění v řezu stěnou. Zdá se být rozumné oddělit obě změny a studovat každou samostatně. Buď v daném bodě fixovat polohu a sledovat časový vývoj v tomto bodě, nebo v daném čase udělat něco jako teplotní snímek a srovnávat teplotu ve vybraném bodě s okolními teplotami ve stejném čase. To vede k následujícímu přístupu, kdy u funkce více proměnných sledujeme reakci na změnu jedné jediné veličiny.

Definice je stejná jako u derivace funkce jedné proměnné, změna je pouze v tom, že je přítomna i další proměnná.

```{prf:definition} Parciální derivace
:nonumber:
Buď $f(x,y)$ funkce dvou proměnných. Výraz
$$\frac{\partial f}{\partial x}:=\lim_{h\to 0}\frac{f(x+h,y)-f(x,y)}h$$ se nazývá *parciální derivace funkce $f$ podle $x$*. Podobně
$$\frac{\partial f}{\partial y}:=\lim_{h\to 0}\frac{f(x,y+h)-f(x,y)}h$$ je *parciální derivace funkce $f$ podle $y$*.
```

Podobně můžeme definovat parciální derivaci pro funkce libovolného konečného počtu proměnných. Počítáme je podle stejných vzorců jako dosud. Proměnná, přes kterou se nederivuje, má vlastně roli parametru, nijak se nemění.

**Příklad.** Pro $f(x,y)=x^2y+3y$ je
$$\frac{\partial f}{\partial x}=2xy,\qquad\frac{\partial f}{\partial y}=x^2+3.$$

Změní-li se obě proměnné, vlivy se při malých změnách sečtou,
$$\Delta f\approx\frac{\partial f}{\partial x}\Delta x+\frac{\partial f}{\partial y}\Delta y.$$

(pr-derivace-ii-tolerance-hmotnosti-desky)=
**Příklad (tolerance rozměrů).** Deska má délku $a=800\pm 1\,\mathrm{mm}$, šířku $b=250\pm 1\,\mathrm{mm}$, tloušťku $h=18\pm 0{,}3\,\mathrm{mm}$ a hustotu $\rho=650\,\mathrm{kg}/\mathrm m^3$. S jakou přesností známe její hmotnost?

**Řešení.** Hmotnost je $m=\rho abh=650\cdot 0{,}8\cdot 0{,}25\cdot 0{,}018=2{,}34\,\mathrm{kg}$. Určíme vliv každého rozměru.

|Rozměr|Parciální derivace|Tolerance|Vliv na hmotnost|
|:---|:---|---:|---:|
|délka $a$|$\rho bh=2{,}93\,\mathrm{kg}/\mathrm m$|0,001 m|0,003 kg|
|šířka $b$|$\rho ah=9{,}36\,\mathrm{kg}/\mathrm m$|0,001 m|0,009 kg|
|tloušťka $h$|$\rho ab=130\,\mathrm{kg}/\mathrm m$|0,0003 m|0,039 kg|

V nejhorším případě se vlivy sečtou na $0{,}051\,\mathrm{kg}$, tedy asi $2{,}2\,\%$ hmotnosti. Naprostou většinu nepřesnosti způsobuje tloušťka, přestože má nejpřísnější toleranci. Zpřesňovat délku by nemělo smysl.

S parciálními derivacemi se setkáme i u veličin, které závisejí na čase i na poloze. Teplota uvnitř dílce v lisu je funkcí $T(x,t)$. Derivace $\frac{\partial T}{\partial t}$ říká, jak rychle se dané místo ohřívá, a $\frac{\partial T}{\partial x}$, jak prudce se teplota v daném okamžiku mění napříč dílcem.

\iffalse

<div class='obtekat'>

```{figure} ../derivace_I/termowood.jpg
Teplotní modifikace dřeva ve VCJR v Útěchově. Jak rychle uvnitř roste teplota? Jak dlouho musíme tepelně opracovávat, aby se teplota dostatečně zvýšila v celém objemu? Zdroj: J. Dömény.
```

</div>

\fi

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
jako funkci prostorových souřadnic.  Musíme tedy být schopni pracovat s
modelem, kdy teplota, nebo obecně nějaká stavová veličina, závisí na
více faktorech. To si vynucuje práci s funkcemi více proměnných a
studium toho, jak se mění vzhledem k jednotlivým proměnným. To je
přesně úkol pro diferenciální počet funkcí více proměnných a
*parciální derivace*.

Výsledkem tohoto přístupu je formulace zákonů v diferenciálním
tvaru. Tento tvar říká, co se děje v konkrétním místě a dává lepší
náhled na fyzikální podstatu. Tento přístup používáme, pokud není
možný makroskopický pohled na těleso jako na jeden celek.

````{prf:algorithm} Jak si funkci více proměnných představit
:class: dropdown

Některé pojmy ztrácejí ve světě funkcí více proměnných smysl, například monotonie nebo inverzní funkce. Proměnné značíme pomocí jejich fyzikálního označení. Bez fyzikálního kontextu zpravidla používáme funkce dvou, tří, nebo $n$ proměnných v následujícím tvaru.

* $f:\mathbb R^2\to\mathbb R$, $f(x,y)$ Geometricky můžeme chápat jako výšku přiřazenou bodu v rovině a výsledkem je [plocha ve 3D](https://sagecell.sagemath.org/?z=eJxNzc0OwiAQBOA7Ce-wN34CPbTxyM34HqhUm4AQQN19e1tTEy-Tb-YyL1-lIKE4m2tO0CgVGkrMvS-PGyyp5Nph69OVM87as87-EqYjuH2VB42adMAiLWo9WlpDGZBo7Gi-op8w-nOITqAwQLtpdbvntzv52IL6uxi2WaoP-CUxIw==&lang=python&interacts=eJyLjgUAARUAuQ==), nebo barvu přiřazenou bodu v rovině a výsledkem je [obarvená rovina](https://sagecell.sagemath.org/?z=eJw1iksKhDAQBfeCd-hdEmw3jtvcwrUSRZmBHlvaD-nbG_wsHlUFL6KChyOINRHVuDybbBLnY6FtVcY0bT95NvC88S7dQrxZuD-AkFjWWF-qtyJMPyLfyD4iUOhHWp8YmFj6IG_-w-LNdz2MOwFGSShb&lang=sage&interacts=eJyLjgUAARUAuQ==).
* $f:\mathbb R^3\to\mathbb R$, $f(x,y,z)$ Geometricky můžeme chápat jako barvu přiřazenou bodu v prostoru a výsledkem je obarvený prostor.
* $f:\mathbb R^n\to\mathbb R$, $f(x_1,x_2,\dots,x_n)$ Geometrická představa zde není možná, chápeme čistě abstraktně.

````

## Proč jsou materiálové zákony lineární

https://youtu.be/yX6azlYcEs0

\iffalse

<div class='obtekat'>

```{figure} Stress_Strain_Ductile_Material.jpg
Podnět a materiálová odezva v případě mechanického namáhání oceli s malým obsahem uhlíku. Pěkně vidíme lineární závislost v okolí počátku a odklon od lineární závislosti pro velké namáhání. Zdroj: https://en.wikipedia.org, Breakeydown
```

</div>

\fi

V inženýrské praxi často potřebujeme modelovat odezvu materiálu reagujícího na vnější podnět. Může se jednat například o změnu délky při mechanickém namáhání, tok tepla materiálem při tepelném namáhání, tok tekutiny porézním materiálem (dřevo, půda) při difuzi nebo rozdílu tlaků a podobně. Pokusíme se modelovat funkci dávající do souvislosti velikost podnětu a reakci materiálu.

* Je přirozené, že při nulovém podnětu není žádná odezva, a proto funkce prochází počátkem.
* S velikostí podnětu odezva na tento podnět roste, a proto funkce v okolí počátku má kladnou derivaci a roste.
* Z lineární aproximace vidíme, že pro $x_0=0$ a $f(0)=0$ se vzorec pro lineární aproximaci redukuje na $$f(x)\approx f'(0)x,$$ tj. na přímou úměrnost.
* Ukazuje se, že v řadě praktických úloh je uvedená aproximace dobrá na dostatečně dlouhém intervalu a podle typu úlohy má tato aproximace povahu fyzikálního zákona a svůj vlastní název. Konstanta úměrnosti $f'(0)$ je materiálová vlastnost, kterou najdeme v tabulkách.

|Zákon|Podnět|Odezva|Konstanta|
|:---|:---|:---|:---|
|Hookův|deformace|napětí|modul pružnosti $E$|
|Fourierův|spád teploty|tok tepla|tepelná vodivost $\lambda$|
|Fickův|spád koncentrace|tok vlhkosti|difuzní koeficient $D$|
|Darcyho|spád tlaku (hydraulický gradient)|tok tekutiny porézním materiálem|koeficient filtrace $k$|

Pro velké podněty linearita selže. U oceli je to patrné z obrázku, u plastů a dřeva se to stává také. Důležitá je proto otázka, *do jaké hranice* lineární zákon platí, a tu je možné ověřit experimentálně.

````{prf:algorithm} Materiálové vztahy: znaménka, směr a odvození
:class: dropdown

* Nejčastěji se setkáme s *Hookovým zákonem* pro deformaci materiálu (relativní prodloužení je úměrné normálovému napětí), *Darcyho zákonem* pro tok tekutiny půdou (filtrační rychlost je úměrná záporně vzatému hydraulickému gradientu), *Fickovým zákonem* pro difuzi (hustota difuzního toku je úměrná záporně vzatému gradientu koncentrace) a *Fourierovým zákonem* pro vedení tepla v materiálu (hustota tepelného toku je úměrná záporně vzatému gradientu teploty). Později, v přednášce o zákonech zachování ve vektorovém poli ke konci semestru, si tyto závislosti naformulujeme ve vícerozměrném prostředí a hlavně ve tvaru, který umožní zohlednit práci s neizotropními materiály (různé fyzikální vlastnosti v různých směrech).
* Matematicky je tedy povaha přímé úměrnosti v materiálových vztazích zřejmá a experimentálně je možné ověřit, pro jaké oblasti platí. Toto nám však mnohdy nestačí a snažíme se tyto vztahy ještě odvodit ze základních fyzikálních vztahů a z představy jak daný proces funguje. To otevírá možnosti potvrdit si, že naše představa o chování materiálu je správná.
* V některých velmi speciálních případech dokonce umíme určit materiálovou charakteristiku výpočtem namísto měření. Pro praktické využití tato dovednost není významná (můžeme vypočítat například koeficient filtrace pro půdu složenou z částic ve tvaru stejně velkých kuliček, v praxi se však s takovým materiálem setkáme nanejvýš při speciálních aplikacích v laboratoři), ale dává nám to důležitý prostor pro ověření fyzikálních hypotéz a matematických postupů.

````

## Derivace z naměřených dat

https://youtu.be/U93Q3XaDnDA

\iffalse

<div class='obtekat'>

```{figure} diference.png
V praxi často pracujeme s daty získanými po skocích. Místo spojité funkce (křivky) tedy máme funkci definovanou v bodech (diskrétní funkce). I zde je nutné mít možnost měření rychlosti změny, která je co nejvíce kompatibilní s derivací.
```

</div>

\fi

Často nemáme vzorec, ale jen tabulku naměřených hodnot. Limitu z definice derivace potom vypočítat neumíme. Základním přístupem je limitní přechod vynechat,
$$\frac{\mathrm df}{\mathrm dx}\approx\frac{f(x+h)-f(x)}{h}.$$
Okamžitá rychlost je nahrazena průměrnou rychlostí na intervalu $(x,x+h)$. Tento podíl se nazývá *dopředná poměrná diference*. Podobně můžeme použít předchozí hodnotu místo následující,
$$\frac{\mathrm df}{\mathrm dx}\approx\frac{f(x)-f(x-h)}{h},$$
to je *zpětná poměrná diference*. Přesnější bývá jejich průměr, *centrální diference*
$$\frac{\mathrm df}{\mathrm dx}\approx\frac{f(x+h)-f(x-h)}{2h}.$$
Využívá informaci z obou stran bodu $x$, a proto dáváme centrální diferenci přednost všude, kde máme obě sousední hodnoty. Na kraji tabulky zbývá dopředná nebo zpětná diference.

(pr-derivace-ii-derivace-teploty-ve-stene-z-mereni)=
**Příklad (teplota ve stěně).** Napříč stěnou je naměřena teplota podle tabulky. Určete derivaci teploty podle polohy v bodě $x=15\,\mathrm{cm}$.

|$x$ (cm)|0|5|10|15|20|25|30|
|:---|---:|---:|---:|---:|---:|---:|---:|
|$T$ (°C)|2|5|9|15|23|30|37|

**Řešení.** Kolem bodu $15\,\mathrm{cm}$ známe hodnoty na obou stranách, použijeme centrální diferenci s krokem $h=5\,\mathrm{cm}$,
$$\frac{\mathrm dT}{\mathrm dx}(15)\approx\frac{T(20)-T(10)}{2\cdot 5}=\frac{23-9}{10}=1{,}4\,{}^\circ\mathrm C/\mathrm{cm}.$$
V daném místě roste teplota s každým centimetrem přibližně o $1{,}4$ stupně. Dopředná diference by dala $1{,}6$ a zpětná $1{,}2$ stupně na centimetr.

Odvození přesnosti a vzorec pro druhou derivaci jsou v kapitole o numerické matematice.

## Druhá derivace a zakřivení

https://youtu.be/PyZcNSio8J0

*Druhá derivace* je derivace derivace. Značíme ji $f''(x)$ nebo $\frac{\mathrm d^2f}{\mathrm dx^2}$. Podobně zavádíme třetí, čtvrtou a další derivace.

Lineární aproximace vychází z předpokladu, že rychlost růstu (nebo poklesu) se příliš nemění. Někdy můžeme mít dodatečnou informaci o tom, jak se tato rychlost změní. Například pokud se bude rychlost zpomalovat, bude skutečná hodnota funkce menší než lineární aproximace. Právě tuto informaci druhá derivace nese a dá se s ní lineární aproximace vylepšit na kvadratickou,
$$f(x)\approx f(x_0)+f'(x_0)(x-x_0)+\frac 12 f''(x_0)(x-x_0)^2.$$

**Příklad.** Pro $f(x)=x^4$ je $f'(x)=4x^3$, $f''(x)=12x^2$, $f'''(x)=24x$ a $f^{(4)}(x)=24$.

Je-li $f$ poloha v závislosti na čase, je první derivace rychlost a druhá zrychlení. Pro nás bude důležitější geometrický význam. První derivace udává sklon křivky a druhá říká, jak rychle se sklon mění, tedy jak je křivka *zakřivená*. Přímka má druhou derivaci nulovou.

Má-li křivka malý sklon, je její druhá derivace přibližně rovna převrácené hodnotě poloměru oblouku,
$$\frac 1R\approx\left|\frac{\mathrm d^2y}{\mathrm dx^2}\right|.$$

(pr-derivace-ii-ohybani-lamely)=
**Příklad (ohýbání lamely).** Lamelu tloušťky $t$ ohýbáme přes formu do oblouku s poloměrem $R$. Vnitřní strana se zkracuje, vnější natahuje a vrstva uprostřed délku nemění. Jak velká je deformace na povrchu?

**Řešení.** Oblouk se středovým úhlem $\varphi$ má uprostřed lamely délku $R\varphi$ a na vnějším povrchu délku $\left(R+\frac t2\right)\varphi$. Relativní prodloužení povrchu je
$$\varepsilon=\frac{\left(R+\frac t2\right)\varphi-R\varphi}{R\varphi}=\frac{t}{2R}.$$
Pro lamelu $t=2\,\mathrm{mm}$ a poloměr $R=500\,\mathrm{mm}$ vychází $\varepsilon=0{,}002$, tedy $0{,}2\,\%$. Desetkrát silnější deska by měla deformaci $2\,\%$, a tu běžné dřevo bez plastifikace nevydrží. Proto se ohýbané dílce lepí z tenkých lamel.

Zakřivení tedy určuje, jak moc je ohýbaný materiál namáhán. V přednášce o integrálu tuto myšlenku obrátíme. Ze zatížení určíme zakřivení police a z něj její průhyb.

````{prf:algorithm} Druhá derivace a deformace nosníků
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} nosniky.jpg
Druhé derivace nám umožňují popsat tak zásadní věc, jako je chování nosníků při zátěži. Zdroj: pixabay.com
```

</div>

\fi

Derivace hrají ústřední roli v teorii studující tuhost, deformaci a
odolnost proti selhání u nosníků. Máme-li nosník podepřený na koncích
a zatížený silou kolmo na podélnou osu nosníku (například vodorovný
nosník se svislým zatížením) a je-li $v(x)$ výchylka od rovnovážného
stavu v bodě $x$, potom derivace $\frac{\mathrm dv}{\mathrm dx}$
vyjadřuje úhel pootočení svislého průřezu nosníku vlivem deformace a
druhá derivace $\frac{\mathrm d^2v}{\mathrm dx^2}$ při malých
deformacích vyjadřuje křivost nosníku. Z fyzikálních úvah a ze vztahu
mezi křivostí a momentem $M(x)$ síly, která nosník deformuje, je možné
odvodit rovnici $$M(x)=EI\frac{\mathrm d^2v}{\mathrm dx^2},$$ kde
konstanta $E$ souvisí s materiálem (Youngův modul pružnosti) a $I$ s
průřezem nosníku (kvadratický moment průřezu). Podobně, pro nosník
namáhaný v ose (například svislá vzpěra) silou $F$ platí vztah
$$EI\frac{\mathrm d^2v}{\mathrm dx^2}+Fv=0.$$ Aplikace jsou, jak bylo uvedeno, při dimenzování nosníků (angl. beam buckling). Odvození výše uvedených rovnic není komplikované, ale vyžaduje dodatečné fyzikální znalosti a proto zde neuvádíme.

Někdy je vhodné mít moment $M(x)$ síly deformující nosník vyjádřený pomocí zatížení nosníku. To souvisí s druhou derivací momentu a proto je nutno rovnici ještě dvakrát derivovat. Proto se ohybová rovnice nosníku někdy uvádí jako vztah obsahující dokonce čtvrtou derivaci.

````

````{prf:algorithm} Taylorův polynom
:class: dropdown

https://youtu.be/PyZcNSio8J0

**Motivace: Je možné chtít více než je lineární aproximace?**

\iffalse

<div class='obtekat'>

```{figure} laser.jpg
Teorie založené na lineárních aproximacích vyřešily mnoho důležitých úloh, ale pokud by příroda fungovala lineárně jako celek, nemohli bychom sestrojit například laser. Ten je založený na nelineární optice a materiálech s nelineární materiálovou odezvou. Neměli bychom řezací stroje, ale ani laserová ukazovátka. Zdroj: pixabay.com
```

</div>

\fi

Lineární aproximace vychází z předpokladu, že rychlost růstu (nebo
poklesu) se příliš nemění. Někdy můžeme mít dodatečnou informaci o tom, jak se tato rychlost změní. Například pokud se bude rychlost
zpomalovat, bude skutečná hodnota funkce menší než lineární
aproximace. 

Je otázka, zda a jak je možné informaci o tom, jak rychle roste
rychlost, případně jak rychle roste rychlost růstu rychlosti, využít.
To znamená že budeme studovat derivaci derivace, derivaci derivace
derivace atd.

Aproximaci funkce $\cos x\approx 1$ zmíněnou výše (odvodíme ve
cvičení), kdy aproximujeme vlastně konstantní funkcí, je možné také
chápat jako selhání lineární aproximace. Následující odstavce a pojem
Taylorův polynom nám umožní najít prostředek pro aproximaci i v těchto
případech.

**Derivace vyšších řádů**

```{prf:definition} Druhá a další vyšší derivace
:nonumber:

* *Druhou derivací* rozumíme derivaci derivace. Označujeme $f''(x)$ nebo $\frac{\mathrm d^2 f}{\mathrm dx^2}$. 
* Podobně *$k$-tou derivací* rozumíme derivaci $(k-1)$-ní derivace. Označujeme $f^{(k)}(x)$ nebo $\frac{\mathrm d^k f}{\mathrm dx^k}$. 

Platí tedy $$\frac {\mathrm d^2 f}{\mathrm dx^2}:=\frac {\mathrm d}{\mathrm dx} \left(\frac {\mathrm d f}{\mathrm dx}\right),\quad  
\frac {\mathrm d^kf}{\mathrm dx^k}:=\frac {\mathrm d}{\mathrm dx}
\left(\frac {\mathrm d^{k-1}f}{\mathrm dx^{k-1}}\right)  $$
aneb
$$f'':=(f')', 
\quad f'''=(f'')', \quad f^{(k)}={(f^{(k-1)})'}.$$
```


Označení derivací pomocí čárek se nazývá Lagrangeova notace, označení
pomocí podílu diferenciálů Leibnizova notace. Ještě se někdy používá i
Eulerova notace, používající $\mathrm Df$, $\mathrm D^2 f$ a $\mathrm
D^k f$ pro první, druhou a $k$-tou derivaci.

**Příklad.** 

* Exponenciální funkce $e^x$ má všechny derivace stejné. 
* U mocninné funkce se každým derivováním sníží exponent. Je-li
exponentem přirozené číslo, po konečném počtu kroků se exponent sníží
na nulu, funkce tedy bude konstantní a všechny další derivace budou
nulové. 
* Polynomy mají všechny derivace od jistého řádu rovny nule.

Podobně je možné pracovat s parciálními derivacemi parciálních derivací. Například $$\frac{\partial ^2 f}{\partial x^2}:=\frac{\partial }{\partial x}\left(\frac{\partial f}{\partial x}\right)$$
$$\frac{\partial ^2 f}{\partial y^2}:=\frac{\partial }{\partial y}\left(\frac{\partial f}{\partial y}\right)$$
nebo 
$$\frac{\partial ^2 f}{\partial x\partial y}:=\frac{\partial }{\partial y}\left(\frac{\partial f}{\partial x}\right).$$

**Taylorův polynom a polynomiální aproximace v 1D**

```{prf:definition} Taylorův polynom
:nonumber:

*Taylorův polynom* stupně $n$ pro funkci $f$ v bodě $x_0$ je polynom 
\dm$$T(x)=f(x_0)+f'(x_0)(x-x_0)+\frac{1}{2!}f''(x_0)(x-x_0)^2+\cdots +\frac{1}{n!}f^{(n)}(x_0)(x-x_0)^n,$$ 
tj.
\dm$$T(x)=f(x_0)+\frac {\mathrm df(x_0)}{\mathrm dx}(x-x_0)+\frac{1}{2!} \frac {\mathrm d^2f(x_0)}{\mathrm dx^2} (x-x_0)^2+\cdots +\frac{1}{n!}\frac {\mathrm d^nf(x_0)}{\mathrm dx^n}(x-x_0)^n.$$
```


Taylorův polynom je nejlepší aproximace funkce $f$ polynomem. Je možné
ukázat, že rozdíl $$f(x)-T(x)$$ je blízký k nule, pokud je $n$
dostatečně velké, $x$ dostatečně blízko k $x_0$ a $(n+1)$-ní derivace
funkce $f$ je relativně malá. V těchto případech je $$f(x)\approx
T(x).$$  V tomto případě dostáváme
následující větu. V ní $O((x-x_0)^{n+1})$ je takzvané [Landauovo velké
O](https://cs.wikipedia.org/wiki/Landauova_notace). Tímto zápisem je
vyjádřen člen, který je pro $x$ blízké k $x_0$ v absolutní hodnotě
menší než násobek funkce $(x-x_0)^{n+1}$, tj. v bodě $x_0$ konverguje k nule
stejně rychle nebo rychleji jako mocninná funkce s exponentem $n+1$.

```{prf:theorem} Taylorova aproximace
:nonumber:

Platí
\dm$$f(x)=T(x)+O((x-x_0)^{n+1}),$$
resp. pro $x=x_0+h$
\dm$$f(x_0+h)=f(x_0)+f'(x_0)h+\frac{1}{2!}f''(x_0)h^2+\cdots +\frac{1}{n!}f^{(n)}(x_0)h^n+O(h^{n+1}),$$
pokud existují spojité derivace funkce $f$ do řádu $n+1$.

Často používáme aproximaci v nule. Potom dostáváme pro aproximaci v okolí nuly
\dm$$f(x)=f(0)+f'(0)x+\frac{1}{2!}f''(0)x^2+\cdots +\frac{1}{n!}f^{(n)}(0)x^n+O(x^{n+1}).$$
```

**Příklad.** $$
\begin{aligned}
\ln \frac{1+x}{1-x}&\approx 2x+\frac 23 x^3+\frac 25 x^5+\frac 27 x^7 +\frac 29 x^9\\
\ln 2=\ln\frac {1+\frac 13}{1-\frac 13}&\approx 0.69314604
\end{aligned}$$
Po tomto výpočtu je prvních pět cifer aproximace $\ln 2$ správně. Tady vidíme i jeden zajímavý trik. Pokud bychom se snažili napsat Taylorův polynom funkce $\ln (x+1)$, která vypadá příjemněji, chyba aproximace by byla mnohem větší.

[Online výpočet.](https://sagecell.sagemath.org/?z=eJx1jrsKwkAQRfuF_YcBmxmMidHKws4_0E4sloQ8IJkJMYm7fr2bNSAErGY4F869BVo6N4yYbi0lmO4skVblQmeolVYbuEwGbsY10svkoJPGsbROqyIeAkUb7aMTxc9KXjgb_vDZdfUONlxDJTnL4MA3HQgM5JOMYLpebN2arPY1rfjTj292WfXr9_-yYNQqmO9BETNStFqEaXL8BuU6CPhBH7pTT2k=&lang=sage)

````

(pr-derivace-ii-od-vazeb-mezi-atomy-k-materialovym-vlastnostem)=
````{prf:algorithm} Od vazeb mezi atomy k materiálovým vlastnostem
:class: dropdown

**Odbočka: od vazeb mezi atomy k materiálovým vlastnostem**


\iffalse

<div class='obtekat'>

```{figure} table-detail.jpg
Stůl z kompozitního materiálu. U řady materiálů je možné ze struktury vypočítat fyzikální vlastnosti ještě dříve, než tyto materiály vůbec vyrobíme. Zdroj: http://seiboncarbon.com.au
```

</div>

\fi

Výraz $$V(r)=\frac 1{r^{12}}-\frac 2{r^6}=r^{-12}-2r^{-6}$$ je (až na konstanty, které pro pohodlí volíme pevně) Lennard-Jonesův potenciál často používaný pro interakci mezi atomy nebo molekulami. Napíšeme Taylorův polynom druhého stupně v bodě $r=1$. K tomu potřebujeme znát funkční hodnotu a hodnotu prvních dvou derivací v tomto bodě.
$$\begin{aligned}
V(1)&=1-2=-1\\
\frac{\mathrm dV}{\mathrm dr}&=-12r^{-13}-2(-6)r^{-7}\Bigr|_{r=1}=-12+12=0\\
\frac{\mathrm d^2V}{\mathrm dr^2}&=12\cdot 13 r^{-14}-2\cdot6\cdot 7r^{-8}\Bigr|_{r=1}=12\cdot 13-12\cdot 7=72\\
V(r)&\approx -1+\frac 12 72 (r-1)^2
\end{aligned}
$$
Konstanta $-1$ je nezajímavá, souvisí s nulovou hladinou potenciálu a nulovou hladinu potenciálu si můžeme volit libovolně.

Lineární člen chybí a kvadratický člen je analogický potenciální
energii pružiny o tuhosti $k$ ve tvaru $$U=\frac 12 kx^2.$$ Molekuly či
atomy popsané tímto potenciálem se chovají jako tělesa na pružině o tuhosti $k=72$ kmitající okolo rovnovážné polohy odpovídající $r=1$. Pro atom o hmotnosti $m$ tedy například platí vzorec pro
úhlovou frekvenci oscilací $\omega = \sqrt{\frac km}$, odvozený
původně pro těleso na pružině. Analogicky se chovají pružné konstrukce. V klidu jsou ve stavu s minimální potenciální energií a při vychýlení z tohoto stavu o malou hodnotu začínají kmitat.

* Pokud aproximujeme potenciál pomocí Taylorova polynomu, z koeficientu u kvadratického členu můžeme určit frekvenci oscilací.
* Dále můžeme tímto způsobem určit pevnost vazby a tím pro daný materiál určit Youngův modul pružnosti, tj. konstantu úměrnosti mezi deformací materiálu a tahovým nebo tlakovým napětím v materiálu.
* Poloha rovnovážné polohy, resp. její závislost na teplotě (pokud bychom do matematického modelu dodali skutečné parametry i s jejich teplotní závislostí) zase definuje koeficient teplotní roztažnosti materiálu.

Takovým způsobem můžeme u materiálu se známou strukturou odhadnout fyzikální vlastnosti výpočtem. To je důležité, protože teoretické předpovídání vlastností materiálu otevírá cestu k navrhování nových materiálů s výhodnějšími vlastnostmi. Materiál můžeme prozkoumat ještě dříve, než jej vyrobíme a dostaneme na stůl.

\iffalse

[Online výpočet a obrázek.](https://gist.github.com/robert-marik/e53bfb4b0bf91809c489780ddcff447c)

\fi

````

## Řešení rovnic: Newtonova metoda

https://youtu.be/1DxpXD8YEYY

Často známe požadovaný výsledek a hledáme vstup, který k němu vede. To znamená řešit rovnici. Mnoho rovnic nejde vyřešit vzorcem, ale lineární aproximace dovolí řešení najít postupným zpřesňováním.

````{prf:algorithm} Prostá a inverzní funkce
:class: dropdown

V praxi se setkáváme s případy, kdy je znám výsledek po aplikování funkce na vstupní data a je nutné rekonstruovat tato vstupní data. Řešíme tedy rovnici, kde neznámá je argumentem funkce a je známa funkční hodnota. Pojmy nutné pro korektní formulaci a jednu z velmi rychlých přibližných metod řešení rovnic si představíme v následujících pasážích.

Nejprve se budeme zabývat tím, jestli se k funkční hodnotě dají vstupní data rekonstruovat jednoznačně (prostá funkce). Pokud ano, představíme si pravidlo, které toto přiřazení vstupních dat k výsledku po aplikaci funkce dokáže realizovat (inverzní funkce). A na závěr si ukážeme metodu, jak při řešení rovnic (resp. při výpočtu funkčních hodnot inverzních funkcí) využít derivaci. To vede k velmi rychlé a velmi obecné metodě numerického řešení (Newtonova metoda).

**Prostá funkce**

Někdy jsme v situaci, že známe výsledek po působení nějaké funkce a
potřebujeme zrekonstruovat vstupní hodnotu. Řešíme tedy pro zadanou
funkci $f$ a hodnotu $y_0$ rovnici $$f(x)=y_0.$$ Řešení této rovnice,
pokud existuje, nemusí být určeno jednoznačně. Pro funkce, pro které
je určeno jednoznačně, zavádíme následující pojem.

```{prf:definition} Prostá funkce
:nonumber:

  Nechť $f$ je funkce a $M\subseteq \mathrm{Dom}(f)$ podmnožina definičního oboru funkce $f$.   Řekneme, že funkce $f$ je *prostá*,
  jestliže každý obraz má jen jediný vzor, tj. pro každé $y_0\in f(M)$
  existuje jediné $x\in M$ s vlastností $f(x)=y_0$.
  Nespecifikujeme-li množinu $M$, máme na mysli, že uvedená vlastnost
  platí na celém definičním oboru funkce $f$.
```


```{prf:theorem} Rovnice s prostou funkcí
:nonumber:
 Pokud je $f$ prostá funkce a platí $$f(x)=f(a),$$ potom platí $x=a.$
```


**Příklad.** Vlastnost být či nebýt prostá je zásadní pro vyslovení odpovědi na  otázku, zda rovnice má jediné řešení, či zda řešení může být více. 

* Funkce $\frac 1x$ je prostá a proto z rovnosti $\frac 1x = \frac 15$ 
plyne $x=5$.
* Funkce $x^2$ není prostá a proto z rovnosti $x^2 = 7^2$ neplyne $x=7$. Ve skutečnosti pro každou rovnici ve které není prostá funkce, potřebujeme speciální metodu. Proto máme speciální vzorec pro řešení kvadratické rovnice, nebo například speciální postupy pro řešení goniometrických rovnic.

**Inverzní funkce**

Inverzní úloha je tak trošku jako reverzní inženýrství. Máme výsledek
a potřebujeme znát vstupní data. U funkcí to je supersnadné, u
konstrukcí supersložité. Užitečné je ale obojí.

```{prf:definition} Inverzní funkce
:nonumber:
   Nechť funkce $f: A\to B$ je prostá. Pravidlo, které každému $x$   z množiny $f(A)$ přiřadí to (jediné) $y$, pro které platí $f(y)=x$ se nazývá *inverzní funkce* k funkci $f$, označujeme   $f^{-1}$.
```


```{prf:remark} Inverzní funkce při řešení rovnic
:nonumber:
 Jinak zapsáno, je-li $$f(y)=x$$ a $f$ má inverzní funkci, platí
$$y=f^{-1}(x).$$ Jedná se o zobecnění pouček jak "převádět výrazy na druhou stranu rovnice".
```


Symbol $f^{-1}(x)$ lze tedy chápat buď jako hodnotu inverzní funkce
  k funkci $f$ v bodě $x$, nebo jako převrácenou hodnotu k číslu
  $f(x)$, tj. jako $[f(x)]^{-1}=\frac{1}{f(x)}$. Nebude-li z kontextu
  zřejmé, o kterou variantu se jedná, musíme toto upřesnit.

**Příklad.** Funkce $y=x^2$ není prostá na $\mathbb R$ a proto zde nemá inverzní funkci. Pokud definiční obor funkce $y=x^2$ zúžíme na nezáporná čísla, tj. požadujeme $x\geq 0$, je taková funkce prostá a má inverzní funkci. Protože tato úloha má praktický význam, vyplatí se pro tuto inverzní funkci zavést speciální označení. Jak dobře víme, inverzní funkcí je druhá odmocnina, tj. funkce $y=\sqrt x$.

````

Newtonova metoda (též Newtonova-Raphsonova metoda) je metoda pro numerické řešení rovnic. Používáme ji v případě, že není možné (nebo není účelné) řešit rovnici přesně a snažíme se najít přibližné řešení.

Budeme hledat řešení rovnice $$f(x)=0.$$ Budeme postupovat tak, že vyjdeme z nějaké aproximace řešení (získáme například graficky nebo zkusmo hrubou výpočetní silou) a tuto aproximaci budeme postupně zpřesňovat. Postup zpřesňování je takový, že v dosažené aproximaci funkci nahradíme lineární funkcí a další aproximace (zpřesnění předchozí aproximace) bude v nulovém bodě této lineární funkce. Vstupem je tedy funkce $f$, její derivace a počáteční odhad, výstupem přibližné řešení rovnice.

Z lineární aproximace funkce $f$ v bodě $x_n$ dostáváme pro $x=x_{n+1}$ a $f(x_{n+1})=0$
$$0=f(x_n)+f'(x_n)(x_{n+1}-x_n).$$
Odsud plyne vzorec Newtonovy metody
$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.$$
Tento vzorec používáme opakovaně až do dosažení požadované přesnosti. Obvyklým testem pro ukončení výpočtu je porovnání dvou po sobě jdoucích iterací. Pokud se v rámci požadované přesnosti shodují, výpočet končí a známe přibližné řešení zadané rovnice.

(pr-derivace-ii-jak-silna-ma-byt-police)=
**Příklad (jak silná má být police).** Chceme, aby se police prohnula nejvýše o $4\,\mathrm{mm}$, což je $\frac{1}{200}$ rozpětí. Započítáme i vlastní tíhu desky s hustotou $650\,\mathrm{kg}/\mathrm m^3$.

**Řešení.** Silnější deska je tužší, ale také těžší. Vlastní tíha přidá k zatížení asi $0{,}0016h$ newtonů na milimetr. Po dosazení do vzorce {eq}`police-pruhyb` a úpravě vyjde podmínka
$$h^3-40{,}8\,h-7680=0.$$
Označíme $f(h)=h^3-40{,}8\,h-7680$, takže $f'(h)=3h^2-40{,}8$. Začneme odhadem $h_0=20$.
$$h_1=20-\frac{f(20)}{f'(20)}=20-\frac{-496}{1159{,}2}\approx 20{,}43$$
Další krok dá $h_2\approx 20{,}42$ a dál už se druhé desetinné místo nemění. Potřebujeme tedy desku aspoň $20{,}4\,\mathrm{mm}$, prakticky nejbližší vyráběnou tloušťku nad touto hodnotou, například $22\,\mathrm{mm}$.

Za poměrně snadno splnitelných předpokladů (začneme dostatečně blízko nulového bodu a funkce má v nulovém bodě nenulovou derivaci) postup konverguje ke kořeni studované rovnice, a to velmi rychle: každým krokem se přibližně zdvojnásobí počet míst, která máme správně. Rychlost konvergence je důležitá, pokud je výpočet funkční hodnoty „drahý“. Například při modelování namáhání dřevěné konstrukce s nelineární charakteristikou řešíme soustavu, která má desítky tisíc proměnných, a každé kolo iterační metody vyžaduje mnoho výpočtů.

````{prf:algorithm} Newtonova metoda: jak rychle konverguje
:class: dropdown

Zkusme najít číslo takové, jehož kosinus je stejný jako toto číslo. Rovnici $$x=\cos x$$ nejprve přepíšeme do tvaru $$x-\cos x=0$$ a hledáme vlastně nulový bod funkce $f(x)=x-\cos x$. Po dosazení $f'(x)=1+\sin x$ získáváme iterační vzorec $$x_{n+1}=x_n-\frac{x_n-\cos x_n}{1+\sin x_n}$$ a jednotlivé iterace s počátečním odhadem $x_0=1$ a s aproximací na 60 desetinných míst [dávají postupně](https://sagecell.sagemath.org/?z=eJyrsDXk5UrLL1LIVMjMUyhKzEtP1TDXtOLlUgCCCluNCl0gSs4v1qjQ1NTXMNQuzswDMTX18jRSMtMzS4ptLQw0IaoLijLzShSAsgDDoBas&lang=sage&interacts=eJyLjgUAARUAuQ==) následující hodnoty.

\bgroup \scriptsize

~~~
0.7503638678402438930349423066821768532469930658553590309665831
0.7391128909113616703605852909048902340028928367356569073234079
0.7390851333852839697601251208568043328895331231701889796312306
0.7390851332151606416617026256850263723252232625296426915134025
0.7390851332151606416553120876738734040134207763670352584051590
0.7390851332151606416553120876738734040134117589007574649656806
0.7390851332151606416553120876738734040134117589007574649656806
~~~

\egroup

Vidíme, že proces opravdu neuvěřitelně rychle konverguje k řešení rovnice.
Rychlost konvergence je důležitá, pokud je výpočet funkční hodnoty "drahý".
Například při modelování namáhání dřevěné konstrukce s nelineární
charakteristikou aproximujeme rovnici pomocí konečných diferencí soustavou
rovnic, která má desítky tisíc proměnných. Každé kolo iterační metody vyžaduje
mnoho výpočtů a rychlost konvergence je zásadní. 

[Python skript](https://gist.github.com/robert-marik/7eb864d3bc5d995772164baf13299e79)

````

````{prf:algorithm} Ad hoc iterace
:class: dropdown

**Ad hoc iterace**

Newtonovu metodu je možné chápat také tak, že rovnici $$f(x)=0$$ přepíšeme do ekvivalentního tvaru 

$$x = x - \frac{f(x)}{f'(x)}$$ (newton*)

a poté hledáme iteracemi 
$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$ takové $x$, kdy se levá strana rovná pravé. Někdy je možné použít analogickou iterační techniku, kdy však zadanou rovnici převedeme do jiného tvaru, než {eq}`newton*`. Zpravidla snížíme šance, že proces konverguje a snížíme rychlost konvergence, ale i tak to může být výhodné, protože nemusíme počítat derivaci funkce. Ad hoc iterace použijeme například při odvození Jacobiho metody pro iterační řešení soustavy lineárních rovnic.


**Příklad (ad hoc iterace).** Například rovnici $$x^4+7x-7=0$$ můžeme přepsat do tvaru $$x=\frac 17 (7-x^4)$$ a iterační vzorec
$$x_{n+1}=\frac 17 (7-x_n^4)$$ s počátečním odhadem $x=1$ dává po deseti iteracích [tři desetinná místa shodná](https://sagecell.sagemath.org/?z=eJxTVqiIM9E2r9A1tzXg5VJWqLA11DdX0DDXBQpr8nLxcgEFeLnS8osUMhUy8xSKEvPSUzVMDTSteLkUgKDCNk8DqEELqkETIlpQlJlXoqCRqVOhCQAgthZa&lang=sage&interacts=eJyLjgUAARUAuQ==).

~~~
0 0.857142857142857
1 0.922889272327007
2 0.896366455780602
3 0.907775917517455
4 0.902989981267125
5 0.905019667139163
6 0.904162819564782
7 0.904525248412642
8 0.904372074163256
9 0.904436833065177
~~~

Vidíme konvergenci a iterační vzorec jsme našli s minimálním úsilím. Rychlost konvergence však není nijak velká a riziko, že výpočet nebude konvergovat roste se složitostí rovnice a silně závisí na zkušenostech uživatele s touto technikou. Newtonova metoda $$x_{n+1}=x_n-\frac{x_n^4+7x_n-7}{4x_n^3+7}$$ je jistější a se stejným počátečním odhadem konverguje mnohem rychleji, což ukazuje následující [výpočet](https://sagecell.sagemath.org/?z=eJwljDEKgDAMAPdA_hBwSdTSikpA6FcEB5UuVYpDnm_RG4_jGrJ16tScxoDQkMXBK7G6qgUBoQqE4yqUKGUqWz53noMsCFSxmNkcf4-2TsTz1No6diryF3dJ-SFOvckLTdwZiw==&lang=sage&interacts=eJyLjgUAARUAuQ==).

~~~
0 0.909090909090909
1 0.904428379310109
2 0.904417592410086
3 0.904417592352745
4 0.904417592352745
~~~

````

## Shrnutí, hlavní myšlenky

* Derivace měří citlivost. Malá změna $\Delta x$ změní výsledek přibližně o $f'(x_0)\Delta x$.
* Derivace udává trend ve změnách veličin a díky tomu umožňuje za určitých okolností nahrazovat komplikované funkční vztahy pomocí vztahů lineárních. Toto nazýváme lineární aproximace a je to jedna ze zásadních metod, jak si inženýři zjednodušují úlohy, které by byly jinak neřešitelné. Platí jen v okolí výchozího bodu.
* Je-li $x_0=0$ a $f(0)=0$, redukuje se lineární aproximace na přímou úměrnost. Odtud pocházejí lineární materiálové zákony.
* U součinu mocnin se procentní změny násobí exponenty. Průhyb police je úměrný $L^4$ a nepřímo úměrný $h^3$.
* Parciální derivace ukazují vliv jednotlivých veličin zvlášť. Díky nim poznáme, na které toleranci záleží.
* Derivaci funkce zadané tabulkou odhadneme centrální diferencí.
* Newtonova metoda řeší rovnici $f(x)=0$ opakovaným použitím lineární aproximace.
* Pokud trend (rychlost změny, derivace) nestačí k podchycení zásadních vlastností veličiny, máme k dispozici nástroje i v tomto případě: derivace vyšších řádů a Taylorův polynom.
* Druhá derivace popisuje zakřivení. Čím větší zakřivení a tloušťka, tím větší deformace při ohybu.

**Ke zkoušce** si odneste vzorec pro lineární aproximaci a jeho použití na zadanou funkci, podmínku, kdy se redukuje na přímou úměrnost, derivaci funkce zadané tabulkou a definici parciální derivace. U Newtonovy metody se ptáme, k čemu slouží, co je vstupem a výstupem a jak se vzorec odvodí z lineární aproximace.

(pisemky-derivace-ii)=
### Otázky z písemek

1. Napište vzorec pro lineární aproximaci funkce a ukažte jeho použití pro aproximaci funkce $y=x^3$ v okolí bodu $x=1$.
1. Napište lineární aproximaci funkce $y=\sqrt{x+1}$ v bodě $x=0$.
1. Hodně závislostí v praxi popisujeme pomocí přímé úměrnosti. Zpravidla se k tomuto popisu dojde lineární aproximací nějaké obecnější závislosti. Napište obecný vzorec pro lineární aproximaci a specifikujte, za jakých podmínek se tato aproximace redukuje na přímou úměrnost.
1. Může se vzorec pro lineární aproximaci za nějakých okolností redukovat na nepřímou úměrnost? Pokud je odpověď negativní, vysvětlete proč.
1. Napište, jak je možno derivovat funkce, u kterých nemáme analytický předpis, ale známe například hodnoty v některých bodech. Ukažte na příkladu funkce dané následující tabulkou. Vypočtěte derivaci v jednom libovolném bodě.

   |$x$|0|2|4|6|8|10|12|
   |:---|---:|---:|---:|---:|---:|---:|---:|
   |$f(x)$|2|5|9|10|12|15|16|

1. Lineární aproximace je v základu Newtonovy metody. Vysvětlete, k čemu metoda slouží (co je vstupem a co je výstupem) a jaká je hlavní myšlenka nebo vzorec pro tuto metodu.
1. Napište definici derivace funkce jedné proměnné a definici parciální derivace funkce dvou proměnných. Kdy kterou z nich používáme?

```{admonition} Odpovědi
:class: dropdown
1. $f(x)\approx f(x_0)+f'(x_0)(x-x_0)$. Pro $f(x)=x^3$ je $f(1)=1$, $f'(x)=3x^2$ a $f'(1)=3$, takže $x^3\approx 1+3(x-1)$.
1. $f(0)=1$, $f'(x)=\frac{1}{2\sqrt{x+1}}$ a $f'(0)=\frac 12$, takže $\sqrt{x+1}\approx 1+\frac 12x$.
1. $f(x)\approx f(x_0)+f'(x_0)(x-x_0)$. Pro $x_0=0$ a $f(0)=0$ zbude $f(x)\approx f'(0)x$, tedy přímá úměrnost. Obecněji stačí, aby platilo $f(x_0)=f'(x_0)x_0$, tedy aby tečna procházela počátkem. Přitom musí být $f'(x_0)\neq 0$, jinak by vyšla konstanta.
1. Ne. Lineární aproximace je vždy lineární funkce a jejím grafem je přímka. Grafem nepřímé úměrnosti je hyperbola.
1. Derivaci nahradíme poměrnou diferencí, nejlépe centrální. Například v bodě $x=4$ je $f'(4)\approx\frac{f(6)-f(2)}{2\cdot 2}=\frac{10-5}{4}=1{,}25$.
1. Slouží k přibližnému řešení rovnice $f(x)=0$. Vstupem je funkce $f$, její derivace a počáteční odhad řešení, výstupem zpřesněný odhad. Funkci nahradíme lineární aproximací a najdeme její nulový bod, $x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}$. Postup opakujeme.
1. $f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}h$ a $\frac{\partial f}{\partial x}=\lim_{h\to 0}\frac{f(x+h,y)-f(x,y)}h$, podobně pro $y$. Obyčejnou derivaci používáme, závisí-li veličina na jediné proměnné. Parciální používáme, závisí-li na více proměnných a zajímá nás vliv jedné z nich při neměnných ostatních, například u teploty závislé na čase a poloze.
```

### Kontrolní otázky

1. Rozpětí police se zvětší o $5\,\%$. O kolik procent přibližně vzroste průhyb?
1. Pro funkci $f$ platí $f(10)=50$ a $f'(10)=-2$. Odhadněte $f(10{,}5)$. Proč není rozumné takto odhadovat $f(40)$?
1. Který rozměr police je třeba dodržet přísněji, šířku, nebo tloušťku?
1. Proč se zakřivené dílce lepí z tenkých lamel a neohýbají z jednoho kusu?

```{admonition} Odpovědi
:class: dropdown
1. Přibližně o $4\cdot 5\,\%=20\,\%$. Přesně je to $1{,}05^4-1\approx 21{,}6\,\%$.
1. $f(10{,}5)\approx 50+(-2)\cdot 0{,}5=49$. Bod $40$ je daleko a derivace se mezitím může výrazně změnit.
1. Tloušťku. Tuhost závisí na její třetí mocnině, na šířce jen lineárně. Navíc stejná odchylka v milimetrech je u tloušťky mnohem větším procentem.
1. Deformace povrchu je $\frac{t}{2R}$, je tedy úměrná tloušťce. Tenká lamela se při stejném poloměru deformuje méně a nepraskne.
```
