# Derivace jako rychlost změny

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Dílec vyjmeme z horkého lisu a necháme chladnout. Jak rychle chladne po pěti minutách? A když nohu stolu zatížíme, kde přesně je její materiál namáhán nejvíc?

Na obě otázky odpovídá tentýž nástroj, *derivace*. Po této přednášce budete umět

* přečíst derivaci jako rychlost změny v čase i v prostoru, včetně jednotky a znaménka,
* vypočítat derivaci běžné funkce pomocí vzorců,
* zapsat rovnicí větu, ve které se mluví o rychlosti.
```

https://youtu.be/yMcaw_J6MKE

## Funkce a úměrnost

Funkce je pravidlo, které každé přípustné vstupní hodnotě $x$ přiřadí jedinou výstupní hodnotu $y=f(x)$. Vstupem může být čas a výstupem teplota dílce, nebo je vstupem zatížení police a výstupem její průhyb. Funkci můžeme zadat vzorcem, grafem i tabulkou naměřených hodnot.

Nejjednodušší a v technice nejčastější závislostí je úměrnost.

```{prf:definition} Přímá a nepřímá úměrnost
:nonumber:
Veličina $y$ je *přímo úměrná* veličině $x$, jestliže existuje konstanta $k$ taková, že platí $$y=kx.$$
Veličina $y$ je *nepřímo úměrná* veličině $x$, jestliže existuje konstanta $k$ taková, že platí $$y=\frac kx.$$
```

Píšeme také $y\sim x$, respektive $y\sim\frac 1x$. Úměrná může být veličina i mocnině jiné veličiny. Například hmotnost krychle ze stejného materiálu je úměrná třetí mocnině její hrany.

**Příklad.** Prodloužení pružiny je přímo úměrné síle, $\Delta \ell=\frac 1k F$. Čas potřebný k projetí desky pilou je nepřímo úměrný rychlosti posuvu, $t=\frac Lv$.

U přímé úměrnosti znamená změna vstupu o jednotku vždy stejnou změnu výstupu. Pro obecnou funkci to neplatí, a právě proto potřebujeme derivaci.

## Od průměrné rychlosti k okamžité

https://youtu.be/e4bnDYi5nkc

Horký dílec měl na začátku teplotu $80\,^\circ\mathrm C$ a po pěti minutách $50\,^\circ\mathrm C$. Průměrně tedy chladl rychlostí
$$\frac{50-80}{5}=-6\,^\circ\mathrm C/\mathrm{min}.$$
Záporné znaménko říká, že teplota klesá. Každý ale ví, že na začátku chladne dílec rychleji a později pomaleji. Průměr tuto informaci nenese.

Průměrná rychlost, s jakou se mění funkce $f$ na intervalu $[x,x+h]$, je
$$\frac{f(x+h)-f(x)}h.$$
Čím kratší interval zvolíme, tím lépe průměrná rychlost vystihuje, co se děje přímo v bodě $x$. Úplně nulový interval vzít nemůžeme, dělili bychom nulou. Můžeme ale sledovat, k jaké hodnotě se podíl blíží, když se $h$ blíží k nule. Této hodnotě říkáme *limita* a píšeme $\displaystyle\lim_{h\to 0}$.

**Příklad.** Pro $f(x)=x^2$ je průměrná rychlost na intervalu $[x,x+h]$ rovna
$$\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h.$$
Pro $h$ blížící se k nule se výraz blíží k hodnotě $2x$.

manimp:derivace|Okamžitou rychlost můžeme určit jako průměrnou rychlost na velmi malém intervalu. V matematice dokážeme jít až na nekonečně malý interval.

````{prf:algorithm} Spojitost a limita přesněji
:class: dropdown

manimp:Spojitost|Díky limitě a spojitosti se naučíme dělit nulou a budeme moci počítat okamžitou rychlost pomocí rychlosti průměrné.

Definice spojitosti zavádí jakousi třídu funkcí, které jsou v jistém smyslu pěkné a můžeme pro ně použít postupy, které pro obecné funkce nefungují. Jsou zde funkce, jejichž funkční hodnoty se mění plynule a nemůžou se změnit skokově. Malá změna ve vstupních datech vyvolá malou změnu ve funkčních hodnotách.  

Buď $f\colon \mathbb R\to\mathbb R$ funkce jedné proměnné.

```{prf:definition} Okolí
:nonumber:
 *Okolím* bodu $x_0$ rozumíme libovolný otevřený interval obsahující bod $x_0$.
```


```{prf:definition} Spojitost
:nonumber:
 Řekneme, že funkce $f$ je *spojitá v bodě* $x_0$ jestliže je v tomto bodě definovaná a pro libovolnou předem zadanou toleranci (i extrémně malou) existuje okolí bodu $x_0$ takové, že všechny body z okolí bodu $x_0$ mají funkční hodnotu v rámci uvažované tolerance nerozlišitelnou od $f(x_0)$. Řekneme, že funkce $f$ je *spojitá* na otevřeném intervalu, je-li spojitá v každém jeho bodě.
```


Definice spojitosti sice není zcela názorná, ale následující definice a věta velmi pomůže. Zhruba řečeno vysvětlují, proč si v naprosté většině prakticky využitelných případů můžeme spojitost ověřit jenom tím, že zjistíme, zda je funkce definována. 

```{prf:definition} Elementární funkce
:nonumber:
 Všechny mnohočleny, goniometrické, cyklometrické,   exponenciální a logaritmické funkce a obecná mocnina se nazývají  *základní elementární funkce*. Všechny funkce, které ze základních  elementárních funkcí získáme konečným počtem operací sčítání,  odečítání, násobení, dělení a skládání těchto funkcí navzájem se  nazývají *elementární funkce*.
```


```{prf:theorem} Spojitost elementárních funkcí
:nonumber:
 Všechny elementární funkce jsou spojité v každém vnitřním bodě svého definičního oboru.
```


Podobně jako spojitost funkce jedné proměnné je definována spojitost funkcí více proměnných. Zůstane dokonce v platnosti předchozí věta. V naprosté většině základních praktických aplikací vystačíme s popisem pomocí elementárních funkcí a proto jsou funkce, se kterými pracujeme, zpravidla automaticky spojité. Opatrnost je nutná pouze tam, kde bychom se od elementárních funkcí odchýlili, například při použití nekonečných řad.

```{prf:remark} Body nespojitosti
Body, v jejichž okolí je funkce ohraničená, ale je zde porušena spojitost, jsou například následující.
 
**skok**
: Na jeho odhalení stačí zvolit toleranci v definici spojitosti menší, než je výška skoku. Například $f(x)=\frac{|x|+x}{2x}$ je jednotkový skok v nule.

**odstranitelná nespojitost**
: Tato nespojitost nás zajímá nejvíce. Je to nespojitost, která zmizí pokud vhodně dodefinujeme funkční hodnotu v bodě nespojitosti. Například funkce $$f(x)= \begin{cases}   \frac {\sin x}{x}& x\neq 0\\   1& x=0 \end{cases} $$ je spojitá funkce. Vznikla doplněním jedné funkční hodnoty do definice funkce $\frac{\sin x}x$, která má odstranitelnou nespojitost v bodě $x=0$.

 [Grafy (Python).](https://sagecell.sagemath.org/?z=eJxVyjsKwzAMgOHd4Dt4lNPECYWMPYxTChH4ISqHKrevTLoUDRL6fsxU382VI9PpIrtC1uD1y7FRqi3hFujsV3dKzRpxDw1DwsIUny-Y1lFnWbw16qG3ICPITaO4MYj3M9wHXX-BKmNRneUHvNcP-C-HCS-5&lang=python&interacts=eJyLjgUAARUAuQ==)
```

**Limita**

Definici limity opřeme o pojem spojitosti. V podstatě pod limitu skryjeme buď funkční hodnotu spojité funkce (pokud existuje), nebo hodnotu, která danou funkci učiní spojitou. Můžeme tedy limitu považovat za  "nejlepší rozumnou náhradu" funkční hodnoty v tom smyslu, že po předefinování jedné funkční hodnoty se funkce stane spojitou, tj. relativně pěknou. 

```{prf:definition} Limita
:nonumber:
 Nechť $f$ je funkce definovaná v okolí bodu $x_0$, s případnou výjimkou bodu $x_0$. Řekneme, že funkce $f$ má v bodě $x_0$ *limitu* rovnu číslu $L$, jestliže funkce $g(x)$ definovaná vztahem $$g(x)= \begin{cases}   L& x=x_0\\ f(x)& \text {jinak,}\end{cases}$$ je spojitá v bodě $x_0$. Píšeme $$\lim_{x\to x_0}f(x)=L.$$
```


Velmi stručně řečeno: pokud se nedá nějaké číslo do funkce dosadit přímo, mohlo by to jít pomocí limity. Například funkce $$\frac{\sin x}{x}$$ není definována v nule. V okolí nuly se však chová v jistém smyslu pěkně: má funkční hodnoty prakticky nerozlišitelné od jedničky, viz graf v odstavci věnovaném spojitosti. Proto platí $$\lim_{x\to 0}\frac{\sin x}{x}=1.$$

````

## Derivace

https://youtu.be/Xh1opdJZy4k

```{prf:definition} Derivace
:nonumber:
*Derivací* funkce $f$ v bodě $x$ rozumíme limitu $$\frac{\mathrm df}{\mathrm dx}:=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}.$$
```

Derivaci značíme $\frac{\mathrm df}{\mathrm dx}$ (Leibnizova notace) nebo $f'(x)$ (Lagrangeova notace). Hodnotu v konkrétním bodě $x_0$ zapisujeme $f'(x_0)$ nebo $\frac{\mathrm df(x_0)}{\mathrm dx}$.

|Část definice|Slovní interpretace|
|:---|:---|
|$f(x+h)-f(x)$|změna funkce na intervalu $[x,x+h]$|
|$\displaystyle\frac{f(x+h)-f(x)}{h}$|průměrná rychlost změny, tedy změna přepočtená na jednotku $x$|
|$\displaystyle\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}$|okamžitá rychlost změny v bodě $x$, derivace|

Derivace udává, o kolik by se veličina změnila při změně vstupu o jednotku, kdyby se dál měnila stejně rychle. Je to stejné jako s tachometrem v autě. Ukazuje $90\,\mathrm{km}/\mathrm h$, i když pojedeme třeba jen deset minut.

```{prf:remark} Jednotka derivace
:nonumber:
Jednotka derivace $\frac{\mathrm df}{\mathrm dx}$ je stejná jako jednotka podílu $\frac fx$. Derivace teploty podle času má například jednotku $^\circ\mathrm C/\mathrm{min}$, derivace teploty podle polohy $^\circ\mathrm C/\mathrm{m}$.
```

<div class='obtekat'>

```{figure} derivace.png
Souvislost mezi chováním funkce a derivací této funkce
```

</div>

Funkce je *rostoucí*, jestliže s rostoucím $x$ roste i $f(x)$, a *klesající*, jestliže s rostoucím $x$ hodnota $f(x)$ klesá. Rozhoduje o tom znaménko derivace.

```{prf:theorem} Znaménko derivace a monotonie
:nonumber:
* Má-li funkce $f$ kladnou derivaci na intervalu $I$, je na tomto intervalu rostoucí.
* Má-li funkce $f$ zápornou derivaci na intervalu $I$, je na tomto intervalu klesající.
```

|Derivace funkce|Chování funkce|
|:---|:---|
|nulová na celém intervalu|Funkce je konstantní.|
|kladná|Funkce roste.|
|záporná|Funkce klesá.|
|blízká k nule|Funkce se mění pomalu.|
|v absolutní hodnotě velká|Funkce se mění rychle, malá změna vstupu má velký vliv.|
|konstantní|Funkce je lineární, mění se pořád stejně rychle.|

````{prf:algorithm} Monotonie a práce s nerovnicemi
:class: dropdown

V následující definici jsou nejdůležitější pojmy
rostoucí a  klesající funkce. Názorně
řečeno, jsou to funkce které zachovávají (rostoucí) nebo obracejí
(klesající) směr nerovnosti při aplikaci funkce na obě strany
nerovnice.

```{prf:definition} Monotonie funkce
:nonumber:
Nechť $f$ je funkce a $M\subseteq \mathrm{Dom}(f)$ podmnožina definičního oboru   funkce $f$.

* Řekneme, že funkce $f$ je na množině $M$ *rostoucí*
 jestliže pro každé $x_1, x_2\in M$ s vlastností $x_1<x_2$, platí
 $f(x_1)<f(x_2)$.
 * Řekneme, že funkce $f$ je na množině $M$ *klesající*
 jestliže pro každé $x_1, x_2\in M$ s vlastností $x_1<x_2$, platí
 $f(x_1)>f(x_2)$.
 * Řekneme, že funkce $f$ je na množině $M$ *(ryze) monotonní*
 je-li buď rostoucí, nebo klesající na $M$.

Nespecifikujeme-li množinu $M$, máme na mysli, že uvedená vlastnost platí na celém definičním oboru funkce $f$.
```

```{prf:remark} Monotonie z hlediska řešitelnosti nerovnic
:nonumber:
Je-li funkce $f$ rostoucí nebo klesající, je i prostá a nerovnice uvedené v předchozí definici jsou dokonce ekvivalentní. Můžeme tedy na obě strany nerovnice aplikovat tutéž rostoucí funkci, nebo rostoucí funkci z obou stran nerovnice vynechat.

* Je-li $f$ rostoucí, platí $$x_1\leq x_2 \iff f(x_1)\leq f(x_2).$$
* Je-li $f$ klesající, platí $$x_1\leq x_2 \iff f(x_1)\geq f(x_2).$$
* Stejné vztahy platí i pro ostré nerovnosti.
```

Tyto poučky použijeme vždy, když rozvažujeme, zda můžeme k oběma
stranám nerovnice přičíst stejné číslo (můžeme), zda můžeme obě strany
nerovnice vynásobit stejným nenulovým číslem (můžeme, ale pokud
násobíme záporným číslem, obrací se směr nerovnosti), zda můžeme obě
strany nerovnice logaritmovat logaritmem o stejném základě (můžeme,
ale v případě logaritmu a základě menším než $1$ se obrací směr
nerovnosti), umocnit (nemůžeme, leda bychom měli dodatečnou informaci
například o tom, že obě strany nerovnice jsou kladné nebo obě strany
nerovnice jsou záporné) apod. Takových situací je mnoho a protože není
v lidských silách si všechny pamatovat, stačí je mít spojeny s
definicí rostoucí a klesající funkce.

**Příklad (užitečnost monotonie při práci s nerovnicemi).** Funkce $\ln x$ a $\sqrt x$ jsou rostoucí a proto z nerovnic $$\ln x>\ln 6$$ a $$\sqrt x>\sqrt 6$$ plyne $$x>6.$$ Zejména v druhém případě je nutné si uvědomit, že používáme definici rostoucí funkce a skutečnost, že nezápornost obou stran nerovnice zajišťuje, že pracujeme na intervalu kladných hodnot $x$, kde je druhá mocnina rostoucí funkce. Nestačí říct, že umocňujeme obě strany nerovnice, jak by někdo mohl tento krok dezinterpretovat. Umocněním obou stran nerovnice se obecně může změnit obor pravdivosti, proto tato operace u nerovnic není povolena. Na celém svém definičním oboru totiž druhá mocnina rostoucí není. 

**Příklad (nerovnice obsahující nemonotonní funkce).** Funkce $\frac 1x$ a $y=x^2$ nejsou ani rostoucí ani klesající a proto z žádné z nerovností
$$\frac 1x \leq \frac 15$$
a
$$x^2 \leq 5^2$$
neplyne ani $x\leq 5$ ani $x\geq 5$. Tento příklad ukazuje, že nerovnice obsahující nemonotonní funkce jsou v obecném případě složitější, protože nemůžeme využít speciálních vlastností monotonních funkcí. Někdy však není nutné pracovat na celém definičním oboru, ale je možno definiční obor zúžit na množinu, kde funkce již monotonní je. Například funkce $\sqrt x$ nabývá nezáporných hodnot a funkce $\frac 1x$ je klesající na $(0,\infty)$. Proto z nerovnosti 
$$\frac 1{\sqrt x} \leq \frac 15$$
plyne 
$$\sqrt x\geq 5=\sqrt {25}.$$ 
Druhá mocnina je na intervalu $(5,\infty)$ rostoucí a proto odsud plyne dále $$x\geq 25.$$

````

## Výpočet derivace

https://youtu.be/-k_roagRII0

Podle definice derivujeme jen výjimečně. V praxi používáme vzorce pro základní funkce a pravidla pro početní operace.

|Funkce|Derivace| |Funkce|Derivace|
|:---|:---|:---|:---|:---|
|$c$ (konstanta)|$0$| |$\ln x$|$\displaystyle\frac 1x$|
|$x^n$|$nx^{n-1}$| |$\sin x$|$\cos x$|
|$e^x$|$e^x$| |$\cos x$|$-\sin x$|

|Pravidlo|Vzorec|
|:---|:---|
|násobek konstantou|$(cf)'=cf'$|
|součet a rozdíl|$(f\pm g)'=f'\pm g'$|
|součin|$(fg)'=f'g+fg'$|
|podíl|$\displaystyle\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}$|
|složená funkce (řetězové pravidlo)|$\bigl(f(g(x))\bigr)'=f'(g(x))\,g'(x)$|

Vzorec pro $x^n$ platí i pro záporné a necelé exponenty. Proto se vyplatí odmocniny a zlomky nejprve přepsat na mocniny.

**Příklad (mocniny).**
$$\begin{aligned}
(3x^2-5x+2)'&=3\cdot 2x-5\cdot 1+0=6x-5\\
\left(\frac{4}{x^3}\right)'&=(4x^{-3})'=4\cdot(-3)x^{-4}=-\frac{12}{x^4}\\
(\sqrt x)'&=\left(x^{1/2}\right)'=\frac 12x^{-1/2}=\frac{1}{2\sqrt x}
\end{aligned}$$

**Příklad (součin).**
$$(x^2e^x)'=(x^2)'e^x+x^2(e^x)'=2xe^x+x^2e^x=x(2+x)e^x$$

**Příklad (složená funkce).** Ve funkci $(5x+1)^3$ je vnější složkou třetí mocnina a vnitřní složkou $5x+1$. Derivujeme vnější složku, vnitřní v ní necháme beze změny a výsledek vynásobíme derivací vnitřní složky.
$$\bigl((5x+1)^3\bigr)'=3(5x+1)^2\cdot 5=15(5x+1)^2$$
Stejně postupujeme u exponenciály, která se v modelech vyskytuje velmi často. Je-li $k$ konstanta, platí
$$\left(e^{-kt}\right)'=e^{-kt}\cdot(-k)=-ke^{-kt}.$$

Složitější funkce můžeme derivovat na počítači, například pomocí [WolframAlpha](https://www.wolframalpha.com/input?i=find+derivative+of+x%5E4%2B4x%5E3-4x%5E2-24x) nebo [knihovny Sympy](https://gist.github.com/robert-marik/cf41fe54729faf7c36c82bfbc3adfe67) v Pythonu. Co výsledek znamená, však počítač neřekne.

## Jak rychle? Změna v čase

https://youtu.be/ysSFnm8Yrdo

Derivace podle času je okamžitá rychlost, s jakou se veličina mění. V textech se skrývá za obraty *rychlost růstu*, *rychlost změny*, *nárůst za jednotku času* nebo *časová změna*. Mluví-li text o *rychlosti poklesu*, použijeme derivaci se záporným znaménkem.

### Zákon ochlazování

Z fyziky je známo, že rychlost, s jakou klesá teplota $T$ horkého tělesa, je úměrná rozdílu mezi teplotou tělesa a teplotou okolí $T_0$ (Newtonův zákon ochlazování). Větu přeložíme do matematiky po částech.

|Slovní popis|Matematický zápis|
|:---|:---|
|rychlost, s jakou klesá teplota|$\displaystyle-\frac{\mathrm dT}{\mathrm dt}$|
|je úměrná|$=k\cdot{}$|
|rozdílu teplot|$(T-T_0)$|

Dostáváme rovnici
$$\frac{\mathrm dT}{\mathrm dt}=-k(T-T_0).$$
Konstanta $k$ má jednotku $\mathrm{min}^{-1}$, aby jednotky na obou stranách souhlasily. Pro těleso, které chladne rychleji, je $k$ větší.

Neznámou v této rovnici je celá funkce $T(t)$. Takovým rovnicím se říká diferenciální a řešit je budeme v samostatné přednášce. Už teď ale umíme ověřit, jestli daná funkce rovnici splňuje.

**Příklad (chladnutí dílce).** Dílec s teplotou $80\,^\circ\mathrm C$ chladne v dílně s teplotou $20\,^\circ\mathrm C$. Po pěti minutách má $50\,^\circ\mathrm C$. Teplotu popisuje funkce
$$T(t)=20+60e^{-kt}.$$
Určete konstantu $k$, ukažte, že funkce splňuje zákon ochlazování, a najděte rychlost chladnutí na začátku, po pěti a po deseti minutách.

**Řešení.** Z podmínky $T(5)=50$ dostáváme $60e^{-5k}=30$, tedy $e^{-5k}=\frac 12$ a $$k=\frac{\ln 2}{5}\approx 0{,}139\,\mathrm{min}^{-1}.$$
Derivujeme podle řetězového pravidla,
$$\frac{\mathrm dT}{\mathrm dt}=-60ke^{-kt}.$$
Protože $T-20=60e^{-kt}$, je pravá strana rovna $-k(T-20)$ a zákon ochlazování je splněn. Nyní stačí dosadit.

|$t$ (min)|$T$ ($^\circ\mathrm C$)|$T'$ ($^\circ\mathrm C/\mathrm{min}$)|
|---:|---:|---:|
|0|80|−8,3|
|5|50|−4,2|
|10|35|−2,1|

Průměrná rychlost za prvních pět minut byla $-6\,^\circ\mathrm C/\mathrm{min}$. Skutečná rychlost mezitím klesla v absolutní hodnotě z $8{,}3$ na $4{,}2$. Po deseti minutách je rozdíl teplot čtvrtinový, a proto je čtvrtinová i rychlost.

```{figure} ochlazovani.png
Chladnutí dílce. Čím je graf strmější, tím rychleji teplota klesá. Čárkované přímky ukazují, jak by se teplota vyvíjela, kdyby od daného okamžiku klesala stále stejně rychle. Jejich sklon je derivace.
```

```{admonition} Otázka
:class: tip
Co přesně znamená zápis $T'(5)=-4{,}2$? Bude mít dílec v čase $t=6$ minut teplotu přesně $45{,}8\,^\circ\mathrm C$?
```

```{admonition} Odpověď
:class: dropdown
V čase pět minut teplota klesá okamžitou rychlostí $4{,}2\,^\circ\mathrm C$ za minutu. Teplota v šesté minutě bude o něco vyšší než $45{,}8\,^\circ\mathrm C$, protože se chladnutí zpomaluje. Přesně vychází $T(6)\approx 46{,}1\,^\circ\mathrm C$.
```

## Jak strmě? Změna v prostoru

https://youtu.be/cy2Mqw4KN4E

Nezávislou proměnnou nemusí být čas. Derivace podle polohy říká, jak prudce se veličina mění od místa k místu, tedy jak nerovnoměrně je rozložena. Často se jí říká *gradient*.

### Tok tepla

Je-li na jedné straně desky teplo a na druhé zima, teče deskou teplo. Nerozhoduje samotná teplota, ale to, jak prudce se teplota v desce mění. Hustota tepelného toku je
$$q=-\lambda\frac{\mathrm dT}{\mathrm dx},$$
kde $\lambda$ je tepelná vodivost materiálu. Tento vztah se nazývá Fourierův zákon. Záporné znaménko vyjadřuje, že teplo teče od teplejšího místa k chladnějšímu, tedy ve směru, ve kterém teplota klesá.

**Příklad.** Dřevěný panel tloušťky $20\,\mathrm{mm}$ má na jednom povrchu $20\,^\circ\mathrm C$ a na druhém $0\,^\circ\mathrm C$. Teplota v něm klesá rovnoměrně a $\lambda=0{,}15\,\mathrm W/(\mathrm m\,\mathrm K)$. Potom
$$\frac{\mathrm dT}{\mathrm dx}=\frac{0-20}{0{,}02}=-1000\,^\circ\mathrm C/\mathrm m,\qquad q=-0{,}15\cdot(-1000)=150\,\mathrm W/\mathrm m^2.$$
U dvakrát silnějšího panelu by byl gradient poloviční, a tedy i tok poloviční. Změna o jeden stupeň Celsia a o jeden kelvin je stejná, proto jednotky souhlasí.

(derivace-strain)=
### Deformace prutu při tahu a tlaku

Uvažujme přímý prut (nohu stolu, sloupek regálu, kovovou vzpěru), jehož osa leží na ose $x$, a namáhejme jej ve směru osy tahem nebo tlakem. Bod, který byl před zatížením v místě $x$, se po zatížení posune do místa $x+u(x)$. Funkce $u(x)$ se nazývá *posunutí*.

Krátký úsek prutu mezi body $x$ a $x+\Delta x$ měl před zatížením
délku $\Delta x$ a po zatížení se prodloužil o $u(x+\Delta x)-u(x)$.
Prodloužení vztahujeme k původní délce a dostáváme *relativní
prodloužení* úseku
$$\frac{u(x+\Delta x)-u(x)}{\Delta x}.$$
To je přesně podíl z definice derivace. Pro $\Delta x\to 0$ dostáváme
relativní prodloužení v bodě $x$, které se nazývá *deformace*
(poměrné prodloužení, anglicky *strain*)
$$\varepsilon=\frac{\mathrm du}{\mathrm dx}.$$
Kladná deformace znamená prodloužení (tah), záporná zkrácení (tlak).
Deformace je bezrozměrná, protože dělíme délku délkou.

**Proč deformace a ne posunutí?** Pro posouzení namáhání materiálu je posunutí nevhodné.

* *Posunutí celého prutu jako celku materiál nenamáhá.* Pokud stůl jen přesuneme o $5\,\mathrm{cm}$, je $u(x)=5\,\mathrm{cm}$ všude, ale materiál se nijak nenatáhl ani nestlačil. Derivace konstanty je nula a deformace správně vychází nulová.
* *Posunutí závisí na délce prutu, deformace je místní veličina.* Zatížíme-li stejně sloupky vysoké $1\,\mathrm m$ a $3\,\mathrm m$ tak, že je v obou deformace $\varepsilon=-2\cdot 10^{-4}$, klesne vrchol kratšího o $0{,}2\,\mathrm{mm}$ a delšího o $0{,}6\,\mathrm{mm}$. Materiál je přitom v obou namáhán stejně.
* *Deformace přímo souvisí s napětím* podle Hookova zákona $\sigma=E\varepsilon$, kde $E$ je modul pružnosti. Materiál se poruší tam, kde je příliš velká deformace, ne tam, kde je velké posunutí.

**Příklad.** Prut délky $2\,\mathrm m$ má posunutí $u(x)=0{,}4x-0{,}1x^2$ v milimetrech, kde $x$ je v metrech. Kde je největší posunutí a kde největší deformace?

**Řešení.** Deformace je $$\varepsilon=\frac{\mathrm du}{\mathrm dx}=0{,}4-0{,}2x$$ v milimetrech na metr, tedy v tisícinách. Mezi nulou a dvěma metry je kladná, posunutí tedy roste a největší je na konci, $u(2)=0{,}4\,\mathrm{mm}$. Deformace naopak klesá. Největší je v místě uchycení, $\varepsilon(0)=0{,}4\cdot 10^{-3}$, a na volném konci je nulová. Prut se tedy nejvíc posune na jednom konci a nejvíc je namáhán na druhém.

```{figure} obr_posun_kost.png
:name: fig-posun-kost
Ocelová zkušební tyč v tahu, výpočet metodou konečných prvků. Shora: barevně vyznačené posunutí, barevně vyznačená deformace, posunutí podél osy tyče a deformace podél osy tyče. Posunutí je největší na taženém konci, deformace v zúžené části (šedě v grafech), kde je průřez poloviční a deformace dvojnásobná. Tam se tyč přetrhne. Deformace je směrnice tečny ke grafu posunutí. Čárkovaně je výsledek jednorozměrného modelu s proměnným průřezem.
```

````{prf:algorithm} Srovnání s prutem konstantního průřezu
:class: dropdown

```{figure} obr_posun_prut.png
:name: fig-posun-prut
Ocelový prut délky $1\,\mathrm m$ a průřezu $1\,\mathrm{cm^2}$ uchycený vlevo a tažený vpravo silou $10\,\mathrm{kN}$, výpočet metodou konečných prvků. Prut je rozdělen na deset prvků. Každý prvek se prodlouží o stejný kus, a proto je deformace všude stejná. Posunutí se ale směrem od uchycení sčítá a na konci prutu je největší. U dvakrát delšího prutu by se posunutí konce zdvojnásobilo, deformace by zůstala stejná.
```

Oba obrázky vytvořil skript {download}`posun_vs_strain.py <posun_vs_strain.py>` v programu ANSYS.
````

Vedení tepla i namáhání prutu mají společný princip. Teplo neteče kvůli vysoké teplotě a materiál není namáhán kvůli velkému posunutí. V obou případech rozhoduje *nerovnoměrnost* veličiny, a tu měří derivace.


## Pro zájemce a další obory

````{prf:algorithm} Funkce jedné proměnné podrobněji
:class: dropdown

https://youtu.be/eNOiuvZ8sas

\iffalse

<div class='obtekat'>

```{figure} strom_vitr.jpg
Strom je z mechanického hlediska také nosník. Svislý a velmi komplikovaný. Zdroj: pixabay.com
```

</div>

\fi

Při hlubším než povrchním studiu libovolného systému nás zajímají veličiny spojené se studovaným problémem a vztahy mezi těmito veličinami. Tyto vztahy jsou zprostředkovávány funkcemi. Jako příklad si představme nosník vetknutý do země a na konci zatížený vodorovnou silou $F$. Deformace nosníku $\delta$ na konci (skalární veličina) souvisí s velikostí zatěžující síly (skalární veličina). Pro studium problému je vhodné mít převodní pravidlo, které pro každé zatížení udává deformaci. Toto pravidlo bude z matematického úhlu pohledu funkce (funkce jedné proměnné). Může mít například formu
$$\delta=\frac 1k F,$$
kde $k$ je konstanta pro daný nosník (tuhost).

Na řadu použití stačí intuitivní chápání funkce i jejích vlastností. Někdy je však potřeba si myšlenky zpřesnit a plně formalizovat. V následujícím představíme definici funkce, rozdělíme funkce na rostoucí, klesající a ostatní a ukážeme si využití těchto vlastností. 

**Funkce jedné proměnné**

```{prf:definition} Funkce jedné proměnné
:nonumber:
Buďte $A$ a $B$ neprázdné podmnožiny množiny reálných čísel.  Pravidlo
$f$, které každému prvku množiny $A$ přiřadí jediný prvek množiny $B$
se nazývá *funkce* (přesněji: *reálná funkce jedné reálné proměnné*).
Zapisujeme $f:A\to B$.  Skutečnost, že prvku $a\in A$ je přiřazen
prvek $b\in B$ zapisujeme $f(a)=b$. Přitom říkáme, že $b$ je *obrazem
prvku* $a$ při zobrazení $f$, resp. že $a$ je *vzorem prvku* $b$ při
zobrazení $f$.
```

```{prf:remark} Terminologie
:nonumber: 
Množina $A$ z definice funkce se nazývá *definiční obor funkce $f$*.
Označujeme $\mathrm D(f)$ (resp.  $\mathrm{Dom}(f)$). Je-li $M$
podmnožina definičního oboru, definujeme množinu $f(M)$ jako množinu
všech obrazů bodů množiny $M$. Množina $f(\mathrm{Dom}(f))$ se
nazývá *obor hodnot funkce $f$*.  Označujeme $\mathrm H(f)$ (resp.
$\mathrm{Im}(f)$).

Je-li $y=f(x)$ nazýváme proměnnou $x$ též *nezávislou proměnnou* a
proměnnou $y$ *závislou proměnnou*.  *Grafem* funkce rozumíme množinu
všech uspořádaných dvojic $[x,y]\in\mathbb R^2$ s vlastností $y=f(x)$.
```

````

````{prf:algorithm} Další příklady úměrnosti: pohyb, koule, stromy ve větru
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} strom_vitr2.jpg
Některé stromy se při pohybu chovají spíše jako kyvadlo, jiné spíše jako nosník. Poznáme to podle toho, jaká veličina je ve vztahu úměrnosti s frekvencí vlastních kmitů (obecněji a více odborně mluvíme o korelaci veličin). Porozumění dynamické odezvě stromů umožní například lépe posuzovat bezpečnost stromů v městském prostředí. Zdroj: pixabay.com, Jan-Mallander.
```

</div>

\fi

**Příklad.**

* Při pohybu konstantní rychlostí je dráha $s$ úměrná času $t$. Příslušnou konstantou úměrnosti je rychlost $v$, tj. $s=vt$. Pro $t=1$ je dráha $s$ přímo rovna konstantě úměrnosti $v$. Proto můžeme konstantu úměrnosti reprezentovat jako dráhu za jednotku času. Takto rychlost i chápeme a v tomto smyslu čteme i její jednotku. Nečteme "kilometrů lomeno hodin" ale "kilometrů za hodinu".
* Při pohybu po předem stanovené dráze $s$ je čas nepřímo úměrný rychlosti $v$. Platí $t=\frac sv$. Konstantou úměrnosti je dráha $s$. Pro $v=1$ je čas přímo roven dráze. Proto je možno konstantu úměrnosti slovně vyjádřit tak, že udává čas, který je nutný pro projetí příslušné dráhy jednotkovou rychlostí.
* Při periodickém pohybu je frekvence $f$ nepřímo úměrná periodě $T$. Příslušnou konstantou úměrnosti je jednička, tj. $f=\frac 1T$.
* Objem $V$ koule o poloměru $r$ je přímo úměrný třetí mocnině poloměru. Existuje tedy konstanta $k$ taková, že platí $V=k r^3$. Pro $r=1$ je objem $V$ přímo roven konstantě $k$. Konstanta $k$ proto vyjadřuje objem koule jednotkového poloměru. Protože objem koule jednotkového poloměru je $\frac 43 \pi$ učí se žáci v matematice rovnou vzorec $V=\frac 43 \pi r^3$.
* Dynamická odezva stromů ve větru je častým námětem mnoha vědeckých prací.
  Souhrnná studie [Jackson, T. et al (2021) The motion of trees in the wind: a
  data synthesis.
  Biogeosciences.](https://bg.copernicus.org/preprints/bg-2020-427/) tvrdí, že v
  některých případech (zpravidla listnáče v lese) je základní frekvence
  vlastních kmitů stromů nepřímo úměrná odmocnině výšky, což je vztah známý pro
  kyvadlo. $$f=\frac 1T \sim \frac 1{\sqrt H}.$$ U jiných stromů (zpravidla
  jehličnaté stromy) je základní frekvence přímo úměrná průměru $d$ a nepřímo
  úměrná druhé mocnině výšky $H$, tj. $$f=\frac 1T\sim \frac{d}{H^2}.$$ Tento
  vztah je znám pro nosníky. Existence dvou různých vztahů ukazuje, že pro některé stromy je pro
  dynamické vlastnosti dominantní hmota v koruně, pro jiné stromy hmota podél
  kmene.
* Síla působící na těleso ve vzdálenosti $r$ od planety je dána vztahem $F=\frac{k}{r^2}$, kde $k$ je konstanta úměrnosti (závislá na hmotnosti planety i tělesa). Toto můžeme slovně vyjádřit tak, že síla je nepřímo úměrná druhé mocnině vzdálenosti. Pro $r$ rovno jedné je síla $F$ přímo rovna konstantě $k$. Konstanta úměrnosti $k$ proto udává sílu působící na těleso v jednotkové vzdálenosti od planety.

````

````{prf:algorithm} Různá pojetí rychlosti
:class: dropdown

\iffalse

**Různé pojetí rychlosti**

<div class='obtekat'>

```{figure} rychlost.jpg
Rychlost chápeme v různých kontextech. Podle kontextu se mění i jednotky, ve kterých rychlost určujeme.  Zdroj: pixabay.com
```

</div>

Budeme se zajímat o to, jak rychle se mění funkční hodnoty v čase nebo při změnách vstupních dat. V souvislosti s obrázkem nás může napadnout mnoho významů pojmu rychlost. 

* Jakou rychlost (v kilometrech za hodinu) může automobil vyvinout?
* Jak rychle (v kilometrech za hodinu za sekundu) automobil zrychluje?
* Jak rychle (v metrech na kilometr za hodinu) se prodlužuje brzdná dráha při zvyšující se rychlosti?
* Jak rychle (v tisících kilometrů na kilopascal) klesá životnost pneumatik při přehuštění?
* Jak rychle (v litrech na 100 kilometrů na kilometr za hodinu) roste spotřeba auta při vyšší průměrné cestovní rychlosti?
* Jak rychle (v tisících Kč na automobil) rostou náklady výrobce automobilů při zvyšování produkce?

\fi

````

````{prf:algorithm} Vztah mezi rychlostmi měnících se veličin, vlhkoměr
:class: dropdown

Derivace umožňují mimo jiné převést statické vztahy mezi hodnotami veličin na vztahy dynamické mezi rychlostmi, s nimiž se tyto veličiny mění. 

Uvažujme kruh o poloměru 30 metrů, jehož poloměr roste rychlostí dva metry za hodinu. Rychlost růstu poloměru je dána derivací $\frac{\mathrm dr}{\mathrm dt}$. Zajímá nás, jak rychle roste obsah kruhu s časem, tj. jaký je nárůst obsahu v metrech čtverečních za hodinu. Je zřejmé, že pokud je kruh malý, je rychlost jiná, než pokud je kruh velký. Přesný vztah mezi těmito rychlostmi je možné najít pomocí derivací. Vztah mezi obsahem a poloměrem je $$S=\pi r^2.$$ Derivace obsahu podle poloměru je $$\frac{\mathrm dS}{\mathrm dr}=2\pi r.$$ To znamená, že zvětšení poloměru o metr způsobí zvětšení obsahu o $$2\pi \times 30 = 188$$ metrů čtverečních.  Rychlost růstu obsahu v čase je dána derivací obsahu podle času, tedy $$\frac{\mathrm dS}{\mathrm dt}=\frac{\mathrm dS}{\mathrm dr} \times \frac{\mathrm dr}{\mathrm dt} = 2\pi r \frac{\mathrm dr}{\mathrm dt}.$$ Pro zadané hodnoty $r=30\,\mathrm {m}$ a $\frac{\mathrm dr}{\mathrm dt}=2 \,\mathrm{m}\,\mathrm{h}^{-1}$ dostáváme $$\frac{\mathrm dS}{\mathrm dt}=\frac{\mathrm dS}{\mathrm dr} \times \frac{\mathrm dr}{\mathrm dt} = 2\pi r \frac{\mathrm dr}{\mathrm dt}=2\pi \times 30\,\mathrm{m} \times 2 \,\mathrm{m}\,\mathrm{h}^{-1}\approx 377 \,\mathrm{m}^2\,\mathrm{h}^{-1}.$$
Tedy obsah roste rychlostí 377 metrů čtverečních za hodinu.

**Rychlost nabíjení kondenzátoru**

\iffalse

<div class='obtekat'>

```{figure} how-to-measure-wood-moisture-content.jpg
Napětí na kondenzátoru při měření elektrického odporu RC členem se mění exponenciální rychlostí. Úloha najít vývoj napětí v čase má několik fází. První z nich je ze znalosti vztahu mezi napětím a nábojem najít souvislost mezi změnami těchto veličin. Zdroj: https://www.handymantips.org/
```

</div>

\fi

Elektrický odpor dřeva a mnoha dalších stavebních materiálů souvisí s vlhkostí a tato souvislost umožňuje sestrojení vlhkoměru. Protože elektrický odpor těchto materiálů je velký, není vhodné pro určení elektrického odporu použít Ohmův zákon a změřený proud a napětí. Jedna z možností je měření času nutného k nabití nebo vybití kondenzátoru přes odpor. Napětí $U$ na kondenzátoru o kapacitě $C$ souvisí s nábojem na kondenzátoru vztahem $$U=\frac 1C Q.$$ Derivováním tohoto vztahu podle času dostaneme vztah mezi rychlostmi změn těchto veličin ve tvaru
$$\frac{\mathrm dU}{\mathrm dt}=\frac 1C \frac{\mathrm dQ}{\mathrm dt}.$$
Veličina $\frac{\mathrm dQ}{\mathrm dt}$ je nabíjecí proud. Ten dokážeme určit analýzou elektrického obvodu, jak si ukážeme v přednášce o diferenciálních rovnicích. Tím budeme znát derivaci $\frac{\mathrm dU}{\mathrm dt}$ a najít napětí jako funkci času z derivace se naučíme v přednášce o integrálech. Důležitým prvním krokem při analýze uvažovaného elektrického zapojení je však souvislost časové změny napětí a časové změny náboje, tj. derivace dvou souvisejících veličin.

````

````{prf:algorithm} Zákon ochlazování: podrobný rozbor
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} polivka.jpg
Rychlost ochlazování není konstantní, ale závisí na rozdílu teplot, který se během ochlazování stírá. Proces se v čase zpomaluje. Zdroj: Iva Balk, pixabay.com
```

</div>

\fi

**Zákon ochlazování**

Horké těleso o teplotě $T$ je v chladnější místnosti o teplotě $T_0$. Z
fyziky je známo (Newtonův zákon tepelné výměny), že rychlost s jakou
klesá teplota tělesa je úměrná teplotnímu rozdílu. Tento rozdíl je $T-T_0$ (od většího odečítáme menší).

* Veličina $T$ je teplota tělesa měřená například ve stupních Celsia.
* Veličina $t$ je čas měřený například v hodinách.
* Derivace $\frac{\mathrm dT}{\mathrm dt}$ ve stupních Celsia
za hodinu je rychlost, s jakou roste teplota tělesa. 
   * Pokud je například derivace kladná a rovna hodnotě $5$ stupňů Celsia za hodinu, znamená to, že teplota roste rychlostí $5$ stupňů Celsia za hodinu. 
   * Pokud je například derivace záporná a rovna hodnotě $-5$ stupňů Celsia za hodinu, znamená to, že teplota klesá rychlostí $5$ stupňů Celsia za hodinu.
   * Pokud je derivace dána vztahem $-e^{-t}$, kde $t$ je čas v hodinách a derivace vychází ve stupních Celsia za hodinu, využijeme toho, že $e^0=1$ a $e^{-1}=0.37$. To znamená, že na počátku se teplota snižuje okamžitou rychlostí jeden stupeň Celsia za hodinu, tato rychlost ochlazování se pozvolna mění a například po hodině se teplota snižuje už jenom rychlostí $0.37$ stupně Celsia za hodinu.
* Matematickým vyjádřením toho, že rychlost s jakou se mění teplota  je úměrná 
teplotnímu rozdílu $T-T_0$ je rovnice $$\frac{\mathrm
dT}{\mathrm dt}=-k(T-T_0),$$ kde $k$ je konstanta úměrnosti a záporné znaménko vyjadřuje, že teplota klesá. 
* Neznámou v sestavené rovnici je funkce $T$ a v rovnici figuruje derivace této
funkce. Takové rovnice se naučíme řešit později.
* Na levé straně rovnice je derivace teploty podle času vyjádřená v jednotkách teploty na jednotku času, například ${}^\circ \mathrm {C}/\mathrm{min}$.  Na pravé straně je rozdíl teplot násobený konstantou $k$. Protože fyzikální jednotka na obou stranách musí souhlasit, platí $$\frac{{}^\circ \mathrm C}{\mathrm {min}}=[k]\times {}^\circ \mathrm C,$$ kde $[k]$ je jednotka konstanty $k$. Odsud plyne $$[k]=\frac{{}^\circ \mathrm C}{\mathrm {min}} \cdot \frac{1}{{}^\circ \mathrm C} = \frac{1}{\mathrm {min}}=\mathrm{min}^{-1},$$ a jednotka konstanty $k$ je rovna převrácené hodnotě jednotky času.
* Je-li teplotní rozdíl roven jedné, tj. je-li $(T-T_0)=1$, plyne z rovnice $$ \frac{\mathrm
  dT}{\mathrm dt}=-k(T-T_0).  $$ vztah $$k = -\frac{\mathrm dT}{\mathrm dt}\qquad (\text{pro }T-T_0=1).$$ To znamená, že v tomto případě je konstanta $k$ rovna záporně vzaté derivaci teploty podle času. To umožňuje vyslovit následující charakterizaci konstanty $k$: _Konstanta $k$ je číselně rovna rychlosti poklesu teploty v okamžiku, kdy je teplotní rozdíl teploty tělesa a okolí roven jedné._ 
* Protože káva v plechovém hrníčku chladne ve stejných podmínkách rychleji než káva v porcelánovém hrníčku, znamená to, že při modelování ochlazování kávy v plechovém hrníčku je hodnota konstanty $k$ větší.
* Stejná rovnice platí i pro studené těleso přemístěné do teplejší místnosti. Rychlost růstu teploty je úměrná teplotnímu rozdílu, tj.$$ \frac{\mathrm dT}{\mathrm dt}=k(T_0-T)$$ a rovnice je (až na algebraickou úpravu spojenou s roznásobením závorky záporným znaménkem) stejná.

V této chvíli je pro nás cenné to, že umíme přeformulovat fyzikální popis vývoje (rychlost změny teploty je úměrná rozdílu teplot) na kvantitativní popis, kde dokážeme realizovat numerickou simulaci. Realizace takové simulace může vypadat například tak, že na krátký časový krok budeme předpokládat konstantní rychlost. Tuto rychlost použijeme pro odhad nové teploty, tato nová teplota změní teplotní rozdíl, tím se změní i rychlost a postup opakujeme. Toto děláme [na počítači, vhodným nástrojem je Python](https://sagecell.sagemath.org/?z=eJxtU02L2zAQvRv8HwZySbJJmhQKpbDHngpLKb4ty6LYk0aRrBHSSFv713dkp7vZpfZFH2-e3rwnLeAh9Rh0axRE3SerWgQfCB7whcmlDKMy5IDas1UjZeU0dM2njuEetmBgDctm2-xXdbWAn0H3mnUWiKc0yhB4zDvoyAfsHML3ZDFQHqBHpm6YawicCtQ6vMS3OvyjI6eLhkgnmZty8ASYKzdS44M2VnXwK7nfuP2RmFVd6d5TYHCp9wOoCM6_rvWKvSW2-rjzQxmVfW-5rsrfPGuRfQ9f9yDfAhgLRN30jWeSVYtRjindT0BBjqpVjEaUBRSKVsVUV5M_-92hAGSl9GwCmcnZq826rswE-jLRGMKTbjU6BlGzl53P-_dKDFmp8dQiPxeyNGFmUOpUlgA9WRQnIUKH1lCCGXdVoB1jyMp-UNEIj_O7UaKJyxv6lfAWwo0ECEZKiwPH1GGPkIr1imVfYvJugDxkuly1DrNB_-WU4x73T7I7GV5XJwqgRRkEJTHeQreH1bfJvsHYFOuquM2P-u5QqmXwBHcgNr9-RWxMDnJpF2d8V3rbmvWyEXy5puu3igWEQcKVBmAUR1QW21hUDCBX1Gl5BnlwYtwRnZp8xF7Om3mbfzqaq47mnQ55Tlzuwtij0JlCLPFcJF44U-eIr_JK6g7bucV5SQK2vCsuLnnTrOZpPNPLcvUXy2kuJg==&lang=python&interacts=eJyLjgUAARUAuQ==). Alternativou je použít specializované postupy pro řešení [diferenciálních rovnic](https://gist.github.com/robert-marik/69021f700bcc7021d736445617ce3540), opět v Pythonu.

```{prf:remark} Smysl příkladu se zákonem ochlazování
:nonumber:
 Předchozí příklad je často v různých obměnách používán na modelování ochlazování kávy, což je proces, který většina lidí důvěrně zná. Nemáme pochopitelně ambice se domnívat, že bychom dokázali z této rovnice odvodit nějaké zásadní výsledky aplikovatelné při pití ranní kávy nebo při konzumaci horké polévky. Učíme se na malých věcech, abychom později mohli dělat věci velké. Na známých věcech se učíme aparát, který bude naším jediným nástrojem tam, kde intuice začne selhávat. Z tohoto příkladu je nutné si odnést, že derivace, jako rychlost změny, hraje roli při kvantitativním popisu dějů a při studiu procesů, kdy se mění veličiny. Ať už doopravdy (studium pohybu nebo dějů, probíhajících v čase) nebo virtuálně (problémy spojené s mechanikou, včetně statiky, stability a deformací, často pracují s virtuálními změnami, tj. se změnami, které jsou sice z hlediska úlohy přípustné, ale příroda je z nějakého důvodu nerealizuje). Tedy naprostá většina dějů a jevů, které studujeme a chceme jim rozumět. Jakmile se v popisu fyzikálního zákona objeví slovo *rychlost*, někdy nahrazené souslovím *časová změna*, znamená to, že kvantitativní popis se děje pomocí derivací.
```

````

````{prf:algorithm} Uhlík $^{14}$C a datování organických nálezů
:class: dropdown

<div class='obtekat'>

\iffalse

```{figure} uhlik.jpg
Při datování pomocí radioaktivního uhlíku využíváme toho, že rychlost procesu souvisí s tím, jak dlouho proces probíhá. Podobně jako u ochlazování. Zdroj: http://geologylearn.blogspot.com/.
```

\fi

</div>

**Uhlík 14C a datování organických nálezů**

V roce 1940 byl objeven uhlík $^{14}C$. Jedná se o
radioaktivní izotop s mnoha skvělými vlastnostmi. Jednou z nich je
vhodná rychlost rozpadu, která jej činí vhodným pro datování
archeologických nálezů pozůstatků živých organismů.

* Rychlost, s jakou se mění množství (a tedy i koncentrace $y$ v daném
  vzorku) nerozpadnutého radioaktivního materiálu je úměrná jeho množství (a tedy i koncentraci). Tato skutečnost je přirozeným
  důsledkem toho, že pro daný nestabilní izotop mají všechny atomy
  stejnou pravděpodobnost, že u nich dojde k rozpadu a tato
  pravděpodobnost se s časem nemění. Kvantitativně je proces rozpadu popsán rovnicí
  $$\frac{\mathrm dy}{\mathrm dt}=-\lambda y,$$
  kde $\lambda$ je konstanta úměrnosti. 
* Konstanta $\lambda$ má jednotku rovnu převrácené hodnotě jednotky času a udává rychlost radioaktivního rozpadu pro jednotkové množství látky. Zdůvodnění tohoto tvrzení je stejné jako u modelu zákona ochlazování.
* Uhlík je na datování vhodný, protože jej během života absorbují živé organismy a protože poločas rozpadu jej činí vhodným pro datování většiny archeologicky zajímavých nálezů. (Pro datování vzorků starších než 50 tisíc let je nutné použít jiný prvek, protože v tomto případě již uhlíku $^{14}C$ ve vzorku zůstane málo.)

````

````{prf:algorithm} Koryto řeky (krajinářství)
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} channel.png
Řez korytem. Voda zaplňuje koryto odspodu, tj. změna v množství vody v korytě se projeví nahoře, kde je šířka koryta $B$. Zdroj: Wikipedia.
```

```{figure} jump.jpg
Derivace hraje roli při odvození podmínky pro vznik hydraulického skoku. Zdroj: Jonathan Ball, https://www.flickr.com/photos/jball359
```

</div>

\fi

**Koryto řeky (krajinářství)**

Uvažujme příčný řez korytem řeky, jak je na obrázku. 
Z tohoto obrázku je
zřejmé, že při zvyšování obsahu průřezu roste hladina. Pokud by stěny byly svislé (tj. $B$ nezávislé na $h$), byl by podíl změny průřezu $\Delta A$ (například v milimetrech čtverečních) a změny výšky $\Delta h$ (například v milimetrech) roven šířce řeky $B$ v milimetrech, protože koryto by bylo obdélníkové a podíl obsahu obdélníka a jeho výšky je šířka. V případě nekonstantního $B$ dostáváme místo podílu derivaci, tj. $$\frac{\mathrm d A}{\mathrm dh}=B.$$ 
Derivace průřezu koryta podle výšky koryta hraje důležitou roli například při přechodu říčního proudění v bystřinné. Tato veličina vyjadřuje,
jak rychle se mění obsah průřezu s rostoucí hladinou. 
V praxi je
 možné ji spočítat pro speciální tvary koryta, proto jsou vzorce pro
vodní skok související s tímto přechodem k dispozici jenom ve speciálních případech, jako například
koryto obdélníkového tvaru.

````

## Shrnutí, hlavní myšlenky

* Derivace je okamžitá rychlost změny. Vznikne z průměrné rychlosti na stále kratším intervalu.
* Jednotka derivace je podíl jednotek obou veličin. Kladná derivace znamená růst, záporná pokles.
* Slovo *rychlost* v popisu děje se v matematickém modelu změní na derivaci.
* Derivace podle polohy měří nerovnoměrnost. Způsobuje tok tepla a u posunutí vyjadřuje deformaci materiálu.

**Ke zkoušce** si odneste interpretaci derivace včetně jednotky, derivování podle vzorců v rozsahu příkladů z této přednášky a překlad věty o rychlosti na rovnici.

### Vzorové otázky

1. Tloušťka vrstvy laku $s$ v mikrometrech závisí na čase $t$ v sekundách. Co znamená $s'(10)=3$ a jakou má derivace jednotku?
1. Derivujte $y=2x^3-\frac 1x$ a $y=5e^{-2t}$.
1. Vlhkost dřeva $u$ klesá rychlostí úměrnou rozdílu mezi vlhkostí dřeva a rovnovážnou vlhkostí $u_r$. Zapište rovnicí.
1. Teplota uvnitř stěny je na jejím levém okraji popsána strmým grafem a na pravém téměř vodorovným. Kde je větší tok tepla, je-li materiál všude stejný?
1. Posunutí prutu je $u(x)=3$ mm ve všech bodech. Jaká je deformace a co se s prutem stalo?

```{admonition} Odpovědi
:class: dropdown
1. V desáté sekundě tloušťka laku roste okamžitou rychlostí $3$ mikrometry za sekundu. Jednotkou je $\mathrm{\mu m}/\mathrm s$.
1. $y'=6x^2+\frac 1{x^2}$ a $y'=-10e^{-2t}$.
1. $\displaystyle\frac{\mathrm du}{\mathrm dt}=-k(u-u_r)$, kde $k$ je kladná konstanta. Je to stejná rovnice jako u chladnutí.
1. Na levém okraji. Tok je úměrný derivaci teploty podle polohy, tedy strmosti grafu.
1. Deformace je nulová. Prut se posunul jako celek a materiál není namáhán.
```
