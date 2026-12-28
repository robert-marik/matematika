# Metoda konečných prvků

```{admonition} Motivace

* Kolik se prohne dřevěný trám pod zatížením, kde je nejvíce namáhán a jakou silou tlačí na podpory? Pro jednoduchý nosník umíme odpověď najít ručně řešením diferenciální rovnice. Stačí však složitější tvar, proměnný průřez, otvor nebo spoj a ruční výpočet selže. Inženýři v takové situaci sáhnou po programu založeném na *metodě konečných prvků* (MKP, anglicky *finite element method*, FEM).
* Ukážeme si, že jádrem této metody je *Galerkinova metoda*: neznámou funkci nahradíme po částech lineární funkcí a z diferenciální rovnice se stane soustava lineárních rovnic. Potkáme se s derivacemi, s integrály, s maticovým zápisem soustavy, s hodností matice a s metodami řešení soustav z předchozích přednášek.
* Začneme nosníkem, kde je vše vidět na malých maticích, a poté si ukážeme, že u dvourozměrných a trojrozměrných těles se postup nemění. Mění se jen velikost matic.
```

Všechny obrázky v této případové studii vytvořil skript {download}`simulace.py <simulace.py>`, který používá jen knihovny `numpy` a `matplotlib`.

## Rovnice nosníku

Uvažujme vodorovný nosník délky $L$ zatížený svislým spojitým zatížením $q(x)$, které udává sílu připadající na jeden metr délky. Svislý posun bodu nosníku v místě $x$ označíme $w(x)$ a budeme mu říkat *průhyb*, kladný směr je dolů. Pro malé průhyby platí *Eulerova–Bernoulliho rovnice*

$$\bigl(EI\,w''(x)\bigr)''=q(x).$$ (mkp1)

Součin $EI$ se nazývá *ohybová tuhost*. Modul pružnosti $E$ popisuje materiál, moment setrvačnosti průřezu $I$ jeho tvar, pro obdélník šířky $b$ a výšky $h$ je $I=\frac{bh^3}{12}$. Moment setrvačnosti roste se třetí mocninou výšky, a proto se trámy kladou na výšku (viz též příklad o nosníku maximální tuhosti v přednášce o lokálních extrémech). Výraz

$$M(x)=-EI\,w''(x)$$

je *ohybový moment*, ze kterého se počítá napětí v materiálu a tedy i to, zda nosník vydrží.

Rovnice {eq}`mkp1` je čtvrtého řádu. Pomocí momentu ji rozdělíme na dvě rovnice druhého řádu,

$$-M''(x)=q(x),\qquad -w''(x)=\frac{M(x)}{EI}.$$ (mkp2)

Budeme se zabývat *prostě podepřeným* nosníkem, který na obou koncích leží na podpoře. Tam je nulový průhyb i moment, $w(0)=w(L)=0$ a $M(0)=M(L)=0$. Obě rovnice {eq}`mkp2` pak můžeme řešit postupně: z první určíme moment, dosadíme jej do druhé a určíme průhyb. Obě úlohy mají stejný tvar

$$-u''(x)=g(x),\qquad u(0)=u(L)=0,$$ (mkp3)

jen pokaždé s jinou pravou stranou. Stejnou rovnici jsme potkali v přednášce o numerických metodách u stacionárního vedení tepla v tyči. Stačí tedy umět řešit úlohu {eq}`mkp3`.

Jako příklad vezmeme smrkový trám průřezu $10\times 20\,\mathrm{cm}$ prostě podepřený na rozpětí $L=4\,\mathrm m$ se zatížením $q=2\,\mathrm{kN}/\mathrm m$. Pro smrk podél vláken je $E\approx 10\,\mathrm{GPa}$, ohybová tuhost je tedy $EI=6{,}67\cdot 10^5\,\mathrm{N\,m^2}$. Pro konstantní $q$ a $EI$ lze rovnice {eq}`mkp2` integrovat a integrační konstanty určit z okrajových podmínek. Dostaneme

$$M(x)=\frac{q\,x(L-x)}{2},\qquad w(x)=\frac{q\,x\,(L^3-2Lx^2+x^3)}{24EI}.$$

Největší moment je uprostřed a činí $\frac{qL^2}{8}=4\,\mathrm{kN\,m}$, největší průhyb je $\frac{5qL^4}{384EI}=10\,\mathrm{mm}$. Tento výsledek budeme používat ke kontrole numerického řešení.

```{figure} obr_nosnik.png
Prostě podepřený trám se spojitým zatížením, jeho průhyb a ohybový moment (přesné řešení).
```

## Galerkinova metoda

### Slabá formulace

Rovnici {eq}`mkp3` vynásobíme libovolnou funkcí $v(x)$, která je nulová na koncích intervalu, a integrujeme od $0$ do $L$. Funkci $v$ budeme říkat *testovací funkce*. Dostaneme

$$-\int_0^L u''(x)\,v(x)\,\mathrm dx=\int_0^L g(x)\,v(x)\,\mathrm dx.$$

Na levé straně se zbavíme druhé derivace. Vyjdeme ze vzorce pro derivaci součinu,

$$\bigl(u'v\bigr)'=u''v+u'v'.$$

Integrujeme od $0$ do $L$. Integrál z derivace je podle Newtonovy–Leibnizovy formule rozdílem hodnot na koncích intervalu, a proto

$$u'(L)\,v(L)-u'(0)\,v(0)=\int_0^L u''v\,\mathrm dx+\int_0^L u'v'\,\mathrm dx.$$

Levá strana je nulová, protože $v(0)=v(L)=0$. Odtud $-\int_0^L u''v\,\mathrm dx=\int_0^L u'v'\,\mathrm dx$. Tomuto obratu se říká *integrace per partes*. Dostáváme rovnost

$$\int_0^L u'(x)\,v'(x)\,\mathrm dx=\int_0^L g(x)\,v(x)\,\mathrm dx,$$ (mkp4)

která musí platit pro každou testovací funkci $v$. Tomuto zápisu se říká *slabá formulace* úlohy. Původní rovnice požaduje rovnost v každém bodě, slabá formulace jen rovnost „v průměru“, váženém libovolnou funkcí $v$. Výhodou je, že ve {eq}`mkp4` vystupuje jen první derivace. Řešení proto nemusí mít druhou derivaci, stačí, aby bylo spojité a mělo po částech první derivaci. Tím se otevírá cesta k po částech lineárním funkcím.

### Po částech lineární funkce

Interval $[0,L]$ rozdělíme na $n$ úseků délky $h=\frac Ln$, kterým říkáme *konečné prvky*. Jejich hranice $x_0=0,x_1,\dots,x_n=L$ jsou *uzly*. Každému uzlu přiřadíme funkci $\varphi_i(x)$, která má v uzlu $x_i$ hodnotu $1$, ve všech ostatních uzlech hodnotu $0$ a mezi uzly je lineární. Pro svůj tvar se jí říká *stříška*. Je nenulová jen na dvou prvcích sousedících s uzlem $x_i$.

Každou po částech lineární funkci se zlomy v uzlech lze zapsat jako součet stříšek,

$$u_h(x)=u_0\varphi_0(x)+u_1\varphi_1(x)+\cdots+u_n\varphi_n(x),$$

a koeficient $u_i$ je přímo hodnota funkce v uzlu $x_i$. Okrajové podmínky $u(0)=u(L)=0$ znamenají $u_0=u_n=0$.

```{figure} obr_strisky.png
Bázové funkce pro čtyři prvky (vlevo) a po částech lineární funkce složená ze stříšek vynásobených hodnotami v uzlech (vpravo).
```

### Galerkinova podmínka

Neznámou funkci $u$ nahradíme funkcí $u_h$ a slabou formulaci {eq}`mkp4` nebudeme požadovat pro všechny testovací funkce, ale jen pro stříšky ve vnitřních uzlech, $v=\varphi_i$, $i=1,\dots,n-1$. Dosazením dostaneme pro každé $i$

$$\sum_{j=0}^{n}\left(\int_0^L\varphi_i'\varphi_j'\,\mathrm dx\right)u_j=\int_0^L g\,\varphi_i\,\mathrm dx.$$

To je soustava $n-1$ lineárních rovnic pro $n-1$ neznámých hodnot $u_1,\dots,u_{n-1}$.

```{prf:definition} Galerkinova metoda s po částech lineárními funkcemi
:nonumber:
Přibližným řešením úlohy {eq}`mkp3` nazýváme funkci $u_h=\sum u_j\varphi_j$, jejíž hodnoty v uzlech jsou řešením soustavy

$$K\vec u=\vec f,\qquad K_{ij}=\int_0^L\varphi_i'(x)\varphi_j'(x)\,\mathrm dx,\quad f_i=\int_0^L g(x)\varphi_i(x)\,\mathrm dx.$$ (mkp5)
```

Galerkinova metoda tedy nehledá řešení mezi všemi funkcemi, ale jen mezi funkcemi, které umíme popsat konečně mnoha čísly. A požadavek „rovnice platí“ nahradí stejným počtem podmínek, kolik je neznámých. Tak se z diferenciální rovnice stane soustava lineárních rovnic.

### Matice soustavy

Integrály ve {eq}`mkp5` se počítají snadno. Na každém prvku je stříška lineární, její derivace je konstantní, rovna $\frac 1h$ nebo $-\frac 1h$. Integrál $\int\varphi_i'\varphi_j'\,\mathrm dx$ je nenulový jen tehdy, když se stříšky $\varphi_i$ a $\varphi_j$ překrývají, tedy pro $j=i-1$, $j=i$ a $j=i+1$. Vychází

$$K_{ii}=\frac 2h,\qquad K_{i,i\pm1}=-\frac 1h,$$

a pro konstantní pravou stranu $g$ je $f_i=g\,h$ (plocha pod stříškou je $h$). Matice $K$ je *třídiagonální*. Každá rovnice soustavy má tvar

$$\frac{-u_{i-1}+2u_i-u_{i+1}}{h}=f_i.$$

Na pravidelné síti jsme tak dostali stejné rovnice jako metodou konečných diferencí v přednášce o numerických metodách. Galerkinova metoda však pracuje stejně dobře s nestejně dlouhými prvky, kde konečné diference selhávají, a jak uvidíme, i s trojúhelníky ve 2D a čtyřstěny ve 3D.

V programech se matice nesestavuje řádek po řádku, ale prvek po prvku. Na jednom prvku jsou nenulové jen dvě stříšky, příspěvek prvku je tedy matice $2\times 2$

$$K_e=\frac1h\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad \vec f_e=\frac{gh}2\begin{pmatrix}1\\1\end{pmatrix}.$$

Globální matici dostaneme tak, že příspěvky všech prvků přičteme na řádky a sloupce odpovídající jejich uzlům. Kde se dva prvky potkávají ve společném uzlu, příspěvky se sečtou, odtud diagonální prvek $\frac 1h+\frac 1h=\frac 2h$.

**Příklad.** Pro čtyři prvky z obrázku u stříšek ($L=4\,\mathrm m$, $h=1\,\mathrm m$, uzly $x_0,\dots,x_4$) a výpočet momentu, kdy $g=q$, dostaneme sečtením čtyř matic prvků

$$K=\frac1h\begin{pmatrix}1&-1&0&0&0\\-1&1+1&-1&0&0\\0&-1&1+1&-1&0\\0&0&-1&1+1&-1\\0&0&0&-1&1\end{pmatrix},\qquad \vec f=qh\begin{pmatrix}1/2\\1\\1\\1\\1/2\end{pmatrix}.$$

V krajních uzlech je moment nulový, $m_0=m_4=0$. Vyškrtneme proto první a poslední řádek i sloupec a zbude soustava tří rovnic pro tři neznámé

$$\frac1h\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}\begin{pmatrix}m_1\\m_2\\m_3\end{pmatrix}=qh\begin{pmatrix}1\\1\\1\end{pmatrix}.$$

Jejím řešením je $m_1=m_3=\frac32qh^2=3\,\mathrm{kN\,m}$ a $m_2=2qh^2=4\,\mathrm{kN\,m}$. To jsou právě hodnoty v uzlech lomené čáry na pravém obrázku u stříšek.

### Vlastnosti matice

* **Symetrie.** Matice $K$ je symetrická, protože $K_{ij}=K_{ji}$.
* **Řídkost.** Každý uzel je spojen jen se sousedy. V jednom řádku jsou nejvýše tři nenulová čísla bez ohledu na to, kolik je prvků.
* **Singularita bez okrajových podmínek.** Pro 10 prvků je úplná matice typu $11\times 11$, ale její hodnost je jen $10$. Součet každého řádku je nulový: přičteme-li ke všem $u_j$ stejné číslo, derivace se nezmění. Pro průhyb to znamená posunout nosník jako celek, bez ohybu. Podle Frobeniovy věty by soustava neměla jediné řešení.

Okrajové podmínky singularitu odstraní. Neznámé $u_0$ a $u_n$ jsou nulové, a proto z matice i vektoru pravých stran vyškrtneme odpovídající řádky a sloupce. Zbylá matice je regulární, a dokonce *pozitivně definitní*, tj. $\vec u^TK\vec u=\int (u_h')^2\,\mathrm dx>0$ pro každý nenulový vektor $\vec u$.

```{figure} obr_matice.png
Struktura matice soustavy. Vlevo nosník s 10 prvky (třídiagonální matice), vpravo dvourozměrná stěna z kapitoly o rozšíření do 2D. Každý bod je nenulový prvek.
```

(pr-mkp-pruhyb-nosniku-metodou-konecnych-prvku)=
## Výpočet průhybu nosníku

Pro nosník řešíme úlohu {eq}`mkp3` dvakrát se stejnou maticí $K$.

1. **Moment.** Pravá strana je $g=q$, řešíme $K\vec m=\vec f$, kde $f_i=\int q\,\varphi_i\,\mathrm dx$.
2. **Průhyb.** Pravá strana je $g=\frac{M}{EI}$, kde za $M$ dosadíme vypočtenou po částech lineární funkci $\sum m_j\varphi_j$. Pravá strana soustavy je pak $\frac 1{EI}\sum_j\bigl(\int\varphi_i\varphi_j\,\mathrm dx\bigr)m_j$, tedy $\frac 1{EI}G\vec m$, kde $G$ je další třídiagonální matice s prvky $G_{ii}=\frac{2h}3$ a $G_{i,i\pm1}=\frac h6$. Řešíme $K\vec w=\frac1{EI}G\vec m$.

**Příklad.** Pro dva prvky, $h=\frac L2$, zbude po zavedení okrajových podmínek jediná neznámá v uzlu uprostřed. První krok dává $\frac 2h\,m_1=qh$, tedy $m_1=\frac{qh^2}2=\frac{qL^2}8=4\,\mathrm{kN\,m}$, přesně jako analytické řešení. Druhý krok dává
$$\frac 2h\,w_1=\frac1{EI}\cdot\frac{2h}3\,m_1=\frac{qh^3}{3EI},\qquad w_1=\frac{qh^4}{6EI}=\frac{qL^4}{96EI}=8\,\mathrm{mm}.$$
Správná hodnota je $10\,\mathrm{mm}$, dva prvky jsou tedy hrubá aproximace.

Soustava s třídiagonální maticí se řeší Gaussovou eliminací, při které se nuly mimo pás nemění. Eliminace proto vyžaduje jen několik operací na řádek a i milion neznámých je vyřešen okamžitě.

````{prf:algorithm} Metoda konečných prvků pro nosník v Pythonu
:class: dropdown

```{rubric} Metoda konečných prvků pro nosník v Pythonu
:heading-level: 3
```

```python
Ke = np.array([[1, -1], [-1, 1]]) / h        # matice prvku
Ge = h / 6 * np.array([[2, 1], [1, 2]])
fe = q * h / 2 * np.array([1, 1])
K, G, f = np.zeros((n+1, n+1)), np.zeros((n+1, n+1)), np.zeros(n+1)
for e in range(n):                           # sestavení
    idx = slice(e, e + 2)                    # uzly e a e+1
    K[idx, idx] += Ke
    G[idx, idx] += Ge
    f[idx] += fe
vn = np.arange(1, n)                         # vnitřní uzly
m, w = np.zeros(n+1), np.zeros(n+1)
m[vn] = np.linalg.solve(K[np.ix_(vn, vn)], f[vn])                # moment
w[vn] = np.linalg.solve(K[np.ix_(vn, vn)], (G @ m)[vn] / EI)     # průhyb
reakce = (K @ m - f)[[0, n]]                 # vyškrtnuté rovnice
```
````

### Co dostaneme

Řešením jsou hodnoty momentu a průhybu v uzlech, mezi uzly je řešení lineární.

* **Moment** určuje napětí v nosníku. Z něj se posuzuje, zda nosník vydrží.
* **Průhyb** se porovnává s normou, která předepisuje, jak moc se nosník smí prohnout.
* **Reakce v podporách.** Řádky soustavy, které jsme při zavedení okrajových podmínek vyškrtli, nejsou zbytečné. Dosadíme-li do nich vypočtené momenty, rozdíl $K\vec m-\vec f$ v krajním uzlu je posouvající síla, kterou na nosník působí podpora. Vychází $4\,\mathrm{kN}$ v každé podpoře, polovina celkového zatížení $qL=8\,\mathrm{kN}$.

```{figure} obr_reseni.png
Ohybový moment a průhyb vypočtené metodou konečných prvků pro 2, 4 a 8 prvků ve srovnání s přesným řešením.
```

| Počet prvků | Chyba momentu v uzlech | Průhyb uprostřed | Největší chyba průhybu |
|---|---|---|---|
| 2 | 0 | 8,000 mm | 20 % |
| 4 | 0 | 9,500 mm | 5 % |
| 8 | 0 | 9,875 mm | 1,25 % |
| 16 | 0 | 9,969 mm | 0,31 % |
| 32 | 0 | 9,992 mm | 0,08 % |

Moment vychází v uzlech přesně. To je zvláštnost jednorozměrné úlohy {eq}`mkp3`, ve 2D a 3D tomu tak není. Mezi uzly se však přesný parabolický průběh nahrazuje lomenou čarou. Při výpočtu průhybu proto už pracujeme s nepřesnou pravou stranou a průhyb je zatížen chybou. Při každém zdvojnásobení počtu prvků klesne chyba na čtvrtinu, tedy úměrně $h^2$. To je obecná vlastnost metody: jemnější síť dává přesnější výsledek za cenu větší soustavy rovnic.

````{prf:algorithm} Souvislost s minimem energie a obecnější nosníky
:class: dropdown

```{rubric} Souvislost s minimem energie a obecnější nosníky
:heading-level: 3
```

Soustava {eq}`mkp5` je zároveň podmínkou minima funkce
$$\Pi(u_h)=\frac12\int_0^L (u_h')^2\,\mathrm dx-\int_0^L g\,u_h\,\mathrm dx=\frac12\vec u^TK\vec u-\vec f^T\vec u,$$
protože položením derivací podle všech $u_i$ rovných nule dostaneme právě $K\vec u=\vec f$. V mechanice je $\Pi$ potenciální energie a Galerkinova metoda hledá mezi po částech lineárními funkcemi tu s nejmenší energií. Galerkinova metoda je však obecnější, funguje i pro rovnice, ke kterým žádná energie neexistuje.

Postupné řešení dvou rovnic {eq}`mkp2` je možné jen tehdy, když jsou okrajové podmínky pro moment známé, jako u prostě podepřeného nosníku. U vetknutého nosníku nebo nosníku na více podporách se obě rovnice musí řešit současně. Soustava je pak dvakrát větší, ale stále lineární. Jinou možností je přímo pro rovnici čtvrtého řádu {eq}`mkp1` použít místo stříšek kubické polynomy, které zachovávají spojitost první derivace.
````

## Rozšíření na 2D a 3D

### Stříšky nad trojúhelníky

Ve dvou rozměrech má rovnice {eq}`mkp3` tvar $-\Delta u=g$, kde $\Delta u=\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}$ je Laplaceův operátor. Popisuje například stacionární rozložení teploty v desce. Oblast rozdělíme na trojúhelníky a stříškou bude funkce, která má v jednom vrcholu hodnotu $1$, v ostatních vrcholech $0$ a na každém trojúhelníku je lineární funkcí souřadnic $x$, $y$. Její graf je jehlan nad trojúhelníky, které mají daný vrchol společný. Úprava pomocí derivace součinu se nahradí její vícerozměrnou obdobou (Greenovou větou) a matice soustavy je

$$K_{ij}=\iint\nabla\varphi_i\cdot\nabla\varphi_j\,\mathrm dx\,\mathrm dy.$$

Jinak se nemění nic. Gradient lineární funkce je na trojúhelníku konstantní, integrály se proto opět počítají snadno, prvek přispívá maticí $3\times 3$ a $K_{ij}$ je nenulové jen pro vrcholy, které leží na společném trojúhelníku.

(pr-mkp-stena-z-trojuhelnikovych-prvku)=
### Stěna z trojúhelníků

Pružnost tělesa popisuje soustava rovnic pro posuny ve vodorovném a svislém směru (jejich odvození je v [přednášce o mechanice kontinua](../mechanika/index.md)), Galerkinova metoda se však použije úplně stejně. Ukážeme si to na konzole délky $2\,\mathrm m$ a průřezu $10\times 20\,\mathrm{cm}$, vetknuté na levém konci a zatížené na pravém konci silou $1\,\mathrm{kN}$. Budeme ji modelovat jako tenkou stěnu v rovině $xy$.

* **Neznámé.** V každém uzlu sítě jsou dva posuny, vodorovný $u$ a svislý $v$, oba aproximujeme po částech lineárními funkcemi nad trojúhelníky.
* **Matice prvku.** Místo součinu gradientů vystupují ve slabé formulaci deformace (parciální derivace posunů) a materiálové konstanty (modul pružnosti a Poissonovo číslo). Trojúhelník má tři uzly po dvou neznámých, matice prvku je typu $6\times 6$.
* **Sestavení a řešení.** Přesně jako u nosníku. Matice prvků se sečtou do globální matice, ve vetknutí se odstraní neznámé s nulovým posunem a vyřeší se soustava $K\vec u=\vec f$.

```{figure} obr_2d.png
Konzola modelovaná jako stěna z trojúhelníků. Nahoře deformovaná síť obarvená podle napětí ve směru osy nosníku (horní vlákna jsou tažena, dolní tlačena), šedě nedeformovaný tvar. Dole průhyb konce pro různě jemné sítě ve srovnání s teorií nosníku.
```

| Síť | Počet neznámých | Průhyb konce | Podíl vůči teorii nosníku |
|---|---|---|---|
| $10\times 1$ | 40 | 0,93 mm | 23 % |
| $20\times 2$ | 120 | 2,17 mm | 54 % |
| $40\times 4$ | 400 | 3,31 mm | 83 % |
| $80\times 8$ | 1440 | 3,82 mm | 95 % |
| $120\times 12$ | 3120 | 3,93 mm | 98 % |

Teorie nosníku dává průhyb konce $\frac{FL^3}{3EI}=4\,\mathrm{mm}$. Hrubá síť je výrazně tužší než skutečnost. Lineární trojúhelník neumí plynule ohnout, a proto se ohybu brání víc, než by měl. Teprve se zjemňováním sítě se výsledek blíží správné hodnotě. Kvalita výsledku tedy závisí na síti, a proto se v praxi výpočet opakuje na jemnější síti a sleduje se, zda se výsledek ještě mění. Pro obdélníkovou stěnu známe výsledek z teorie nosníku a výpočet slouží jen jako kontrola. Skutečný přínos metody je v tom, že stejný postup funguje pro téměř libovolný tvar tělesa, například s otvorem, zářezem nebo spojem, zatímco analytické řešení umíme najít jen pro speciální tvary.

Pro jednoduchost jsme materiál považovali za izotropní. Dřevo má ve směru vláken a napříč nimi velmi odlišné vlastnosti. Do metody konečných prvků se to promítne jen změnou materiálových konstant v matici prvku, postup zůstává stejný.

### Trojrozměrná tělesa

Ve 3D se těleso rozdělí na čtyřstěny, stříšky jsou lineární funkce nad čtyřstěny, v každém uzlu jsou tři neznámé posuny a matice prvku je typu $12\times 12$. Jinak se nemění nic: slabá formulace, matice prvků, sestavení, okrajové podmínky, soustava $K\vec u=\vec f$. Z posunů se derivováním spočítají deformace a napětí, které se zobrazují barevně.

```{figure} ../derivace_III/nosnik_3bodovy.png
Trojrozměrný model tříbodového ohybu nosníku. Barevně je napětí ve směru osy nosníku.
```

Jemná trojrozměrná síť má snadno statisíce až miliony neznámých. Matice $K$ má pak bilion prvků a ani by se nevešla do paměti počítače, kdybychom ukládali všechny. Nenulových je však jen nepatrný zlomek, protože stříšky se překrývají jen u sousedních uzlů. Už u malé stěny z obrázku se strukturou matice je nenulových prvků jen $7{,}7\,\%$ a s rostoucí sítí tento podíl dále klesá. Ukládají se proto jen nenulové prvky a soustava se řeší buď přímou metodou, která šetří řídkou strukturu, nebo iteračními metodami. Ty jsou příbuzné Jacobiho a Gaussově–Seidelově metodě z přednášky o soustavách rovnic: v každém kroku se jen násobí matice vektorem, a to je u řídké matice levné. Pro symetrické pozitivně definitní matice se nejčastěji používá *metoda sdružených gradientů*. Dalším způsobem, jak výpočet zkrátit, je využít symetrii úlohy a počítat jen část tělesa, jak jsme viděli u využití parity funkcí při technických výpočtech.

## Shrnutí, hlavní myšlenky

\iffalse

<div class='obtekat'>

```{figure} ../message.jpg
A jaká je hlavní message? Zdroj: pixabay.com
```

</div>

\fi

* Ohyb prostě podepřeného nosníku lze rozdělit na dvě rovnice druhého řádu, $-M''=q$ a $-w''=M/EI$, které mají stejný tvar a řeší se postupně.
* Galerkinova metoda rovnici vynásobí testovací funkcí, integruje a pomocí derivace součinu převede druhou derivaci na součin prvních derivací. Ve vzniklé slabé formulaci stačí první derivace, a proto lze řešení hledat mezi po částech lineárními funkcemi.
* Po částech lineární funkce je součtem stříšek vynásobených hodnotami v uzlech. Požadavek, aby slabá formulace platila pro všechny stříšky, vede na soustavu lineárních rovnic $K\vec u=\vec f$, kde $K_{ij}=\int\varphi_i'\varphi_j'\,\mathrm dx$.
* Matice $K$ se sestavuje sečtením malých matic jednotlivých prvků. Je symetrická a řídká, v 1D třídiagonální. Bez okrajových podmínek je singulární, po jejich zavedení pozitivně definitní a soustava má právě jedno řešení.
* Řešením jsou hodnoty v uzlech, z vyškrtnutých rovnic získáme reakce v podporách. Jemnější síť dává přesnější výsledek, ale větší soustavu.
* Ve 2D a 3D jsou stříšky lineární funkce nad trojúhelníky a čtyřstěny a postup se nemění. Soustavy s miliony neznámých se řeší díky tomu, že je matice řídká.

## Přehled symbolů

| Symbol | Význam | Poznámka |
|---|---|---|
| $L$ | délka nosníku | |
| $w(x)$ | průhyb | kladný dolů |
| $q(x)$ | spojité zatížení | síla na jednotku délky |
| $E$ | modul pružnosti | |
| $I$ | moment setrvačnosti průřezu | |
| $M(x)$ | ohybový moment, $M=-EIw''$ | |
| $u$, $g$ | neznámá funkce a pravá strana v úloze $-u''=g$ | |
| $v$ | testovací funkce | ve 2D svislý posun |
| $n$, $h$ | počet prvků, délka prvku | |
| $x_i$ | uzly | |
| $\varphi_i$ | stříška příslušná uzlu $x_i$ | bázová funkce |
| $K$, $\vec f$ | matice soustavy a vektor pravých stran | v mechanice matice tuhosti a vektor zatížení |
| $G$ | matice s prvky $\int\varphi_i\varphi_j\,\mathrm dx$ | |
| $\vec m$, $\vec w$ | hodnoty momentu a průhybu v uzlech | |

**Upozornění** Velká část dokumentu byla vygenerována pomocí LLM Claude Opus 5.5. Za správnost odpovídá autor.
