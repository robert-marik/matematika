# Integrál přes průřez

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Proč se police, pod kterou přilepíme úzkou lištu, skoro přestane prohýbat? A proč mají nosníky tvar písmene I?

O tuhosti nerozhoduje jen množství materiálu, ale hlavně jeho rozložení. Po této přednášce budete umět

* vysvětlit dvojný integrál jako součet přes plochu a vypočítat ho pro obdélník,
* najít těžiště průřezu složeného z obdélníků,
* vypočítat kvadratický moment obdélníka a složeného průřezu,
* rozhodnout, kam přidat materiál, aby byl výrobek tužší.
```

## Součet přes plochu

V přednášce o integrálu jsme sčítali příspěvky podél úsečky. V praxi ale pracujeme i s řadou veličin, které se počítají tak, že se parametr systému násobí obsahem.

* Z plošné hustoty a obsahu násobením obdržíme hmotnost.
* Z hloubky nádrže a obsahu obdržíme násobením objem.
* Z tlaku a obsahu obdržíme násobením tlakovou sílu.

Je však otázka, jak tento přístup použít v případě, že daný parametr není po celé ploše, na které je rozložen, konstantní. Deska může být nehomogenní, nádrž nemusí mít vodorovné dno a ponořená deska nemusí mít všechny své části ve stejné hloubce. Řešení této nesnáze je použití dvojného integrálu, který si nyní představíme.

<div class='obtekat'>

```{figure} dvojny_integral.png
Oblast $\Omega$ dělíme na malé kousky a příspěvky z nich sčítáme.
```

</div>

Uvažujme plošný materiál (desku) $\Omega$ s danou plošnou hustotou. Budeme se snažit vypočítat hmotnost.

* Pokud je deska homogenní, je její (plošná) hustota konstantní
  a její hmotnost je možno získat jednoduše jako součin této hustoty a
  obsahu.
* Pokud deska není homogenní, ale skládá se z konečného počtu homogenních kousků, určíme
  postupem z minulého bodu hmotnost každého kousku a tyto hmotnosti
  poté sečteme.
* Zbývá případ, kdy je hustota dána nějakou obecnou funkcí. Pokud se
  hustota desky mění a v obecném bodě $(x,y)$ je dána funkcí
  $f(x,y)$, můžeme myšlenkově rozdělit desku na malé kousky o obsahu $\Delta S$, v rámci
  každého malého kousku hustotu aproximovat konstantou a postupovat
  jako u desky z konečného počtu (malých) homogenních částí. Každý kousek má hmotnost přibližně $f(x,y)\,\Delta S$.
* Získaná veličina je aproximací celkové hmotnosti. Pro jemnější
  dělení se přesnost aproximace zlepšuje.

V limitním přechodu, kdy rozměry všech kousků, na něž je deska dělena, jdou k nule, dostáváme *dvojný integrál*
$$\iint_\Omega f(x,y)\,\mathrm dx\,\mathrm dy=\lim_{\Delta S\to 0}\sum f(x_i,y_i)\,\Delta S.$$
Používá se také kratší zápis $\iint_\Omega f\,\mathrm dS$ nebo $\iint_\Omega f\,\mathrm dA$.

Vidíte dvojný integrál a potřebujete promyslet, co vyjadřuje? Představte si, že integrovaná veličina je konstantní. Potom se integrál redukuje na součin a ten už zpravidla je snadné vyjádřit slovně. Například dvojný integrál hloubky jezera vypočítaný přes celé jezero. Pro konstantní hloubku se tato veličina redukuje na součin hloubky a obsahu hladiny. To je ale objem jezera. Proto dvojný integrál hloubky jezera vyjadřuje objem vody v jezeře.

Pro $f=1$ dostaneme přímo obsah,
$$S=\iint_\Omega\mathrm dx\,\mathrm dy.$$

(pr-dvojny-integral-objem-jezera-a-prutok-v-rece)=
````{prf:algorithm} Hmotnost desky, objem jezera a průtok v řece
:class: dropdown

**Hmotnost nehomogenní desky**

<div class='obtekat'>

\iffalse

```{figure} table.jpg
Deska s nekonstantní plošnou hustotou,  https://www.flickr.com/photos/svacher, licence CC BY-NC-ND  2.0
```

\fi

</div>

* Hmotnost desky $\Omega$ je možno vypočítat jako součin plošné
  hustoty (hmotnost na jednotku obsahu) a obsahu desky. $$M=\sigma S$$
* Toto funguje pro desky s konstantní plošnou hustotou, kdy má deska
  ve všech místech stejné fyzikální vlastnosti.
* Pokud je deska slepená z konečného počtu malých homogenních desek o
  různých plošných hustotách, určíme hmotnost každé jednotlivé desky
  samostatně a výsledky potom sečteme.
  $$m=\sigma_1 S_1+\sigma_2 S_2+\cdots + \sigma_n S_n$$
* Pokud není možné nebo vhodné použít předchozí bod, musíme
  předpokládat, že hustota je obecnou funkcí. Potom namísto součtu
  konečného počtu sčítanců následuje nekonečný počet sčítanců a
  vybudujeme aparát, který nám umožní psát
  $$m=\iint_\Omega \sigma \,\mathrm dS.$$

**Objem vody v jezeře**

<div class='obtekat'>

\iffalse

```{figure} lake.jpg
Nádrž s proměnnou hloubkou, https://www.pixabay.com
```

\fi

</div>

* Objem vody $V$ v nádrži nebo bazénu (se svislými stěnami, ale jinak
  i nepravidelného půdorysu $\Omega$) vypočteme jako součin obsahu
  hladiny $S$ a hloubky vody $h$, tj. $$V=Sh$$ To ovšem platí jenom,
  pokud je v každém místě stejná hloubka.
* Pokud má jedna část bazénu jinou hloubku než část druhá, vypočteme
  objem u každé hloubky samostatně a příspěvky sečteme,
  tj. $$V=S_1h_1+S_2h_2.$$
* Předchozí postup je možné aplikovat pro konečně mnoho hloubek, ale
  někdy to je nevhodné nebo, v případě spojitě se měnící hloubky,
  dokonce nemožné. Potom místo součtu konečně mnoha příspěvků
  použijeme dvojný integrál a dostáváme $$V=\iint_\Omega h\mathrm dS.$$

**Průtok v řece nebo v potrubí**

<div class='obtekat'>

\iffalse

```{figure} pipe.jpg
Průtok potrubím je ovlivněn tím, že u stěny teče tekutina pomaleji než ve středu, potrubí na Aljašce, https://www.pixabay.com
```

\fi

</div>

* Teče-li průřezem $\Omega$ tekutina kolmo na průřez rychlostí $v$, je
  celkový průtok $Q$ (objem, který proteče průřezem za jednotku času)
  dán součinem $$Q=vS,$$ kde $S$ je plošný obsah průřezu.
* Teče-li různými místy průřezu voda různou rychlostí, sečteme
  jednotlivé příspěvky.  $$Q=v_1S_1+v_2S_2+\dots +v_nS_n$$
* Myšlenku z předchozího bodu není snadné udělat, pokud se rychlost
  mění spojitě. Například v potrubí je rychlost rozdělena parabolicky
  a ubývá se vzdáleností od středu. Situaci zachraňuje dvojný integrál
  $$Q=\iint_\Omega v\,\mathrm dS.$$

````

### Linearita a aditivita

Dvojný integrál je odvozen (tak jako všechny integrály) pro aditivní
veličiny a proto se "dobře snáší" se sčítáním (ať už integrovaných
funkcí, nebo integračních oborů) a s násobením integrované funkce
konstantou. Přesněji, platí následující věty.

```{prf:theorem} Linearita dvojného integrálu
:nonumber:
   Buď $f_1$, $f_2$ funkce integrovatelné v $\Omega$ a $c_1$, $c_2$   libovolná reálná čísla. Platí
\dm$$     \iint_{\Omega} \bigl[c_1f_1(x,y)+c_2f_2(x,y)\bigr]\mathrm dx\mathrm dy     =     c_1\iint_{\Omega} f_1(x,y)\mathrm dx\mathrm dy+     c_2\iint_{\Omega} f_2(x,y)\mathrm dx\mathrm dy $$
```


```{prf:theorem} Aditivita vzhledem k oboru integrace
:nonumber:
  Nechť je množina $\Omega$ rozdělena na dvě oblasti $\Omega_1$   a $\Omega_2$, které mají společné nejvýše hraniční body. Platí $$     \iint_\Omega f(x,y)\mathrm dx\mathrm dy=     \iint_{\Omega_1} f(x,y)\mathrm dx\mathrm dy+     \iint_{\Omega_2} f(x,y)\mathrm dx\mathrm dy. $$
```

Druhá věta bude dnes nejdůležitější. Průřez složený z několika obdélníků můžeme počítat po částech a výsledky sečíst.

## Výpočet přes obdélník

<div class='obtekat'>

```{figure} fub_3.png
Integrál přes obdélník.
```

</div>

Kousky, na které jsme obdélník rozdělili, můžeme sčítat po řádcích a po sloupcích. Nejprve sečteme každý sloupec, tedy integrujeme podle $y$, a potom sečteme sloupce, tedy integrujeme podle $x$. Dvojný integrál se tak změní na dva obyčejné.

```{prf:theorem} Fubiniova věta na obdélníku
:nonumber:
 Nechť $R=[a,b]\times[c,d]$ je uzavřený obdélník v $\mathbb{R}^2$ a
$f$ funkce definovaná a spojitá na $R$. Pak platí
$$    \begin{aligned}\iint_R f(x,y)\mathrm{d}x \mathrm{d}y 
&= \int_a^b\Bigl[\int_c^d f(x,y)\mathrm{d}y \Bigr]\mathrm{d}x 
\\&= \int_c^d\Bigl[\int_a^b f(x,y)\mathrm{d}x \Bigr]\mathrm{d}y .\end{aligned}
$$

Platí-li dokonce rovnost $f(x,y)=g(x)h(y)$, pak
$$
\iint_R f(x,y)\mathrm{d}x \mathrm{d}y  =     \int_a^b g(x) \mathrm{d}x  \int_c^d h(y)\mathrm{d}y .
$$

```

Ve vnitřním integrálu považujeme druhou proměnnou za konstantu, stejně jako u parciální derivace. Na pořadí integrace u obdélníkové oblasti nezáleží a při jeho záměně se meze nemění.

(pr-dvojny-integral-deska-s-promennou-hustotou)=
**Příklad (deska s proměnnou hustotou).** Deska má rozměry $0{,}8\times 0{,}25$ metru. Její plošná hustota v kilogramech na metr čtvereční roste po délce podle vzorce $\sigma(x,y)=11+2x$. Určete hmotnost.

**Řešení.**
$$\begin{aligned}
m&=\int_0^{0{,}8}\left[\int_0^{0{,}25}(11+2x)\,\mathrm dy\right]\mathrm dx=\int_0^{0{,}8}0{,}25\,(11+2x)\,\mathrm dx\\
&=0{,}25\left[11x+x^2\right]_0^{0{,}8}=0{,}25\cdot 9{,}44=2{,}36\,\mathrm{kg}
\end{aligned}$$

Dvojný integrál můžeme počítat i přes oblast ohraničenou křivkami. Meze vnitřního integrálu potom závisejí na vnější proměnné a při záměně pořadí integrace je nutno je přepočítat, nestačí prosté prohození integrálů. Princip se nemění a výpočet obvykle přenecháme programu. Většina průřezů v nábytku a konstrukcích se naštěstí skládá z obdélníků.

````{prf:algorithm} Dvojný integrál přes oblast mezi křivkami
:class: dropdown

**Výpočet pro oblast mezi funkcemi proměnné $x$**

<div class='obtekat'>

\iffalse

```{figure} fub_1.png
Oblast mezi funkcemi proměnné $x$.
```

\fi

</div>

V závislosti na tom, jakými nerovnostmi množinu $\Omega$ definujeme,
můžeme pro výpočet dvojného integrálu použít následující věty. Tyto
věty udávají, jak je možno dvojný integrál přepsat jako dvojnásobný
integrál. Mají název **Fubiniovy věty**.

```{prf:theorem} Fubiniova věta
:nonumber:
 Nechť $f$ je funkce spojitá v uzavřené oblasti
$$  
\Omega=\{(x,y)\in\mathbb{R}^2:{a\leq x\leq b}\text{ a }
{\varphi (x)\leq y\leq \psi (x)}\}.$$ 
Potom 
$$
\iint_{\Omega}f(x,y)\mathrm{d}x \mathrm{d}y ={\int_{a}^{b}}
\Bigl[ \int_{\varphi (x)}^{\psi(x)}   
f(x,y){\mathrm{d}y }\Bigr]{\mathrm{d}x }.
$$
```


**Výpočet pro oblast mezi funkcemi proměnné $y$**

<div class='obtekat'>

\iffalse

```{figure} fub_2.png
Oblast mezi funkcemi proměnné $y$.
```

\fi

</div>

```{prf:theorem} Fubiniova věta pro jiné pořadí integrace
:nonumber:
 Nechť $f$ je funkce spojitá v uzavřené oblasti
$$  \Omega=\{(x,y)\in\mathbb{R}^2:{a\leq y\leq b}\text{ a }
{\varphi (y)\leq x\leq
\psi (y)}\}.
$$
Potom 
$$
\iint_{\Omega}f(x,y)\mathrm{d}x \mathrm{d}y ={\int_a^b}\Bigl[ 
{\int_{\varphi (y)}^{\psi(y)}}
f(x,y){\mathrm{d}x }\Bigr]{\mathrm{d}y }.
$$

```


<div class='obtekat'>

\iffalse

```{figure} fub_4.png
Oblast, pro kterou jsou možná obě pořadí integrace.
```

\fi

</div>

**Problematika záměny pořadí integrace**

Často je možné oblast integrace zapsat pomocí obou možností uvedených
výše. Například oblast na obrázku je možno zapsat
buď jako
$$\begin{gathered}
0\leq x \leq 2\\
0\leq y\leq x^2
\end{gathered}$$
nebo
$$\begin{gathered}
0\leq y \leq 4\\
\sqrt{y}\leq x\leq  2.
\end{gathered}$$

Pro integrál funkce $f(x,y)$ přes takovou množinu tedy máme dvě alternativy:
$$\int_0^2 \int _0^{x^2} f(x,y)\;\mathrm{d}y\;\mathrm{d}x$$
a
$$\int_0^4 \int _{\sqrt y}^{2} f(x,y)\;\mathrm{d}x\;\mathrm{d}y.$$

Všimněte si, že nestačí prosté prohození integrálů. Je nutno
přepočítávat meze a hraniční křivky je nutno vyjádřit jednou jako
funkce proměnné $x$ a jednou jako funkce proměnné $y$. V důsledku
tohoto dochází v průběhu výpočtu dvěma různými způsoby k tomu, že
pracujeme se dvěma různými integrály. Výsledky jsou stejné, nemusí
však být dosažitelné srovnatelnou námahou, jedna z cest může být
snazší.

````

(pr-dvojny-integral-objem-kopce-nebo-jezera-z-vrstevnic)=
````{prf:algorithm} Objem kopce nebo jezera pomocí vrstevnic
:class: dropdown

**Objem kopce nebo jezera pomocí vrstevnic**

<div class='obtekat'>

\iffalse

```{figure} fuji.jpg
Posvátná hora Japonska. Objem se dá určit pomocí obsahů vrstevnic.
```

\fi

</div>

* Obsah množiny ohraničené vrstevnicí na mapě vynásobený rozestupem
mezi vrstevnicemi je přibližně roven objemu vrstvy mezi dvěma
vrstevnicemi.
* Pokud sečteme obsahy všech vrstevnic a vynásobíme rozestupem mezi
těmito vrstevnicemi, dostaneme odhad pro objem kopce. Vlastně je to
jako bychom kopec rozřezali na stejně tlusté plátky, naskládali je
vedle sebe, sečetli obsahy postav takto vzniklých těles a vynásobili
výškou.
* Podobně je možné odhadnout objem jezera.
* V tomto případě je dvojný integrál pouze koncept. Samozřejmě nemáme
ambice vyjadřovat vrstevnice v analytickém tvaru a integrovat pomocí
Fubiniovy věty. Ke slovu přijde spíše numerický výpočet integrálu.

````

## Těžiště

*Těžiště* je bod, ve kterém bychom rovinný obrazec vyvážili na špičce prstu. Jeho souřadnice jsou střední hodnoty souřadnic všech bodů obrazce. Střední hodnotu počítáme jako v minulé přednášce, jen místo délky intervalu dělíme obsahem. *Integrální střední hodnota* funkce $f$ na množině $\Omega$ je
$$\frac 1S\iint_\Omega f(x,y)\,\mathrm dx\,\mathrm dy.$$
Volbou $f(x,y)=x$ a $f(x,y)=y$ dostaneme souřadnice těžiště
$$x_0=\frac 1S\iint_\Omega x\,\mathrm dx\,\mathrm dy,\qquad y_0=\frac 1S\iint_\Omega y\,\mathrm dx\,\mathrm dy.$$

U obdélníka leží těžiště uprostřed. Poloha těžiště složeného obrazce není aditivní veličinou, těžiště částí tedy nemůžeme jen sečíst. Dvojný integrál však aditivní veličinou je. Integrál $\iint y\,\mathrm dx\,\mathrm dy$ přes část s obsahem $S_1$ a těžištěm ve výšce $y_1$ je $S_1y_1$ a příspěvky částí se sčítají.

```{prf:theorem} Těžiště složeného obrazce
:nonumber:
Skládá-li se obrazec z částí s obsahy $S_1$, $S_2$ a těžišti ve výškách $y_1$, $y_2$, leží jeho těžiště ve výšce
$$y_0=\frac{S_1y_1+S_2y_2}{S_1+S_2}.$$
Pro více částí přibudou v čitateli i ve jmenovateli další sčítance.
```

Poloha těžiště složeného obrazce je
tedy *váženým průměrem* těžišť jednotlivých složek, kde váha každé
složky je určena jejím obsahem (u desek z různých materiálů hmotností). Protože se jedná o vážený průměr,
tj. vlastně o lineární kombinaci bodů, kdy součet koeficientů je roven
jedné, okamžitě vidíme, že těžiště složeného obrazce ze dvou částí je na úsečce mezi
těžišti jednotlivých částí.

(pr-dvojny-integral-teziste-t-prurezu)=
**Příklad (T-průřez).** Průřez se skládá ze stojiny široké $20\,\mathrm{mm}$ a vysoké $100\,\mathrm{mm}$ a z pásnice široké $100\,\mathrm{mm}$ a vysoké $20\,\mathrm{mm}$, která leží na stojině. V jaké výšce je těžiště?

**Řešení.** Výšku měříme od spodní hrany.

|Část|Obsah (mm²)|Výška těžiště (mm)|
|:---|---:|---:|
|stojina|2000|50|
|pásnice|2000|110|

$$y_0=\frac{2000\cdot 50+2000\cdot 110}{4000}=80\,\mathrm{mm}$$

```{figure} prurezy.png
Tři průřezy z této přednášky ve stejném měřítku. Čárkovaně je vyznačena vodorovná osa procházející těžištěm.
```

````{prf:algorithm} Těžiště složeného obrazce: odvození
:class: dropdown

**Aplikace dvojného integrálu - těžiště složeného obrazce**

Uvažujme množinu $M$ s jednotkovou plošnou hustotou, rozdělenou na dvě
disjunktní části $M_1$ a $M_2$. Tyto množiny mají $x$-ovou polohu
těžiště v bodě
$$x_{0i}=\frac1{S_i}{\iint_{M_i}x\,\mathrm dx\mathrm dy}, \qquad S_i=\iint_{M_i}\,\mathrm dx\mathrm dy,\qquad i=1,2.$$
Poloha těžiště není aditivní veličinou. Dvojný integrál však aditivní veličinou je. Platí
$$
\begin{aligned}
\iint _{M} x\,\mathrm dx\mathrm dy&=\iint _{M_1} x\,\mathrm dx\mathrm dy + \iint _{M_2} x\,\mathrm dx\mathrm dy\\
&=S_1 x_{01} + S_2 x_{02}
\end{aligned}
$$
a těžiště množiny $M$ je
$$
\begin{aligned}
x_0&=\frac 1{S_1+S_2}\iint _{M} x\,\mathrm dx\mathrm dy\\
&=\frac 1{S_1+S_2}(S_1 x_{01} + S_2 x_{02})\\
&=\frac {S_1 x_{01} + S_2 x_{02}}{S_1+S_2}.
\end{aligned}
$$
Totéž je možné provést pro $y$-ovou souřadnici, nebo pro libovolný
konečný počet částí. Podobně je možné odvodit vzorec s obecnou
nekonstantní plošnou hustotou.

Zobecnění výše uvedených myšlenek na množinu rozdělenou na více částí
je již snadné.

````

## Kvadratický moment průřezu

### Proč právě druhá mocnina

Při výpočtu průhybu jsme použili rovnici, ve které ohybová tuhost byla součinem $EI$, a číslo $I$ jsme vzali jako hotové. Teď vysvětlíme, odkud pochází.

Prohneme-li desku do oblouku s poloměrem $R$, horní vlákna se zkrátí, spodní natáhnou a vrstva procházející těžištěm průřezu délku nemění. Vlákno ve vzdálenosti $y$ od této vrstvy se deformuje o
$$\varepsilon=\frac yR.$$
To jsme viděli u ohýbané lamely, kde povrch byl ve vzdálenosti $\frac t2$ a deformace vyšla $\frac{t}{2R}$. Dále postupujeme takto.

1. Podle Hookova zákona je ve vlákně napětí $\sigma=E\varepsilon=\frac{E}{R}y$.
1. Na kousek průřezu o obsahu $\Delta S$ působí síla $\sigma\,\Delta S=\frac ERy\,\Delta S$.
1. Tato síla má vzhledem k ose rameno $y$, její moment je proto $\frac ERy^2\,\Delta S$.
1. Celý průřez odolává součtu těchto momentů, tedy
$$M=\frac ER\iint_\Omega y^2\,\mathrm dx\,\mathrm dy.$$

Jedno $y$ pochází z deformace a druhé z ramene. Proto druhá mocnina.

```{prf:definition} Kvadratický moment průřezu
:nonumber:
*Kvadratický moment* průřezu $\Omega$ vzhledem k ose $x$ je
$$I_x=\iint_\Omega y^2\,\mathrm dx\,\mathrm dy.$$
```

Odvodili jsme vztah $M=\frac{EI}{R}$. Protože $\frac 1R$ je přibližně velikost druhé derivace průhybu, je to rovnice, ze které jsme průhyb police počítali. Při ohybu bereme $I$ vždy vzhledem k vodorovné ose procházející těžištěm průřezu. Jednotkou je $\mathrm{mm}^4$.

````{prf:algorithm} Přehled vzorců: obsah, momenty, těžiště
:class: dropdown

**Matematické aplikace dvojného integrálu**

* **Obsah** $\mu(\Omega)$ množiny $\Omega$ vypočteme jako integrál
    $$\mu(\Omega)=\iint_\Omega \mathrm{d}x \mathrm{d}y.$$
* **Integrální střední hodnota** funkce $f(x,y)$ definované na množině
  $\Omega$ je 
  $$ \frac{\iint_\Omega f(x,y)\mathrm{d}x \mathrm{d}y }{\mu (\Omega)},$$ 
  kde $\mu (\Omega)=\iint_\Omega\mathrm{d}x\mathrm{d}y$ je obsah
  množiny $\Omega$.

**Fyzikální aplikace dvojného integrálu**

* **Hmotnost** množiny $M$ je $$m=\iint_M \sigma(x,y)\mathrm{d}x
  \mathrm{d}y,$$ kde $\sigma(x,y)$ je **plošná hustota** (hmotnost
  vztažená na jednotku povrchu).
* **Lineární momenty** hmotné množiny $M$ vzhledem k osám $y$ a $x$
  jsou rovny $$\iint_M x\sigma(x,y)\mathrm{d}x \mathrm{d}y$$ a
  $$\iint_M y\sigma(x,y)\mathrm{d}x \mathrm{d}y.$$
* **Moment setrvačnosti** hmotné množiny $M$ vzhledem k ose je
  $$J=\iint_M \rho^2(x,y)\sigma(x,y)\mathrm{d}x \mathrm{d}y ,$$ kde
  $\rho(x,y)$ je vzdálenost bodu $(x,y)$ od osy otáčení. Například pro
  osu $x$ je $\rho(x,y)=y$ a pro osu $y$ je $\rho (x,y)=x$. Pro osu
  procházející kolmo počátkem je $\rho(x,y)=\sqrt{x^2+y^2}$.

**Technické aplikace dvojného integrálu**

* **Souřadnice těžiště** množiny jsou podílem lineárních momentů a
  celkové hmotnosti množiny.
* **Kvadratický moment průřezu** (což je moment setrvačnosti pro
  $\sigma(x,y)=1$, anglicky *second moment of area*) je veličina,
  která hraje podstatnou roli v mechanice (nábytek, stavby) při
  dimenzování (polic, nosných tyčí, nosníků).
* V technické praxi zpravidla neuvažujeme nekonstantní plošnou hustotu. Potom je možné ji bez újmy na obecnosti nahradit jedničkou.
  Vzorce pro obsah, $x$-ovou souřadnici těžiště ($x_0$), $y$-ovou
  souřadnici těžiště ($y_0$), kvadratický moment vzhledem k ose $x$
  ($I_x$) a kvadratický moment vzhledem k ose $y$ ($I_y$) (pro množinu $M$ s plošnou hustotou $1$) jsou
  $$
  \begin{alignedat}{2}
	  %  S&=\iint_M\mathrm{d}x \mathrm{d}y \\
	  x_0&=\frac 1S \iint_M x\mathrm{d}x \mathrm{d}y ,&\qquad    I_x&= \iint_M y^2\mathrm{d}x \mathrm{d}y, \\
	  y_0&=\frac 1S \iint_M y\mathrm{d}x \mathrm{d}y , &    I_y&= \iint_M x^2\mathrm{d}x \mathrm{d}y, \\
  \end{alignedat}
  $$
  kde $S=\mu (M)$ je obsah množiny $M$.
  Poloha těžiště je tedy střední hodnotou funkcí $x$ a $y$.

````

### Obdélník

**Příklad.** Určete kvadratický moment obdélníka šířky $b$ a výšky $h$ vzhledem k vodorovné ose procházející těžištěm.

**Řešení.** Počátek zvolíme v těžišti, takže $x$ probíhá od $-\frac b2$ do $\frac b2$ a $y$ od $-\frac h2$ do $\frac h2$. Integrál se rozpadne na součin.
$$I=\int_{-b/2}^{b/2}\mathrm dx\cdot\int_{-h/2}^{h/2}y^2\,\mathrm dy=b\left[\frac{y^3}3\right]_{-h/2}^{h/2}=b\left(\frac{h^3}{24}+\frac{h^3}{24}\right)=\frac{1}{12}bh^3$$

```{prf:theorem} Kvadratický moment obdélníka
:nonumber:
Obdélník šířky $b$ a výšky $h$ má vzhledem k vodorovné ose procházející těžištěm kvadratický moment
$$I=\frac{1}{12}bh^3.$$
```

**Dokončení police.** Deska police má $b=250\,\mathrm{mm}$ a $h=18\,\mathrm{mm}$, a proto
$$I=\frac{250\cdot 18^3}{12}=121\,500\,\mathrm{mm}^4.$$
To je číslo, které jsme při výpočtu průhybu měli zadané. Dosadíme-li $I=\frac 1{12}bh^3$ do vzorce $w=\frac{5qL^4}{384EI}$, vyjde
$$w=\frac{5qL^4}{32Ebh^3},$$
tedy vzorec z přednášky o lineární aproximaci. Kruh je uzavřen a víme, odkud se vzala třetí mocnina tloušťky.

**Šířka a výška.** Ze vzorce máme okamžitě několik pozorování. Pokud šířka vzroste dvakrát, tuhost vzroste také dvakrát. Pokud ale dvakrát vzroste výška, tuhost vzroste dokonce osmkrát. Pro nosník s poměrem stran 1:2 je poměr tuhostí při poloze naplacato a nastojato roven 1:4.

**Naležato a nastojato.** Postavíme-li tutéž desku na hranu, vymění se role $b$ a $h$,
$$I=\frac{18\cdot 250^3}{12}\approx 23{,}4\cdot 10^6\,\mathrm{mm}^4.$$
To je asi $193$krát více ze stejného materiálu. Proto jsou trámy postavené na užší straně.

```{admonition} Otázka
:class: tip
Trám čtvercového průřezu nahradíme trámem s dvojnásobnou stranou. Kolikrát se zvětší spotřeba materiálu a kolikrát tuhost?
```

```{admonition} Odpověď
:class: dropdown
Obsah průřezu vzroste čtyřikrát, kvadratický moment $\frac 1{12}a^4$ šestnáctkrát. Na jednotku materiálu je tedy silnější trám čtyřikrát tužší. Naopak vyvrtáme-li do kulatiny otvor o polovičním průměru, ztratíme čtvrtinu materiálu, ale jen šestnáctinu tuhosti, asi $6\,\%$. Proto se používají trubky.
```

````{prf:algorithm} Tuhost nosníků a stabilita stromů s dutinou
:class: dropdown

**Praktické aplikace dvojného integrálu - tuhost nosníků, stabilita stromů**

\iffalse

<div class='obtekat'>

```{figure} beam.jpg
Tuhost a nosnost nosníků nebo podpěr souvisí s kvadratickým momentem průřezu. Zdroj: pixabay.com
```

```{figure} vanocni_strom.jpg
Poloviční poloměr znamená u homogenního materiálu šestnáctkrát menší tuhost. Tedy jenom šest procent původní tuhosti! U stromu je tento poměr ještě horší díky různým druhům dřeva uprostřed a na kraji. Vánoční strom pro Prahu na Vánoce 2019. Zdroj: Taiko, Pražský deník
```

</div>

\fi

Tuhost (odolnost vůči deformaci) pro nosník obdélníkového průřezu o výšce $b$ a
šířce $a$ je dána kvadratickým momentem obdélníkového průřezu vzhledem
k vodorovné ose procházející těžištěm. 
$$\begin{aligned}I_x&= \iint_{\left[-\frac a2,\frac a2\right]\times \left[-\frac b2,\frac b2\right]} y^2\,\mathrm dx\mathrm dy\\
&= \int_{-\frac a2}^{\frac a2} \,\mathrm dx\int_{-\frac b2}^{\frac b2}
y^2 \,\mathrm dy= a\left[\frac 13 y^3\right]_{-\frac b2}^{\frac b2} =\frac 1{12}ab^3
\end{aligned}
$$
Odsud máme další pozorování

* Pro čtvercový průřez roste tuhost se čtvrtou mocninou délky
  strany $$I_x=\frac 1{12} a^4.$$  Stejná závislost (přímá úměrnost mezi kvadratickým momentem a čtvrtou mocninou rozměru) musí být u každého průřezu
  jednoparametrického tvaru, například pro kruh. To plyne například z věty nazývané [Buckinghamův $\Pi$ teorém](https://en.wikipedia.org/wiki/Buckingham_%CF%80_theorem). Jako aplikaci uvažujme strom modelovaný jako nosník s kruhovým průřezem. Například strom, ve
  kterém je dutina o velikosti poloviny průměru kmene většinou vyvolá
  obavy ze stability. I když taková dutina vypadá obrovská, tuhost se
  sníží o původní tuhost vynásobenou koeficientem
  $$(0.5)^4=0.0625\approx 6\%.$$ 
  Vidíme, že i s hrozivě vypadající dutinou má kmen pořád tuhost 
  $94\%$ původní tuhosti (za předpokladu dutiny uprostřed
  kmene).

````

## Složené průřezy

Kvadratické momenty částí smíme sečíst jen tehdy, když jsou všechny vzhledem ke stejné ose. Vzorec $\frac 1{12}bh^3$ ale platí pro osu procházející těžištěm daného obdélníka a části T-průřezu mají každá těžiště jinde. Potřebujeme přepočet na rovnoběžnou osu.

```{prf:theorem} Steinerova věta
:nonumber:
Má-li obrazec s obsahem $S$ vzhledem k ose procházející svým těžištěm kvadratický moment $I_T$, je jeho kvadratický moment vzhledem k rovnoběžné ose ve vzdálenosti $d$
$$I=I_T+Sd^2.$$
```

**Proč to platí.** Měříme-li $y$ od těžiště, je vzdálenost od nové osy $y+d$ a
$$\iint(y+d)^2\,\mathrm dS=\iint y^2\,\mathrm dS+2d\iint y\,\mathrm dS+d^2\iint\mathrm dS=I_T+0+Sd^2.$$
Prostřední člen je nulový, protože v těžišti je střední hodnota $y$ rovna nule.

Člen $Sd^2$ není nikdy záporný. Ze všech rovnoběžných os má proto obrazec nejmenší kvadratický moment vzhledem k ose procházející těžištěm. Tento člen roste s druhou mocninou vzdálenosti a u složených průřezů bývá rozhodující.

```{prf:remark} Postup pro složený průřez
:nonumber:
1. Průřez rozdělíme na obdélníky a určíme jejich obsahy a těžiště.
1. Vypočítáme společné těžiště jako vážený průměr.
1. Pro každý obdélník vypočítáme $\frac 1{12}bh^3+Sd^2$, kde $d$ je vzdálenost jeho těžiště od společného těžiště.
1. Výsledky sečteme.
```

**Příklad (T-průřez, pokračování).** Těžiště je ve výšce $80\,\mathrm{mm}$ a obě části jsou od něj vzdálené $30\,\mathrm{mm}$.

|Část|$\frac 1{12}bh^3$ (mm⁴)|$Sd^2$ (mm⁴)|Součet (mm⁴)|
|:---|---:|---:|---:|
|stojina|$1{,}67\cdot 10^6$|$1{,}80\cdot 10^6$|$3{,}47\cdot 10^6$|
|pásnice|$0{,}07\cdot 10^6$|$1{,}80\cdot 10^6$|$1{,}87\cdot 10^6$|

Celkem $I\approx 5{,}33\cdot 10^6\,\mathrm{mm}^4$. Čtverec se stejným obsahem $4000\,\mathrm{mm}^2$ má kvadratický moment $\frac{4000^2}{12}\approx 1{,}33\cdot 10^6\,\mathrm{mm}^4$, tedy čtyřikrát menší.

**Příklad (police s lištou).** Pod polici přilepíme uprostřed šířky lištu ze stejného materiálu, širokou $18\,\mathrm{mm}$ a vysokou $40\,\mathrm{mm}$, po celé délce. Jak se změní průhyb?

**Řešení.** Výšku měříme od spodní hrany lišty. Lišta má obsah $720\,\mathrm{mm}^2$ a těžiště ve výšce $20\,\mathrm{mm}$, deska obsah $4500\,\mathrm{mm}^2$ a těžiště ve výšce $49\,\mathrm{mm}$. Společné těžiště je
$$y_0=\frac{720\cdot 20+4500\cdot 49}{5220}=45\,\mathrm{mm}.$$
Lišta je od něj vzdálená $25\,\mathrm{mm}$ a deska $4\,\mathrm{mm}$.
$$\begin{aligned}
I&=\underbrace{\frac{18\cdot 40^3}{12}+720\cdot 25^2}_{\text{lišta}}+\underbrace{\frac{250\cdot 18^3}{12}+4500\cdot 4^2}_{\text{deska}}\\
&=96\,000+450\,000+121\,500+72\,000=739\,500\,\mathrm{mm}^4
\end{aligned}$$
To je $6{,}1$krát více než u samotné desky. Průhyb klesne ve stejném poměru z $5{,}3\,\mathrm{mm}$ na $0{,}87\,\mathrm{mm}$, přestože materiálu přibylo jen $16\,\%$. Největším dílem přispěl člen $450\,000$, tedy vzdálenost lišty od osy.

Výpočet předpokládá dokonalé přilepení. Kdyby lišta pod deskou jen volně ležela, obě části by se ohýbaly každá kolem své osy a momenty by se sečetly bez Steinerových členů, $121\,500+96\,000=217\,500\,\mathrm{mm}^4$. Lepený spoj tedy rozhoduje o více než dvou třetinách tuhosti.

````{prf:algorithm} Steinerova věta pro moment setrvačnosti
:class: dropdown

**Aplikace dvojného integrálu - Steinerova věta**

Nechť je dána množina $M$ s plošnou hustotou $\sigma(x,y)$. *Ukážeme,
že vzhledem k ose procházející těžištěm je nejmenší moment
setrvačnosti.* Ukážeme si dále, že pomocí momentu setrvačnosti
vzhledem k ose procházející těžištěm je možné vyjádřit momenty
setrvačnosti i k libovolným rovnoběžným osám. Pro jednotkovou plošnou
hustotu dostáváme jako speciální případ vzorce pro kvadratický moment,
důležité ve statice.

Nechť $m=\iint \sigma(x,y)\,\mathrm dx\mathrm dy$, $y_0=\frac
1{m}\iint_M y\sigma(x,y)\,\mathrm dx\mathrm dy$ a $I_{xT}=\iint_M
(y-y_0)^2\sigma(x,y)\,\mathrm dx\mathrm dy$ jsou hmotnost, $y$-ová poloha těžiště
a moment setrvačnosti vzhledem k ose jdoucí těžištěm rovnoběžně s osou
$x$. Moment setrvačnosti vzhledem k ose  $x$ je
$$I_{x0}=\iint y^2\sigma(x,y)\,\mathrm dx\mathrm dy.$$
Platí (píšeme zkráceně $\sigma$ místo $\sigma(x,y)$)
$$\begin{aligned}
I_{xT}&=\iint_M
(y-y_0)^2\sigma\,\mathrm dx\mathrm dy\\
&=\iint_M
(y^2-2yy_0+y_0^2)\sigma\,\mathrm dx\mathrm dy\\
&=\iint_M
y^2\sigma\,\mathrm dx\mathrm dy
-2y_0
\iint_M
y\sigma\,\mathrm dx\mathrm dy
+y_0^2
\iint_M
\sigma\,\mathrm dx\mathrm dy\\
&=I_{x0}
-2y_0 m y_0
+
y_0^2 m
\\
&=I_{x0}
-m y_0^2.
\end{aligned}
$$
Odsud dostáváme
$$I_{x0}=I_{xT}+my_0^2,$$
což lze interpretovat tak, že *moment setrvačnosti vzhledem k ose $o$
je součtem momentu setrvačnosti vzhledem k ose procházející těžištěm rovnoběžně s $o$
a momentu setrvačnosti hmotného bodu ležícího
v těžišti množiny a o stejné hmotnosti jako je hmotnost množiny vzhledem k ose $o$.*

````

````{prf:algorithm} Tlak vody na svislou plochu a působiště tlakové síly
:class: dropdown

**Aplikace dvojného integrálu - tlak na svislou plochu**

\iffalse

<div class='obtekat'>

```{figure} bobri.jpeg
Bobři v ZOO v Brně jsou za skleněnou stěnou obdélníkového tvaru.
```

</div>

\fi

Vzorec pro tlakovou sílu $F=pS$ není možné použít například pro
výpočet celkové síly působící na svislou stěnu nebo hráz, protože tlak $p$ se
mění s hloubkou a není tedy konstantní na celém průřezu o obsahu
$S$. Pro obdélníkovou stěnu jsme úlohu vyřešili pomocí obyčejného integrálu v přednášce o integrálu, pro stěnu obecného tvaru použijeme integrál dvojný.

Uvažujme svislou rovinnou hráz $M$. Hrází je přitom myšlena rovinná
množina s jednotkovou plošnou hustotou, ne postavený trojrozměrný
objekt. Počátek kartézské soustavy souřadnic volíme u hladiny, osa $y$
směřuje dolů, osa $x$ vodorovně. Tlak v hloubce $y$ je roven $p=y\rho
g$, kde $\rho$ je hustota vody a $g$ tíhové zrychlení. Na plochu o
rozměrech $\Delta S$ v hloubce $y$ působí tlaková síla
$$\Delta F=y\rho g \Delta S.$$
Tato tlaková síla má ve všech bodech hráze stejný směr a celkovou sílu
na hráz je možno zjistit sečtením sil v jednotlivých bodech. Podobná
myšlenková úvaha jako v úvodu pro hmotnost desky, nebo přesný
matematický popis, nás dovedou k tomu, že celková síla na hráz je dána
integrálem
$$F=\iint _M y\rho g \,\mathrm d x\mathrm dy.$$
Protože $g$ a $\rho$ jsou konstanty, je možno psát
$$F=\rho g\iint _M y \,\mathrm d x\mathrm dy.$$
Využijeme-li vzorec pro $y$-ovou souřadnici těžiště, má výsledný vztah tvar
$$F=\rho g y_0 S,$$
kde $S$ je obsah hráze. Formálně tento vztah odpovídá vzorci

$$F=p_0 S,$$ (H1)

kde $p_0=\rho g y_0$ je tlak v těžišti. *Proto v praxi stačí znát těžiště
hráze a pro výpočet síly na hráz použít celkovou plochu hráze a tlak
v těžišti.* Protože jsme pracovali s obecnou množinou $M$, není tento
poznatek nijak vázán na konkrétní tvar hráze. Musí být však splněna
podmínka, že všechny body hráze leží v jedné rovině.

Ve výpočtu výše jsme uvažovali svislou rovinu, ale zobecnění na šikmou
rovinu je snadné. Stačí opravit vztah pro hloubku, protože když svislou množinu
i s kartézskými souřadnicemi pootočíme okolo osy procházející
hladinou, hloubka všech bodů se sníží faktorem $\sin \alpha$, kde
$\alpha$ je úhel mezi vodorovnou hladinou a rovinou hráze. Formálně
tato operace dopadne stejně, jako kdybychom tekutinu nahradili tekutinou
s hustotou $\sin\alpha$-krát nižší. Protože však vztah {eq}`H1`
nezávisí na hustotě, nic se na něm nezmění. Také zobecnění na několik rovin
je snadné. Zobecnění na zakřivenou plochu je náročnější a vyžaduje
jiný typ integrálu.

V předchozím textu jsme proměnnou veličinu popisující tlak na hráz
jako funkci hloubky nahradili konstantní veličinou, udávající tlak v
těžišti. Výsledný účinek na hráz se nezměnil. To je přesně smysl
střední hodnoty. V matematických pojmech je možno říci, že střední
hodnota tlaku na svislou hráz je rovna tlaku v těžišti hráze. (Protože
hrází myslíme spíše rovinnou plochu, tak by přesnější terminologie
měla používat raději pojem geometrický střed. Budeme se však držet
ustálené terminologie.)

Nikde ve výpočtu jsme nepoužili konkrétní meze pro integraci. Výsledek
tedy platí nejenom pro hráz dosahující k hladině, ale například i pro
poklop výpusti, který je celý pod vodou.

**Aplikace dvojného integrálu - působiště tlakové síly**

Budeme pokračovat v předchozím příkladě a hledat působiště výsledné
tlakové síly.

Tlaková síla působící na svislou hráz má celkový nulový moment
vzhledem k ose procházející působištěm. Je-li hráz definována množinou
$M$ a je-li $y_c$ působiště výsledné tlakové síly, je v hloubce $y$
tlaková síla na plošku o velikosti $\Delta S$ rovna $y\rho g \Delta S$ a
součin $(y_c-y)y\rho g\Delta S$ je příspěvek k otáčivému momentu
vzhledem k ose, procházející vodorovně působištěm tlakové
síly. Součet všech těchto příspěvků se nuluje, tedy musí platit
$$\iint_M (y_c-y)y\rho g\,\mathrm dx\mathrm dy=0.$$
Odsud po vydělení konstantami $\rho g$ dostáváme
$$\iint_M (y_c-y)y\,\mathrm dx\mathrm dy=0$$
a po roznásobení závorky, rozdělení integrálu na dva a vytknutí konstanty
$$y_c\iint_M y\,\mathrm dx\mathrm dy = \iint_M y^2\,\mathrm dx\mathrm dy.$$
Nyní již snadno dostaneme výsledný vztah

$$y_c=\frac{\iint_M y^2\,\mathrm dx\mathrm dy}{\iint_M y\,\mathrm dx\mathrm dy}.$$ (H2)

Pokud je množina $M$ obdélník s horní stranou v hladině, je možné ji (po vhodné změně jednotek) brát jako jednotkový čtverec. Protože platí
$$\iint_{[0,1]\times [0,1]}y\,\mathrm dx\mathrm dy=\frac 12, \quad
\iint_{[0,1]\times [0,1]}y^2\,\mathrm dx\mathrm dy=\frac 13,
$$
dostáváme $y_c=\frac{\frac 13}{\frac 12}=\frac 23$
a působiště na obdélníkovou hráz je v hloubce odpovídající dvěma třetinám celkové hloubky.

Formálně vztah pro $y_c$ odpovídá vztahu pro těžiště množiny s plošnou
hustotou $y$. Na tomto pozorování a na skutečnosti, že u pravidelných
množin umíme těžiště najít geometricky, je založena metoda nalezení
působiště tlakové síly pomocí [zatěžovacího obrazce](https://en.wikipedia.org/wiki/Pressure_prism).

Kvadratický moment v čitateli zlomku {eq}`H2` vyjadřujícího $y_c$ je často
výhodnější rozepsat pomocí Steinerovy věty. Ve jmenovateli je součin
obsahu $S$ a $y$-ové souřadnice těžiště $y_0$. Tím dostaneme
$$y_c=\frac{I_{xT}+Sy_0^2}{Sy_0}=\frac{I_{xT}}{Sy_0}+y_0,$$
kde $I_{xT}$ je kvadratický moment vzhledem k ose procházející vodorovně těžištěm.
Působiště tlakové síly $y_c$ je tedy posunuto směrem dolů od těžiště
$y_0$ o hodnotu odpovídající kvadratickému momentu vzhledem k
vodorovné ose těžištěm $I_{xT}$ vydělenému součinem obsahu hráze $S$ a
$y$-ové polohy těžiště $y_0$.

````

### Proč je I-profil tuhý

\iffalse

<div class='obtekat'>

```{figure} I-nosniky.jpg
Dřevostavba realizovaná pomocí I-nosníků. I-nosníky mají vysoký kvadratický moment při nízké spotřebě materiálu. Proto jsou tuhé a silné i při nízké hmotnosti. Ve strojařině se používají odedávna, první dřevostavba z nosníků tohoto typu byla v ČR [realizována 2011](https://stavba.tzb-info.cz/7551-prvni-rodinny-dum-v-cr-s-konstrukcnim-systemem-i-nosniku-fermacell-steico). Zdroj: https://www.taus.eu
```

</div>

\fi

Materiál blízko osy k tuhosti skoro nepřispívá, materiál daleko od osy hodně. Porovnejme dva průřezy stejné výšky $100\,\mathrm{mm}$ a stejného obsahu $4000\,\mathrm{mm}^2$.

* Plný obdélník $40\times 100$ má $I=\frac{40\cdot 100^3}{12}\approx 3{,}33\cdot 10^6\,\mathrm{mm}^4$.
* I-průřez s pásnicemi $85\times 20$ a stojinou $10\times 60$ má
$$I=2\left(\frac{85\cdot 20^3}{12}+1700\cdot 40^2\right)+\frac{10\cdot 60^3}{12}\approx 5{,}73\cdot 10^6\,\mathrm{mm}^4.$$

Stejné množství materiálu dá o $72\,\%$ vyšší tuhost. Stojina přitom není zbytečná. Drží pásnice ve vzdálenosti a přenáší mezi nimi smyk, podobně jako lepidlo mezi deskou a lištou. Na stejné myšlence stojí voštinové desky, sendvičové panely nebo žebra na spodní straně plastových výrobků.

**Trubka místo tyče.** Pro nosník čtvercového průřezu roste tuhost se čtvrtou mocninou rozměrů. Obsah (a tedy i hmotnost) roste s druhou mocninou. Pokud tedy u nosníku se čtvercovým průřezem zdvojnásobíme množství materiálu, tuhost vzroste čtyřnásobně. Toto si můžeme představit tak, že jsme původní nosník obalili trubkou vyrobenou ze stejného množství materiálu. Protože společná tuhost je čtyřnásobná, znamená to, že přidaná trubka má trojnásobnou tuhost oproti původní tyči. Proto se v konstrukcích nepoužívají tyče, ale trubky nebo analogické struktury (I-čka apod). I příroda zná tyto zákonitosti a kosti tvořící opěrný aparát živočichů jsou trubkovitého tvaru.

## Shrnutí, hlavní myšlenky

* Mnoho veličin, které nás zajímají, počítáme jako součin obsahu plochy s nějakou jinou veličinou. Zpravidla veličina, kterou takto počítáme, souvisí s objektem jako s celkem a veličina, kterou násobíme s plochou, souvisí se situací v jednom konkrétním místě. Například hmotnost desky z plošného materiálu (vlastnost objektu) je součinem plošné hustoty (charakteristika materiálu) a obsahu. Celková tlaková síla na hráz (vlastnost objektu) je součinem tlaku (vlastnost v daném bodě) a obsahu. Problém však nastane, pokud vlastnosti nejsou všude stejné. Například plošný materiál může mít v různých místech různé vlastnosti, nebo tlak může být v každém místě hráze jiný, protože hráz je napříč více hloubkami. V takových případech je potřeba součin něčím nahradit. Příslušná náhrada je dvojný integrál.
* Dvojný integrál počítáme převodem na dvojnásobný integrál, tj. dva integrály, z nichž jeden je uvnitř druhého. V některých situacích (integrál funkce sestavené jako součin funkcí jedné proměnné a počítaný přes obdélník) se dokonce může situace redukovat na součin dvou integrálů funkce jedné proměnné.
* Dvojný integrál je také odpověď na problém, jak sesčítat veličinu rozloženou v ploše (kvadratický moment obrazce, veličina důležitá pro posuzování tuhosti a pevnosti nosníků) nebo jak ji zprůměrovat (integrální střední hodnota funkce dvou proměnných, těžiště).
* Těžiště složeného průřezu je vážený průměr těžišť částí, vahami jsou obsahy.
* Kvadratický moment $\iint y^2\,\mathrm dS$ měří, jak tvar průřezu odolává ohybu. Pro obdélník je $I=\frac 1{12}bh^3$.
* Části složeného průřezu sčítáme až po přepočtu na společnou osu pomocí Steinerovy věty.
* Materiál se vyplatí umístit daleko od osy a pevně ho spojit se zbytkem průřezu.

**Ke zkoušce.** V písemkách z posledních let dvojný integrál ani kvadratický moment samostatnou otázku neměly. Látku ale budete potřebovat při výpočtech tuhosti. Odneste si význam dvojného integrálu, vzorec pro obdélník a postup pro průřez složený ze dvou obdélníků. Porozumění si ověříte na následujících otázkách.

### Kontrolní otázky

1. Kam umístíte přidaný materiál, aby průhyb police klesl nejvíc, a proč?
1. Proč nelze kvadratické momenty částí T-průřezu jen sečíst?
1. Latka má průřez $20\times 60\,\mathrm{mm}$. Kolikrát je tužší nastojato než naležato?
1. Co vyjadřuje integrál $\iint_\Omega p(x,y)\,\mathrm dx\,\mathrm dy$, je-li $p$ tlak lisu na desku $\Omega$?
1. Vypočtěte $\displaystyle\iint_\Omega xy\,\mathrm dx\,\mathrm dy$ přes obdélník $0\leq x\leq 2$, $0\leq y\leq 3$.

```{admonition} Odpovědi
:class: dropdown
1. Co nejdále od osy procházející těžištěm, tedy na spodní nebo horní okraj, a pevně ho přilepíme. Příspěvek k tuhosti roste s druhou mocninou vzdálenosti.
1. Vzorec pro obdélník platí pro osu jeho vlastním těžištěm. Osa celého průřezu prochází jinudy, proto je třeba přičíst členy $Sd^2$.
1. $\frac{20\cdot 60^3}{60\cdot 20^3}=\left(\frac{60}{20}\right)^2=9$krát.
1. Celkovou sílu, kterou lis na desku působí. Kdyby byl tlak konstantní, byl by to součin tlaku a obsahu.
1. $\int_0^2x\,\mathrm dx\cdot\int_0^3y\,\mathrm dy=2\cdot\frac 92=9$.
```
