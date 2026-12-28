# Střední hodnota a numerický integrál

```{admonition} O čem je tato přednáška
**Otázka z praxe.** V dílci jsme v pěti hloubkách změřili vlhkost. Jaká je jeho průměrná vlhkost? Stačí hodnoty sečíst a vydělit pěti?

Po této přednášce budete umět

* vypočítat průměr veličiny, která se spojitě mění,
* odhadnout integrál z tabulky naměřených hodnot a posoudit přesnost odhadu,
* integrovat funkce, ve kterých je místo $x$ výraz $ax+b$,
* určit práci síly, která se během pohybu mění.
```

https://youtu.be/nvagZcCVm4k

Naučili jsme se integrovat pomocí neurčitého a určitého
integrálu. Neurčitý integrál vyjadřuje funkční hodnotu vypočítanou z
akumulace okamžitých změn. Z principiálních důvodů není možné, pokud
je zadána pouze rychlost změny, určit celou veličinu, ale jenom její
změnu. Proto je neurčitý integrál dán jednoznačně až na aditivní
konstantu. Velikost změny na zadaném intervalu je dána určitým
integrálem, ke kterému je možné dospět i geometricky a fyzikálně
názorným způsobem představeným v definici Riemannova integrálu. Ten
otevírá možnost rozšířit platnost mnoha fyzikálních vzorců na případ,
kdy parametry úlohy nejsou konstantní. Dokážeme tak počítat dráhu
pohybu proměnnou rychlostí, celkovou sílu na nerovnoměrně zatíženou polici a podobně.

V následujícím textu rozvineme některé poznatky o integrálu, ukážeme si, jak integrál odhadnout z naměřených dat, že každá
spojitá funkce má primitivní funkci, a také otevřeme cestu k
definování funkcí, které nejsou elementární.

## Vlastnosti integrálu

https://youtu.be/uyiQAbYZVRU

<div class='obtekat'>

```{figure} int_vlastnosti.png
Monotonie a aditivita vzhledem k mezi pro určitý integrál.
```

</div>

Následující věty nejsou překvapivé. Vyjadřují intuitivně
zřejmá fakta.

* Příspěvky můžeme sčítat v libovolném pořadí a společný násobek vytknout.
* Pokud se veličina mění rychleji, výsledná změna je větší.
* Pokud sledujeme změnu veličiny za určitý čas, můžeme sledovat změnu
  do nějakého mezičasu a poté od mezičasu do konce a obě částečné
  změny poté sečíst.

Je však důležité vědět, že tyto myšlenky platí pro libovolné
integrovatelné funkce a proto zformulujeme následující věty.

```{prf:theorem} Linearita určitého integrálu
:nonumber:
 Určitý integrál zachovává
součet a násobení konstantou. Tedy pro libovolné funkce $f$, $g$ a
libovolnou konstantu $c$ platí $$
\begin{aligned}
  \int_a^b f+g\,\mathrm dx&=\int_a^b f\,\mathrm dx + \int_a^b g\,\mathrm dx,\\
  \int_a^b cf\,\mathrm dx&=c\int_a^b f\,\mathrm dx.
\end{aligned}
$$
```

```{prf:theorem} Monotonie vzhledem k funkci
:nonumber:
 Je-li $f(x)\geq g(x)$ na
  intervalu $[a,b]$, platí $$\int_a^b f(x)\,\mathrm dx\geq \int_a^b
  g(x)\,\mathrm dx.$$
```

```{prf:theorem} Integrál nezáporné funkce je nezáporný
:nonumber:
Integrál nezáporné funkce je nezáporný. Přesněji, je-li $a<b$ a $f(x)\geq 0$ na $[a,b]$, platí $$\int _a^b f(x)\,\mathrm dx \geq 0.$$
```

```{prf:theorem} Aditivita vzhledem k integračnímu oboru
:nonumber:

Platí $$\int_a^b f(x)\,\mathrm dx= \int_a^c f(x)\,\mathrm dx + \int_c^b f(x)\,\mathrm dx.$$
```

Věta o aditivitě vzhledem k integračnímu oboru je například pro
Newtonovu definici integrálu důsledkem zřejmého vztahu
$$[F(b)-F(c)]+[F(c)-F(a)]=F(b)-F(a)$$ pro libovolnou primitivní funkci
$F$. Graficky i fyzikálně je názorný případ, kdy $c$ leží v intervalu
$[a,b]$. Vzorec však platí pro libovolné uspořádání mezí podle
velikosti.

Aditivita se hodí, když je funkce na každé části intervalu dána jiným předpisem, například ve vrstveném materiálu. Integrál potom počítáme po vrstvách.

```{prf:theorem} Záměna mezí a rovnost mezí v určitém integrálu
:nonumber:
 Platí $$
\begin{aligned}
  \int _a^a f(x)\,\mathrm dx&=0,\\
  \int _a^b f(x)\,\mathrm dx&=-  \int _b^a f(x)\,\mathrm dx.
\end{aligned}
$$
```

## Střední hodnota

https://youtu.be/8Qc0RI4T5LI

Průměr z pěti čísel vypočítat umíme. Jak ale zprůměrovat veličinu, která má v každém bodě jinou hodnotu? Určitou souvislost s monotonií vzhledem k funkci má otázka, zda je
možné funkci definovanou na intervalu $[a,b]$ nahradit funkcí
konstantní tak, aby obě funkce měly stejný integrál. V praxi to
znamená, že bychom například při pohybu tělesa časový průběh rychlosti
nahradili jednou hodnotou takovou, že dráha za daný čas bude
stejná. To je přesně to, co známe z běžného života jako definici
průměrné rychlosti. Je to současně i návod pro následující rozšíření
pojmu průměrná rychlost na libovolné integrovatelné funkce. Jedná se
vlastně o jakousi průměrnou hodnotu, při které ale nepočítáme průměr z
konečného počtu hodnot, ale z hodnot rozložených spojitě na
zadaném intervalu.

Definice střední hodnoty je snadným důsledkem toho, že hledáme hodnotu
$\mu$ s vlastností $$\int_a^b f(x)\,\mathrm dx=\int_a^b \mu\,\mathrm dx=\mu \int_a^b \mathrm dx=\mu(b-a).$$

```{prf:definition} Střední hodnota
:nonumber:
 Nechť $f$ je funkce definovaná a
  integrovatelná na uzavřeném intervalu $[a,b]$. Číslo $\mu$
  definované vztahem $$\mu=\frac 1{b-a}\int_a^b f(x)\,\mathrm dx$$ se
  nazývá *střední hodnota* funkce $f$ na intervalu $[a,b]$.
```

<div class='obtekat'>

```{figure} mean.png
Střední hodnota lineární a obecné funkce.
```

</div>

Geometricky je střední hodnota výška obdélníka, který má jednu stranu
tvořenou intervalem $[a,b]$ a obsah je roven integrálu $\int_a^b
f(x)\,\mathrm dx.$ Pokud je funkce $f(x)$ kladná a lineární, je tento
integrál roven obsahu lichoběžníka o základnách $f(a)$ a $f(b)$ a
výšce $b-a$. Tedy $$\int_a^b f(x)\,\mathrm dx=(b-a)\frac{f(a)+f(b)}2$$
a střední hodnota lineární funkce je průměrem hodnoty na začátku
a na konci intervalu, $\mu=\frac{f(a)+f(b)}2$. V takovém případě nemusíme integrovat. Pro jiné funkce to obecně neplatí.

Integrál má jednotku součinu $f$ a $x$ a při výpočtu střední hodnoty ho jednotkou $x$ zase vydělíme. Střední hodnota má proto stejnou jednotku jako funkce $f$. Je-li $f$ rychlost, s jakou se mění nějaká veličina, je integrál celková změna této veličiny a střední hodnota je průměrná rychlost změny, tedy celková změna dělená dobou, za kterou nastala.

(pr-integraly2-vlhkost-dilce-ze-vzorce)=
**Příklad (vlhkost ze vzorce).** Při sušení je dílec tloušťky $20\,\mathrm{mm}$ uvnitř vlhčí než na povrchu. Vlhkost v procentech v hloubce $x$ milimetrů popisuje funkce $u(x)=8+0{,}06\,x(20-x)$. Jaká je průměrná vlhkost?

**Řešení.** Na obou površích je $u=8\,\%$, uprostřed $u(10)=14\,\%$. Průměr krajních hodnot je $8\,\%$ a zjevně neodpovídá skutečnosti. Integrál je
$$\int_0^{20}\bigl(8+1{,}2x-0{,}06x^2\bigr)\,\mathrm dx=\left[8x+0{,}6x^2-0{,}02x^3\right]_0^{20}=160+240-160=240$$
a střední hodnota
$$\mu=\frac{240}{20}=12\,\%.$$

Tato hodnota rozhoduje o tom, kolik vody dílec celkem obsahuje. Tolik procent by měl, kdyby se vlhkost uvnitř vyrovnala.

(pr-integraly2-stredni-hodnota-tepelne-vodivosti)=
````{prf:algorithm} Střední hodnota materiálové konstanty
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} tepelna_vodivost.png
Když materiálová konstanta není konstantní a chceme ji zprůměrovat, použijeme integrální střední hodnotu. Zdroj: Cengel, Ghajar: Heat and Mass Transfer.
```

</div>

\fi

```{prf:remark} Střední hodnota materiálové konstanty
:nonumber:
 Tepelná vodivost materiálu podrobeného analýze tepelně-izolačních vlastností nemusí být konstantní v celém rozsahu teplot, ale může se měnit s teplotou. Pokud je známa  funkce $k(T)$, je střední hodnota tepelné vodivosti v tepelném rozsahu od $T_1$ do $T_2$ dána vztahem (viz Cengel, Ghajar: Heat and Mass Transfer) $$k_{avg}=\frac 1{T_2-T_1} \int_{T_1}^{T_2} k(T)\,\mathrm dT$$ V praxi nemáme analytický předpis pro funkci $k(T)$, ale funkce je dána v několika bodech tabulkou. Takové funkce můžeme integrovat numericky, což bude ukázáno v další části této přednášky.
```


**Příklad.** Střední hodnota funkce $y=2x^2-1$ na intervalu $[0,2]$ je
$$\frac 12 \int_0^2 2x^2-1 \,\mathrm dx=\frac 12 \left[\frac 23 x^3-x\right]_0^2=\frac 12 \left[\frac 23 8-2 - 0\right]=\frac 53.$$

[Online výpočet.](https://sagecell.sagemath.org/?z=eJwz1DfSyswrSU0vSixJ1TDSqogz0jXU0ajQMdAx0tQEAIuACEI=&lang=sage)

````

## Integrál z naměřených dat

https://youtu.be/7jo_pZJjgRA

Následující myšlenka se týká výlučně určitého integrálu. Někdy se stane, že neumíme nebo nepotřebujeme určitý integrál
vypočítat přesně, například proto, že neznáme primitivní funkci. Nebo že ani nemáme dostatek informací pro přesný
výpočet, například funkce může být známa jenom v několika bodech,
které jsou výsledkem měření a mimo tyto body nejsou žádné informace o
funkčních hodnotách. To je přesně situace pro numerickou aproximaci
určitého integrálu. Mechanický model základních myšlenek aproximace je
shrnut v několika následujících bodech.

* Představme si, že máme určit dráhu pohybu, ale v zadaném časovém
  intervalu máme pouze několik záznamů hodnoty rychlosti z
  tachometru.
* Mimo tyto záznamy se mohlo dít v podstatě cokoliv.
  Budeme však doufat, že rychlost se měnila spíše pozvolna.
* Základní taktika odhadu dráhy může být taková, že mezi každými
  zaznamenanými hodnotami rychlosti na tachometru nahradíme pohyb
  rovnoměrným pohybem rychlostí, která je průměrem krajních hodnot.
* Předchozí postup aplikovaný na libovolnou funkci odpovídá tomu, že
  mezi každými dvěma hodnotami nahradíme funkci funkcí lineární a poté
  integrál vypočítáme pro tuto lineární funkci. Plocha pod grafem se tím rozpadne na lichoběžníky. Tento postup
  (*lichoběžníkové pravidlo*) je možné modifikovat nebo
  vylepšit. Například je možné použít pro aproximaci části parabol
  místo přímek (Simpsonovo pravidlo). U funkce, která je rostoucí, je
  možné například použít funkční hodnotu v dolní mezi a tím dostaneme
  dolní odhad pro výsledný integrál.

(pr-integraly2-vlhkost-dilce-z-mereni)=
**Příklad (vlhkost z měření).** V jiném dílci tloušťky $20\,\mathrm{mm}$ jsme naměřili tyto hodnoty.

|Hloubka (mm)|0|5|10|15|20|
|:---|---:|---:|---:|---:|---:|
|Vlhkost (%)|8|12|14|12|8|

Jaká je jeho průměrná vlhkost?

**Řešení.** Na každém úseku dlouhém $5\,\mathrm{mm}$ nahradíme vlhkost průměrem krajních hodnot.
$$\int_0^{20}u\,\mathrm dx\approx 5\cdot\frac{8+12}2+5\cdot\frac{12+14}2+5\cdot\frac{14+12}2+5\cdot\frac{12+8}2=230$$
Střední hodnota je $\frac{230}{20}=11{,}5\,\%$.

```{figure} vlhkost.png
Naměřená vlhkost, lichoběžníky a střední hodnota. Plocha pod čárkovanou čárou je stejná jako plocha pod lomenou čarou.
```

Prostý průměr pěti čísel je $\frac{8+12+14+12+8}5=10{,}8\,\%$. Rozdíl není v zaokrouhlení. Povrchová hodnota zastupuje jen polovinu úseku, protože na druhé straně už žádný materiál není. Vnitřní hodnota zastupuje polovinu úseku na obou stranách. Prostý průměr tedy povrchu přiděluje větší váhu, než mu patří, a protože je povrch sušší, vyjde méně.

V předchozím příkladě byla funkce dána v pravidelných
intervalech. Proto se ve všech členech objevuje faktor $\frac 52$,
který je možné vytknout. Po vytknutí zůstane v závorce součet, kde
se hodnoty funkce v dolní a horní mezi objeví jednou a ostatní
dvakrát. To v obecném případě vede k následujícímu vzorci.

```{prf:theorem} Lichoběžníkové pravidlo
:nonumber:
 Nechť je funkce $f$  spojitá na
  intervalu $[a,b]$. Rozdělme interval $[a,b]$ na $n$ intervalů
  stejné délky $h$, tj. platí $h=\frac{b-a}n$. Krajní body
  těchto intervalů označme po řadě $x_0$, $x_1$, ..., $x_n$ a jim
  odpovídající funkční hodnoty funkce $f$ po řadě $y_0$, $y_1$, ...,
  $y_n$. Platí
  $$
    \int_a^bf(x)\,\mathrm dx\approx \frac h2\Bigl(
    {y_0}+2y_1+2y_2+\cdots+2y_{n-1}+{y_n}\Bigr).
  $$  
```

```{prf:remark} Slovní interpretace lichoběžníkového pravidla
:nonumber:
 Pokud ve vzorci pro lichoběžníkové pravidlo dosadíme za hodnotu $h$ odpovídající délku intervalu $\frac{ b-a}n$ a přeuspořádáme členy, dostaneme   $$ \int_a^bf(x)\,\mathrm dx\approx (b-a)\frac {{y_0}+2y_1+2y_2+\cdots+2y_{n-1}+{y_n}}{2n} $$  a $$ \frac 1{b-a}\int_a^bf(x)\,\mathrm dx\approx \frac {{y_0}+2y_1+2y_2+\cdots+2y_{n-1}+{y_n}}{2n}. $$ Toto je odhad pro veličinu, kterou jsme výše nazvali střední hodnotou. Lichoběžníkové pravidlo je tedy možné chápat tak, že vezmeme funkční hodnoty v pravidelných intervalech a vypočteme vážený průměr těchto hodnot, kdy všechny funkční hodnoty ve vnitřních bodech se berou s dvojnásobnou vahou než funkční hodnoty v krajních bodech. To je odhad střední hodnoty, který stačí vynásobit délkou intervalu a dostaneme odhad integrálu.
```

Nejsou-li body rozmístěny pravidelně, sečteme obsahy lichoběžníků jeden po druhém. Vzorec z věty pak použít nelze.

### Jak hustě měřit?

Přesnost ověříme na funkci $u(x)=8+0{,}06\,x(20-x)$, u které známe přesný integrál $240$.

|Krok $h$|Lichoběžníkové pravidlo|Chyba|
|---:|---:|---:|
|10 mm|220|20|
|5 mm|235|5|
|2,5 mm|238,75|1,25|

Poloviční krok zmenší chybu na čtvrtinu. U hladkých funkcí to platí přibližně vždy a dá se to využít ke kontrole. Vypočítáme integrál s daným krokem a s polovičním krokem. Liší-li se výsledky málo, je krok dostatečně jemný. Stejně se u počítačových simulací ověřuje, zda je dost jemná síť.

```{admonition} Otázka
:class: tip
Lichoběžníkové pravidlo dalo pro vlhkostní profil méně, než je přesná hodnota. Je to náhoda? U jakého profilu by dalo více?
```

```{admonition} Odpověď
:class: dropdown
Náhoda to není. Profil je vypouklý nahoru, takže úsečky spojující body leží pod grafem a kousek plochy chybí. U profilu prohnutého dolů, například u průběhu teploty při chladnutí, leží úsečky nad grafem a výsledek je větší než přesná hodnota.
```

## Integrál funkce $f(ax+b)$

V minulé přednášce jsme použili vzorec $\int e^{ax}\,\mathrm dx=\frac 1ae^{ax}+C$. Je to zvláštní případ obecného pravidla. Zderivujeme-li složenou funkci $F(ax+b)$, kde $F'=f$, dostaneme podle řetězového pravidla
$$\bigl(F(ax+b)\bigr)'=f(ax+b)\cdot a.$$
Při integrování musíme činitel $a$ naopak vydělit.

```{prf:theorem} Integrál s lineární vnitřní složkou
:nonumber:
Je-li $F$ primitivní funkce k funkci $f$ a $a\neq 0$, platí
$$\int f(ax+b)\,\mathrm dx=\frac 1aF(ax+b)+C.$$
```

**Příklad.**
$$\begin{aligned}
\int (2x+1)^3\,\mathrm dx&=\frac 12\cdot\frac{(2x+1)^4}{4}+C=\frac{(2x+1)^4}{8}+C\\
\int e^{5-3x}\,\mathrm dx&=-\frac 13e^{5-3x}+C\\
\int\frac{1}{T-20}\,\mathrm dT&=\ln|T-20|+C\\
\int\frac{1}{20-T}\,\mathrm dT&=-\ln|20-T|+C
\end{aligned}$$
Poslední dva integrály se liší jen znaménkem, které snadno unikne. Budeme je potřebovat při výpočtu sušení a chladnutí.

Pravidlo funguje jen pro lineární vnitřní složku. Integrál $\int e^{-x^2}\,\mathrm dx$ takto vypočítat nelze. Vrátíme se k němu v části o integrálu jako funkci meze.

(pr-integraly2-prumerna-teplota-lepici-spary)=
**Příklad (průměrná teplota při ohřevu).** Lepicí spára se v lisu ohřívá podle vzorce $T(t)=80-60e^{-t/5}$, kde $t$ je v minutách a teplota ve stupních Celsia. Jaká je její průměrná teplota během prvních deseti minut?

**Řešení.** Vnitřní složka je $-\frac 15t$, integrál exponenciály tedy násobíme číslem $-5$.
$$\mu=\frac 1{10}\int_0^{10}\bigl(80-60e^{-t/5}\bigr)\,\mathrm dt=\frac 1{10}\left[80t+300e^{-t/5}\right]_0^{10}=\frac{800+300e^{-2}-300}{10}\approx 54\,^\circ\mathrm C$$
Na začátku měla spára $20\,^\circ\mathrm C$ a na konci přibližně $72\,^\circ\mathrm C$. Průměr krajních hodnot je $46\,^\circ\mathrm C$, skutečný průměr je vyšší, protože nejrychleji se spára ohřívá na začátku.

````{prf:algorithm} Integrace substituční metodou
:class: dropdown

**Integrace substituční metodou**

https://youtu.be/tdK-zog1cv0


Substituční metoda je metoda odvozená z derivace složené funkce
$$[u(v(x))]'=u'(v(x))v'(x),$$
což dává

$$u(v(x))=\int u'(v(x))v'(x)\,\mathrm dx.$$ (i.1)

Označme $u'(x)=f(x)$, tj. $u(x)=\int f(x)\,\mathrm dx$. Označíme-li
dále $v(x)=t$, platí $$u(v(x))=u(t)=\int f(t)\,\mathrm dt.$$ Přeznačme
ještě $v(x)$ na $\varphi(x)$. Potom má {eq}`i.1` po záměně levé a pravé
strany tvar uvedený v následující větě.

```{prf:theorem} Substituční metoda pro neurčitý integrál
:nonumber:
 Platí
 
$$\int f(\varphi (x))\varphi'(x)\,\mathrm dx=\int f(t)\,\mathrm
dt,$$ (i.2)

kde po výpočtu integrálu napravo dosazujeme $t=\varphi (x).$
```


Formálně výraz napravo ve {eq}`i.2` přejde ve výraz nalevo a naopak
dosazením rovností
$$\varphi(x)=t,\qquad \varphi'(x)\,\mathrm dx=\mathrm dt.$$ 
Toto je současně i návod, jak substituční metodu použít prakticky.

S použitím zápisu derivace pomocí diferenciálů máme

$$\int f(\varphi (x))\frac{\mathrm d\varphi}{\mathrm dx}\,\mathrm dx=\int
f(\varphi)\,\mathrm  d\varphi,$$
přičemž formálně odpadá nutnost použití proměnné $t$ a vztah ukazuje, že v tomto
případě je
možné chápat derivaci $\frac{\mathrm d\varphi}{\mathrm dx}$ jako podíl
diferenciálů, s touto derivací jako s podílem diferenciálů pracovat a zkrátit
člen $\mathrm dx$ klasickým krácením (resp. násobením) zlomků. 

**Příklad.** Substituce $x^2=t$ vede na vztah mezi diferenciály ve tvaru $2x\,\mathrm dx=\mathrm dt$. Odsud
$$\int x e^{x^2}\,\mathrm dx=\frac 12 \int e^t\,\mathrm dt=\frac 12e^t=\frac 12 e^{x^2}+c.$$

**Příklad.** Substituce $f(x)=t$ vede na vztah mezi diferenciály ve tvaru $f'(x)\,\mathrm dx=\mathrm dt$. Odsud
$$\int \frac {f'(x)}{f(x)}\,\mathrm dx=\int \frac 1t\,\mathrm dt=\ln |t|=\ln|f(x)|+c.$$
Například
\dm$$\int \frac{x}{x^2+1}\,\mathrm dx=\frac 12\int \frac{2x}{x^2+1}\,\mathrm dx= \frac 12\int \frac{(x^2+1)'}{x^2+1}\,\mathrm dx=\frac 12 \ln|x^2+1|+c.$$

**Příklad.** Substituce $ax+b=t$ vede na vztah mezi diferenciály ve
tvaru $a\,\mathrm dx=\mathrm dt$. Odsud je možné odvodit vzorec, který
již známe pro integrál funkce s lineární vnitřní složkou. Vskutku, platí
$$\int  f(ax+b)\,\mathrm dx= \int  \frac 1af(t)\,\mathrm dt= \frac 1a F(t)= \frac 1a F(ax+b)+C,$$ kde $F(x)=\int f(x)\,\mathrm dx.$

Vztah {eq}`i.2` je základní vztah pro substituci v neurčitém
integrálu. Používáme jej ve vhodných případech zprava doleva i zleva
doprava. U určitého integrálu se kromě integrované funkce mění i meze. Dobře je to vidět, když tutéž úlohu vyjádříme
v jiných jednotkách. Obecný
vzorec pro integrování určitého integrálu substituční metodou je v
následující větě.

```{prf:theorem} Substituční metoda pro určitý integrál
:nonumber:
 Platí $$\int_a^b f(\varphi (x))\varphi'(x)\,\mathrm dx=\int_{\varphi
  (a)}^{\varphi(b)} f(t)\,\mathrm dt.$$
```


Meze tedy podléhají stejné transformaci, jako integrovaná
proměnná. Pokud používáme substituci $t=\varphi(x)$, potom v dolní
mezi pro $x=a$ platí $t=\varphi(a).$ Podobná situace je i v mezi
horní.

````

## Integrál jako funkce meze

https://youtu.be/qUwPJkVBFOQ

Integrál může být součástí definice funkce. Tím se můžeme dostat mimo
množinu elementárních funkcí a značně tak rozšířit třídu funkcí, se
kterými umíme pracovat.

```{prf:theorem} Integrál jako funkce horní meze
:nonumber:
 Buď $f$ spojitá funkce na intervalu $I$ a $a\in I$. Funkce
$F(x)$ definovaná vztahem
$$
    F(x):=\int_a^x f(t)\,\mathrm dt
$$
  má na intervalu $I$ derivaci a platí $F'(x)=f(x)$, tj. $F(x)$ je primitivní funkcí k funkci $f(x)$. 
```


**Příklad.**  Pro funkci $f(x)=x^2$ platí $$\int_0^x t^2\,\mathrm dt=\left[\frac
    {t^3}{3}\right]_0^{x}=\frac{x^3}{3}$$ což je skutečně jedna
  z primitivních funkcí k funkci $x^2$, jak již víme z přednášky
  o neurčitém integrálu.

Věta o integrálu jako funkci horní meze dokonce udává tvar primitivní
funkce pro libovolnou spojitou funkci. Tím dostáváme okamžitě
následující tvrzení.

```{prf:corollary} Postačující podmínka existence primitivní funkce
:nonumber:

  Ke každé  spojité funkci existuje neurčitý integrál. 
```


Bohužel, ne vždy neurčitý integrál dokážeme efektivně najít. Zatímco
problém nalezení derivace funkce složené z funkcí, které umíme
derivovat, spočívá pouze ve správné aplikaci vzorců pro derivování,
problém nalézt neurčitý integrál i k funkci tak jednoduché, jako je
například $e^{-x^2}$ je neřešitelný ve třídě elementárních
funkcí. Totéž platí pro další "nevinně vyhlížející" funkce jako $\int
\sin (x^2)\,\mathrm dx$ nebo $\int \frac{\sin x}{x}\,\mathrm dx$. Věta
o integrálu jako funkci horní meze nabízí možnost zapsat primitivní
funkci vztahem $$\int e^{-x^2}\,\mathrm dx=c+\int_0^x
e^{-t^2}\,\mathrm dt.$$ Funkční hodnoty takové funkce můžeme určovat
například tak, že integrál aproximujeme numericky, například lichoběžníkovým pravidlem.

Následující ukázka demonstruje, že i s funkcí definovanou pomocí
integrálu je možné jistým způsobem pracovat, aniž bychom měli k
dispozici analytické vyjádření této funkce.

````{prf:algorithm} Ukázka funkce definované pomocí integrálu
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} slide-rule.jpg
Součin se na součet mění například u logaritmického pravítka.  Zdroj: pixabay.com
```

</div>

\fi

Uvažujme funkci definovanou vztahem 

$$f(x)=\int_1^x\frac 1t\,\mathrm dt.$$  (i-I)

Ukážeme si, že tento tvar umožňuje odvodit některé vlastnosti funkce $f$. Dokážeme například, že funkce $f$ mění násobení na sčítání, tj. že platí $$f(ab)=f(a)+f(b).$$
Podle definice je
$$f(ab)=\int_1^{ab}\frac 1t \,\mathrm dt.$$
Podle aditivity vzhledem k integračnímu oboru platí

$$f(ab)=\int_1^{a}\frac 1t \,\mathrm dt+\int_a^{ab}\frac 1t \,\mathrm dt =f(a)+\int_a^{ab}\frac 1t \,\mathrm dt.$$ (i-II)

Ve druhém integrálu bychom potřebovali dostat jedničku v dolní mezi,
abychom dostali integrál stejný jako v definici funkce $f$. Proto
zavedeme substituci $\frac ta=s$, $t=sa$, $\mathrm dt=a\mathrm ds$. S
použitím této substituce se {eq}`i-II` transformuje na
$$f(ab) =f(a)+\int_1^{b}\frac 1{sa} a\,\mathrm ds =f(a)+\int_1^{b}\frac 1{s} \,\mathrm ds =f(a)+f(b).$$

Pokud si všimneme, že integrál {eq}`i-I` v definici funkce $f$ je možné
vypočítat a že funkce $f$ je vlastně funkce $\ln x$, není vlastnost,
že funkce mění násobení na sčítání nijak překvapivá. Pro nás však bylo
důležité, že v důkaze jsme použili jenom definici funkce $f$ pomocí
integrálu a pravidla pro práci s integrály. Nemuseli jsme nijak
používat ani vlastnosti logaritmu, ani vlastnosti funkce k logaritmu
inverzní, což bývá základem středoškolského odvození tohoto
vzorce. Vidíme, že integrál je možné použít k definici funkce a s
touto funkcí je možné dále pracovat. Substituce $t^{\frac 1r}=s$,
$t=s^r$, $\mathrm dt=rs^{r-1}\,\mathrm ds$ například ukáže, že platí
$$f(a^r)=\int_1^{a^r}\frac 1t\,\mathrm dt= \int _1^a \frac
1{s^r}rs^{r-1}\,\mathrm ds= r\int _1^a\frac 1s\,\mathrm ds=rf(a).$$

````

## Práce proměnné síly

https://youtu.be/Z8wDZxap794

Působí-li konstantní síla $F$ po dráze $s$, vykoná práci $W=Fs$. Síla se ale během pohybu často mění. Dráhu proto rozdělíme na malé úseky $\Delta x$, na každém vykoná síla práci $F(x)\,\Delta x$ a příspěvky sečteme integrálem.

```{prf:remark} Práce konaná silou proměnné velikosti
:nonumber:
 Práce vykonaná silou $F(x)$ při přemístění tělesa z polohy $x=a$ do polohy $x=b$ je $$W=\int_a^b F(x)\,\mathrm dx.$$ Jako speciální případ dostáváme pro konstantní sílu $F$ středoškolský vzorec $$W=Fs,$$ kde $s=b-a$ je posunutí.
```

Práce je plocha pod grafem závislosti síly na dráze. Naměříme-li při zkoušce spoje sílu a posunutí, dostaneme lichoběžníkovým pravidlem energii, kterou spoj pohltil.

(pr-integraly2-pruzina-ve-vysuvu)=
**Příklad (pružina ve výsuvu).** Pružina má tuhost $k=2\,\mathrm N/\mathrm{mm}$. Jakou práci vykonáme, když ji stlačíme o $30\,\mathrm{mm}$? A jakou, je-li už z výroby předepnutá o $10\,\mathrm{mm}$ a stlačíme ji na celkových $30\,\mathrm{mm}$?

**Řešení.** Síla je přímo úměrná stlačení, $F=kx$. Pro nepředepnutou pružinu
$$W=\int_0^{30}2x\,\mathrm dx=\left[x^2\right]_0^{30}=900\,\mathrm N\,\mathrm{mm}=0{,}9\,\mathrm J,$$
pro předepnutou
$$W=\int_{10}^{30}2x\,\mathrm dx=\left[x^2\right]_{10}^{30}=900-100=800\,\mathrm N\,\mathrm{mm}=0{,}8\,\mathrm J.$$
Předepnutou pružinu stlačujeme jen o dvě třetiny dráhy, ale vykonáme osm devítin práce. Práce totiž roste s druhou mocninou stlačení a poslední milimetry jsou nejdražší.

Obecně je $W=\frac 12kx^2$. Stejná energie se v pružině uloží a při návratu se uvolní. Totéž platí pro každý pružně deformovaný výrobek, tedy i pro prohnutou polici nebo sedák židle.

(pr-integraly2-tazeni-parezu)=
````{prf:algorithm} Práce z měřené síly: tažení pařezu
:class: dropdown

**Příklad.** Zahradnická firma vytáhla pařez a malotraktorem jej
odtáhla o 20 metrů bokem. Vzhledem k nepravidelnému tvaru a tažení po
různých druzích povrchu po cestě se síla měnila. Pracovníkovi se
podařilo odhadnout sílu během pohybu. Závislost síly na dráze
zachycuje následující tabulka.


|$s$/m|0|5|10|15|20|
|-|-|-|-|-|-|
|$F$/kN|2.3|1.5|2.1|3.1|2.0|

Odhadneme celkovou vykonanou práci.
\dm$$W=5 \frac{2.3+1.5}2 +5 \frac{1.5+2.1}2 +5 \frac{2.1+3.1}2 +5 \frac{3.1+2.0}2=44.25 \,\mathrm{kN}\,\mathrm {m} = 44.25\,\mathrm{kJ}$$

````

(pr-integraly2-prace-pri-vytahovani-retezu)=
````{prf:algorithm} Práce při vytahování řetězu
:class: dropdown

**Příklad: práce při vytahování řetězu**

\iffalse

<div class='obtekat'>

```{figure} chain.jpg
Visící řetěz. Při vytahování na střechu se zmenšuje síla, kterou je nutno překonávat.  Zdroj: pixabay.com
```

</div>

\fi

Ze střechy budovy o výšce $50$ metrů visí řetěz dlouhý $30$
metrů. Jeden metr řetězu váží dva kilogramy. Vypočítáme práci
potřebnou pro povytažení řetězu o deset metrů a poté práci potřebnou
pro úplné vytažení řetězu.

Z fyziky víme, že na těleso o hmotnosti $m$ působí síla $F$ daná vztahem $$F=mg,$$ kde $g$
je tíhové zrychlení a že práce $W$ konaná silou $F$ po dráze $s$ je rovna
součinu $$W=Fs.$$

Pokud z budovy visí $h$ metrů řetězu o lineární hustotě
$\tau=2\,\mathrm{kg}/\mathrm m$, je nutné při vytahování řetězu zvedat těleso o hmotnosti $h\tau$, tj.
vyvinout sílu $$F=h\tau g.$$ Při vytahování řetězu se délka visící
části zkracuje a změna délky $\Delta h$ je záporná. Při povytažení
řetězu o délku $|\Delta h|=-\Delta h$ je nutné vykonat práci $$\Delta
W=F|\Delta h|=-h\tau g \Delta h.$$

Při povytažení o 10 metrů řetěz vytahujeme spojitě od $h_1=30$ po
$h_2=20$. Celková práce je
$$\begin{aligned}W&=\int_{h_1}^{h_2}-h\tau g\,\mathrm dh=\tau g\int_{h_2}^{h_1}h\,\mathrm dh =\tau g\left[\frac 12 h^2\right]_{h_2}^{h_1}\\& =\tau g\left[\frac 12 h_1^2 - \frac 12 h_2^2\right]=\frac 12 \tau g (h_1^2-h_2^2)
\\&=\frac 12 \tau g (h_1-h_2)(h_1+h_2).
\end{aligned}
$$
Pro $\tau =2\,\mathrm{kg}\,\mathrm m^{-1}$ a $g=9.81\,
\mathrm{m}\,\mathrm {s}^{-2}$ dostáváme $W=4905\,\mathrm
J.$ Formálně je tento výsledek stejný, jako bychom hmotnost dolních
$h_1-h_2$ metrů řetězu soustředili do středu tohoto úseku (tedy do
úrovně $\frac 12 (h_1+h_2)$ metrů pod střechu) a poté tento hmotný bod
přemístili konstantní silou po dráze $\frac 12 (h_1+h_2)$ na střechu.

Práci pro vytažení celého řetězu dostaneme volbou $h_2=0$. Tedy
$$W=\frac 12 \tau g h_1^2$$ a numericky $W=8829\,\mathrm J.$ Protože vytáhnout první třetinu je nejtěžší, očekáváme, že práce potřebná pro vytažení celého řetězu bude menší než trojnásobek práce nutné pro povytažení o třetinu. Toto se přirozeně potvrzuje porovnáním numerických hodnot.

[Online výpočet.](https://sagecell.sagemath.org/?z=eJwrSyzSUC9JLFVIV8hQyDBUyDBS1-TlKs7IL9fIzCtJTS9KLElV0NDN0AKq0UrX0cjQyTDUyTDS1CROlUaGka0BsWqBArZGOum2lnoWQBFDW2MDoLitEYX6wdoBxXNBdg==&lang=sage)

````

````{prf:algorithm} Práce při vytahování řetězu pomocí potenciální energie
:class: dropdown

**Příklad: práce při vytahování řetězu určená pomocí potenciální energie**

\iffalse

<div class='obtekat'>

```{figure} zdymadlo.jpg
Lodní výtah Falkirk Wheel. Zdroj: Wikipedie.
```

</div>

\fi

Vypočítáme příklad s prací při vytahování řetězu tak, že určíme změnu potenciální energie
řetězu. Práci $W$ vykonanou při vyzvednutí tělesa o hmotnosti $m$ o výšku
$h$ vypočteme jako změnu potenciální energie v tíhovém poli Země,
tj. $$W=mgh.$$ Komplikace v tomto případě je, že každou část řetězu
vytahujeme z jiné hloubky. Část řetězu délky $\Delta h$ váží
$m=\tau\Delta h$ kilogramů a při vytažení z hloubky $h$ na úroveň
střechy je změna potenciální energie (a vykonaná práce) $$\Delta
W=mgh=\tau\Delta h g h.$$ Součet těchto příspěvků pro dolní třetinu řetězu, od
$h_2=20\,\mathrm m$ po $h_1=30\,\mathrm m$ je $$W=\int_{h_2}^{h_1}\tau
g h\,\mathrm dh=\tau g\int_{h_2}^{h_1} h\,\mathrm dh.$$
Tím výpočet přechází ve stejný integrál jako v předchozím přístupu a
výsledky jsou tedy stejné. Práci pro celý řetěz získáme opět volbou
$h_2=0.$

Že práce vykonaná při vytažení celého řetězu je stejná jako změna
potenciální energie celého řetězu je zřejmé. Za zmínku ještě stojí
úvaha, proč je povytažení řetězu o 10 metrů ekvivalentní změně
potenciální energie dolních 10 metrů při vytažení této části řetězu na
střechu. Stačí uvážit, že bychom řetěz přetočili vzhůru nohama,
povytáhli o 10 metrů, rozpojili a visící část znovu otočili vzhůru
nohama. Otočení vzhůru nohama není spojeno s konáním práce, stejně tak
rozpojení a případné opětovné napojení. Práce se tedy koná jenom tak,
že řetěz vytahujeme o 10 metrů. Výsledek však je stejný, jako
kdybychom řetěz nepřetáčeli, jenom odpojili dolních 10 metrů a tuto
část zvedli nahoru.


Ještě možná stojí za rozvážení fakt, že při otočení řetězu okolo
středu se nekoná práce. Tato skutečnost se dá opět dokázat myšlenkovým
rozdělením řetězu na kousky a sečtením práce nutné pro přemístění
těchto kousků. Ta bude kladná pro kousky pod těžištěm, záporná pro
kousky nad těžištěm a výsledný součet bude nulový. Na podobném
principu pracuje lodní výtah Falkirk Wheel. Práce potřebná pro otočení
výtahu a vytažení lodě nahoru (nebo spuštění dolů nebo obojí současně)
je překvapivě malá -- jedna loď potenciální energii získává, druhá loď
stejně velkou potenciální energii ztrácí (pokud není loď, použije se
místo lodi voda) a stačí jenom vykompenzovat třecí síly v
mechanismu. V minulosti zde byla soustava 11 zdymadel a lodě touto
soustavou proplouvaly celý den.

````

(pr-integraly2-prace-pri-cerpani-vody)=
````{prf:algorithm} Práce při čerpání vody
:class: dropdown

**Příklad: práce při čerpání vody**

\iffalse

<div class='obtekat'>

```{figure} mojzisuv_most_pod_vodou.jpg
Mojžíšův most je z obou stran chráněný přehradou umožňující regulaci  výšky vody v okolí mostu, vzhledem k charakteru krajiny v Holandsku  však není překvapení, že může být i zatopený. Zdroj:  http://veryhungryexplorer.com/the-day-i-nearly-walked-on-water/
```

</div>

\fi

Pokud potřebujeme vyčerpat vodu z rezervoáru, nádrže, rybníka nebo
jezera, musíme ji dopravit za stěnu (za hráz, dostat na břeh,
...). Představme si, že po opadnutí vody v okolí Mojžíšova mostu, se
kterým jsme se seznámili v minulé přednášce, zůstane uvnitř voda. Tu
je potřeba vyčerpat. Tím se most proměnil v nádrž o hloubce
$H$. Povrch hladiny ve chvíli, kdy je voda $x$ jednotek délky pod
okrajem mostu označme $S$. (Pro nádrž ve tvaru kvádru by $S$ bylo
konstantní a rovno obsahu dna.)

1. Pro vyzvednutí tělesa o hmotnosti $m$ o výšku $h$ musíme vykonat
   práci $W=mgh,$ abychom vykompenzovali nárůst potenciální energie.
2. Vodu v nádrži rozdělíme na vodorovné vrstvy o výšce $\Delta
   x$. Hmotnost vrstvy o výšce $\Delta x$ v hloubce $x$ pod okrajem
   nádrže bude $\Delta m=S\Delta x\rho$ a abychom vodu dostali přes
   okraj, musíme vykonat práci $$\Delta W=\Delta m gx=S\Delta x\rho
   gx.$$
3. Celková práce na vyčerpání vody se vypočte jako součet jednotlivých
   příspěvků. Spojitě se měnící veličinu sčítáme integrálem, což vede
   na vztah $$W=\int_0^H S\rho gx \,\mathrm dx=\rho g\int_0^H Sx
   \,\mathrm dx.$$
4. Pro nádrže ve tvaru kvádru by veličina $S$ byla konstantní a
   integrál by vycházel \dm$$W=S\rho g\int_0^H x\,\mathrm dx=S\rho g\left[\frac 12 x^2\right]_0^H=S\rho g\frac 12 H^2=(SH\rho)g\frac 12 H.$$ Výraz $SH\rho$ je celková hmotnost. Práce je tedy stejná, jako
   kdybychom těleso o stejné hmotnosti jako je hmotnost vodní masy
   zvedli z poloviční hloubky pod hladinou na úroveň hladiny. Je to
   stejná práce, jakou bychom vykonali, kdyby všechna voda byla
   stlačena v těžišti a my bychom tuto vodu zvedli na úroveň okraje
   nádrže.

````

## Shrnutí, hlavní myšlenky

* Střední hodnota je integrál dělený délkou intervalu. Slouží jako náhrada aritmetického průměru v situacích, kdy počítáme průměr z nekonečně mnoha veličin a vzorec pro klasický aritmetický průměr selhává. Je to konstanta, která má stejný celkový účinek jako proměnná veličina.
* Určitý integrál se dá numericky aproximovat. Hodí se to, když neznáme primitivní funkci nebo máme jen naměřené hodnoty. Integrál z naměřených dat odhadneme lichoběžníkovým pravidlem. Vnitřní hodnoty mají dvojnásobnou váhu než krajní.
* Poloviční krok zmenší chybu lichoběžníkového pravidla zhruba na čtvrtinu.
* Při integrování funkce $f(ax+b)$ dělíme číslem $a$.
* Integrál je také nástrojem, který nás dokáže vymanit ze světa elementárních funkcí a můžeme pomocí tohoto integrálu definovat funkce, které nejsou elementární. Základním prostředkem je integrál jako funkce horní meze. Toto se využívá například ve statistice. Vedlejším produktem je věta zaručující existenci primitivní funkce pro libovolnou spojitou funkci.
* Práce proměnné síly je integrál síly podle dráhy, tedy plocha pod grafem.

**Ke zkoušce** si odneste definici střední hodnoty a její výpočet, její jednotku a zjednodušení pro lineární funkci, průměrnou rychlost změny za daný čas a myšlenku i použití lichoběžníkového pravidla. Pravidlo pro $f(ax+b)$ potřebujete při integrování exponenciál a později u diferenciálních rovnic.

(pisemky-integraly2)=
### Otázky z písemek

1. Voda se z nádrže odpařuje rychlostí $r(t)=3-0{,}5t$ litrů za den, kde $t$ je čas ve dnech. Napište definici střední hodnoty funkce na intervalu a určete průměrnou rychlost odpařování za první čtyři dny.
1. Z nařízlé borovice vytéká pryskyřice rychlostí $r(t)=4e^{-2t}$, kde $t$ je čas v hodinách a rychlost je v gramech za hodinu. Kolik pryskyřice vyteče za první dvě hodiny?
1. V praxi bychom rychlost vytékání z předchozí otázky neznali ve tvaru vzorce, ale jenom z měření prováděných například každých 15 minut. Jak bychom potom množství pryskyřice vyteklé za první dvě hodiny určili? Napište název metody, která se používá pro odhad integrálu pomocí funkčních hodnot, a hlavní myšlenku této metody nebo vzorec.
1. Určete střední hodnotu funkce $y=x^2-1$ na intervalu $[0,2]$.
1. Napište definici integrální střední hodnoty funkce $y=f(x)$ na intervalu $[a,b]$. Specifikujte dále, jak se obecný vzorec zjednoduší při určování střední hodnoty lineární funkce a jakou má střední hodnota funkce $f$ jednotku.
1. Veličina $r(t)$ udává rychlost, s jakou vytéká olej z děravé nádrže (v litrech za hodinu). Co vyjadřuje určitý integrál $\displaystyle\frac 13\int_2^5 r(t)\,\mathrm dt$?
1. Napište definici střední hodnoty a rozmyslete, zda existuje nenulová funkce, která má střední hodnotu na nějakém intervalu nulovou. Odpověď zdůvodněte. (Nulová funkce je funkce $y(x)=0$.)
1. Zformulujte větu o určitém integrálu jako funkci horní meze a vysvětlete, k čemu je užitečná.

```{admonition} Odpovědi
:class: dropdown
1. Střední hodnota funkce $f$ na intervalu $[a,b]$ je $\mu=\frac 1{b-a}\int_a^bf(x)\,\mathrm dx$. Zde je $\frac 14\int_0^4(3-0{,}5t)\,\mathrm dt=\frac 14\left[3t-0{,}25t^2\right]_0^4=\frac 84=2$ litry za den. Funkce je lineární, stačí tedy i průměr krajních hodnot, $\frac{3+1}2=2$.
1. $\int_0^2 4e^{-2t}\,\mathrm dt=\left[-2e^{-2t}\right]_0^2=2-2e^{-4}\approx 1{,}96\,\mathrm g$.
1. Lichoběžníkovým pravidlem. Dvě hodiny rozdělíme na osm úseků po $h=0{,}25$ hodiny a na každém nahradíme rychlost lineární funkcí, tj. počítáme s průměrem krajních hodnot. Množství je přibližně $\frac{0{,}25}2\bigl(r_0+2r_1+2r_2+\cdots+2r_7+r_8\bigr)$.
1. $\displaystyle\frac 12\int_0^2(x^2-1)\,\mathrm dx=\frac 12\left[\frac{x^3}3-x\right]_0^2=\frac 12\left(\frac 83-2\right)=\frac 13$.
1. $\mu=\frac 1{b-a}\int_a^bf(x)\,\mathrm dx$. Pro lineární funkci je to průměr hodnot na začátku a na konci intervalu, $\mu=\frac{f(a)+f(b)}2$. Jednotka je stejná jako jednotka funkce $f$.
1. Průměrnou rychlost vytékání oleje (v litrech za hodinu) mezi druhou a pátou hodinou. Samotný integrál je objem oleje, který v této době vytekl, a dělíme ho délkou intervalu, což jsou tři hodiny.
1. Ano, například $y=x$ na intervalu $[-1,1]$. Definice je $\mu=\frac 1{b-a}\int_a^bf(x)\,\mathrm dx$ a příspěvky z části, kde je funkce kladná, se vyruší s příspěvky z části, kde je záporná.
1. Je-li $f$ spojitá na intervalu $I$ a $a\in I$, má funkce $F(x)=\int_a^xf(t)\,\mathrm dt$ na $I$ derivaci $F'(x)=f(x)$, je to tedy primitivní funkce k $f$. Věta zaručuje, že každá spojitá funkce má primitivní funkci, a umožňuje tuto funkci zapsat a numericky vyčíslit i tehdy, když ji neumíme vyjádřit pomocí elementárních funkcí, například pro $e^{-x^2}$.
```

### Kontrolní otázky

1. Proč se střední hodnota vlhkosti liší od prostého průměru naměřených hodnot?
1. Co se stane s chybou lichoběžníkového pravidla, budeme-li měřit dvakrát hustěji?
1. Vypočtěte $\int e^{-0{,}2t}\,\mathrm dt$ a $\int\frac{1}{2x+3}\,\mathrm dx$.
1. Co fyzikálně znamená plocha pod grafem závislosti síly na prodloužení? Kolikrát více práce potřebujeme na dvojnásobné stlačení pružiny?

```{admonition} Odpovědi
:class: dropdown
1. Krajní hodnota zastupuje jen polovinu úseku mezi měřenými body, vnitřní hodnota polovinu na obou stranách. Prostý průměr dává všem hodnotám stejnou váhu, a okraje proto přeceňuje.
1. U hladké funkce klesne přibližně na čtvrtinu.
1. $-5e^{-0{,}2t}+C$ a $\frac 12\ln|2x+3|+C$.
1. Je to vykonaná práce, tedy energie dodaná tělesu. U pružiny je $W=\frac 12kx^2$, na dvojnásobné stlačení proto potřebujeme čtyřikrát více práce.
```
