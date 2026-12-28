# Matice a transformace tvaru

> * Procvičíme maticový součin.
> * Naučíme se číst a psát matice transformací a skládat je ve správném pořadí.
> * Vypočteme jednoduchou Bézierovu křivku.

(pr-cv08-nasobeni-matic)=
## Násobení matic
Vynásobte matice $A$ a $B$ pro obě pořadí násobení.
$$A=  \begin{pmatrix}  1 & -2 & 3\\  0 & 1 & 0\\  1 & 2 & -2\end{pmatrix},\qquad B=  \begin{pmatrix}  2 & -2 & 2\\  -1 & 2 & -1\\  0 & 1 & 3\end{pmatrix}.$$
Vynásobte matice $B$ a $C$ pro obě pořadí násobení, je-li 
$$
C=  \begin{pmatrix}
  1 & 0 & 0\\
  0 & 3 & 0\\
  0 & 0 & 4
\end{pmatrix}.
$$

_V tomto příkladě si vyzkoušíme násobení matic a kromě toho uvidíme, že násobení diagonální maticí je v jistém smyslu jednoduché. Podle toho, v jakém pořadí násobíme matice, diagonálními prvky se násobí řádky nebo sloupce druhé matice._

```{prf:example} Řešení
:class: dropdown
:nonumber:

S rozepsáním pomocí lineárních kombinací vektorů tvořených sloupci matice $A$ dostáváme
$$2\cdot   \begin{pmatrix}  1 \\  0 \\  1 \end{pmatrix} -1\cdot\begin{pmatrix}   -2 \\   1 \\   2 \end{pmatrix} +0\cdot\begin{pmatrix}3\\ 0\\ -2\end{pmatrix} = \begin{pmatrix} 4\\ -1\\ 0\end{pmatrix}$$
$$-2\cdot  \begin{pmatrix}  1 \\  0 \\  1 \end{pmatrix}+2\cdot\begin{pmatrix}   -2 \\   1 \\   2 \end{pmatrix}+1\cdot\begin{pmatrix}3\\ 0\\ -2\end{pmatrix} = \begin{pmatrix}-3\\ 2\\ 0\end{pmatrix}$$
$$2\cdot  \begin{pmatrix}  1 \\  0 \\  1 \end{pmatrix}-1\cdot\begin{pmatrix}   -2 \\   1 \\   2 \end{pmatrix}+3\cdot\begin{pmatrix}3\\ 0\\ -2\end{pmatrix}=\begin{pmatrix}13\\ -1\\ -6\end{pmatrix}
$$
Odsud dostáváme
$$
AB=  \begin{pmatrix}
  4 & -3 & 13 \\
  -1 & 2 & -1\\
  0 & 0 & -6
\end{pmatrix}
$$
Jinou metodou, s podrobným rozepsáním pomocí skalárního součinu řádků první matice a sloupců druhé matice, dostáváme
$$ 
  \begin{aligned}   AB&=    \begin{pmatrix}
  1 & -2 & 3\\
  0 & 1 & 0\\
  1 & 2 & -2
\end{pmatrix} \begin{pmatrix}
  2 & -2 & 2\\
  -1 & 2 & -1\\
  0 & 1 & 3
\end{pmatrix}
\\&= \begin{pmatrix}
  1\times 2-2\times (-1)+3\times 0 & 1\times (-2)-2\times 2+3\times 1 & 1\times 2-2\times (-1)+3\times 3\\
  0\times 2 +1\times (-1) +0\times 0  &   0\times (-2) +1\times 2 +0\times 1  &   0\times 2 +1\times (-1) +0\times 3  \\
  1\times 2 +2\times (-1) -2\times 0 &  1\times (-2) +2\times 2 -2\times 1 &  1\times 2 +2\times (-1) -2\times 3
\end{pmatrix}
\\&= \begin{pmatrix}
  4 & -3 & 13 \\
  -1 & 2 & -1\\
  0 & 0 & -6
\end{pmatrix}.
\end{aligned}
$$
Poté již stručněji (rozepište si sami)
$$
   BA=    \begin{pmatrix}
     4 & -2 & 2 \\
-2 & 2 & -1 \\
3 & 7 & -6
\end{pmatrix}\quad
BC= \begin{pmatrix}
  2 & -6 & 8 \\
-1 & 6 & -4 \\
0 & 3 & 12
\end{pmatrix}
\quad
CB= \begin{pmatrix}
  2 & -2 & 2 \\
-3 & 6 & -3 \\
0 & 4 & 12
\end{pmatrix}.
$$
V případě součinů s diagonální maticí se diagonálními prvky násobí odpovídající řádky nebo sloupce matice, podle toho, v jakém pořadí součin uvažujeme.

```

(pr-cv08-co-dela-matice-s-dilcem)=
## Co dělá matice s dílcem

Obdélníkový dílec má vrcholy $(0,0)$, $(4,0)$, $(4,2)$ a $(0,2)$. Určete, na jaký útvar ho zobrazí následující matice, a obrazy načrtněte.
$$A=\begin{pmatrix}\frac12&0\\0&2\end{pmatrix},\quad B=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\quad C=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad D=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

```{prf:example} Řešení
:class: dropdown
:nonumber:

Počátek zůstává na místě. Zbývající vrcholy vynásobíme maticí.

|Matice|Obraz $(4,0)$|Obraz $(4,2)$|Obraz $(0,2)$|Význam|
|:---|:---|:---|:---|:---|
|$A$|$(2,0)$|$(2,4)$|$(0,4)$|vodorovně poloviční, svisle dvojnásobný|
|$B$|$(-4,0)$|$(-4,2)$|$(0,2)$|zrcadlení podle osy $y$|
|$C$|$(4,0)$|$(6,2)$|$(2,2)$|zkosení na rovnoběžník|
|$D$|$(0,4)$|$(-2,4)$|$(-2,0)$|otočení o $90^\circ$ proti směru hodin|
```

(pr-cv08-timmyho-transformace)=
## Timmyho transformace

```{figure} Timmy.png

```

Figurka na obrázku je Timmy ve třech situacích. Jednou pozoruje svůj obraz ve vodě, jednou spadl na záda a jednou vrhá stín. Vyjádřete pomocí matice transformaci, která vzor (černá malůvka) převádí na obraz (barevná malůvka).

Poznámka: Stačí si všímat, kam se zobrazují jednotkové vektory ve směru os, tj. kam se zobrazí Timmyho nakročená noha a Timmyho ruka, která je natažená dozadu. Případné neceločíselné složky matice jenom odhadněte. *Podle LAFF Linear Algebra - Foundations to Frontiers (www.ulaff.net)*

```{prf:example} Řešení
:class: dropdown
:nonumber:

Nakročená noha je v bodě $(1,0)$ a tento bod se transformuje sám na sebe pro krajní obrázky a na bod $(0,1)$ pro prostřední obrázek. Tím je dán první sloupec matice zobrazení. Ruka natažená dozadu je v bodě $(0,1)$ a u modrého Timmyho se transformuje (odhadem) na $(0,-0.8)$, u červeného Timmyho na $(-1,0)$ a u šedého Timmyho (odhadem) na $(1,0.8)$. Matice jsou postupně
$$
  M_{\text{modrá}}=   \begin{pmatrix}
    1 & 0
    \\
    0 &-0.8
  \end{pmatrix},
 \quad
  M_{\text{červená}}=   \begin{pmatrix}
    0 & -1
    \\
    1 & 0
  \end{pmatrix},\quad
  M_{\text{šedá}}=   \begin{pmatrix}
    1 & 1
    \\
    0 & 0.8
  \end{pmatrix}.
$$

```

(pr-cv08-matice-rotace)=
## Matice rotace

Matice rotace o úhel $\theta$ v kladném smyslu je
$$R_\theta=   \begin{pmatrix}
    \cos\theta & -\sin \theta\\
    \sin\theta & \cos\theta
  \end{pmatrix}.
$$
Násobením ověřte, že otočení o úhel $-\theta$ a potom o úhel $\theta$ vrátí vše na původní místo, tj. že součin obou matic je jednotková matice. (Matici s touto vlastností nazýváme inverzní, viz přednáška 9.)

_Návod:_ Funkce kosinus je sudá funkce a funkce sinus je lichá funkce. Proto platí $$\cos(-\theta)=\cos \theta \qquad\text{a}\qquad \sin(-\theta)=-\sin \theta.$$

_Matice rotace je důležitá v aplikacích zabývajících se deformacemi, protože umožní odfiltrovat tu část změny polohy referenčních bodů, která je způsobena rotací a nepřispívá tedy ke změně tvaru tělesa._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Při zkratce $S=\sin \theta$ a $C=\cos\theta$ platí
$$ 
  R_{-\theta}=\begin{pmatrix} \cos(-\theta) & -\sin(-\theta) \\ \sin(-\theta) & \cos(-\theta)
  \end{pmatrix}   =\begin{pmatrix} \cos \theta  & \sin \theta \\ -\sin\theta & \cos\theta
  \end{pmatrix}   =   \begin{pmatrix}
    C & S\\ -S & C
  \end{pmatrix}
$$
a potom $$R_\theta R_{-\theta}=   \begin{pmatrix}     C & -S \\ S& C  \end{pmatrix}   \begin{pmatrix}     C & S\\ -S & C   \end{pmatrix}   =   \begin{pmatrix}     C^2+S^2 & CS-SC \\ SC-CS & S^2+C^2\end{pmatrix} = \begin{pmatrix}  1 & 0 \\0& 1\end{pmatrix}, $$ 
kde jsme využili identitu
$$\sin^2\theta + \cos^2\theta=1.$$

```

(pr-cv08-matice-posunuti)=
## Matice posunutí

Transformace pomocí násobení matic zachovává počátek a nemůže proto charakterizovat například posunutí roviny. Pokud chceme mít
pomocí maticového násobení realizováno i posunutí, musíme zavést
homogenní souřadnice a ztotožnit bod $(x,y)$ se sloupcovým vektorem
se složkami $x$, $y$, $1$. Ukažte, že matice
$$P_{a,b}= \begin{pmatrix}
  1& 0& a\\
  0 & 1 & b\\
  0& 0& 1
\end{pmatrix}
$$
je matice posunutí o $a$ doprava a $b$ nahoru. Odhadněte, jak bude
vypadat matice popisující opačnou transformaci a pro jedno nějaké pořadí
součinu ověřte, že součin těchto matic je jednotková matice.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Platí
$$ \begin{pmatrix}  1& 0& a\\  0 & 1 & b\\  0& 0& 1\end{pmatrix}\begin{pmatrix}  x\\y\\1\end{pmatrix} = \begin{pmatrix}  x+a\\y+b\\1\end{pmatrix} $$
a vidíme, že k souřadnici $x$ se přičítá $a$ a k souřadnici $y$ se přičítá $b$.
Opačná transformace bude posunutí o $a$ doleva a o $b$ dolů, tj. 
$$   \begin{pmatrix}  1& 0& -a\\  0 & 1 & -b\\  0& 0& 1\end{pmatrix}.$$
Přímým výpočtem vidíme, že platí
$$ \begin{pmatrix}  1& 0& a\\  0 & 1 & b\\  0& 0& 1\end{pmatrix}  \begin{pmatrix}  1& 0& -a\\  0 & 1 & -b\\  0& 0& 1\end{pmatrix}=   \begin{pmatrix}  1& 0& 0\\  0 & 1 & 0\\  0& 0& 1\end{pmatrix}.$$

```

(pr-cv08-prava-a-leva-bocnice)=
## Pravá a levá bočnice

Levá bočnice skříňky má na výkresu vrcholy $(0,0)$, $(300,0)$, $(300,720)$, $(0,720)$ v milimetrech a otvor pro závěs se středem $(37,100)$. Pravou bočnici chceme získat zrcadlením podle svislé hrany $x=300$.

1. Napište matici tohoto zrcadlení v homogenních souřadnicích. Návod: posuňte hranu do osy $y$, zrcadlete a posuňte zpět.
1. Kde bude otvor na pravé bočnici?
1. Vyšla by stejná matice, kdybychom rovinu zrcadlili podle osy $y$ a potom ji posunuli o $300\,\mathrm{mm}$ doprava?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Operace zapisujeme odprava v pořadí, v jakém je provádíme,
   $$\begin{pmatrix}1&0&300\\0&1&0\\0&0&1\end{pmatrix}\begin{pmatrix}-1&0&0\\0&1&0\\0&0&1\end{pmatrix}\begin{pmatrix}1&0&-300\\0&1&0\\0&0&1\end{pmatrix}=\begin{pmatrix}-1&0&600\\0&1&0\\0&0&1\end{pmatrix}.$$
   Bod $(x,y)$ přejde do bodu $(600-x,\ y)$. Kontrola: body na hraně $x=300$ zůstávají na místě.
1. Střed otvoru bude v bodě $(600-37,\ 100)=(563,\ 100)$.
1. Ne. Vyšlo by $(300-x,\ y)$, tedy zrcadlení podle přímky $x=150$. Pravá bočnice by se překrývala s levou.
```

(pr-cv08-matice-derivovani)=
````{prf:algorithm} Matice derivování
:class: dropdown

V této úloze znamená zápis $(a,b,c)^T$ sloupcový vektor se složkami $a$, $b$, $c$.

Ukažte, že matice 
$A=\begin{pmatrix}  0 & 0 & 0 \\  2 & 0 & 0 \\  0 & 1 & 0\end{pmatrix}$ je matice derivování polynomů stupně nejvýše $2$, pokud polynom $ax^2+bx+c$ ztotožníme s vektorem $\begin{pmatrix}  a \\ b\\c\end{pmatrix}$.  Vysvětlete, jak bychom
interpretovali matici $A^2$ a $A^3$ a tyto matice vypočtěte.

_Návod: je možné ukázat buď pro obecný polynom $ax^2+bx+c$, nebo samostatně pro polynomy  $x^2$, $x$ a $1$ a poté si všimnout, že ostatní polynomy můžeme dostat lineárními kombinacemi a maticové násobení tyto lineární kombinace nepokazí díky tomu, že je distributivní a komutuje při násobení s konstantou.
 V tomto příkladě mimo jiné vidíme, že mocnina nenulové matice může být nula. To je efekt, který nemá obdobu u násobení reálných čísel._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Polynom $x^2$ má derivaci $2x$, tj. v označení pomocí vektorů
se musí vektor $(1,0,0)^T$ zobrazit na $(0,2,0)^T$. Toto snadno
ukážeme, že platí, protože se vlastně jedná o první sloupec matice
$A$. Podobně, polynom $x$ má derivaci $1$ a polynom $1$ má derivaci
$0$, tj. v označení pomocí vektorů se musí vektory $(0,1,0)^T$ a
$(0,0,1)^T$ zobrazit na $(0,0,1)^T$ a $(0,0,0)^T$. Opět vidíme snadno,
že pro naši matici $A$ platí (dostáváme vlastně druhý a třetí sloupec
matice $A$).

Protože libovolný polynom druhého stupně dostaneme pomocí lineárních
kombinací výše uvedených vektorů a protože tyto lineární kombinace
zůstanou při maticovém násobení zachovány, je při výše definovaném
zobrazení obrazem libovolného polynomu druhého stupně jeho derivace.

Pro obecný polynom $ax^2+bx+c$ s derivací $2ax+b$ vidíme, že obrazem
vektoru $(a,b,c)^T$ musí být $(0,2a, b)^T$, což matice $A$ opět (po
krátkém výpočtu) splňuje.

Matice $A^2$ je druhá derivace a $A^3$ třetí derivace a mají tvar
$$  A^2=   \begin{pmatrix}  0 & 0 & 0 \\  0 & 0 & 0 \\  2 & 0 & 0\end{pmatrix}, \qquad   A^3=   \begin{pmatrix}  0 & 0 & 0 \\  0 & 0 & 0 \\  0 & 0 & 0\end{pmatrix}.$$

```

````

(pr-cv08-obraz-skrinky-na-papire)=
## Obraz skříňky na papíře

Kabinetní promítání znázorní prostorové těleso v rovině tak, že šířku a výšku kreslí ve skutečné velikosti a hloubku šikmo pod úhlem $45^\circ$ a v poloviční délce. Šířku označíme $x$, hloubku $y$ a výšku $z$.

1. Kam se v obrázku zobrazí jednotkové vektory ve směru os? Sestavte matici promítání řádu $2\times3$.
1. Skříňka je široká $800$, hluboká $400$ a vysoká $720$ milimetrů. Kam se zobrazí její horní zadní pravý roh $(800,400,720)$?
1. Dá se z obrázku bodu zjistit, kde bod v prostoru leží?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Šířka $(1,0,0)$ se zobrazí na $(1,0)$ a výška $(0,0,1)$ na $(0,1)$. Hloubka $(0,1,0)$ se zobrazí na vektor délky $\frac12$ pod úhlem $45^\circ$, tedy na $\left(\frac12\cos45^\circ,\ \frac12\sin45^\circ\right)\approx(0{,}354;\ 0{,}354)$. Obrazy jsou sloupci matice
   $$M=\begin{pmatrix}1&0{,}354&0\\0&0{,}354&1\end{pmatrix}.$$
1. $$M\begin{pmatrix}800\\400\\720\end{pmatrix}\approx\begin{pmatrix}800+141\\141+720\end{pmatrix}=\begin{pmatrix}941\\861\end{pmatrix}$$
1. Ne. Na stejné místo papíru se promítne mnoho různých bodů. Například body $(0{,}354;\,0;\,0{,}354)$ a $(0,1,0)$ mají stejný obraz. Při promítání se jeden rozměr ztrácí.
```

(pr-cv08-matice-projekce)=
````{prf:algorithm} Matice projekce
:class: dropdown

Matice $P=\begin{pmatrix}  \cos^2 \alpha & \cos \alpha \sin \alpha \\  \cos\alpha\sin\alpha & \sin^2 \alpha\end{pmatrix}$ reprezentuje kolmou projekci na přímku, která jde počátkem soustavy souřadnic a svírá s kladnou částí osy $x$ úhel $\alpha$. Druhá část úlohy využívá inverzní matici a determinant z přednášky 9.

1. Ukažte, že platí $P^2=P$.
1. Ukažte, (nemusíte výpočtem, například graficky, nebo využitím
  toho, že každý bod přímky se zobrazí sám na sebe) že dva různé body
  se projekcí mohou zobrazit na stejný bod a proto není naděje na to
  mít inverzní zobrazení. Proto neexistuje inverzní matice.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Pro $C=\cos \alpha$ a $S=\sin\alpha$ dostáváme
$$  \begin{aligned}P^2&=  \begin{pmatrix}    C^2 & CS \\CS & S^2  \end{pmatrix}  \begin{pmatrix}    C^2 & CS \\CS & S^2  \end{pmatrix} = \begin{pmatrix}  C^4+C^2S^2 & C^3S+CS^3 \\C^3S+CS^3 & C^2S^2+S^4\end{pmatrix} \\&= \begin{pmatrix}  C^2(C^2+S^2) & CS(C^2+S^2) \\CS(C^2+S^2) & S^2(C^2+S^2) \end{pmatrix} = \begin{pmatrix}  C^2 & CS \\CS & S^2\end{pmatrix} =P\end{aligned}$$

Evidentně jakýkoliv bod mimo přímku projekce a jeho obraz jsou dva různé body, které mají stejný obraz. Proto nemůže existovat inverzní zobrazení.

Pro determinant platí
$$  |P|=   \begin{vmatrix}      C^2 & CS \\CS & S^2  \end{vmatrix} =C^2S^2-(CS)(CS)=C^2S^2-C^2S^2=0$$
a tento výpočet potvrzuje, že neexistuje inverzní matice.

```

````

(pr-cv08-zaoblena-hrana-jako-bezierova-krivka)=
## Zaoblená hrana jako Bézierova křivka

Profil hrany stolové desky tvoří Bézierova křivka s řídicími body $P_0=(0,0)$, $P_1=(0,40)$, $P_2=(40,40)$ v milimetrech.

1. Najděte předpis křivky a její bod pro $t=\frac12$.
1. Určete směry tečen na koncích. Naváže na křivku bez zlomu vodorovná horní plocha desky a svislá boční plocha?
1. Je křivka čtvrtkružnicí se středem $(40,0)$ a poloměrem $40\,\mathrm{mm}$?
1. Deska je široká $600\,\mathrm{mm}$ a protější hrana má stejný profil. Jaké má řídicí body?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Z definice $P(t)=(1-t)^2P_0+2t(1-t)P_1+t^2P_2$ dostáváme
   $$x(t)=40t^2,\qquad y(t)=80t(1-t)+40t^2=80t-40t^2.$$
   Pro $t=\frac12$ je to bod $(10,30)$.
1. Derivace je $P'(t)=(80t,\ 80-80t)$. Na začátku má směr $(0,80)$, tedy svislý, na konci $(80,0)$, tedy vodorovný. Obě plochy navazují bez zlomu.
1. Není. Bod $(10,30)$ má od středu $(40,0)$ vzdálenost $\sqrt{30^2+30^2}\approx 42{,}4\,\mathrm{mm}$, ne $40\,\mathrm{mm}$. Rozdíl je malý, ale kružnici touto křivkou přesně zapsat nejde.
1. Zrcadlíme podle přímky $x=300$, bod $(x,y)$ přejde do $(600-x,\ y)$. Stačí zobrazit řídicí body, vyjde $(600,0)$, $(600,40)$ a $(560,40)$.
```
