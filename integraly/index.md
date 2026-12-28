# Integrál: od změny k celku

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Na polici postavíme řadu knih. O kolik se prohne uprostřed? Vzorec, který jsme zatím používali hotový, si dnes odvodíme.

Derivace udělá z veličiny rychlost její změny. *Integrál* jde opačným směrem. Po této přednášce budete umět

* najít veličinu, známe-li rychlost její změny a výchozí stav,
* vypočítat celkovou změnu veličiny určitým integrálem,
* sečíst příspěvky veličiny, která se spojitě mění,
* vysvětlit, co je ohybový moment, a vypočítat z něj průhyb police.
```

https://youtu.be/w2qTl73CsnI

Naučili jsme se pracovat s derivacemi, tedy s rychlostí změny.
Známe-li funkci a zderivujeme ji, dostaneme rychlost změny. Pokud potom
původní funkci "ztratíme" a zůstane nám jenom derivace, je otázka,
jestli dokážeme původní funkci z této derivace najít. Odpověď zní, že v
jistém smyslu ano. Spojení "v jistém smyslu" naznačuje, že souvislost
nebude tak snadná jako je souvislost u navzájem inverzních
funkcí. Derivováním totiž můžeme ztratit aditivní konstanty, které v
derivaci dávají nulu a zpětně není možné rekonstruovat, derivováním
jaké konstanty jsme tuto nulu dostali. A protože problém uchopíme
poněkud obecněji, uvedeme si dokonce hned tři různé "protijedy" na
derivování.

Jeden představíme jako opak derivace (**neurčitý integrál**), druhý
jako změnu funkce vypočtenou ze zadané rychlosti změny (**Newtonův určitý
integrál**) a třetí jako náhradu součtu pro případ, kdy potřebujeme
sčítat nekonečně mnoho příspěvků, z nichž každý má v podstatě nulovou
hodnotu (**Riemannův určitý integrál**).

Intervalem $I$ budeme rozumět otevřený interval.

## Od rychlosti zpět k veličině

https://youtu.be/lfg_ylc87NQ

Představíme nástroj, který nám umožní odpovědět na následující otázky.

* Je známa rychlost, s jakou se mění veličina $f$. Jaká je rovnice udávající závislost veličiny $f$ na čase?
* Je znám směr křivky v každém bodě (tj. směr tečny, derivace). Jaká je rovnice křivky?

V obou případech hledáme funkci, jejíž derivace je zadaná.

\iffalse 

**Motivace:  Jak z rychlosti změny vypočítat změnu?**

Derivace umožní z veličiny v prvním sloupci získat veličinu v
pravém sloupci. Pohledem na tyto příklady věříme, že bude fungovat i
něco, co naopak z rychlosti zrekonstruuje původní veličinu, která se
touto rychlostí mění.

Závislá proměnná|Derivace podle času|
|------------------------|------------------------|
|veličina $x$|rychlost růstu veličiny $x$|
|výška stromu|rychlost růstu do výšky|
|objem kmene stromu (smrk)|rychlost růstu ve smyslu přírůstu dřevní hmoty|
|dráha|rychlost|
|rychlost|zrychlení|
|všeobecná cenová hladina (cca náklady na živobytí)|inflace|

\fi

```{prf:definition} Primitivní funkce a neurčitý integrál
:nonumber:
Řekneme, že funkce $F$ je *primitivní funkcí* k funkci $f$ na intervalu $I$, jestliže platí $$F'(x)=f(x)$$ na intervalu $I$. Množina všech primitivních funkcí k funkci $f$ se nazývá *neurčitý integrál* funkce $f$ a značí $$\int f(x)\,\mathrm dx.$$
```

**Příklad.** Funkce $x^2$ má primitivní funkci $\frac 13x^3$. Stejně dobře ale poslouží $\frac 13x^3+7$ nebo $\frac 13x^3-\pi$, protože derivace konstanty je nula. Všechny možnosti zapíšeme najednou,
$$\int x^2\,\mathrm dx=\frac 13x^3+C.$$

```{prf:theorem} Jednoznačnost primitivní funkce
:nonumber:
Primitivní funkce je dána jednoznačně, až na aditivní konstantu. Je-li $F$ primitivní funkcí k $f$ na intervalu $I$, mají všechny primitivní funkce k $f$ na tomto intervalu tvar $F(x)+C$, kde $C\in\mathbb R$.
```

Konstanta $C$ se nazývá *integrační konstanta*. Není to formalita. Derivováním jsme ztratili informaci o výchozím stavu a samotná rychlost nám ji nevrátí. Z tachometru poznáme, kolik kilometrů jsme ujeli, ale ne odkud jsme vyjeli.

### Vzorce

Vzorce pro integrování jsou vzorce pro derivování čtené pozpátku.

|Funkce $f(x)$|Integrál $\int f(x)\,\mathrm dx$| |Funkce $f(x)$|Integrál $\int f(x)\,\mathrm dx$|
|:---|:---|:---|:---|:---|
|$k$ (konstanta)|$kx+C$| |$e^x$|$e^x+C$|
|$x^n$, $n\neq-1$|$\displaystyle\frac{x^{n+1}}{n+1}+C$| |$e^{ax}$, $a\neq 0$|$\displaystyle\frac 1a e^{ax}+C$|
|$\displaystyle\frac 1x$|$\ln\lvert x\rvert+C$| |$\cos x$|$\sin x+C$|
| | | |$\sin x$|$-\cos x+C$|

```{prf:theorem} Linearita neurčitého integrálu
:nonumber:
Integrál součtu je součet integrálů a konstantu lze vytknout před integrál,
$$\int \bigl(f+g\bigr)\,\mathrm dx=\int f\,\mathrm dx+\int g\,\mathrm dx,\qquad \int cf\,\mathrm dx=c\int f\,\mathrm dx.$$
```

**Příklad.** Odmocniny a zlomky přepíšeme na mocniny, stejně jako při derivování.
$$\begin{aligned}
\int \bigl(6x^2-4x+5\bigr)\,\mathrm dx&=6\cdot\frac{x^3}3-4\cdot\frac{x^2}{2}+5x+C=2x^3-2x^2+5x+C\\
\int\frac{4}{x^3}\,\mathrm dx&=4\int x^{-3}\,\mathrm dx=4\cdot\frac{x^{-2}}{-2}+C=-\frac{2}{x^2}+C\\
\int\sqrt x\,\mathrm dx&=\int x^{1/2}\,\mathrm dx=\frac{x^{3/2}}{3/2}+C=\frac 23x^{3/2}+C
\end{aligned}$$
Výsledek si můžeme vždy zkontrolovat derivováním.

Pozor, pro součin a podíl funkcí podobně jednoduché pravidlo neexistuje. Složitější integrály přenecháme počítači, například [WolframAlpha](https://www.wolframalpha.com/).

````{prf:algorithm} Úplný přehled vzorců pro integrování
:class: dropdown

```{prf:remark} Vzorce pro výpočet integrálu

Následující vzorce jsou zpravidla vzorce pro derivování napsané naopak (integrál derivace je roven původní funkci, až na aditivní konstantu).

<div style='column-count: 2;'>

1. $\displaystyle\int c\,\mathrm dx=cx+C$
1. $\displaystyle\int  x^n\,\mathrm dx= \frac{x^{n+1}}{n+1}+C$, $n\neq -1$
1. $\displaystyle\int  \frac 1x\,\mathrm dx=\ln |x|+C$
1. $\displaystyle\int  e^x\,\mathrm dx=e^x+C$
1. $\displaystyle\int  \sin x\,\mathrm dx=-\cos x+C$
1. $\displaystyle\int  \cos x\,\mathrm dx=\sin x+C$
1. $\displaystyle\int  \frac 1{\cos^2 x}\,\mathrm dx=\mathop{\mathrm{tg}} x+C$
1. $\displaystyle\int  \frac 1{\sin^2 x}\,\mathrm dx=-\mathop{\mathrm{cotg}} x+C$
1. $\displaystyle\int  \frac 1{A^2+x^2}\,\mathrm dx=\frac 1A \mathrm{\mathrm {arctg}} \frac xA+C$
1. $\displaystyle\int  \frac1{\sqrt{A^2-x^2}}\,\mathrm dx=\arcsin\frac xA+C$
1. $\displaystyle\int  f(ax+b)\,\mathrm dx=\frac 1a F(ax+b)+C$, kde $F(x)=\int f(x)\,\mathrm dx$

</div>

```

**Příklad.**

$$\int 2x^4-e^{4x}+\frac 1x\,\mathrm dx=\frac 25 x^5 -\frac 14 e^{4x}+\ln |x|+C$$

````

### Konstantu určí výchozí stav

```{prf:remark} Veličina vypočtená z rychlosti své změny
:nonumber:
 Pokud se veličina $f(t)$ mění v čase rychlostí $r(t)$, platí $$f(t)=\int r(t)\,\mathrm dt,$$ přičemž pravá strana je dána jednoznačně až na aditivní konstantu. To koresponduje s pozorováním, že rychlost změn k jednoznačné identifikaci časového průběhu měnící se veličiny nestačí. Je potřeba mít zadán ještě výchozí stav.
```

(pr-integraly-teplota-dilce-z-rychlosti-chladnuti)=
**Příklad (chladnoucí dílec).** Dílec vyjmutý z lisu má teplotu $80\,^\circ\mathrm C$ a chladne rychlostí
$$\frac{\mathrm dT}{\mathrm dt}=-6e^{-0{,}1t}\,^\circ\mathrm C/\mathrm{min},$$
kde $t$ je čas v minutách. Jakou teplotu má v čase $t$?

**Řešení.** Teplota je integrálem své rychlosti,
$$T=\int -6e^{-0{,}1t}\,\mathrm dt=\frac{-6}{-0{,}1}e^{-0{,}1t}+C=60e^{-0{,}1t}+C.$$
Na začátku, pro $t=0$, má být $T=80$. Po dosazení $80=60e^0+C$ a odsud $C=20$. Teplota je
$$T=\bigl(20+60e^{-0{,}1t}\bigr)\,^\circ\mathrm C.$$
Hodnota $C$ tedy souvisí s počáteční teplotou. Zde má navíc názorný význam. Konstanta $20\,^\circ\mathrm C$ je teplota, ke které se dílec blíží, tedy teplota okolí.

\iffalse

<div class='obtekat'>

```{figure} how-to-measure-wood-moisture-content.jpg
Napětí na kondenzátoru při měření elektrického odporu RC členem se mění exponenciální rychlostí. Úloha najít vývoj napětí v čase je formálně stejná, jako tato úloha s exponenciálně klesající teplotou. Zdroj: https://www.handymantips.org/
```

</div>

\fi

(pr-integraly-vlhkost-dreva-elektrickou-metodou)=
**Poznámka (vlhkost dřeva elektrickou metodou).** Podobný výpočet se využívá u měření elektrického odporu dřeva pro stanovení vlhkosti. Protože elektrický odpor dřeva je velký, není vhodné pro určení elektrického odporu použít Ohmův zákon a změřený proud a napětí. Jedna z možností je měření času nutného k nabití nebo vybití kondenzátoru přes odpor. V případě nabíjení proud exponenciálně klesá (zdůvodníme později v přednášce věnované diferenciálním rovnicím) a proto (díky elektrickým vlastnostem kondenzátoru) exponenciálně klesá i rychlost, s jakou roste napětí na kondenzátoru. Toto napětí je nutné pro výpočet odporu. Pokud známe rychlost, s jakou se napětí mění, určíme napětí integrováním a znalostí napětí na začátku nabíjení.

(pr-integraly-tvar-nosneho-lana-zaveseneho-mostu)=
````{prf:algorithm} Tvar nosného lana zavěšeného mostu
:class: dropdown

**Motivace: Jak z derivace křivky získat rovnici křivky?**

\iffalse

<div class='obtekat'>

```{figure} zaveseny_most.jpg
Zavěšený most na Hauraki Rail Trail (Nový Zéland). Tyto traily byly otevřeny v květnu  2012 a získaly Winer Timber Design Award v kategorii Sustainability. Zdroj: nzwood.co.nz
```

```{figure} 5.png
Schema poloviny mostu se silami působícími na část lana.
```

</div>

\fi

Na této úloze si připomeneme další roli derivace (směrnice tečny) a
představíme si úžasný druh mostů – mosty zavěšené na nosných lanech,
které mohou překlenout obrovské vzdálenosti.

U zavěšeného mostu lano nese prostřednictvím svislých lan hmotnost
rovnoměrně rozloženou ve vodorovném směru. Je potřeba zvolit vhodnou
délku svislých lan tak, aby síla působící na nosné lano byla vždy ve
směru tohoto nosného lana. Potom je systém nejstabilnější a nejpevnější.

Díky symetrii stačí uvažovat jenom půlku mostu. Na část lana nad
intervalem $[0,x]$ působí následující síly.

* Tahová síla lana v minimu ($x=0$) o velikosti $T$ doleva.
* Gravitační síla o velikosti $G=\mu x g$ směrem dolů, kde $\mu$ je
  lineární hustota (hmotnost jednotkové délky mostu) a $\mu x$ je
  hmotnost části mostu, odpovídající intervalu $[0,x]$.
* Tahová síla $F$ doprava nahoru na pravém konci. Protože je most v
  klidu, velikost a směr této síly jsou takové, aby součet všech sil
  působících na uvažovanou část mostu byl roven nule. Jako stavitelé mostu
  chceme, aby směr síly souhlasil se směrem lana, tj. aby síla byla
  tečná k nosnému lanu.

Vektorový součet sil musí být nulový a proto všechny tři síly tvoří
pravoúhlý trojúhelník. Poměr odvěsen $\frac{\mu g x}{T}$ udává
směrnici přepony. Křivka udávající směr nosného lana tedy musí mít
tvar funkce, která splňuje $$y'=\frac{\mu g}{T} x,$$ kde $\mu$, $g$, a
$T$ jsou pro danou úlohu konstanty.

<hr>

Z rozboru vidíme, že máme dánu křivku danou pomocí derivace a tuto
křivku musíme najít. Formálně to je stejný problém, jako když máme
rychlost změny funkce a chceme najít časový průběh této
funkce. Mechanickým modelem může být například pohyb zadanou rychlostí
a úloha určit dráhu tohoto pohybu. Tento problém se na základní škole
redukuje na případ pohybu konstantní rychlostí ($s=vt$) a na střední
škole rozšiřuje na rychlost, která se mění jako lineární funkce
($s=\frac 12 at^2$). Nyní stojíme před úkolem, jak si poradit v
případě obecné rychlosti, měnící se libovolně. Přesně to je úkol pro
neurčitý integrál.

**Příklad.** Výše je popsáno, že křivka,
která je přirozená pro nosné lano zavěšeného mostu, splňuje rovnici
$$y'=\frac{\mu g}{T}x.$$ Pouze za této podmínky bude lano namáháno ve
směru své nejvyšší pevnosti, tj. v podélném směru, ve směru své
osy. Integrací získáme $$y=\int \frac{\mu g}{T}x\,\mathrm dx=\frac{\mu
g}{2T }x^2+C.$$ Lano tedy bude v každém bodě namáháno ve směru své osy
pokud má tvar paraboly. Prohnutí paraboly (koeficient u $x^2$) je dáno
hmotností mostu a tahem napínajícím lano.

````

## Určitý integrál jako celková změna

https://youtu.be/t3oJxxPZxkY

Představíme si mírnou modifikaci neurčitého integrálu. Rychlost změny
nebudeme používat k hledání předpisu funkce, ale budeme hledat změnu
funkce na zadaném intervalu. Na to integrační konstanta není potřeba, protože se při odečtení vyruší.

```{prf:definition} Určitý integrál, Newtonova definice
:nonumber:
Buď $F$ primitivní funkce k funkci $f$ na intervalu $I$ a $[a,b]\subset I$. *Určitým integrálem funkce $f$ na intervalu $[a,b]$* rozumíme číslo $$\int_a^b f(x)\,\mathrm dx:=F(b)-F(a).$$
```

Výraz $F(b)-F(a)$, tj. změnu funkce $F(x)$ na intervalu $[a,b]$, označujeme také $[F(x)]_a^b$. Tento zápis se často používá jako mezivýpočet při výpočtu určitého integrálu. Například
$$\int_0^1x^2\,\mathrm dx=\left[\frac 13x^3\right]_0^1=\frac 13\cdot 1^3-\frac 13\cdot 0^3=\frac 13.$$

```{prf:remark} Změna veličiny vypočtená pomocí rychlosti
:nonumber:
 Pokud se veličina $f(t)$ mění v časovém intervalu od $t=a$ do $t=b$ rychlostí $r(t)$, je změna veličiny $f$ za tento časový interval rovna $$\Delta f=f(b)-f(a)=\int_a^b r(t)\,\mathrm dt.$$
```

Slovy, integrálem rychlosti, s jakou se veličina mění, je změna této veličiny. Rychlost přitom násobíme časem, a proto je jednotka integrálu součinem jednotky veličiny $r$ a jednotky času. Je-li například $r$ v gramech za hodinu a čas v hodinách, vychází integrál v gramech. Čas musí být v obou případech ve stejných jednotkách. Rychlost ve stupních za minutu nejde integrovat podle času v hodinách bez předchozího převodu.

**Příklad (chladnoucí dílec, pokračování).** O kolik klesne teplota dílce za prvních deset minut a o kolik za dalších deset?

**Řešení.** V předchozím příkladě jsme použili neurčitý integrál. Potřebovali jsme
ještě znát počáteční hodnotu teploty a našli jsme teplotu jako funkci
času. Nyní zapojíme určitý integrál. Nepotřebujeme informaci o počáteční
teplotě, ale zato jsme schopni určit jenom změnu teploty za daný
časový interval.
$$\begin{aligned}
\int_0^{10}-6e^{-0{,}1t}\,\mathrm dt&=\left[60e^{-0{,}1t}\right]_0^{10}=60e^{-1}-60\approx-37{,}9\,^\circ\mathrm C\\
\int_{10}^{20}-6e^{-0{,}1t}\,\mathrm dt&=\left[60e^{-0{,}1t}\right]_{10}^{20}=60e^{-2}-60e^{-1}\approx-14{,}0\,^\circ\mathrm C
\end{aligned}$$
Záporný výsledek znamená pokles. Druhých deset minut přinese méně než polovinu poklesu z prvních deseti.

Na proměnné nezáleží. Místo času to může být poloha. Známe-li, jak rychle se teplota mění napříč stěnou, dostaneme integrálem rozdíl teplot mezi jejími povrchy.

```{prf:remark} Změna veličiny vypočtená pomocí (jednodimenzionálního) gradientu
:nonumber:
 Pokud se veličina $f$ mění podél přímky v závislosti na veličině $x$ na intervalu od $x=a$ do $x=b$ rychlostí $r(x)$ (tj. $r(x)=\frac{\mathrm df(x)}{\mathrm dx}$), je změna veličiny $f$ na intervalu $[a,b]$ rovna $$\Delta f=f(b)-f(a)=\int_a^b r(x)\,\mathrm dx.$$
```

````{prf:algorithm} Další příklad na teplotu z rychlosti změny
:class: dropdown

*Uvažujme těleso, jehož teplota klesá známou rychlostí. Derivace teploty podle času je $\frac{\mathrm dT}{\mathrm dt}=-0.1 e^{-0.01
t} \,{}^\circ \mathrm C/\mathrm{min}.$ Cílem je najít teplotu jako
funkci času. Dodatečná informace je, že počáteční teplota je $28
^\circ \mathrm{C}$.*

Použijeme skutečnost, že integrál konstantního násobku je konstantní násobek integrálu a vzorec $$\int e^{ax}\,\mathrm{d}x=\frac 1a e^{ax}+c.$$
Teplota jako
funkce času je dána integrálem
\dm $$T=\int - 0.1 e^{-0.01t} \,\mathrm dt=\frac{-0.1}{-0.01} e^{-0.01t}+C = 10 e^{-0.01t}+C.$$
Hodnota $C$ souvisí s počáteční teplotou. Protože počáteční teplota je $28 ^\circ \mathrm{C}$, dosadíme do vztahu
pro $T$ hodnoty $T=28 ^\circ \mathrm{C}$ a $t=0$ a ze vzniklé rovnice
určíme $C$. Dostáváme takto podmínku $$28=10 e^0 +C,$$ která implikuje
$C=18 ^\circ \mathrm C$. Funkce udávající závislost
teploty tělesa na čase je $$T=\left(18+10 e^{-0.01
t}\right)\,{}^\circ \mathrm C.$$

\iffalse

[Online výpočet (Python)](https://gist.github.com/robert-marik/01a508cd521ba4e0c672098cdac3f9ce)

[Online výpočet (Sage)](https://sagecell.sagemath.org/?z=eJw1ikEOgjAQRfck3GF2zGAhU1duuu01TE2KNoFC6Kg9vqOG3Xv__VfYsZOO2mZCIXAw8Gihh1g3VGTbizavIWWJ9z1IxO_T_ObrlHKYNXoYwI_leSsojglOcL60TXmsb_R0wP-tus2rHGrqkrJjA3UJ1Vlmpg9IRCjL&lang=sage&interacts=eJyLjgUAARUAuQ==)

\fi

**Změna funkce z rychlosti změny (časová změna teploty)**

*Uvažujme těleso, jehož teplota klesá známou rychlostí. Derivace teploty podle času je 
$\frac{\mathrm dT}{\mathrm dt}=-0.1 e^{-0.01 t} \,{}^\circ \mathrm
C/\mathrm{min}.$ Chceme určit pokles teploty za první hodinu a pokles teploty za druhou hodinu.*

Neurčitý integrál
$$\int - 0.1 e^{-0.01t} \,\mathrm dt=10 e^{-0.01t}+C$$
jsme vypočítali výše. Potřebovali jsme
ještě znát počáteční hodnotu teploty a našli jsme teplotu jako funkci
času.

Nyní zapojíme určitý integrál. Nepotřebujeme informaci o počáteční
teplotě, ale zato jsme schopni určit jenom změnu teploty za daný
časový interval. Za první hodinu bude změna teploty
\dm$$\int_0^{60} - 0.1 e^{-0.01t} \,\mathrm dt=\left[10 e^{-0.01t}\right]_0^{60}= 10 e^{-0.01\cdot 60} - 10 e^{-0.01\cdot 0}\approx  -4.5 ^\circ \mathrm C.$$
Za druhou hodinu bude změna teploty
\dm$$\int_{60}^{120} - 0.1 e^{-0.01t} \,\mathrm dt=\left[10 e^{-0.01t}\right]_{60}^{120}= 10 e^{-0.01\cdot 120} - 10 e^{-0.01\cdot 60}\approx  -2.5 ^\circ \mathrm C. $$

\iffalse

[Online výpočet (Python)](https://gist.github.com/robert-marik/01a508cd521ba4e0c672098cdac3f9ce)

[Online výpočet (Sage).](https://sagecell.sagemath.org/?z=eJwrSyzSUC9R1-TlStMo0VSwVdA10DNU0FJIrSjQADINDLVKgHIFRZl5JQoaQCI1vSixJFUDpFhHo0THQMfMQFMTnwozAx1DI5AaANtfHHM=&lang=sage&interacts=eJyLjgUAARUAuQ==)


\fi

````

(pr-integraly-tok-tepla-valcovou-izolaci)=
````{prf:algorithm} Tok tepla válcovou izolací a proudění podzemní vody
:class: dropdown

**Změna funkce z rychlosti změny (prostorová změna teploty)**

\iffalse

<div class='obtekat'>

```{figure} izolace_schema.jpg
Nákres pro nalezení vzorce pro tok tepla válcovou izolací.
```

</div>

\fi

*Mějme ustálené proudění tepelnou izolací mezi dvěma soustřednými válcovými plochami. Délka izolace je $L$, vnitřní a vnější poloměr jsou $r$ a $R$. Teploty uvnitř a vně jsou $T_1$ a $T_2$. Izolací prostupuje teplo rychlostí $Q$, tj. každou myšlenou válcovou plochou o poloměru $x$ projde za jednotku času teplo $Q$. Cílem je najít vztah dávající uvedené veličiny do souvislosti. Odvodíme vztah, který jsme použili v přednášce o lokálních extrémech a slíbili dokázat později.*

Z Fourierova zákona plyne, že teplo, které projde jednotkovou plochou
za jednotku času, je úměrné záporně vzatému gradientu
teploty, tj.
$$\frac{Q}{2\pi xL}=-k\frac {\mathrm dT}{\mathrm dx},$$
kde $k$ je tepelná vodivost. Tento zákon definuje rychlost, s jakou se
mění teplota v prostoru a my jej použijeme ke stanovení vztahu mezi
tokem tepla a teplotním rozdílem mezi vnější a vnitřní stranou
izolace. Snadnou úpravou dostáváme
$$\frac {\mathrm dT}{\mathrm dx} =-\frac{Q}{2k\pi xL}$$
a odsud
$$\Delta T= \int_r^R -\frac{Q}{2k\pi xL}\,\mathrm dx=-\frac{Q}{2k\pi L}\int_r^R \frac 1x\,\mathrm dx.$$
Protože platí
$$\int _r^R \frac 1x \,\mathrm dx= [\ln x]_r^R = \ln R-\ln r = \ln \frac Rr,$$
dostáváme po dosazení a vynásobení minus jedničkou vztah
$$-\Delta T=T_1-T_2=\frac{Q}{2k\pi L}\ln \frac Rr,$$
který jsme použili v přednášce o lokálních extrémech a slíbili dokázat
později.

Stejný princip funguje pro libovolné ustálené proudění radiálním směrem při konstantní materiálové charakteristice. Stejný přístup je možné použít pro proudění podzemní vody popsané Darcyho zákonem (namísto Fourierova zákona) pro zvodeň namísto izolace (zvodeň je prostor kde se nachází a teče podzemní voda, tj. něco jako podzemní rybník nebo řeka zasypaná pískem nasáklým vodou) a piezometrickou výšku $h$ namísto teploty (piezometrická výška udává, jak vysoko vystoupá voda ve zkušebním vrtu). Pokud máme zvodeň s napjatou hladinou (voda je pod tlakem sevřena mezi dvěma nepropustnými vrstvami), je vodivost konstantní. Rovnice popisující tuto situaci má tvar $$h-h_0=\frac{Q}{2\pi T}\ln \frac r{r_0}$$ a nazývá se [Thiemova rovnice](https://en.wikipedia.org/wiki/Aquifer_test#Steady-state_Thiem_solution).

Pokud sledujeme prostup tepla izolací, jejíž teplotní vodivost se mění s teplotou, není veličina $k$ konstantní a proto výše uvedený postup není možné realizovat a odvozený vzorec pro takový případ neplatí. Stejná situace nastává u podzemní vody a proudění s volnou hladinou (není horní nepropustná vrstva zvodně). Takové úlohy vedou na jinou problematiku, kterou se naučíme řešit v kapitole s diferenciálními rovnicemi.

````

## Určitý integrál jako součet příspěvků

https://youtu.be/iKG-4g864Q4

manimp:UrcityIntegral|Určitý integrál dokáže nahradit součin v případě, že koeficient násobící měnící se veličinu není konstantní.

<div class='obtekat'>

```{figure} 1.png
Obsah pod konstantní funkcí.
```

```{figure} 2.png
Obsah pod funkcí po částech konstantní.
```

```{figure} 3.png
Obsah pod obecnou funkcí je $\int_a^b f(x)\,\mathrm dx$.
```

</div>

Ze středoškolské fyziky dobře známe vzorce pro dráhu, práci a tlakovou
sílu. Ovšem jenom v extrémně pěkných případech.

* Dráha rovnoměrného pohybu je určena vzorcem 
 
  $$s=vt.$$ (1) 
  
  Tento
  vzorec není použitelný pro pohyb proměnnou rychlostí. Z první části
  přednášky víme, že obecný vzorec je 
  
  $$s=\int v\,\mathrm dt.$$ (2)
  
  Pokud je $v$ konstantní, vzorec {eq}`1` je důsledkem vzorce
  {eq}`2`.
* Hydrostatická tlaková síla $F$ působící ve vodě v hloubce $h$ na
  plochu o velikosti $S$ se určí podle vztahu $$F=Sh\rho g,$$ kde
  $\rho$ je hustota vody a $g$ tíhové zrychlení. Tento vzorec však
  není možné použít, pokud různé části plochy jsou v různých
  hloubkách. Například není možné pomocí tohoto vzorce určit celkovou
  sílu na svislou stěnu reprezentující hráz přehrady.
* Práce vykonaná konstantní silou $F$ po dráze $s$ je 

  $$W=Fs.$$ (3)

  Co když se ale síla nebo dráha mění? Pokud nás zajímá práce nutná k
  navinutí visícího řetězu na rumpál, síla se během namotávání plynule
  zmenšuje, protože visící kus řetězu se při namotávání
  zkracuje. Pokud nás zajímá práce nutná k vyčerpání vodní nádrže,
  musíme každý litr vody, který je na dně, "tahat" po delší dráze než
  každý litr vody, který je na hladině a proto se mění dráha. Vzorec {eq}`3` selhává v obou případech. Jednou kvůli nekonstantní síle,
  podruhé kvůli dráze.

* Síla, kterou tlačí knihy na polici, je součinem zatížení na jednotku
  délky a délky police. To ale platí jen tehdy, když je zatížení všude stejné.
* Obsah obrazce mezi konstantní funkcí $f$ a osou $x$ nad intervalem
  $[a,b]$ se vypočte snadno, protože se jedná o obdélník se stranami
  $f$ a $\Delta x=b-a$. Proto $$S=f\cdot \Delta x.$$ Tento přístup
  však není možné použít, pokud se funkce $f$ na intervalu $[a,b]$
  mění. Formálně je tato úloha stejná jako ostatní úlohy výše, má však
  snadnou geometrickou interpretaci. Právě tuto interpretaci využijeme
  v následujícím k definici druhého typu určitého integrálu
  (Riemannova).

Všechny uvedené vzorce mají tvar součinu a předpokládají, že se žádný z činitelů během děje nemění. Proto také nestačí vynásobit rychlost růstu časem, pokud se rychlost během této doby mění. Jak postupovat, ukážeme na součinu $f\,\Delta x$.

* Je-li $f$ konstantní, stačí součin $f\,\Delta x$.
* Je-li $f$ konstantní po částech, sečteme součiny za jednotlivé části, $f_1\Delta x_1+f_2\Delta x_2$.
* Mění-li se $f$ spojitě, rozdělíme interval $[a,b]$ na mnoho malých částí délky $\Delta x$. Na každé z nich je $f$ skoro konstantní a příspěvky opět sečteme.

Čím jemnější dělení, tím přesnější součet. Prostředky matematické analýzy je možné "zjemňovat dělení do
nekonečna", přesněji, můžeme použít limitní přechod podobný limitnímu
přechodu, který v definici derivace převedl podíl (průměrnou
rychlost) na derivaci (okamžitou rychlost). Díky tomu není nutné se
omezovat na po částech konstantní funkce, ale postup bude fungovat i
pro velmi obecné funkce. Výsledným produktem je *Riemannův určitý integrál*
$$\int_a^b f(x)\,\mathrm dx=\lim_{\Delta x\to 0}\sum f(x_i)\,\Delta x.$$
Odtud pochází i zápis. Znak $\int$ je protažené písmeno S jako součet a $\mathrm dx$ připomíná velmi malé $\Delta x$. Geometricky jde pro kladnou funkci o obsah plochy mezi grafem a osou $x$. Kde je funkce záporná, jsou záporné i příspěvky, a integrál proto může vyjít záporný nebo nulový.

(pr-integraly-nerovnomerne-zatizena-police)=
**Příklad (nerovnoměrně zatížená police).** Police délky $800\,\mathrm{mm}$ nese knihy, které jsou vpravo větší. Zatížení na jednotku délky je $q(x)=0{,}1+0{,}0005x$ newtonů na milimetr, vlevo tedy $0{,}1$ a vpravo $0{,}5\,\mathrm N/\mathrm{mm}$. Jakou silou působí knihy celkem?

**Řešení.** Polici rozdělíme na čtyři části dlouhé $200\,\mathrm{mm}$ a na každé počítáme se zatížením na jejím levém konci.
$$F\approx(0{,}1+0{,}2+0{,}3+0{,}4)\cdot 200=200\,\mathrm N$$
Skutečná síla je větší, protože zatížení doprava roste. Zjemníme dělení.

|Počet částí|4|8|100|limita|
|:---|---:|---:|---:|---:|
|Součet|200 N|220 N|238,4 N|240 N|

Limitu dá přímo integrál,
$$F=\int_0^{800}\bigl(0{,}1+0{,}0005x\bigr)\,\mathrm dx=\left[0{,}1x+0{,}00025x^2\right]_0^{800}=80+160=240\,\mathrm N.$$

Všimněme si, co jsme udělali. Součet nekonečně mnoha příspěvků jsme vypočítali pomocí primitivní funkce. Že obě pojetí určitého integrálu dávají stejné číslo, zaručuje jedna z nejdůležitějších vět matematiky.

```{prf:theorem} Newtonova–Leibnizova věta
:nonumber:
Je-li $f$ spojitá funkce na intervalu $[a,b]$ a $F$ její primitivní funkce, je limita součtů $\sum f(x_i)\,\Delta x$ rovna $F(b)-F(a)$.
```

Riemannův integrál je velmi názorný, ale poměrně obtížně se
počítá, pokud postupujeme přímo podle definice. Pokud však je funkce v
určitém smyslu pěkná (má primitivní funkci na intervalu, který uvnitř
obsahuje interval $[a,b]$), jsou Riemannův a Newtonův integrál
stejné. Proto mezi nimi nerozlišujeme, používáme jeden pojem **určitý
integrál** a počítáme jej pomocí definice Newtonova integrálu. Úlohu tedy sestavíme jako součet příspěvků a vypočítáme ji pomocí primitivní funkce.

Newtonova–Leibnizova věta udává, jak vypočteme určitý integrál pomocí neurčitého. Zajímavé
je, že v některých případech je vhodné postupovat naopak a určit
neurčitý integrál pomocí integrálu určitého, což si ukážeme v
následující přednášce.

(pr-integraly-draha-pohybu-promennou-rychlosti)=
````{prf:algorithm} Dráha pohybu proměnnou rychlostí
:class: dropdown

**Nasčítání příspěvků k celkové dráze**

\iffalse

<div class='obtekat'>

```{figure} parasutista.jpg
Při pohybu proměnnou rychlostí je dráha integrálem rychlosti. Zdroj: pixabay.com
```

</div>

\fi

1. Těleso pohybující se po dobu $\Delta t$ konstantní rychlostí $v$ po
   přímce urazí dráhu $$s=v\Delta t.$$
1. Těleso pohybující se po dobu $\Delta t_1$ konstantní rychlostí
   $v_1$ po přímce a poté po dobu $\Delta t_2$ rychlostí $v_2$ urazí
   celkovou dráhu $$s=v_1\Delta t_1+v_2\Delta t_2.$$ Toto je možné
   zobecnit na libovolný pohyb skládající se z konečného počtu úseků,
   kdy se těleso pohybuje konstantní rychlostí.  $$s=v_1\Delta
   t_1+v_2\Delta t_2+\cdots +v_k \Delta t_k=\sum_{i=1}^k v_i\Delta t_i$$
   Příspěvek za každou část pohybu, kdy je rychlost konstantní, je
   $$\Delta s=v\Delta t, $$ kde $v$ a $\Delta t$ jsou příslušná
   rychlost a doba pohybu, po kterou je rychlost konstantní.
1. Pokud se rychlost mění spojitě a $a$ a $b$ jsou počáteční a koncový
   okamžik pohybu, platí $$s=\int_a^b v(t)\,\mathrm dt.$$

````

(pr-integraly-celkova-sila-vody-na-prehradu)=
````{prf:algorithm} Celková síla vody na přehradu
:class: dropdown

**Nasčítání příspěvků k celkové síle na přehradu**

\iffalse

<div class='obtekat'>

```{figure} mojzisuv_most.jpg
Celkovou sílu působící na jednu stěnu Mojžíšova mostu podle obrázku  není možné určit středoškolským vzorcem, protože tlak není podél celé  stěny konstantní, ale mění se s hloubkou. Zdroj:  https://www.flickr.com/photos/huphtur
```

```{figure} prehrada.png
Celkovou sílu působící na jednu stěnu mostu získáme jako součet sil  na myšlené vodorovné pásy dělící tuto stěnu.
```

</div>

\fi

[Mojžíšův
most](http://www.netherlands.cz/mkportal/modules/wiki/index.php/Moj%C5%BE%C3%AD%C5%A1%C5%AFv_most)
(Holandsko, pevnost Fort de Roovere) je v celosvětovém měřítku
unikátním mostem. Je postavený ze dřeva a zanořený do vodního příkopu
okolo pevnosti tak, aby splýval s krajinou. Představme si
zjednodušeně, že vodní masu drží svislá dřevěná stěna a budeme se
snažit najít celkovou sílu působící na tuto stěnu tlakem vodní
masy. (Ve skutečnosti most leží na dně a dno se zvedá směrem ke stěnám
mostu. Google umí najít stavební plán mostu.) Délku mostu označíme
$L$, výšku stěny (přesněji vzdálenost ode dna po hladinu vody)
označíme $H$.

1. Tlaková síla na rovinnou plochu o obsahu $S$ vyvolaná tlakem $p$ je
   rovna $$F=pS.$$ Tlak v hloubce $h$ je dán vzorcem $$p=h\rho g,$$
   kde $\rho$ je hustota vody a $g$ tíhové zrychlení.
1. Myšlenkově rozdělíme celou stěnu na části. Tlaková síla na celou
   stěnu je rovna součtu tlakových sil, které působí na jednotlivé
   části. Má smysl volit části tak, aby na nich byl tlak
   konstantní. Myšlenkově tedy stěnu rozřežeme na vodorovné pásky.
1. Na myšlený vodorovný pás, který má výšku $\Delta x$ a je v hloubce
   $x$, působí tlak $p=x\rho g$. Obsah pásu je podle vzorce pro obsah
   obdélníka $\Delta S=L\Delta x$. Celková síla působící na tento pás
   je $$\Delta F=p\Delta S=L\rho g x\Delta x.$$
1. Celkovou sílu na celou stěnu najdeme sečtením všech
   příspěvků. Formálně $$F=\sum L\rho g x\Delta x.$$ Protože těchto
   příspěvků je nekonečně mnoho, sečteme je integrálem
   $$F=\int_0^H L\rho gx\,\mathrm dx.$$
1. Po výpočtu dostáváme
   \dm $$F=\int_0^H L\rho gx\,\mathrm dx=L\rho g\int_0^H x\,\mathrm dx =L\rho g \left[\frac 12 x^2\right]_0^H=L\rho g \left[\frac 12 H^2-\frac 12 0^2\right]=\frac 12 LH^2 \rho g. $$
   Tento vztah je stejný, jako kdyby na celou plochu o velikosti $LH$
   působila tlaková síla vyvolaná tlakem $\frac 12 H\rho g$,
   tj. tlakem v poloviční hloubce.

````

(pr-integraly-celkovy-tok-potrubim)=
````{prf:algorithm} Celkový tok potrubím
:class: dropdown

**Nasčítání příspěvků k celkovému toku potrubím**

\iffalse

<div class='obtekat'>

```{figure} flow.jpg
Parabolické rozložení rychlosti v toku je nejen v potrubí, ale můžeme někdy pozorovat přímo v přírodě. Zdroj: pixabay.com (Anders Sandberg).
```

</div>

\fi

V předchozím příkladě jsme "krájeli" přehradu na vodorovné pásy,
protože ve vodorovném směru byl konstantní parametr, který jsme
potřebovali mít konstantní pro výpočet k celkovému příspěvku. V
následujícím případě je obdobný parametr konstantní na kružnicích a
proto budeme dělit a sčítat příspěvky pomocí mezikruží.

V potrubí o poloměru $R$ teče viskózní tekutina tak, že uprostřed má
maximální rychlost a u stěn nulovou. Rychlost ve vzdálenosti $r$ od
osy potrubí je dána vztahem $$v(r)=v_{max}\frac{R^2-r^2}{R^2}.$$
Střední rychlost dostaneme jako celkový tok potrubím dělený obsahem
$S=\pi R^2$. Tok v případě konstantní rychlosti je součinem rychlosti
a obsahu průřezu. V případě rychlosti nekonstantní rozdělíme průřez na
části $\Delta S$, na každé části určíme příspěvek k celkovému toku a
poté vše sečteme, tj.  $$Q=\sum_{\text{průřez}} v(r)\Delta S$$ Protože
rychlost závisí na $r$, je stejná na kružnicích a proto se jeví vhodné
rozdělit průřez na mezikruží a sečíst přes poloměr těchto
mezikruží. Budeme tedy integrovat přes proměnnou $r$. Vyjádření $Q$
přepíšeme do tvaru $$Q=\sum_{\text{průřez}} v(r)\frac{\Delta S}{\Delta
r}\Delta r$$ a limitním přechodem se změní suma na integrál a podíl
změn na derivaci, tj.  $$Q=\int_0^R v(r)\frac{\mathrm d S}{\mathrm d
r}\,\mathrm d r =\int_0^R v_{max}\frac{R^2-r^2}{R^2}\frac{\mathrm d
S}{\mathrm d r}\,\mathrm d r .$$ Odsud pomocí $S=\pi r^2$,
$\frac{\mathrm dS}{\mathrm dr}=2\pi r$ dostáváme po vytknutí konstant,
roznásobení závorek a integraci 
\dm$$Q=\frac{2\pi v_{max}}{R^2}\int_0^R (R^2-r^2)r\,\mathrm dr=\frac{2\pi v_{max}}{R^2}\left[R^2\frac{r^2}{2}-\frac {r^4}4\right]_0^R =\frac{2\pi v_{max}}{R^2} \frac{R^4}{4} =\frac{v_{max}}{2} \pi R^2.$$ 
Tok je tedy formálně stejný, jako by voda tekla v celém průřezu
rychlostí poloviční ve srovnání s maximální rychlostí ve středu
trubice. Proto je $\frac {v_{max}}2$ nazývána střední profilová rychlost průřezu. 

(Volně podle Dany Říhové a Jany Markové, Poznámky k přednáškám z Hydrauliky, přednáška č. 3.)

````

(pr-integraly-moment-setrvacnosti-tyce)=
````{prf:algorithm} Moment setrvačnosti tyče
:class: dropdown

**Nasčítání příspěvků k celkovému momentu setrvačnosti tyče**

\iffalse

<div class='obtekat'>

```{figure} bohdanka.jpg
Při posuzování stability rozhledny hraje moment setrvačnosti ústřední roli. Moment setrvačnosti rozhledny je možné získat součtem momentů setrvačnosti jednotlivých trámů. Rozhledna Bohdanka. Zdroj: http://tvstav.cz
```

```{figure} 4.png
Tyč rotující okolo kolmé osy.
```

```{figure} wallenda.jpg
Provazochodec při přechodu přes Grand Canyon. Zdroj:  cbsnews.com
```

</div>

\fi

* Kinetická energie tělesa o hmotnosti $m$ pohybujícího se posuvným
  pohybem rychlostí $v$ je dána vztahem $E=\frac 12 mv^2$. Kinetická energie
  tělesa o momentu setrvačnosti $J$ pohybujícího se otáčivým pohybem
  úhlovou rychlostí $\omega$ je dána vztahem $E=\frac 12 J\omega
  ^2$. Odsud vidíme, že energie potřebná k vyvolání rotačního pohybu
  je úměrná momentu setrvačnosti. Moment setrvačnosti je tedy jakousi
  mírou odolnosti tělesa vůči silám, které se jej snaží uvést do
  rotačního pohybu. Zjednodušeně, větší moment setrvačnosti znamená,
  že těleso je stabilnější.
* Moment setrvačnosti hmotného bodu o hmotnosti $m$ vzhledem k ose
  otáčení vzdálené $r$ od tohoto bodu je $J=mr^2$. Pro soustavu
  hmotných bodů stačí příspěvky sečíst. Pro případ tělesa se spojitě
  rozloženou hmotností bychom museli "sečíst nekonečně mnoho nekonečně
  malých příspěvků" a proto sčítáme integrálem.

Budeme studovat rotaci tyče o hmotnosti $m$ a délce $L$ okolo osy
kolmé k tyči. Nechť je tyč položena podél osy $x$ a rotuje okolo osy
$y$. Kousek tyče o délce $\Delta x$ má hmotnost $\frac{\Delta x}{L}m$
a pokud je jeho vzdálenost od osy $y$ rovna $x$, příspěvek k celkovému
momentu setrvačnosti je $$\Delta J= \frac{\Delta x}{L}m x^2 =\frac{m}{L} x^2\Delta x.$$ Celkový moment setrvačnosti je dán
integrálem, ale závisí na poloze tyče vzhledem k ose otáčení.

1. Pro tyč umístěnou levým koncem v počátku dostáváme moment vzhledem
   k ose procházející koncem tyče ve tvaru $$J=\int_0^L \frac{m}{L}
   x^2\,\mathrm dx=\frac mL \left[\frac 13 x^3\right]_0^L= \frac mL
   \frac 13 L^3=\frac 13 mL^2.  $$
1. Pro tyč umístěnou středem v počátku dostáváme moment vzhledem k ose
   procházející středem ve tvaru
   \dm$$J=\int_{-\frac L2}^{\frac L2} \frac{m}{L} x^2\,\mathrm dx=\frac mL \left[\frac 13 x^3\right]_{-\frac L2} ^{\frac L2} = \frac mL \left[\frac 13 \frac {L^3}8 - \frac 13 (-1)^3 \frac {L^3}8\right] = \frac 1{12} mL^2. $$

**Závěr.**

* Na roztočení tyče okolo konce je potřeba více energie, než na
  roztočení okolo středu. Čtyřikrát více. (Z praxe víme, že s dlouhým
  žebřem se manipuluje nejlépe, pokud jej držíme uprostřed.)
* Tyč o konstantní délkové hustotě $\tau$ (dané použitým průřezem a
  materiálem) má hmotnost $m=\tau L$ a moment setrvačnosti vzhledem ke
  středu $$J=\frac1{12}\tau L^3.$$ Vidíme, že moment setrvačnosti
  roste dramaticky při zvětšování délky, s třetí mocninou. Proto
  provazochodci nosí na laně dlouhou tyč a proto při extrémních
  výkonech, jako je přechod Grand Canyon, bývá použita extrémně dlouhá
  tyč (pro Grand Canyon 9.1 metrů a 20 kilogramů, viz [Nik
  Wallenda](https://en.wikipedia.org/wiki/Nik_Wallenda#Canyon_walk)).

````

(pr-integraly-jak-se-prohne-police)=
## Jak se prohne police

Vraťme se k polici z přednášky o lineární aproximaci. Má délku $L=800\,\mathrm{mm}$, leží na koncích na podpěrách a nese zatížení $q=0{,}3\,\mathrm N/\mathrm{mm}$. Cestu k průhybu rozdělíme na tři kroky.

### Krok 1: ohybový moment

Kdo zkoušel povolit zarezlý šroub, ví, že nezáleží jen na síle, ale i na délce klíče. Otáčivý účinek síly vyjadřuje *moment síly*,
$$\text{moment}=\text{síla}\times\text{rameno},$$
kde rameno je kolmá vzdálenost síly od místa, kolem kterého se otáčí. Jednotkou je newton krát metr, u nábytku častěji newton krát milimetr. Síla $100\,\mathrm N$ na klíči dlouhém $0{,}2\,\mathrm m$ má moment $20\,\mathrm N\,\mathrm m$.

Podobně působí síly na polici. Myšlenkově ji v místě $x$ rozřízneme a podíváme se na síly, které působí na její levou část.

* Podpěra tlačí nahoru. Celé zatížení je $qL$ a každá podpěra nese polovinu, tedy $\frac{qL}2$. Rameno vzhledem k řezu je $x$.
* Knihy na levé části tlačí dolů silou $qx$. Jejich působiště je uprostřed této části, rameno je tedy $\frac x2$.

Oba účinky působí proti sobě a rozdíl je *ohybový moment* v místě $x$,
$$M(x)=\frac{qL}2\cdot x-qx\cdot\frac x2=\frac q2\,x(L-x).$$
Tímto momentem se snaží vnější síly polici v řezu ohnout a materiál v řezu mu musí odolat.

Na podpěrách, pro $x=0$ a $x=L$, je moment nulový. Největší je uprostřed, kde má hodnotu
$$M\left(\frac L2\right)=\frac{qL^2}{8}=\frac{0{,}3\cdot 800^2}{8}=24\,000\,\mathrm N\,\mathrm{mm}=24\,\mathrm N\,\mathrm m.$$
Proto se přetížená police láme uprostřed.

```{figure} police_moment.png
Police zatížená knihami (nahoře), ohybový moment (uprostřed) a průhyb (dole). Průhyb je kladný směrem dolů, svislá osa je proto otočená.
```

### Krok 2: moment určuje zakřivení

Ohybový moment desku zakřivuje. Čím větší je moment, tím větší je zakřivení, a čím tužší je deska, tím je zakřivení menší. Pro malé deformace je tato závislost lineární, stejně jako ostatní materiálové zákony. Zakřivení málo skloněné křivky udává druhá derivace. Označíme-li $y(x)$ průhyb police v místě $x$ kladný směrem dolů, platí

$$EI\,\frac{\mathrm d^2y}{\mathrm dx^2}=-M(x).$$ (integraly-ohyb)

Součin $EI$ je *ohybová tuhost*. Modul pružnosti $E$ popisuje materiál a *kvadratický moment průřezu* $I$ popisuje tvar průřezu. Odkud se $I$ bere, vysvětlíme v přednášce o integrálu přes průřez. Dnes ho vezmeme jako zadané číslo. Pro naši polici je
$$E=2500\,\mathrm{MPa},\qquad I=121\,500\,\mathrm{mm}^4,\qquad EI=3{,}0375\cdot 10^8\,\mathrm N\,\mathrm{mm}^2.$$
Znaménko minus souvisí s volbou směru. Průhyb nejprve roste a od středu zase klesá, sklon se tedy zleva doprava zmenšuje a druhá derivace je záporná.

### Krok 3: dvakrát integrujeme

Známe druhou derivaci, hledáme funkci. Dosadíme moment,
$$EI\,y''=-\frac q2\bigl(Lx-x^2\bigr),$$
a integrujeme. Při každé integraci přibude jedna konstanta.
$$\begin{aligned}
EI\,y'&=-\frac q2\left(\frac{Lx^2}{2}-\frac{x^3}{3}\right)+C_1\\
EI\,y&=-\frac q2\left(\frac{Lx^3}{6}-\frac{x^4}{12}\right)+C_1x+C_2
\end{aligned}$$

Konstanty určíme z toho, jak je police uložená. Na podpěrách se nemůže prohnout, proto $y(0)=0$ a $y(L)=0$. Takovým podmínkám říkáme *okrajové podmínky*.

* Z podmínky $y(0)=0$ plyne $C_2=0$.
* Z podmínky $y(L)=0$ plyne $\displaystyle C_1L=\frac q2\left(\frac{L^4}{6}-\frac{L^4}{12}\right)=\frac{qL^4}{24}$, a tedy $\displaystyle C_1=\frac{qL^3}{24}$.

Po dosazení a úpravě má prohnutá police tvar

$$y(x)=\frac{q}{24EI}\bigl(x^4-2Lx^3+L^3x\bigr).$$ (integraly-pruhyb)

Největší průhyb je uprostřed. Pro $x=\frac L2$ je závorka rovna $\frac{L^4}{16}-\frac{L^4}{4}+\frac{L^4}{2}=\frac{5L^4}{16}$ a dostáváme
$$w=\frac{5qL^4}{384EI}=\frac{5\cdot 0{,}3\cdot 800^4}{384\cdot 3{,}0375\cdot 10^8}\approx 5{,}3\,\mathrm{mm}.$$

To je hledaný vzorec. Pochází z jediné rovnice o zakřivení, dvou integrací a dvou podmínek na okrajích. Počítáme průhyb krátce po zatížení. Desky na bázi dřeva se pod trvalým zatížením prohýbají dál a po letech může být průhyb výrazně větší.

```{prf:remark} Rovnice ohybu ze zatížení
:nonumber:
Druhá derivace momentu $M(x)=\frac q2(Lx-x^2)$ je $-q$. Když tedy rovnici {eq}`integraly-ohyb` dvakrát zderivujeme, dostaneme
$$EI\,\frac{\mathrm d^4y}{\mathrm dx^4}=q.$$
Tato rovnice nevyžaduje předem znát moment. Integruje se čtyřikrát, a proto potřebuje čtyři okrajové podmínky. Pro volně položenou polici to jsou $y=0$ a $y''=0$ na obou koncích, protože na podpěře je nulový průhyb i ohybový moment.
```

```{admonition} Otázka
:class: tip
Konce police pevně zasadíme do boků skříně tak, že se nemohou ani natočit. Říkáme, že je police *vetknutá*. Jak se změní okrajové podmínky? Bude průhyb větší, nebo menší?
```

```{admonition} Odpověď
:class: dropdown
Na koncích bude nulový průhyb a také nulový sklon, tedy $y=0$ a $y'=0$. Podmínka $y''=0$ už neplatí, protože uložení na desku působí momentem. Rovnice $EIy^{(4)}=q$ má s těmito podmínkami řešení
$$y=\frac{q}{24EI}\,x^2(L-x)^2$$
a uprostřed vychází $\frac{qL^4}{384EI}\approx 1{,}05\,\mathrm{mm}$. To je pětkrát méně než u volně položené police. Skutečné spoje jsou někde mezi oběma případy.
```

## Shrnutí, hlavní myšlenky

* Někdy máme zadánu rychlost, s jakou se mění veličina a potřebujeme znát funkční předpis pro tuto veličinu, tj. hodnotu v libovolném čase. To je úloha inverzní k derivaci a řeší ji neurčitý integrál.
* Při zadané rychlosti změny není možné bez zadání výchozího stavu určit hodnotu veličiny, která se mění. Je možné vypočítat jenom změnu této veličiny za určitý časový úsek (Newtonův určitý integrál) anebo je řešení dáno až na počáteční stav vyjádřený integrační konstantou v neurčitém integrálu.
* Někdy potřebujeme veličinu, která nás zajímá, najít posčítáním nekonečně mnoha příspěvků. Toto je v situaci, kdy se "za běhu" mění parametry úlohy, například se během pohybu mění rychlost pohybu. V tomto případě používáme Riemannův určitý integrál, který je definovaný jinak než Newtonův, ale v prakticky zajímavých úlohách se počítá stejně.
* Další aplikací procesu opačného k derivování je úloha, kdy jsou vlastnosti křivky popsány pomocí derivace a hledáme rovnici pro tuto křivku. Příkladem je prohnutá police.
* Ohybový moment je součet účinků síla krát rameno. Určuje zakřivení police a dvojí integrací z něj dostaneme průhyb.
* Integrační konstanty u police určují okrajové podmínky. Vyjadřují, jak je police uložená.

**Ke zkoušce** si odneste výpočet neurčitého i určitého integrálu z mocnin a exponenciál (často s parametrem), výpočet změny veličiny ze zadané rychlosti a slovní interpretaci integrálu i s jednotkou. Odvození průhybu police nemusíte umět zpaměti, máte mu ale rozumět.

(pisemky-integraly)=
### Otázky z písemek

1. Vypočtěte integrál $\int \bigl(x^2-e^{2x}\bigr)\,\mathrm dx$.
1. Vypočtěte integrál $\int \bigl(3\sqrt x-e^{-3x}\bigr)\,\mathrm dx$.
1. Voda se z nádrže odpařuje rychlostí $r(t)=3-0{,}5t$ litrů za den, kde $t$ je čas ve dnech. Kolik vody se odpaří během prvních čtyř dnů?
1. Veličina $r(t)=0{,}1e^{-t}$ udává v gramech za hodinu rychlost, s jakou dřevo ve vlhku nasává vodu. Vypočtěte, kolik vody dřevo nasaje za první hodinu a kolik za druhou hodinu.
1. Veličina $r(t)$ udává rychlost, s jakou dopoledne roste teplota vzduchu po mrazivé noci. Navrhněte, v jakých jednotkách by se taková rychlost dala měřit. Napište, jakou slovní interpretaci by měl integrál $\int_a^b r(t)\,\mathrm dt$ a v jakých by vycházel jednotkách.
1. Integrál typicky používáme pro hledání změny veličiny ze zadané rychlosti. Ze střední a základní školy a z běžného života ale víme, že stačí rychlost vynásobit s časem a dostáváme změnu. Například rychlost růstu cen v korunách za rok vynásobíme počtem let a budeme mít celkové zdražení za daný počet let. Vysvětlete tento rozpor. Proč máme ambice počítat změnu pomocí integrálu, když se nabízí mnohem jednodušší postup pomocí násobení?
1. Napište dva příklady využití integrálního počtu. Jeden příklad pro integraci podle času a jeden příklad pro integraci podle polohy. V každém z příkladů vysvětlete, co vyjadřuje integrovaná funkce a co vyjadřuje výsledný integrál.
1. Napište příklad funkce a intervalu tak, aby integrál této funkce na tomto intervalu byl záporný. Pokud takový příklad není možné sestavit, vysvětlete proč.

```{admonition} Odpovědi
:class: dropdown
1. $\displaystyle\frac{x^3}{3}-\frac 12e^{2x}+C$.
1. $\displaystyle 3\cdot\frac 23x^{3/2}-\frac{1}{-3}e^{-3x}+C=2x^{3/2}+\frac 13e^{-3x}+C$.
1. $\int_0^4(3-0{,}5t)\,\mathrm dt=\left[3t-0{,}25t^2\right]_0^4=12-4=8$. Odpaří se 8 litrů vody.
1. Za první hodinu $\int_0^1 0{,}1e^{-t}\,\mathrm dt=\left[-0{,}1e^{-t}\right]_0^1=0{,}1\bigl(1-e^{-1}\bigr)\approx 0{,}063\,\mathrm g$, za druhou $\int_1^2 0{,}1e^{-t}\,\mathrm dt=0{,}1\bigl(e^{-1}-e^{-2}\bigr)\approx 0{,}023\,\mathrm g$.
1. Rychlost lze měřit například ve stupních Celsia za hodinu. Integrál udává, o kolik se teplota vzduchu změnila od času $a$ do času $b$, a vychází ve stupních Celsia (stupně za hodinu násobíme hodinami).
1. Násobení je správné jen tehdy, je-li rychlost po celou dobu konstantní. Pokud se rychlost mění, není jasné, kterou její hodnotou máme násobit. Integrál rozdělí dobu na krátké úseky, na kterých je rychlost skoro konstantní, a příspěvky sečte. Pro konstantní rychlost dává integrál stejný výsledek jako násobení, rozpor tedy nenastává.
1. Podle času například: integrovaná funkce je rychlost ohřevu dílce ve stupních za minutu, integrál udává, o kolik stupňů se dílec za daný čas ohřeje. Podle polohy například: integrovaná funkce je zatížení police na jednotku délky, integrál je celková síla, kterou police nese.
1. Stačí funkce, která je na daném intervalu záporná, například $\int_0^1(-1)\,\mathrm dx=-1$. Pokud je funkce rychlostí změny, znamená to, že veličina klesá a její změna je záporná.
```

### Kontrolní otázky

1. Proč potřebujeme k výpočtu teploty počáteční hodnotu, ale k výpočtu její změny ne?
1. Kolik okrajových podmínek potřebuje rovnice $EIy^{(4)}=q$? Které to jsou u volně položené a které u vetknuté police?
1. Kde je u volně položené police největší ohybový moment a kde nulový? Co z toho plyne pro umístění spoje desky z kusů?

```{admonition} Odpovědi
:class: dropdown
1. Rychlost říká jen to, jak se teplota mění. Změnu z ní vypočítáme, ale odkud změna začala, je samostatná informace. Při výpočtu změny se integrační konstanta odečte.
1. Čtyři. U volně položené $y=y''=0$ na obou koncích, u vetknuté $y=y'=0$ na obou koncích.
1. Největší je uprostřed, nulový na podpěrách. Spoj je vhodné umístit co nejblíže k podpěře, kde je namáhán nejméně ohybem.
```
