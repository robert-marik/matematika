# Diferenciální rovnice

> * Sestavíme diferenciální rovnici ze slovního popisu.
> * Procvičíme separaci proměnných a výpočet doby, za kterou děj dosáhne zadaného stavu.
> * Posoudíme rovnovážné stavy a vyzkoušíme Eulerovu metodu.

_Umění najít řešení diferenciální rovnice je sympatické a procvičíme je v několika úlohách. Není to však nic proti umění sestavit model (naučili jsme se již v prvním cvičení a připomeneme si v následující úloze), umění posoudit jednoznačnost řešení (většina modelů se řeší numericky a musíme být přesvědčeni o smysluplnosti takové činnosti) a stabilitu řešení (řešení, která nejsou stabilní, jsou sice v souladu s přírodními zákony, ale pravděpodobnost jejich spontánního výskytu je nulová). Jednoznačnost a zjednodušenou verzi stability řešení (stabilita konstantních řešení) jsme viděli na přednášce a připomeneme v dalších příkladech._

(pr-cv07-sestaveni-rovnice-ze-slovniho-popisu)=
## Sestavení rovnice ze slovního popisu

Zapište děje diferenciální rovnicí a doplňte počáteční podmínku. Konstanty úměrnosti volte kladné.

1. Dřevo s vlhkostí $8\,\%$ je v místnosti s rovnovážnou vlhkostí $12\,\%$. Vlhkost se mění rychlostí úměrnou rozdílu od rovnováhy.
1. Dílec o teplotě $20\,{}^\circ\mathrm C$ vložíme do lisu s teplotou $120\,{}^\circ\mathrm C$. Teplota roste rychlostí úměrnou rozdílu teplot.
1. Tloušťka vrstvy vosku na desce stolu se používáním zmenšuje rychlostí úměrnou této tloušťce. Na začátku je $0{,}1\,\mathrm{mm}$.
1. Z nádrže s $200$ litry laku se odebírá stálých $5$ litrů za hodinu a navíc se za hodinu odpaří $1\,\%$ aktuálního množství.

_Všechny úlohy zmiňují rychlost změny, tj. derivaci. V poslední z nich se na změně podílejí dva procesy a jejich účinek se sčítá. Úloha navíc připomíná, jak se pracuje se změnou vyjádřenou procenty. Toto je používané například při úročení spojitým úrokem. Pokud pokles změníme na růst, tj. pokud změníme znaménka u derivace, máme okamžitě model růstu financí na účtu, na kterém se pravidelně připisuje úrok a k tomu se přidává fixní úložka._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\displaystyle\frac{\mathrm du}{\mathrm dt}=k(12-u)$, $u(0)=8$. Vlhkost roste, proto je pravá strana na začátku kladná.
1. $\displaystyle\frac{\mathrm dT}{\mathrm dt}=k(120-T)$, $T(0)=20$.
1. $\displaystyle\frac{\mathrm dh}{\mathrm dt}=-kh$, $h(0)=0{,}1$.
1. $\displaystyle\frac{\mathrm dV}{\mathrm dt}=-5-0{,}01V$, $V(0)=200$. Rychlosti obou úbytků se sčítají. Rovnice platí, dokud v nádrži nějaký lak je.
```

(pr-cv07-rust-ryb-podle-bertalanffyho)=
````{prf:algorithm} Růst úměrný vzdálenosti od cílové hodnoty
:class: dropdown

**Model růstu úměrného vzdálenosti od cílové hodnoty**

\iffalse

```{figure} pstruh.jpg
Model popsaný v této úloze se často používá například při studiu růstu ryb. Obrázek: pixabay.com, PublicDomainImages
```

\fi

Mnoho
živočichů roste tak, že mohou dorůstat jisté maximální délky a
rychlost jejich růstu je úměrná délce, která jim do této maximální
délky chybí (tj. kolik ještě musí do této maximální délky
dorůst). Sestavte matematický model popisující takovýto růst
(von Bertalanffy growth model).

_Jakmile vidíme, že v zadání figuruje rychlost změny veličiny,
  která nás zajímá, je jasné, že kvantitativní model bude obsahovat
  derivaci. Rovnici je možné i vyřešit, a to stejně jako u sušení řeziva v další úloze._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $L$ délka a $L_{\max}$ maximální délka, potom do maximální délky chybí  $L_{\max}-L$ a model má tvar $$\frac{\mathrm dL}{\mathrm dt}=k (L_{\max}-L).$$


```

````

(pr-cv07-kontaminace-a-cisteni)=
````{prf:algorithm} Kontaminace a čištění
:class: dropdown

**Kontaminace a čištění**

\iffalse

```{figure} kontaminace.jpg
pixabay.com
```

\fi

Znečišťující látky se v kontaminované oblasti rozkládají tak, že za den se samovolně rozloží 
$8\%$ aktuálního znečištění. Kromě toho pracovníci odstraňují látky rychlostí $30$
galonů denně. Vyjádřete tento proces kvantitativně pomocí vhodného
modelu.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $y$ znečištění v galonech a $t$ čas ve dnech, má model tvar
$$\frac{\mathrm dy}{\mathrm dt}=-0.08y-30.$$

```

````

(pr-cv07-suseni-reziva)=
## Sušení řeziva

Řezivo s vlhkostí $40\,\%$ schne při rovnovážné vlhkosti $8\,\%$ podle rovnice
$$\frac{\mathrm du}{\mathrm dt}=-0{,}1\,(u-8),$$
kde $t$ je čas ve dnech.

1. Jak rychle vlhkost klesá na začátku a jak rychle ve chvíli, kdy má řezivo $12\,\%$?
1. Najděte vlhkost jako funkci času.
1. Za jak dlouho klesne vlhkost na $12\,\%$?
1. Za jakou dobu se zmenší rozdíl od rovnováhy na polovinu? Závisí tato doba na počáteční vlhkosti?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Dosadíme do pravé strany. Pro $u=40$ je $-0{,}1\cdot 32=-3{,}2$, vlhkost klesá o $3{,}2\,\%$ za den. Pro $u=12$ je $-0{,}1\cdot 4=-0{,}4$, tedy osmkrát pomaleji.
1. Konstantní řešení $u=8$ nesplňuje počáteční podmínku. Oddělíme proměnné a integrujeme
   $$\frac{\mathrm du}{u-8}=-0{,}1\,\mathrm dt,\qquad \ln|u-8|=-0{,}1t+C.$$
   Z podmínky $u(0)=40$ plyne $C=\ln 32$ a po odlogaritmování
   $$u(t)=8+32e^{-0{,}1t}.$$
1. Řešíme rovnici
   $$12=8+32e^{-0{,}1t},\qquad e^{-0{,}1t}=\frac18,\qquad t=10\ln 8\approx 20{,}8\,\text{dne}.$$
1. Rozdíl od rovnováhy je $32e^{-0{,}1t}$. Na polovinu klesne, když $e^{-0{,}1t}=\frac12$, tedy za $t=10\ln 2\approx 6{,}9$ dne. Na počáteční vlhkosti tato doba nezávisí. Rozdíl měl klesnout z $32$ na $4$, tedy třikrát na polovinu, a skutečně $3\cdot 6{,}93\approx 20{,}8$.
```

(pr-cv07-nabytek-bez-atestu)=
## Nábytek bez atestu

Formaldehyd se z dřevěného výrobku v malé nevětrané místnosti uvolňuje jenom do dosažení určité rovnovážné koncentrace $c_r$. Rychlost, s jakou přibývá koncentrace formaldehydu ve vzduchu, je úměrná tomu, co do rovnovážné koncentrace chybí. Místnost jsme před chvílí důkladně vyvětrali.

1. Zapište tento proces diferenciální rovnicí s počáteční podmínkou a rovnici vyřešte.
1. Po čtyřech hodinách dosáhla koncentrace poloviny rovnovážné hodnoty. Kdy dosáhne $90\,\%$?
1. Pomůže proti formaldehydu jednorázové vyvětrání?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Označíme $c(t)$ koncentraci v čase $t$. Platí
   $$\frac{\mathrm dc}{\mathrm dt}=k(c_r-c),\qquad c(0)=0.$$
   Oddělíme proměnné a integrujeme. Před logaritmem je minus, protože derivace výrazu $c_r-c$ podle $c$ je $-1$,
   $$\frac{\mathrm dc}{c_r-c}=k\,\mathrm dt,\qquad -\ln(c_r-c)=kt+C.$$
   Pro $t=0$ a $c=0$ je $C=-\ln c_r$. Odsud
   $$\ln\frac{c_r-c}{c_r}=-kt,\qquad c(t)=c_r\left(1-e^{-kt}\right).$$
1. Z podmínky $1-e^{-4k}=\frac12$ je $k=\frac{\ln 2}{4}\approx 0{,}173\,\text{h}^{-1}$. Hodnoty $90\,\%$ dosáhneme, když $e^{-kt}=0{,}1$, tedy za
   $$t=\frac{\ln 10}{k}\approx 13{,}3\,\text{hodiny}.$$
1. Jen nakrátko. Po vyvětrání se koncentrace znovu blíží ke stejné rovnovážné hodnotě a za čtyři hodiny je na její polovině. Pomůže trvalé větrání nebo odstranění zdroje.
```

(pr-cv07-zname-rychlost-jako-funkci-casu)=
## Známe rychlost jako funkci času

Nejjednodušší diferenciální rovnice mají na pravé straně jen čas. Stačí jednou integrovat.

1. Teplota studeného akumulátoru přeneseného do místnosti o pokojové teplotě roste rychlostí $\frac12e^{-t}\ {}^\circ\mathrm C/\mathrm{hod}$, kde $t$ je čas v hodinách. Najděte změnu teploty akumulátoru za prvních pět hodin.
1. Termohrnek bez atestu vyrobený z rozemletého plastu ze staré elektroniky uvolňuje do nápoje zpomalovače hoření (BFR). Tempo se snižuje s rostoucí kontaminací a s klesající teplotou nápoje, tedy klesá v čase. Vhodným modelem může být například rychlost $r(t)=(10-2t)\,\mu\mathrm g/\mathrm{hod}$, kde $t$ je čas v hodinách. Jaké množství BFR se uvolní za první hodinu a jaké za druhou?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Změna teploty je integrálem rychlosti,
   $$\Delta T=\int_0^5\frac12e^{-t}\,\mathrm dt=\frac12\left[-e^{-t}\right]_0^5=\frac12\left(1-e^{-5}\right)\approx 0{,}497\,{}^\circ\mathrm C.$$
1. Za první hodinu se uvolní
   $$\int_0^1(10-2t)\,\mathrm dt=\left[10t-t^2\right]_0^1=9\,\mu\mathrm g$$
   a za druhou
   $$\int_1^2(10-2t)\,\mathrm dt=\left[10t-t^2\right]_1^2=16-9=7\,\mu\mathrm g.$$
   Za druhou hodinu je to o $2\,\mu\mathrm g$ méně. Model má smysl jen do páté hodiny, kdy rychlost klesne na nulu.
```

(pr-cv07-reseni-rovnic-a-pocatecnich-uloh)=
## Řešení ODE a IVP 

1. $\frac{\mathrm dy}{\mathrm dx}=xy^2$
1. $\frac{\mathrm dy}{\mathrm dt}=te^y$
1. $\frac{\mathrm dy}{\mathrm dx}=x\sqrt y$
1. $\frac{\mathrm dy}{\mathrm dx}=x\sqrt y,\ \ y(0)=1$
1. $\frac{\mathrm dr}{\mathrm dt}=kr^3,\ \ r(0)=r_0>0$
1. $\frac{\mathrm dm}{\mathrm dt}=m+2,\ \ m(0)=0$
1. $\frac{\mathrm dm}{\mathrm dt}=m+2,\ \ m(0)=-2$

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\frac{\mathrm dy}{\mathrm dx}=x\cdot y^2$
   *  Konstantní řešení jsou řešení rovnice $$ y^2=0,$$ tj. je jediné konstantní řešení $$ y=0.$$
    * Pro nekonstantní řešení dostaneme po separaci  $$ y^{-2}\mathrm dy=x\mathrm dx $$ a integrováním $$ -\frac 1y=\frac 12 x^2+C.$$
1. $\frac{\mathrm dy}{\mathrm dt}=t\cdot e^y$
    * Konstantní řešení jsou řešení rovnice $$ e^y=0.$$ Protože tato rovnice nemá řešení, zadaná diferenciální rovnice nemá konstantní řešení.
    * Pro nekonstantní řešení dostaneme po separaci  $$ e^{-y}\mathrm dy= t\mathrm dt$$ a integrováním $$ -e^{-y}=\frac 12 t^2 +C.$$
1. $\frac{\mathrm dy}{\mathrm dx}=x\cdot \sqrt y$
    * Konstantní řešení jsou řešení rovnice $$ \sqrt y=0,$$ tj. jediné řešení $$ y=0.$$
    * Pro nekonstantní řešení dostaneme po separaci  $$ \frac 1{\sqrt y}\mathrm dy=x\mathrm dx $$ a integrováním $$ 2\sqrt y=\frac 12 x^2+C.$$
1. $\frac{\mathrm dy}{\mathrm dx}=x\sqrt y,\ \ y(0)=1$
    * Konstantní řešení $$y=0$$ (viz předchozí příklad) nesplňuje počáteční podmínku a proto jej nemusíme uvažovat.
    * Obecné řešení  $$ 2\sqrt y=\frac 12x^2 +C$$ dává po dosazení $x=0$ a $y=1$ rovnici $$2\sqrt 1=0+C.$$ Odsud dostáváme $C=2$ a řešení zadané počáteční úlohy je $$2\sqrt y=\frac 12 x^2+2.$$
1. $\frac{\mathrm dr}{\mathrm dt}=k\cdot r^3,\ \ r(0)=r_0>0$
    * Konstantní řešení jsou řešení rovnice $$ r^3=0,$$ tj. jediné konstantní řešení je $$ r=0$$ a toto řešení nesplňuje počáteční podmínku.
    * Pro nekonstantní řešení dostaneme po separaci  $$ r^{-3}\mathrm dr=k\mathrm dt $$ a integrováním $$ -\frac 12 r^{-2}=kt+C.$$ Dosazením počáteční podmínky $t=0$, $r=r_0$ dostáváme $$ -\frac 12 r_0^{-2}=C.$$ Tím je dána konstanta $C$ a po použití této konstanty v obecném řešení dostáváme řešení počáteční úlohy ve tvaru $$ -\frac 12 r^{-2}=kt-\frac 12 r_0^{-2}.$$
1. $\frac{\mathrm dm}{\mathrm dt}=m+2$, $m(0)=0$
    * Konstantní řešení jsou řešení rovnice $$ m+2=0,$$ tj. $$ m=-2$$ a toto řešení nesplňuje počáteční podmínku.
    * Pro nekonstantní řešení dostaneme po separaci  $$ \frac1{m+2}\mathrm dm=\mathrm dt $$ a integrováním $$ \ln|m+2|=t+C.$$ Po dosazení počáteční podmínky $t=m=0$ dostáváme $$C=\ln 2$$ a počáteční úloha má řešení $$\ln(m+2)=t+\ln (2).$$ (Vzhledem k počáteční podmínce je $m+2$ kladné a nemusíme psát absolutní hodnotu.)
1. $\frac{\mathrm dm}{\mathrm dt}=m+2$, $m(0)=-2$
    * Konstantní řešení jsou řešení rovnice $$ m+2=0,$$ tj. $$ m=-2.$$ Toto řešení splňuje počáteční podmínku.
    * Pravá strana má ohraničenou (dokonce konstantní) derivaci podle $m$. Proto je řešení každé počáteční úlohy určeno jednoznačně. Řešení z předchozího bodu je jediné a další nemusíme hledat.

```

(pr-cv07-tloustka-ledu)=
````{prf:algorithm} Tloušťka ledu
:class: dropdown

**Tloušťka ledu**

\iffalse 

```{figure} ledni_medved.jpg
pixabay.com
```

\fi 

Takzvaný Stefanův zákon (J. Stefan, Über die Theorie der Eisbildung, insbesondere über die Eisbildung im Polarmeere, 1891) vyjadřuje, že tloušťka ledu na hladině moře roste ve
stabilních podmínkách rychlostí nepřímo úměrnou této tloušťce. Zapište
tento fakt pomocí vhodného matematického modelu a najděte řešení
vzniklé diferenciální rovnice.

```{prf:example} Řešení
:class: dropdown
:nonumber:

$$
\begin{aligned}
\frac{\mathrm dh}{\mathrm dt}&=\frac kh\\
h\,\mathrm dh&=k\, \mathrm dt\\
\int h\,\mathrm dh&=\int k\, \mathrm dt\\
\frac {h^2}{2}&=kt+C\\
\end{aligned}
$$

```

````

(pr-cv07-vypousteni-nadrze)=
````{prf:algorithm} Model vypouštění nádrže
:class: dropdown

**Model vypouštění nádrže**

\iffalse 

```{figure} voda_plastovky.jpg
www.rodovystatek.cz
```

\fi 

Z fyziky je známo, že rychlost, s jakou
vytéká tekutina otvorem u dna nádoby, je úměrná odmocnině výšky hladiny
(protože se mění potenciální energie úměrná výšce na kinetickou
energii úměrnou druhé mocnině rychlosti). Proto je i rychlost, s jakou
se zmenšuje objem vody v nádrži, úměrná odmocnině výšky
hladiny.

Ukažte, že matematickým popisem procesu je diferenciální rovnice.
Napište rovnici pro výšku hladiny vody v nádrži jako funkci času.
Uvažujte tři případy:
nádrž *cylindrického tvaru* (válec postavený na podstavu),
nádrž ve tvaru
*kvádru* 
a nádrž ve tvaru *kužele* otočeného vrcholem dolů (trychtýř). 

_V tomto příkladě vystupuje derivace jako rychlost, ale po přepisu zadání do modelu máme v rovnici dvě různé veličiny, které se mění: objem vody a výšku hladiny. Musíme ještě najít a použít vztah mezi rychlostmi změn těchto veličin. Fyzikální zákon je formulován pro derivaci objemu a nás zajímá derivace výšky._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Buď $V$ objem vody a $h$ výška hladiny od dna.
Podle zadání ve všech případech platí $$\frac {\mathrm dV}{\mathrm dt}=-k_1\sqrt h$$ a musíme derivaci $\frac {\mathrm dV}{\mathrm dt}$ vyjádřit pomocí $\frac {\mathrm dh}{\mathrm dt}$.

Pro cylindr, kvádr nebo jakoukoliv nádrž se svislými stěnami je objem úměrný výšce hladiny, $V=k_2 h$, a proto $\frac {\mathrm dV}{\mathrm dt}=k_2\frac {\mathrm dh}{\mathrm dt}$. Odsud
$$k_2\frac {\mathrm dh}{\mathrm dt}=\frac {\mathrm dV}{\mathrm dt}=-k_1\sqrt h,$$
tj.
$$\frac {\mathrm dh}{\mathrm dt}=-\frac{k_1}{k_2}\sqrt h$$
a pro $k=\frac{k_1}{k_2}$ má model tvar
$$\frac {\mathrm dh}{\mathrm dt}=-k\sqrt h.$$

Pro kužel platí díky konstantnímu úhlu u vrcholu vztah $V=k_3h^3$ (díky podobnosti je objem přímo úměrný třetí mocnině libovolného délkového parametru) a proto
$\frac {\mathrm dV}{\mathrm dt}=k_3 \times 3h^2 \frac {\mathrm dh}{\mathrm dt}$.
Odsud
$$3k_3 h^2 \frac {\mathrm dh}{\mathrm dt}=\frac {\mathrm dV}{\mathrm dt}=-k_1\sqrt h,$$
tj. 
$$\frac {\mathrm dh}{\mathrm dt}=-\frac{k_1}{3k_3}h^{-3/2}$$
a po přeznačení konstanty má model pro kuželovou nádrž tvar
$$\frac {\mathrm dh}{\mathrm dt}=-kh^{-3/2}.$$

```

````

(pr-cv07-jednoznacnost-v-modelu-vypousteni-nadrze)=
````{prf:algorithm} Jednoznačnost v modelu vypouštění nádrže
:class: dropdown

**Problematika jednoznačnosti v modelu vypouštění nádrže**

<div class="shorten" data-text="Příklad ukazuje, že nemusí být vždy jednoznačně určené řešení a že to není fyzikální nesmysl. Zde není jednoznačnost při prodlužování zpětně v čase.">

\iffalse 

```{figure} voda_plastovky.jpg
www.rodovystatek.cz
```

\fi 

Dříve jsme odvodili rovnici
$$\frac{\mathrm dh}{\mathrm dt}=-k\sqrt h$$
popisující úbytek hladiny vody v nádrži tvaru kvádru, ze které vypouštíme vodu.

1. Zkontrolujte, že pro $h>0$ má každá počáteční úloha jediné řešení. Interpretujte tento výsledek prakticky.
1. Pro $h=0$ by řešení nemuselo být určeno jednoznačně. A opravdu
  není. Řešením je například $h(t)=0$ nebo $$h(t)=   \begin{cases}
    \frac 14 k^2 t^2 & t<0\\
    0 & t\geq 0.
  \end{cases}$$
Zkontrolujte dosazením (pozor: pro $t<0$ platí $\sqrt {t^2}=|t|=-t$) a rozmyslete, jestli nejednoznačnost je jenom matematický trik, nebo jestli má
 fyzikální interpretaci.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Ad 1: Nabídneme dvě  varianty, pro argumentaci je možno použít kteroukoliv z nich. 

* *Podle obecné věty o jednoznačnosti:* Stačí ověřit, že pravá strana má ohraničenou parciální derivaci podle $h$. Protože platí
  $$\frac{\partial }{\partial h}(k\sqrt h)=k\frac 12
  h^{-1/2}=\frac{k}{2\sqrt h}$$ a tato derivace je definovaná a
  ohraničená v nějakém okolí libovolného bodu splňujícího $h>0$.
  Podle věty o existenci a jednoznačnosti řešení obecné
  diferenciální rovnice má počáteční úloha právě jedno řešení.
* *Podle věty o jednoznačnosti pro rovnici se separovanými proměnnými:* Stačí ověřit,
  že část závislá na $h$ je nenulová. Toto jistě platí, protože pro
  $h>0$ je $\sqrt{h}\neq 0$. 

Pokud je tedy v nádrži nějaká voda, je jednoznačně dáno, jak bude vytékat a je možné vypočítat, jaká bude v libovolném okamžiku hladina.

Ad 2: Pro $h=\frac 14 k^2 t^2$ a $t<0$ dostáváme
    $$\begin{aligned}
      \frac{\mathrm dh}{\mathrm dt}&=\frac 14 k^2 \cdot 2t = \frac 12 k^2 t\\
      -k\sqrt h&=-k\sqrt{\frac 14 k^2 t^2} = - k \frac 12 |k| \cdot |t| =       - k \frac 12 k (-t) = \frac 12 k^2 t
    \end{aligned}  $$
    a obě strany rovnice jsou stejné. Pro $h=0$ je dosazení triviální.

Je-li $h(t_0)=0$, může to být proto, že voda v čase $t_0$ právě vytekla, nebo proto, že vytekla před hodinou nebo proto, že v nádrži nikdy voda nebyla. Proto je nejednoznačnost přirozená. Například $h(t)=0$ je řešení odpovídající tomu, že voda v nádrži nikdy nebyla. Funkce $h(t)=\frac 14 k^2t^2$ pro $t<0$ odpovídá tomu, že pro $t<0$ v nádrži voda byla a vytekla v čase $t=0$.

```

</div>

````

(pr-cv07-stavebniny-model-prodeje)=
## Stavebniny vedle čebínského nádraží: model

\iffalse 

```{figure} pokros.jpg
vlastní
```

\fi 

Hromada sypkého materiálu má tvar kužele. Úhel u vrcholu je
konstantní, daný mechanickými vlastnostmi materiálu a je nezávislý na
objemu. Předpokládejme, že personál stavebnin přisypává na hromadu
materiál konstantní rychlostí (v jednotkách objemu za jednotku
času). Tato hromada je však v poměrně otevřené krajině a vítr
rozfoukává materiál po okolí. Je rozumné předpokládat, že rozfoukávání
(opět v jednotkách objemu za jednotku času) se děje rychlostí úměrnou
povrchu návětrné strany pláště. Vyjádřete proces kvantitativně pomocí
derivací.  Napište rovnici pro derivaci objemu hromady podle času.

_Toto je podobný model jako model vypouštění nádrže, ale kratší. Opět máme po přepisu zadání do matematického modelu dvě veličiny měnící se s časem v jedné rovnici. Derivace objemu, která nás zajímá, již v rovnici přítomna naštěstí je. Stačí vyjádřit obsah pomocí objemu, nejlépe úvahou o tom, jak obě veličiny rostou při zvětšení rozměrů._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Rychlost, s jakou se mění objem, je $\frac{\mathrm dV}{\mathrm dt}$, rychlost přisypávání označme $R$, povrch návětrné strany $S$.
Podle zadání platí
$$  \frac{\mathrm dV}{\mathrm dt} = R - k_0S.$$
Protože kužel má stále stejný tvar, objem jednoznačně determinuje rozměry, povrch kužele, nebo i povrch poloviny pláště, tj. povrch návětrné strany. Zvětšíme-li všechny rozměry kužele $\lambda$-krát, vzroste povrch $\lambda^2$-krát a objem $\lambda^3$-krát. Povrch je proto úměrný objemu umocněnému na $\frac 23$. Existuje tedy konstanta taková, že $$S=k_1V^{\frac 23}.$$ Spojením těchto dvou vztahů dostáváme
$$  \frac{\mathrm dV}{\mathrm dt} = R - k V^{\frac 23},$$
kde $R$ a $k=k_0k_1$ jsou konstanty.

```

(pr-cv07-stavebniny-stabilita-reseni)=
## Stavebniny vedle čebínského nádraží: stabilita řešení

\iffalse 

```{figure} pokros.jpg
vlastní
```

\fi 

Hromada sypkého materiálu má tvar kužele. Úhel u vrcholu je konstantní, daný
mechanickými vlastnostmi materiálu a je nezávislý na
objemu. V předchozím příkladě jsme sestavili diferenciální rovnici popisující růst hromady ve tvaru
$$\frac{\mathrm dV}{\mathrm dt}=R-kV^{\frac 23},$$
kde $R$ je rychlost přisypávání a $k$ konstanta.

1. Existuje konstantní řešení? Pokud ano, je stabilní nebo nestabilní? Zdůvodněte.
1. Může hromada skončit i při neustálém přisypávání celá rozfoukaná?
1. Mohou pracovníci navršit hromadu do libovolné výšky anebo pro velkou hromadu je již rozfoukávání rychlejší než přisypávání?

```{prf:example} Řešení
:class: dropdown
:nonumber:

Označme $f(V)=R-kV^{\frac 23}$.
Konstantní řešení je řešením rovnice $f(V)=0$, tj. $$R-kV^{\frac 23}=0.$$ Odsud
$$V_0=\left(\frac{R}{k}\right)^{3/2}.$$ Protože $f$ klesá v bodě $V_0$, je toto řešení stabilní.

Protože $f(0)>0$, malá hromada vždy roste a proto nemůže skončit celá rozfoukaná. Pro malý objem je přisypávání intenzivnější než rozfoukávání.

Protože $f$ je pro velké $V$ záporná, pro velkou hromadu objem ubývá (více se rozfouká než přisype) a hromadu není možné navršit libovolně velkou. 

```

(pr-cv07-eulerova-metoda)=
## Eulerova metoda

Vraťte se k sušení řeziva, $\frac{\mathrm du}{\mathrm dt}=-0{,}1(u-8)$, $u(0)=40$.

1. Vypočtěte třemi kroky Eulerovy metody vlhkost po šesti dnech.
1. Porovnejte ji s přesnou hodnotou a vysvětlete, proč se výsledek odchyluje právě tímto směrem.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Krok je $h=2$ dny a počítáme podle vzorce $u_{n+1}=u_n-2\cdot 0{,}1\,(u_n-8)$,
   $$\begin{aligned}u_1&=40-0{,}2\cdot 32=33{,}6\\ u_2&=33{,}6-0{,}2\cdot 25{,}6=28{,}48\\ u_3&=28{,}48-0{,}2\cdot 20{,}48\approx 24{,}4.\end{aligned}$$
1. Přesně je $u(6)=8+32e^{-0{,}6}\approx 25{,}6$. Metoda dala vlhkost nižší. V každém kroku počítá s rychlostí z jeho začátku, schnutí se ale během kroku zpomaluje.
```
