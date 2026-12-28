# Neurčitý a určitý integrál

> * Naučíme se hledat neurčitý a určitý integrál funkce. Stačí mít po ruce vzorce.
> * Určíme integrační konstantu z výchozího stavu.
> * Procvičíme si interpretaci integrálu v kontextu změny veličiny, která se mění nekonstantní rychlostí.
> * Vypočítáme celkovou změnu a součet příspěvků veličiny, která není konstantní.
> * Najdeme průhyb police pro různé způsoby uložení.
> * Výsledky si můžeme zkontrolovat na počítači pomocí [WolframAlpha](https://www.wolframalpha.com/) nebo Pythonu (možno automatizovat, spustit v cyklu nebo zakomponovat do rozsáhlejšího výpočtu).

(pr-cv04-vypocet-integralu)=
## Výpočet integrálu

Najděte následující integrály.

1. $\int \bigl(6x^2-2x+3\bigr)\,\mathrm dx$
1. $\int \left(\frac{1}{x^2}+\frac 3x\right)\mathrm dx$
1. $\int \sqrt x\,(x+1)\,\mathrm dx$
1. $\int \frac{x^3-2}{x}\,\mathrm dx$
1. $\int 12e^{-0{,}2t}\,\mathrm dt$
1. $\int_0^3\bigl(x^2-2x\bigr)\,\mathrm dx$
1. $\int_1^4\frac{1}{\sqrt x}\,\mathrm dx$
1. $\int_0^{10}5e^{-0{,}1t}\,\mathrm dt$

```{prf:example} Řešení
:class: dropdown
:nonumber:

Součiny a podíly nejprve přepíšeme na součet mocnin.

1. $\int \bigl(6x^2-2x+3\bigr)\,\mathrm dx=2x^3-x^2+3x+C$
1. $\int \left(x^{-2}+\frac 3x\right)\mathrm dx=-\frac 1x+3\ln|x|+C$
1. $\int \bigl(x^{3/2}+x^{1/2}\bigr)\,\mathrm dx=\frac 25x^{5/2}+\frac 23x^{3/2}+C$
1. $\int \left(x^2-\frac 2x\right)\mathrm dx=\frac{x^3}{3}-2\ln|x|+C$
1. $\int 12e^{-0{,}2t}\,\mathrm dt=\frac{12}{-0{,}2}e^{-0{,}2t}+C=-60e^{-0{,}2t}+C$
1. $\int_0^3\bigl(x^2-2x\bigr)\,\mathrm dx=\left[\frac{x^3}3-x^2\right]_0^3=9-9=0$. Integrál je nulový, přestože funkce nulová není. Část plochy leží pod osou a počítá se záporně.
1. $\int_1^4x^{-1/2}\,\mathrm dx=\left[2\sqrt x\right]_1^4=4-2=2$
1. $\int_0^{10}5e^{-0{,}1t}\,\mathrm dt=\left[-50e^{-0{,}1t}\right]_0^{10}=50-50e^{-1}\approx 31{,}6$

```

(pr-cv04-dalsi-integraly)=
````{prf:algorithm} Další integrály na procvičení
:class: dropdown

Najděte následující integrály.

1. $\int x^2+2x\mathrm dx$
1. $\int \sqrt{x}\Bigl(x+\sqrt{x}\Bigr)\mathrm dx$
1. $\int \frac 1{\sqrt x}+\sqrt x\mathrm dx$
1. $\int \frac{x^2-1}x\mathrm dx$
1. $\int e^x+e^{2x}\mathrm dx$
1. $\int \sin\left(x+\frac \pi 3\right)\mathrm dx$
1. $\int \frac 1{4x^2}\mathrm dx$
1. $\int \frac 1{4+x^2}\mathrm dx$
1. $\int \frac 1{1+4x^2}\mathrm dx$
1. $\int \frac 1{r^2}-\frac 1{r^6}\,\mathrm dr$
1. $\int _0^{\frac \pi 2} \cos x\mathrm dx$
1. $\int _0^1(x-1)^3\mathrm dx$
1. $\int _{-1}^{1} 3x^2+x^5\mathrm dx$
1. $\int_0^{10} e^{-0.1 t}\,\mathrm dt$
1. $\int_{-a}^{a} u^3\,\mathrm du$

```{prf:example} Řešení
:class: dropdown
:nonumber:

Funkce s posunutou nebo vynásobenou vnitřní složkou, například $(x-1)^3$ nebo $\sin\left(x+\frac \pi 3\right)$, integrujeme podle vzorce $\int f(ax+b)\,\mathrm dx=\frac 1aF(ax+b)+C$ z úplného přehledu vzorců v přednášce. Dále používáme vzorce $\int x^n\,\mathrm dx=\frac 1{n+1}x^{n+1}+c$, $\int e^x\,\mathrm dx=e^x+c$, $\int e^{ax}\,\mathrm dx=\frac 1a e^{ax}+c$ a dále linearitu (integrál zachovává součet a konstantní násobek)

1.   $\int x^2+2x\,\mathrm dx=\frac 13 x^3 + 2\frac 12 x^2 = \frac 13 x^3+x^2+c$
1.  $\int \sqrt x(x+\sqrt x)\,\mathrm dx=\int x\sqrt x+\sqrt x\sqrt x\,\mathrm dx=\int x^{\frac 32}+x\,\mathrm dx=\frac 25 x^{\frac 52}+\frac 12 x^2+c$
1.  $\int \frac 1{\sqrt x}+\sqrt x \,\mathrm dx=\int x^{-\frac 12}+x^{\frac 12}\,\mathrm dx=2x^{\frac 12}+\frac 23 x^{\frac 32}+c$
1. $\int \frac{x^2-1}{x}\,\mathrm dx=\int x-\frac 1x \,\mathrm dx=\frac {x^2}{2} - \ln|x|+C$
1. $\int e^x+e^{2x}\,\mathrm dx=e^x+\frac 12 e^{2x}+c$
1. $\int \sin\left(x+\frac\pi 3\right)\,\mathrm dx=-\cos\left(x+\frac \pi3\right)+C$
1. $\int\frac{1}{4x^2}\,\mathrm dx=\frac 14 \int x^{-2}\,\mathrm dx=\frac 14  (-1)x^{-1}=-\frac {1}{4x}+c$
1. $\int \frac{1}{4+x^2}\,\mathrm dx=\frac 12 \mathop{\mathrm{arctg}} \frac x2 +C$
1. $\int \frac{1}{1+4x^2}\,\mathrm dx=\int \frac{1}{1+(2x)^2}\,\mathrm dx=\frac 12 \mathop{\mathrm{arctg}} 2x +C$
1. $\int \frac 1{r^2}-\frac 1{r^6}\,\mathrm dr=\int r^{-2}-r^{-6}\,\mathrm dr=(-1)r^{-1}+\frac 15 r^{-5}=-\frac 1r+\frac 1{5r^5}+c$
1. $\int_0^{\frac \pi2}\cos(x)\,\mathrm dx=[\sin x]_0^{\frac \pi2}=\sin\frac \pi2- \sin 0=1$
1. $\int_0^1 (x-1)^3\,\mathrm dx=\left[\frac 14 (x-1)^4\right]_0^1=\frac 14 (1-1)^4- \frac 14 (0-1)^4=-\frac 14$
1. $\int_{-1}^1 3x^2+x^5\,\mathrm dx=\left[x^3+\frac 16 x^6\right]_{-1}^1=\left(1^3+\frac 16 1^6\right)-\left((-1)^3+\frac 16 (-1)^6\right)=2$
1. $\int_0^{10} e^{-0.1 t}\,\mathrm dt=\left[-10 e^{-0.1t}\right]_0^{10}=-10 e^{-0.1\times 10}-\left(-10 e^{-0.1\times 0}\right)=-10 e^{-1}+10$
1.  $\int_{-a}^{a} u^3\,\mathrm du=\left[\frac 14 u^4\right]_{-a}^a=\frac 14 a^4 - \frac 14 (-a)^4 = 0$

```

````

(pr-cv04-integral-s-parametrem)=
````{prf:algorithm} Určení parametru tak, aby integrál měl zadanou hodnotu
:class: dropdown

V praktických úlohách je někdy situace, kdy integrujeme funkci s parametrem a hodnotu parametru je nutno doladit tak, aby integrál měl
předem stanovenou hodnotu.  Určete hodnotu reálného parametru $a$ tak,
aby byl integrál $$\int_0^{10} a \sqrt x\,\mathrm dx$$ roven hodnotě
2019.

```{prf:example} Řešení
:class: dropdown
:nonumber:

$$\int _0^{10} a\sqrt x\,\mathrm dx=\left[a\frac 23 x^{\frac 32}\right]_0^{10}=\frac {2a}{3}(10)^{\frac 32}$$

$$\begin{aligned}
  2019&=\frac {2a}{3}(10)^{\frac 32}\\
  a&=\frac 32 2019 (10)^{-\frac 32}\end{aligned}$$

```

````

(pr-cv04-ohrev-lepene-spary)=
## Ohřev lepené spáry

Spára lepeného dílce má na začátku lisování teplotu $20\,^\circ\mathrm C$ a ohřívá se rychlostí $12e^{-0{,}2t}$ stupňů Celsia za minutu, kde $t$ je čas v minutách.

1. Najděte teplotu jako funkci času.
1. O kolik stupňů se spára ohřeje během prvních pěti minut a o kolik během dalších pěti?
1. Ke které teplotě se spára blíží?

_Toto a další příklady jsou klasické aplikace integrálu, kdy integrálem rychlosti, s jakou se mění nějaká veličina, je změna této veličiny._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Teplota je integrálem rychlosti ohřevu, $T=\int 12e^{-0{,}2t}\,\mathrm dt=-60e^{-0{,}2t}+C$. Z podmínky $T(0)=20$ plyne $20=-60+C$, tedy $C=80$ a
$$T=80-60e^{-0{,}2t}.$$
1. Ke změně teploty počáteční hodnotu nepotřebujeme.
$$\begin{aligned}
\int_0^5 12e^{-0{,}2t}\,\mathrm dt&=\left[-60e^{-0{,}2t}\right]_0^5=60-60e^{-1}\approx 37{,}9\,^\circ\mathrm C\\
\int_5^{10} 12e^{-0{,}2t}\,\mathrm dt&=60e^{-1}-60e^{-2}\approx 14{,}0\,^\circ\mathrm C
\end{aligned}$$
1. Exponenciála se pro velké $t$ blíží k nule, teplota se tedy blíží k $80\,^\circ\mathrm C$. To je teplota desek lisu.

```

(pr-cv04-odsavani-pilin)=
## Odsávání pilin

Do zásobníku odsávání přitékají piliny rychlostí $r(t)=3+0{,}2t$ kilogramů za hodinu, kde $t\in[0,8]$ je čas v hodinách od začátku směny. Rychlost roste, protože se zapínají další stroje.

1. Co vyjadřují výrazy $\int_0^8r(t)\,\mathrm dt$ a $5+\int_0^8r(t)\,\mathrm dt$, bylo-li v zásobníku na začátku směny $5\,\mathrm{kg}$ pilin?
1. Obě hodnoty vypočtěte.
1. Zásobník pojme $20\,\mathrm{kg}$. Kdy bude plný?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. První výraz je hmotnost pilin, které za směnu přibudou. Druhý je celková hmotnost pilin v zásobníku na konci směny.
1. $\int_0^8(3+0{,}2t)\,\mathrm dt=\left[3t+0{,}1t^2\right]_0^8=24+6{,}4=30{,}4\,\mathrm{kg}$ a celkem $35{,}4\,\mathrm{kg}$.
1. V čase $t$ je v zásobníku $5+3t+0{,}1t^2$ kilogramů. Rovnice $5+3t+0{,}1t^2=20$ neboli $t^2+30t-150=0$ má kladné řešení
$$t=-15+\sqrt{375}\approx 4{,}4\,\mathrm h.$$

```

(pr-cv04-vytekani-oleje)=
````{prf:algorithm} Vytékání oleje
:class: dropdown

\iffalse 

```{figure} oil.jpg
pixabay.com
```

\fi 

Najděte slovní interpretaci integrálu
$$
  \int_0^{10} r(t)\mathrm dt,
$$
kde $r(t)$ je rychlost, s jakou vytéká olej z děravé nádrže (v litrech
za hodinu) a $t$ je čas v hodinách. Vypočtěte integrál pro $r(t)=200-4t$.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Integrál udává objem oleje, který vyteče za prvních 10 hodin. Pro zadanou funkci dostáváme
$$
    \int_0^{10}r(t)\mathrm{d}t= \int_0^{10}(200-4t)\mathrm{d}t=     \left[200t-2t^2\right]_0^{10}= 2000-200-(0-0)=1800.
  $$
  Za 10 hodin vyteče 1800 litrů oleje.

```

````

(pr-cv04-populace-vcel)=
````{prf:algorithm} Populace včel
:class: dropdown

\iffalse 

```{figure} bees.jpg
pixabay.com
```

\fi 

Populace včel o počáteční velikosti 100 včel se rozmnožuje rychlostí $r(t)$. Najděte slovní interpretaci výrazů
$$
  \int_0^{15} r(t)\mathrm dt,
$$
a
$$
  100+\int_0^{15} r(t)\mathrm dt.
$$

```{prf:example} Řešení
:class: dropdown
:nonumber:

První integrál značí přírůstek populace včel za patnáct jednotek času, druhý výraz značí celkovou velikost populace včel po uplynutí patnácti jednotek času. (Jednotky času nejsou v zadání specifikovány.)

```

````

(pr-cv04-napousteni-nadrze)=
````{prf:algorithm} Napouštění nádrže
:class: dropdown

Chemikálie teče do nádrže rychlostí
$180+3t$ litrů za minutu, kde $t\in [0,60]$ je čas v minutách. Určete, kolik chemikálie
nateče do nádrže během prvních 20 minut.

(Podle Stewart: Calculus.)

```{prf:example} Řešení
:class: dropdown
:nonumber:

Změna množství v nádrži je integrál rychlosti, tj. 
$$
  \int_0^{20} (180+3t)\,\mathrm dt=180\times 20 + \left[\frac 32 t^2\right]_0^{20}=4\, 200 \,\mathrm l.
$$

```

````

(pr-cv04-praskla-kanalizace)=
````{prf:algorithm} Prasklá kanalizace
:class: dropdown

\iffalse 

```{figure} kanalizace.jpg
pixabay.com
```

\fi 

Prasklá kanalizace způsobila znečištění jezera v rekreační
oblasti. Koncentrace bakterií $C(t)$ (v bakteriích na kubický
centimetr, $t$ je čas ve dnech) se po ošetření úniku pro $t\in[0,6]$  vyvíjí
rychlostí $$C'(t)=10^3(t-7).$$ Jaká je změna koncentrace bakterií mezi
čtvrtým a šestým dnem?

(Podle Marsden, Weinstein: Calculus I.)

```{prf:example} Řešení
:class: dropdown
:nonumber:

Změna koncentrace je integrál z rychlosti, s jakou se koncentrace mění, tj. 
$$
  \int_4^6 10^3(t-7)\,\mathrm dt= \left[10^3\left (\frac 12 t^2-7t\right)\right]_4^6=-4000
$$
a koncentrace poklesne o $4000$ jednotek (bakterií na kubický centimetr).

```

````

(pr-cv04-rychlost-uceni)=
````{prf:algorithm} Rychlost učení
:class: dropdown

\iffalse 

```{figure} slovnik.jpg
vlastní
```

\fi

Nechť $W(t)$ je počet francouzských slovíček,
které se naučíme po $t$ minutách. Typicky může být (pro první dvě hodiny učení)
$$W(0)=0\quad \text {a} \quad W'(t)=\frac{4t}{100}-3\left (\frac  t{100}\right)^2.$$ Najděte pomocí integrálu funkci $W(t)$.

(Podle Marsden, Weinstein: Calculus I.)

```{prf:example} Řešení
:class: dropdown
:nonumber:

Výsledná funkce je integrálem rychlosti učení, tj.
$$
W(t)=\int W'(t) \,\mathrm dt  =  \int \frac{4t}{100}-3\left (\frac  t{100}\right)^2 \,\mathrm dt  =\frac {2t^2}{100}-\frac{t^3}{10000} +C,
$$
kde $C$ je integrační konstanta. Protože musí platit $W(0)=0$, je $C=0$ a proto
$$
  W(t)=\frac {2t^2}{100}-\frac{t^3}{10000}.
$$

Jiné řešení je pomocí určitého integrálu najít změnu a poté přičíst k počáteční hodnotě. Aby nedošlo ke kolizi mezi označením integrační proměnné $t$ a mezi koncem časového intervalu, budeme tento konec časového intervalu označovat $T$. Tedy platí
$$
  W(T)=W(0)+\int_0^T W'(t)\,\mathrm dt=   0+ \int_0^T \frac{4t}{100}-3\left (\frac  t{100}\right)^2 \,\mathrm dt  =\frac {2T^2}{100}-\frac{T^3}{10000}.
$$
Tedy
$$
  W(T)=\frac {2T^2}{100}-\frac{T^3}{10000}
$$
a po přeznačení proměnné máme stejný výsledek jako předešlým postupem.

```

````

(pr-cv04-police-s-tezsimi-knihami-uprostred)=
## Součet příspěvků: police s těžšími knihami uprostřed

Zatížení police délky $L=800\,\mathrm{mm}$ je u krajů nulové a směrem ke středu roste podle vzorce
$$q(x)=\frac{x(800-x)}{400\,000}$$
v newtonech na milimetr.

1. Jak velké je zatížení uprostřed?
1. Odhadněte celkovou sílu tak, že polici rozdělíte na čtyři stejné části a na každé použijete zatížení v jejím středu.
1. Vypočtěte celkovou sílu integrálem a porovnejte.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $q(400)=\frac{400\cdot 400}{400\,000}=0{,}4\,\mathrm N/\mathrm{mm}$.
1. Středy částí jsou v $100$, $300$, $500$ a $700\,\mathrm{mm}$. Zatížení je v nich $0{,}175$, $0{,}375$, $0{,}375$ a $0{,}175$ a každá část je dlouhá $200\,\mathrm{mm}$.
$$F\approx (0{,}175+0{,}375+0{,}375+0{,}175)\cdot 200=220\,\mathrm N$$
1. Přesná hodnota je
$$F=\frac 1{400\,000}\int_0^{800}\bigl(800x-x^2\bigr)\,\mathrm dx=\frac 1{400\,000}\left[400x^2-\frac{x^3}{3}\right]_0^{800}\approx 213{,}3\,\mathrm N.$$
Už se čtyřmi částmi je odhad přesný na $3\,\%$.

```

(pr-cv04-pruhyb-police-na-konzole)=
## Průhyb police na konzole

Police je pevně zasazená do zdi a druhý konec je volný. Vyčnívá do vzdálenosti $L=300\,\mathrm{mm}$ a nese zatížení $q=0{,}3\,\mathrm N/\mathrm{mm}$. Ohybová tuhost je $EI=3{,}0375\cdot 10^8\,\mathrm N\,\mathrm{mm}^2$. Průhyb $y$ kladný směrem dolů splňuje rovnici
$$EI\,y''=\frac q2(L-x)^2,$$
kde $x$ měříme od zdi.

1. Ukažte, že pravá strana je velikost ohybového momentu, kterým na řez v místě $x$ působí zatížení na vyčnívající části police.
1. Zformulujte okrajové podmínky u zdi.
1. Najděte $y(x)$ a průhyb volného konce.
1. Kolikrát by se průhyb zvětšil, kdyby police vyčnívala dvakrát dál?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Za řezem zbývá část délky $L-x$. Zatížení na ní má velikost $q(L-x)$ a působí uprostřed, tedy na rameni $\frac{L-x}2$. Součin síly a ramene je $\frac q2(L-x)^2$.
1. Zeď nedovolí ani průhyb, ani natočení, proto $y(0)=0$ a $y'(0)=0$.
1. Pravou stranu roznásobíme, $EI\,y''=\frac q2(L^2-2Lx+x^2)$, a dvakrát integrujeme.
$$\begin{aligned}
EI\,y'&=\frac q2\left(L^2x-Lx^2+\frac{x^3}3\right)+C_1\\
EI\,y&=\frac q2\left(\frac{L^2x^2}2-\frac{Lx^3}3+\frac{x^4}{12}\right)+C_1x+C_2
\end{aligned}$$
Z okrajových podmínek je $C_1=C_2=0$ a po úpravě
$$y=\frac{q}{24EI}\bigl(x^4-4Lx^3+6L^2x^2\bigr).$$
Na volném konci je závorka rovna $3L^4$, proto
$$y(L)=\frac{qL^4}{8EI}=\frac{0{,}3\cdot 300^4}{8\cdot 3{,}0375\cdot 10^8}=1{,}0\,\mathrm{mm}.$$
1. Průhyb je úměrný $L^4$, zvětšil by se tedy šestnáctkrát na $16\,\mathrm{mm}$.

```

(pr-cv04-volne-polozena-a-vetknuta-police)=
## Volně položená a vetknutá police

Police délky $L=800\,\mathrm{mm}$ má ohybovou tuhost $EI=3{,}0375\cdot 10^8\,\mathrm N\,\mathrm{mm}^2$ a nese zatížení $q=0{,}3\,\mathrm N/\mathrm{mm}$.

1. Volně položená police má průhyb $y=\frac q{24EI}\bigl(x^4-2Lx^3+L^3x\bigr)$. Ověřte, že splňuje $EIy^{(4)}=q$ a že na obou koncích platí $y=0$ a $y''=0$.
1. Vypočtěte sklon volně položené police na podpěře ve stupních.
1. Vyřešte rovnici $EIy^{(4)}=q$ pro polici na obou koncích vetknutou, tedy s podmínkami $y=0$ a $y'=0$ pro $x=0$ i $x=L$. Porovnejte průhyb uprostřed s volně položenou policí.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Postupně derivujeme.
$$\begin{aligned}
y'&=\frac q{24EI}\bigl(4x^3-6Lx^2+L^3\bigr),&y''&=\frac q{24EI}\bigl(12x^2-12Lx\bigr),\\
y'''&=\frac q{24EI}(24x-12L),&y^{(4)}&=\frac q{EI}
\end{aligned}$$
Pro $x=0$ je zřejmě $y=y''=0$. Pro $x=L$ je $L^4-2L^4+L^4=0$ a $12L^2-12L^2=0$.
1. $y'(0)=\frac{qL^3}{24EI}=\frac{0{,}3\cdot 800^3}{24\cdot 3{,}0375\cdot 10^8}\approx 0{,}021$. Je to tangens úhlu, úhel je přibližně $0{,}021$ radiánu, tedy $1{,}2^\circ$.
1. Čtyřikrát integrujeme.
$$EIy=\frac{qx^4}{24}+C_1\frac{x^3}6+C_2\frac{x^2}2+C_3x+C_4$$
Z podmínek pro $x=0$ je $C_4=0$ a $C_3=0$. Podmínky pro $x=L$ po vydělení $L^2$, respektive $L$ dají
$$\frac{qL^2}{24}+C_1\frac L6+\frac{C_2}2=0,\qquad \frac{qL^2}6+C_1\frac L2+C_2=0.$$
Od druhé rovnice odečteme dvojnásobek první, $\frac{qL^2}{12}+C_1\frac L6=0$, a odsud $C_1=-\frac{qL}2$ a $C_2=\frac{qL^2}{12}$. Po dosazení
$$y=\frac q{24EI}\bigl(x^4-2Lx^3+L^2x^2\bigr)=\frac q{24EI}x^2(L-x)^2.$$
Uprostřed je $y=\frac{qL^4}{384EI}\approx 1{,}05\,\mathrm{mm}$, pětkrát méně než u volně položené police ($5{,}27\,\mathrm{mm}$).

```
