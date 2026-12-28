# Vektory a matice: tvar v CAD

```{admonition} O čem je tato přednáška
**Otázka z praxe.** V programu otočíte dílec o $90^\circ$ a posunete ho na místo v sestavě. Kolega provede tytéž dva kroky v opačném pořadí a dílec skončí jinde. Jak program tyto operace počítá a proč na pořadí záleží?

Po této přednášce budete umět

* počítat s vektory a násobit matice,
* zapsat soustavu rovnic i fyzikální zákon pomocí maticového součinu,
* přečíst z matice, co udělá s tvarem, a napsat matici pro změnu měřítka, zrcadlení a otočení,
* složit několik transformací do jediné matice, včetně posunutí,
* sestavit jednoduchou Bézierovu křivku a navázat dvě křivky bez zlomu.
```

https://youtu.be/cPrmTKdk3yk

Vektory a matice neslouží jen ke kreslení. V této přednášce a v přednáškách, které na ni navazují, je využijeme ještě ke dvěma věcem.

* Naučíme se efektivně pracovat s libovolně velkými soustavami rovnic.
* Naučíme se zobrazovat vektory na vektory, které nemusí mířit stejným směrem. To vede k novému typu fyzikálních veličin, k tenzorům.

````{prf:algorithm} K čemu ještě slouží lineární algebra
:class: dropdown

> **Motivace (podrobněji).**
>
> * V předchozích přednáškách jsme se seznámili s derivacemi, s nástroji umožňujícími převést fyzikální představu o procesech v materiálu do kvantitativní podoby, kdy dokážeme studované jevy kvantifikovat. V praxi však je analytické řešení těchto fyzikálních modelů realizovatelné pouze v nejjednodušších případech. Pro netriviální příklady používáme numerický přístup, který je v mnoha případech nakonec redukován na řešení soustavy rovnic. Tyto soustavy mají typicky obrovské množství rovnic a neznámých (i v jednoduchých aplikacích řádově desetitisíce nebo statisíce rovnic) a proto je nutné mít k dispozici nástroje, umožňující práci s takto obrovskými soustavami rovnic. V této přednášce si představíme nové objekty, matice, se kterými je libovolně velkou soustavu rovnic možno zapsat jako jeden součin tvaru $$AX=B.$$
> * V přednášce o vektorových polích naformulujeme rovnici vedení tepla jako rovnici, popisující fyzikální podstatu přenosu tepla v materiálu. Tento popis je ve vícerozměrných úlohách nutno zobecnit na dvourozměrný nebo trojrozměrný případ. Potom však u materiálu, který má v různých směrech různé vlastnosti, dochází k tomu, že odezva nemá stejný směr jako podnět. Například u vedení tepla je tok tepla dán směrem poklesu teploty jenom částečně. Vlivem vysoké vodivosti v podélném směru ve srovnání s příčným směrem však je tok tepla odkloněný částečně do podélného směru. Pro popis takového procesu tedy potřebujeme zobrazení, které dokáže změnit nejenom délku, ale i směr vektoru. Toto zobrazení je možné realizovat pomocí matic.

````

## Vektory

https://youtu.be/iK6KMeYeTcM

Výkres v počítači je seznam bodů a pravidel, jak je spojit. Bod v rovině zapisujeme dvojicí čísel, bod v prostoru trojicí.

Vektorem rozumíme uspořádanou $n$-tici objektů, pro které má smysl
operace sčítání a násobení číslem. Počet komponent v této $n$-tici se
nazývá dimenze vektoru. Tyto komponenty jsou zpravidla čísla nebo
skalární funkce. Aby se s vektory dalo rozumně pracovat, musí tvořit
vhodnou strukturu. Například operace musí mít neutrální prvek a
každý vektor musí mít opačný prvek.

```{prf:definition} Vektory, vektorový prostor
:nonumber:

Množinu $V$ uspořádaných $n$-tic  $(a_1, a_2,\dots, a_n)$ s operacemi sčítání a násobení reálným číslem
  definovanými
  $$\begin{gathered}  (a_1, a_2,\dots, a_n)+(b_1, b_2,\dots, b_n)=(a_1+b_1, a_2+b_2,\dots, a_n+b_n)\\    c\cdot (a_1, a_2,\dots, a_n)=(c\cdot a_1, c\cdot a_2,\dots,c\cdot a_n)  \end{gathered}$$
  pro všechna $c\in\mathbb R$ a $(a_1, a_2,\dots, a_n),(b_1, b_2,\dots, b_n)\in V$ nazýváme *vektorovým
    prostorem*. Prvky tohoto prostoru nazýváme *vektory*. Prvky $a_1, \dots, a_n$ nazýváme *složky vektoru* $(a_1,a_2,\dots, a_n)$. Číslo
  $n$ nazýváme *dimenze prostoru $V$*.
```

Vektorový prostor, jehož prvky jsou uspořádané $n$-tice reálných čísel označujeme $\mathbb R^n$.

Často pracujeme se sloupcovými vektory. Zápis je potom přehlednější. $$\begin{pmatrix}   1\cr-2\cr1 \end{pmatrix} + 3 \begin{pmatrix}   -1\cr5\cr2 \end{pmatrix} = \begin{pmatrix}   1-3\cr-2+15\cr1+6 \end{pmatrix} = \begin{pmatrix}   -2\cr13\cr7 \end{pmatrix}$$ 

Neutrálním prvkem vzhledem ke sčítání vektorů je *nulový vektor* $\vec o$, jehož
všechny komponenty jsou nulové. Vektor, ke kterému přičteme nulový
vektor, se nezmění.
$$\vec u +\vec o=\vec u$$

### Vektory v rovině a v prostoru

<div class='obtekat'>

```{figure} vektor.png
Modrý vektor je součtem ostatních tří vektorů. U černého vektoru je pravoúhlý trojúhelník pro výpočet délky pomocí Pythagorovy věty. Zdroj: Wikipedie.
```

</div>

Dvourozměrné vektory s komponentami danými reálnými čísly můžeme
reprezentovat graficky pomocí orientovaných úseček. Ve zvolené
soustavě souřadnic a při zvoleném výchozím bodu vektor znázorníme
takovou orientovanou úsečkou, že komponenty vektoru označují změnu
polohy v jednotlivých směrech. Sčítání vektorů 
odpovídá posunutí počátečního bodu druhého vektoru do koncového bodu
prvního vektoru a nahrazení dvou částečných posunutí jedním
celkovým. Je přirozené zavést délku vektoru $\vec u= \begin{pmatrix}   u_1\\u_2 \end{pmatrix}$ pomocí Pythagorovy věty vzorcem $|\vec u|=\sqrt{u_1^2+u_2^2}$. Násobení vektoru kladným číslem odpovídá
změně délky vektoru. Násobení záporným číslem odpovídá změně délky a
otočení směru.

### Lineární kombinace

Ze zadaných vektorů vytváříme další tak, že je vynásobíme čísly a výsledky sečteme.

```{prf:definition} Lineární kombinace
:nonumber:

Nechť $\vec u_1$, $\vec u_2$, $\dots$ $\vec u_k$ je
konečná posloupnost vektorů z vektorového prostoru $V$. Vektor
$\vec u$, pro který platí
$$
  \vec u=t_1\vec u_1+t_2\vec u_2+\cdots +t_k \vec u_k,
$$
kde $t_1$, $t_2$, $\dots$, $t_k$ jsou nějaká reálná čísla, se nazývá
*lineární kombinace* vektorů $\vec u_1$, $\vec u_2$, $\dots$, $\vec u_k$.
Čísla $t_1$, $t_2$, $\dots$, $t_k$ nazýváme *koeficienty lineární kombinace*.
```

**Příklad (souřadnice).** Každý vektor v rovině je lineární kombinací jednotkových vektorů $\vec e_1=(1,0)$ a $\vec e_2=(0,1)$ ve směru os. Například
$$(4,3)=4\,(1,0)+3\,(0,1)=4\vec e_1+3\vec e_2.$$
Souřadnice jsou tedy koeficienty lineární kombinace.

**Příklad (bod na úsečce).** Pro body $P_0$, $P_1$ a číslo $t$ od $0$ do $1$ leží bod $(1-t)P_0+tP_1$ na úsečce mezi nimi. Pro $t=0$ je to $P_0$, pro $t=1$ je to $P_1$ a pro $t=\frac12$ střed. Ve třetí části přednášky takto z několika bodů vytvoříme křivku.

````{prf:algorithm} Lineární závislost a nezávislost, báze
:class: dropdown

**Lineární závislost a nezávislost vektorů**

V $n$-rozměrném prostoru existuje $n$-tice vektorů, pomocí
nichž můžeme dostat libovolný vektor jako lineární kombinaci. Taková
$n$-tice se nazývá *báze*. Dá se ukázat, že bází je nekonečně mnoho a
pro zadanou bázi a vektor je vyjádření vektoru pomocí bázových
vektorů jednoznačné až na pořadí. Nejjednodušší báze je tvořena
jednotkovými vektory, které mají všechny komponenty kromě jedné
nulové. Například pro bázové vektory $\vec e_1=(1,0)$ a $\vec e_2=(0,1)$
dvourozměrného vektorového prostoru a pro vektor $\vec v=(4,3)$ platí
$$\vec v=(4,3)=(4,0)+(0,3) = 4 (1,0) +3 (0,1) = 4\vec e_1+3 \vec e_2.$$
Koeficienty lineární kombinace se nazývají souřadnice. Například
souřadnice vektoru $\vec v=(4,3)$ v uvažované bázi jsou
$\begin{bmatrix} 4\\3 \end{bmatrix}_{e_1,e_2}$. Pro bázové vektory $\vec \varepsilon_1=(2,1)$ a $\vec
\varepsilon_2=(0,1)$ platí
$$\vec v=(4,3)=2(2,1)+1(0,1)=2\vec \varepsilon_1+\vec \varepsilon_2$$
a souřadnice vektoru $\vec v=(4,3)$ v nové bázi jsou $\begin{bmatrix} 2\\1 \end{bmatrix} _{\varepsilon_1,\varepsilon_2}$. Tady vidíme
výhodu "pěkné volby" bázových vektorů v prvním případě. Tam jsou souřadnicemi přímo komponenty vektoru.

<div class='obtekat'>

\iffalse

```{figure} baze.png
Stejný modrý vektor vyjádřený ve dvou různých bázích ve 3D, v červené a fialové bázi. Bázové vektory volíme zpravidla jednotkové délky, na obrázku už jsou vynásobeny vhodnými konstantami tak, abychom jako lineární kombinaci obdrželi požadovaný vektor. Zdroj: Wikipedia.
```

\fi

</div>

Aby použití souřadnic mělo smysl, musí existovat jediná možnost jak daný vektor vyjádřit pomocí lineární kombinace zadaných bázových vektorů. Tato úloha se dá redukovat na úlohu, zda taková jednoznačnost existuje u nulového vektoru. Tím je motivována následující úvaha a z ní vyplývající definice.

Výsledkem triviální lineární kombinace, tj. lineární kombinace s
nulovými koeficienty, je nulový vektor.  Pro některé vektory můžeme
nulový vektor dostat i jako jinou lineární kombinaci, než je ta
triviální. Ukazuje se, že je důležité identifikovat tyto případy a pro
rozlišení toho, zda se nulový vektor dá nebo nedá vyjádřit jako
netriviální lineární kombinace zavedeme nové pojmy, lineární závislost
a nezávislost.

```{prf:definition} Lineární závislost a nezávislost
:nonumber:

Řekneme, že vektory $\vec u_1$, $\vec u_2$, $\dots$, $\vec u_k$ jsou
  *lineárně závislé*, jestliže existuje alespoň jedna
  netriviální lineární kombinace těchto vektorů, jejímž
  výsledkem je nulový vektor $\vec o$, tj. existují-li reálná čísla $t_1$,
  $t_2$, $\dots$, $t_k$, z nichž alespoň jedno je různé od nuly, taková,
  že platí
$$
    \vec o=t_1\vec u_1+t_2\vec u_2+\cdots +t_k \vec u_k.
$$
   V opačném případě říkáme, že vektory jsou *lineárně nezávislé*.
```


Platí následující.

* Vektory, které tvoří bázi, jsou lineárně nezávislé.
* Je-li vektorů větší počet, než je dimenze prostoru, jsou tyto vektory lineárně závislé.
* Je-li v posloupnosti vektorů některý vektor násobkem jiného vektoru nebo lineární kombinací ostatních vektorů, jedná se o lineárně závislou posloupnost vektorů.

Ve výše uvedených případech poznáme lineární závislost snadno. Mimo
tyto případy je to snadné pouze pro dvojici vektorů, které jsou
lineárně závislé právě tehdy když je jeden vektor násobkem druhého. V
tom případě říkáme, že vektory mají stejný směr. V ostatních případech
se lineární závislost a nezávislost naučíme posuzovat později při
výpočtu hodnosti.

````

## Matice a jejich součin

https://youtu.be/DY044M_RbVs

```{prf:definition} Matice
:nonumber:
 *Maticí řádu $m\times n$*  rozumíme schéma $$ A= \begin{pmatrix} a_{11}& a_{12}& a_{13}& \cdots{}& a_{1n}\\a_{21}& a_{22}& a_{23}& \cdots{}& a_{2n}\\\vdots{}& \vdots{}& {}& \ddots{}& \vdots{}\\a_{m1}& a_{m2}& \cdots{}& \cdots{}& a_{mn} \end{pmatrix}$$kde $a_{ij}$ pro $i=1..m$ a $j=1..n$ jsou reálná čísla nebo funkce. Množinu všech matic řádu $m\times n$, jejichž prvky jsou reálná čísla, označujeme symbolem $\mathbb R^{m\times n}$. Zkráceně zapisujeme též ${A=(a_{ij})}$.

Je-li $m=n$ nazývá se matice $A$ *čtvercová  matice*, jinak *obdélníková matice*. Je-li $A$ čtvercová matice, nazýváme prvky tvaru $a_{ii}$, tj. prvky, jejichž řádkový a sloupcový index jsou stejné, *prvky hlavní diagonály*.
```

Pro matice definujeme *sčítání* a *násobení číslem* stejně jako u vektorů,
tj. po složkách. Má potom smysl mluvit o lineární kombinaci matic. Tyto operace přirozeně
přebírají všechny důležité vlastnosti operace sčítání, jako jsou
asociativita, komutativita, existence neutrálního prvku nebo existence
opačného prvku.

V této fázi je vlastně jedno, jestli prvky jsou uspořádány jako
řádkový nebo sloupcový vektor nebo jako matice. Odlišení matic a
vektorů provedeme zavedením maticového součinu.

```{prf:definition} Součin matic
:nonumber:

  Buďte $A=(a_{ij})$ matice řádu $m\times n$ a $B=(b_{ij})$ matice
  řádu $n\times p$. *Součinem matic* $A$ a $B$
    (v tomto pořadí) rozumíme matici $G=(g_{ij})$ řádu $m\times p$,
  kde
$$
    g_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\cdots +a_{in}b_{nj}
$$
  pro všechna
  $i=1..m$, $j=1..p$. Zapisujeme $${G=AB}$$ (v tomto pořadí).
  
  Slovy: v $j$-tém sloupci matice $AB$ je lineární kombinace sloupců matice $A$, přičemž koeficienty této lineární kombinace jsou prvky z $j$-tého sloupce matice $B$.
```


Na maticový součin můžeme pohlížet i pomocí pojmů  známých z analytické geometrie. Prvky v součinu matic jsou skalárními součiny řádků první matice se sloupci druhé matice.

Maticový součin

  * je asociativní $$(AB)C=A(BC)=ABC,$$
  * je distributivní vzhledem ke sčítání $$A(B+C)=AB+AC\qquad \text {a}\qquad (B+C)A=BA+CA,$$
  * není však komutativní ($AB$ je obecně různé od $BA$, proto v předchozím máme roznásobování závorky zleva i zprava),
  * ale při násobení skalárem komutativní je:
  $$A(\lambda B)=\lambda (AB),$$
  kde $\lambda$ je reálné číslo a $A$ a $B$ jsou matice.

Můžeme tedy měnit uzávorkování, můžeme
roznásobovat závorky, nesmíme však měnit pořadí matic při násobení.

**Příklad (matice krát vektor).** Prvek výsledku je součet součinů řádku matice s vektorem,
$$\begin{pmatrix}2&1\\0&3\end{pmatrix}\begin{pmatrix}4\\5\end{pmatrix}=\begin{pmatrix}2\cdot4+1\cdot5\\0\cdot4+3\cdot5\end{pmatrix}=\begin{pmatrix}13\\15\end{pmatrix}.$$
Stejný výsledek dostaneme jako lineární kombinaci sloupců,
$$4\begin{pmatrix}2\\0\end{pmatrix}+5\begin{pmatrix}1\\3\end{pmatrix}=\begin{pmatrix}13\\15\end{pmatrix}.$$

**Příklad (na pořadí záleží).**
$$\begin{pmatrix}2&1\\0&3\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}1&2\\3&0\end{pmatrix},\qquad\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}2&1\\0&3\end{pmatrix}=\begin{pmatrix}0&3\\2&1\end{pmatrix}.$$

### Neutrální prvek maticového součinu

U každé operace nás zajímá neutrální prvek, což je prvek, který se v dané operaci nijak neprojeví. Třeba u sčítání čísel je neutrálním prvkem nula, při násobení čísel je neutrálním prvkem jednička. Pokud nějaký prvek potřebujeme zapsat ve tvaru součinu, zapíšeme ho jako součin sebe sama s jedničkou. To využijeme například při vytýkání ve kterém u vytýkaného prvku nefiguruje v některém členu druhý součinitel, jako třeba ve výpočtu $$3x^2+x=3x \cdot x + 1\cdot x = (3x+1)\cdot x.$$ Podobný neutrální prvek existuje i u násobení matic a trik podobný výše uvedenému využijeme později, až budeme mluvit o vlastních vektorech matice.

Neutrálním prvkem při násobení matic čtvercových  je čtvercová
matice, která má jedničky v hlavní diagonále a nuly mimo tuto
diagonálu. Tato matice se nazývá *jednotková matice* a označuje
$I$. Mají-li čtvercové matice $A$ a $I$ stejný počet řádků a sloupců,
platí $$AI=IA=A.$$ Například
$$I=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad I=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}.$$

````{prf:algorithm} Matice $3\times3$ a neutrální prvek podrobněji
:class: dropdown

Například pro matice $3\times 3$ je jednotková matice $$ I= \begin{pmatrix} 1&0&0\\ 0&1&0\\ 0&0&1 \end{pmatrix} .$$ Je-li $A$
matice $3\times 3$, kterou násobíme zprava maticí $I$, výsledná matice
$AI$ bude mít tři sloupce (matice $I$ má tři sloupce), v prvním
sloupci bude první sloupec matice $A$ (lineární kombinace sloupců
matice $A$ s koeficientem 1 pro první sloupec a koeficienty 0 pro
všechny další sloupce) atd. Jako výsledek součinu dostaneme přirozeně
matici $A$. Že stejný výsledek dostaneme i pro opačné pořadí v součinu
je možné pro nějaký konkrétní případ ověřit přímo a že toto funguje
obecně se nejsnáze ukáže, až si představíme operaci transponování
matice a její vztah k maticovému součinu.

````

### Soustava rovnic jako maticový součin

Pomocí matic je libovolně velkou soustavu rovnic možno zapsat jako jeden součin tvaru $$AX=B,$$ kde v matici $A$ jsou koeficienty u neznámých, ve sloupci $X$ neznámé a ve sloupci $B$ pravé strany. Například
$$\begin{aligned}2x_1+x_2&=13\\3x_2&=15\end{aligned}\qquad\text{zapíšeme jako}\qquad\begin{pmatrix}2&1\\0&3\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}13\\15\end{pmatrix}.$$
Pokud neznámá v některé rovnici chybí, je na jejím místě v matici nula. Řešit soustavu znamená najít vektor, který matice $A$ zobrazí na zadanou pravou stranu. Z příkladu výše víme, že zde je to vektor se složkami $4$ a $5$.

### Maticový součin a fyzikální zákony

Nejdůležitější aplikací maticového součinu je to, že pomocí maticového součinu je  možné vyjádřit zobrazení, kde na vstupu i na výstupu jsou vektorové veličiny. To umožní rozšířit fyzikální zákony na anizotropní látky (různé vlastnosti v různých směrech, například dřevo nebo obecně látky vykazující uspořádanou strukturu). Kromě fyzikálních veličin, které mají číselnou hodnotu (skaláry) nebo číselnou hodnotu a směr (vektory) tak získáváme další fyzikální veličiny, tenzory. Více v přednášce o anizotropii.

Je-li druhá matice v součinu sloupcový vektor $\vec u$, je výsledkem maticového součinu matice $A$ a tohoto vektoru opět sloupcový vektor $A\vec u$. Matici je tedy možné chápat jako zobrazení, kdy vektoru $\vec u$ je přiřazen vektor $\vec v$ vztahem $$\vec v = A\vec u.$$ Tento vztah je možné chápat jako přímé rozšíření vztahu pro přímou úměrnost mezi veličinami. Zobecnění je v tom, že obě veličiny mezi nimiž je vztah úměrnosti jsou vektorovými veličinami a konstanta úměrnosti je matice. Ve fyzice tato matice mívá ještě některé speciální vlastnosti související například s tím, že fyzikální zákony nezávisí na volbě souřadné soustavy a proto se takové matice nazývají **tenzory** (přesněji tenzory druhého řádu). Používáme je pro popis zobrazení mezi vektory, které nezachovává směr vektoru. Například studium transportních dějů v anizotropních materiálech (tj. například vedení tepla ve dřevě nebo difuze ve dřevě).

````{prf:algorithm} Lineární kombinace v numerických výpočtech
:class: dropdown

**Příklad.** Lichoběžníkové pravidlo   $$
    \int_a^bf(x)\,\mathrm dx\approx \frac h2\Bigl(
    {y_0}+2y_1+2y_2+\cdots+2y_{n-1}+{y_n}\Bigr).
  $$  
ukazuje, že určitý integrál je možno aproximovat lineární kombinací
funkčních hodnot na pravidelné mřížce rozdělující obor integrace. Koeficienty lineární kombinace jsou dvojky s výjimkou prvního  a posledního koeficientu, které jsou jednotkové. Existují i další aproximační vzorce, které používají jiné koeficienty a jsou založeny například na aproximaci funkce parabolami namísto přímek.

**Příklad.** V metodě konečných diferencí (viz kapitola o numerických postupech)  se derivace aproximují výrazy, které jsou lineární kombinací po sobě jdoucích funkčních hodnot hledané funkce na pravidelné mřížce délky $h$. Pro konkrétnost, pro první derivaci máme
$$\frac{\mathrm df}{\mathrm dx}\approx\frac{f(x+h)-f(x-h)}{2h} =\frac 1{2h}f(x+h)-\frac 1{2h}f(x-h), $$
a pro druhou derivaci
\dm$$ \frac{\mathrm d^2f}{\mathrm dx^2}\approx\frac{f(x-h)-2f(x)+f(x+h)}{h^2}=\frac{1}{h^2} f(x-h) - \frac{2}{h^2} f(x) + \frac{1}{h^2} f(x+h).$$

https://youtu.be/4jqBoskZ9Ak

**Derivace diskrétní funkce**

Z numerické aproximace derivace víme, že derivace umíme aproximovat výrazy, které jsou lineární kombinací po sobě jdoucích funkčních hodnot hledané funkce na pravidelné mřížce délky $h$. Toto je možné vyjádřit pomocí maticového součinu. Pro konkrétnost, pro druhou derivaci aproximujeme pomocí tří po sobě jdoucích hodnot v ekvidistantních krocích vzorcem 
$$ f''(x)\approx\frac{1}{h^2} f(x-h) - \frac{2}{h^2} f(x) + \frac{1}{h^2} f(x+h).$$
Tento vztah  můžeme chápat jako lineární kombinaci hodnot 
$$\frac 1{h^2}, \quad -\frac{2}{h^2}, \quad \frac 1{h^2}$$ s koeficienty 
$$f(x-h), \quad f(x), \quad  f(x+h).$$ Pokud je například funkce $f(x)$ na intervalu $I$ dána funkčními hodnotami $f(x_1)$, $f(x_2)$, $f(x_3)$, $f(x_4)$, $f(x_5)$ v bodech rovnoměrně rozmístěných ve vzdálenosti $h$ od sebe, můžeme vypočítat druhé derivace $f''(x_2)$, $f''(x_3)$ a $f''(x_4)$ pomocí vztahů 
$$ f''(x_2)\approx\frac{1}{h^2} (f(x_1) - 2 f(x_2) +  f(x_3))$$
$$ f''(x_3)\approx\frac{1}{h^2} (f(x_2) - 2 f(x_3) + f(x_4))$$
a
$$ f''(x_4)\approx\frac{1}{h^2} (f(x_3) - 2 f(x_4) +  f(x_5)).$$
Tyto tři rovnice je možno zapsat jediným vztahem pomocí 
maticového násobení 
$$\begin{pmatrix}f''(x_2)\\f''(x_3)\\f''(x_4)\end{pmatrix} =\frac 1{h^2}\begin{pmatrix} 1 & -2 & 1& 0& 0\\0& 1 & -2 & 1& 0\\0& 0 & 1  & -2 & 1\\\end{pmatrix}\begin{pmatrix}f(x_1)\\f(x_2)\\f(x_3)\\f(x_4)\\f(x_5)\end{pmatrix}.$$
Proto matice 
$$\begin{pmatrix}-2 & 1& 0& 0 & 0\\1 & -2 & 1& 0& 0\\0& 1 & -2 & 1& 0\\0& 0 & 1  & -2 & 1\\0& 0& 0 & 1  & -2 \\\end{pmatrix}$$
hraje důležitou roli v numerické matematice při numerickém modelování fyzikálních dějů. Až na první a poslední řádek se jedná o matici, která umí zprostředkovat numerické  derivování funkce. První a poslední řádek se přidávají, aby matice získala čtvercový tvar a jistou míru symetrie. (Symetrickým maticím se věnuje následující přednáška.) Tyto dva přidané řádky se uplatní při formulaci okrajových podmínek definujících chování funkce na koncích intervalu.
Pomocí maticového součinu dokážeme reprezentovat libovolné zobrazení, které zachovává součet a násobení konstantou, mezi něž derivování patří. Jiný přístup k maticové formulaci derivace, k derivování na množině polynomů, si ukážeme ve cvičení.

````

(pr-matice-model-migrace-a-markovovy-retezce)=
````{prf:algorithm} Model migrace a Markovovy řetězce
:class: dropdown

**Model migrace jako přepínání stavů**

\iffalse 

<div class='obtekat'>

```{figure} city.jpg
Markovovy řetězce umožňují modelování situací, ve kterých dochází k přepínání stavů. Například migrace mezi městem a venkovem. Zdroj: pixabay.com
```

</div>

\fi

Na příkladě si ukážeme, kdy je přirozené pracovat s lineárními
kombinacemi vektorů. Pokusíme se na jednoduchém modelu migrace mezi
městem a venkovem demonstrovat přístup, který se používá v případech,
kdy je možné rozdělit jednotlivé části systému do konečného počtu
navzájem disjunktních stavů a jednotlivé části mohou měnit svůj stav,
přičemž pravděpodobnost změny je dána pouze současným stavem a ne
například historií předchozích stavů. Aplikace zahrnují například
modelování vegetace na stanovištích (zájmová oblast je rozdělena na
stanoviště a ke každému stanovišti je přiřazen převažující typ
vegetace), pro modelování změn druhového složení v lese nebo v
krajině, ale i v hydrologických modelech, předpovědi počasí a
jinde. Základní model má řadu rozšíření a ukážeme si jej jen v
nejjednodušší formě a na případě dvou stavů.

**Slovní formulace:** Každý rok měříme velikosti populací ve městě a na
venkově. Na počátku $60\%$ populace žije ve městě a $40\%$ na venkově. Každý
rok zůstane $95\%$ městské populace ve městě a $5\%$ se stěhuje na
venkov. Podobně $97\%$ obyvatelstva venkova zůstává a $3\%$ se stěhuje
do města.

**Matematický model:**
Procentuální složení zaznamenáváme ve formě
vektoru. Na počátku bude $$ \vec q_0= \begin{pmatrix}
  0.6 \\ 0.4
\end{pmatrix}.
$$
Po jednom roce je rozložení populace dáno vektorem
$$ \vec q_1= \begin{pmatrix}
  0.95 \\ 0.05 
\end{pmatrix}
0.6 + \begin{pmatrix}
  0.03 \\ 0.97
\end{pmatrix}
0.4 .
$$
Intenzita migrace jednotlivými směry je ve sloupcových vektorech na
pravých stranách. Koeficienty v této lineární kombinaci jsou
koeficienty vektoru $\vec q_0$.

Podobně, rozložení po dvou letech bude dáno lineární kombinací s
koeficienty, danými vektorem $\vec q_1$.  Pokud bychom potřebovali
znát rozložení populace po $k$ letech, situace se komplikuje. Dostali
bychom rekurentní vzorec, který je nutno stále opakovat. Pro
odstranění tohoto nepohodlí se zavádí pojem matice, viz níže.

**Markovovy řetězce**

\iffalse 

<div class='obtekat'>

```{figure} city.jpg
Markovovy řetězce umožňují modelování situací, ve kterých dochází k přepínání stavů. Například migrace mezi městem a venkovem. Zdroj: pixabay.com
```

</div>

\fi

Budeme pokračovat v příkladě s migrací. Viděli jsme, že po jednom roce je tedy rozložení populace dáno vektorem
$$ \vec q_1=0.6 \begin{pmatrix}  0.95 \\ 0.05 \end{pmatrix}+0.4\begin{pmatrix}  0.03 \\ 0.97\end{pmatrix}.$$
Koeficienty vektoru $\vec q_0=\begin{pmatrix}  0.6\\0.4\end{pmatrix}$ jsou koeficienty v této lineární kombinaci.
To lze zapsat jako maticový součin
$$ \vec q_1= \begin{pmatrix}   0.95 & 0.03 \\ 0.05 & 0.97 \end{pmatrix} \begin{pmatrix}  0.6\\0.4\end{pmatrix}.$$
Pro další rok tento postup opakujeme. 
Pro matici $A=\begin{pmatrix}   0.95 & 0.03 \\ 0.05 & 0.97 \end{pmatrix}$
platí $$\vec q_1=A\vec q_0.$$
Je-li $\vec q_k$ vektor charakterizující rozložení po $k$ letech, rozložení v následujícím roce získáme ze vztahu
$$\vec q_{k+1}=A\vec q_k.$$
Pro stav po dvou letech platí
$$\vec q_2=A\vec q_1=A(A \vec q_0)=(AA)\vec q_0=A^2 \vec q_0.$$
Po $k$ letech je rozložení populace dáno vektorem $$\vec q_k=A^k \vec q_0.$$
Pokud pro některý vektor $\vec q$ platí $$\vec q=A\vec q$$ znamená to, že systém je
ve stacionárním stavu a procentuální zastoupení stavů se
nemění. Například v našem modelu to znamená, že počet lidí
přestěhovaných z města do vesnice je stejný jako počet lidí
přestěhovaných opačným směrem. Tento stacionární stav se dá najít opakovanými iteracemi z náhodného výchozího stavu. [Online výpočet.](https://sagecell.sagemath.org/?z=eJxztM1NLCnKrNCIjjbQszTVMdAzMI7VAbINQGxL89hYTV6uCLgiAz0zoLBJrKZeSVFiXnFBfnGqBlBBcUZ-uYajXp5GSmZ6ZkmxrZEmTDACTTDC1lErggw5sGBGSW6OhpKenp5CYkmKAog2NDBQSEnMObrw8NrkDIXMktSixOTDa5VAOtLyixQyFTLzFIAOTU9V0AAq1bTi5VIAAqhFOOwzw-MWAnIAy25f0Q==&lang=sage&interacts=eJyLjgUAARUAuQ==)

Takový rekurentní vzorec je možno chápat jako jakýsi stavový automat,
který řídí přepínání mezi dvěma stavy (obyvatel města, obyvatel
vesnice). V matematice se nazývá *Markovův řetězec*. Protože uvnitř
matice jsou pravděpodobnosti a v každém sloupci vždy nastane právě
jeden z jevů, který tyto pravděpodobnosti reprezentují, je součet
čísel v každém sloupci matice roven jedné. V obecných stavových
modelech, kde se nepracuje s pravděpodobností, jako je například
Leslieho model růstu populace níže, tato podmínka platit nemusí.

(Podle D. Lay, Linear algebra. Markovovy řetězce viz též Wikipedie,
ale pozor: někdy se místo zde představeného zápisu používá zápis s
řádkovým vektorem nalevo od matice popisující změnu stavů.)

````

(pr-matice-rust-populace-leslieho-matice)=
````{prf:algorithm} Růst populace pomocí Leslieho matice
:class: dropdown

**Růst populace pomocí Leslieho matice**

\iffalse 

<div class='obtekat'>

```{figure} potkan.jpg
Patrick Holt Leslie (1900-1972) roku 1945 publikoval v časopisu Biometrika On the use of matrices in certain population mathematics. V něm sestavil a analyzoval model růstu počtu samic v populaci potkanů (Rattus norvegicus); jeho model ovšem může být stejně dobře použit pro lidskou nebo jinou populaci. Zdroj: pixabay.com
```

</div>

\fi

Leslieho model používá matice pro modelování vývoje populace, který
zohledňuje věkovou strukturu populace. Model předpokládá, že populace
je rozdělena do několika věkových kategorií a v každé kategorii je
dána pravděpodobnost dožití se do další kategorie a průměrný počet
potomků. Situace je podobná jako u Markovova řetězce s tím, že
nenulový prvek matice bude jenom tam, kde dochází k přesunu do další
věkové kategorie nebo tam, kde kumulujeme počet nově narozených
jedinců v nejnižší věkové kategorii pro jednotlivé věkové skupiny
rodičů.

Příslušný model například pro populaci rozdělenou do tří věkových
kategorií by byl dán rovnicí $$\begin{pmatrix} x_1(k+1) \\ x_2(k+1) \\ x_3 (k+1) \end{pmatrix}= \begin{pmatrix}   f_1 & f_2 & f_3 \\ p_1 & 0 & 0\\ 0 & p_2 & 0 \end{pmatrix} \begin{pmatrix} x_1(k) \\ x_2(k) \\ x_3 (k) \end{pmatrix} $$

Opakovaným násobením získáme věkovou strukturu populace v další
generaci a toto se opakuje podobně jako u Markovova řetězce.

Původně byl Leslieho model odvozen pro modelování populace samic, dá se
však adaptovat na populaci obecně.

Další informace:

* [Z. Pospíšil, Maticové populační modely](http://portal.matematickabiologie.cz/index.php?pg=analyza-a-modelovani-dynamickych-biologickych-dat--maticove-populacni-modely--prolog--leslieho-model-rustu-populace#pro14)

````

(pr-matice-analyza-siti-a-toku)=
````{prf:algorithm} Analýza sítí a toků v sítích
:class: dropdown

**Analýza sítí a toků v sítích**

<div class='obtekat'>

\iffalse

```{figure} food-web.png
Jednoduchý potravní řetězec. Zdroj: https://linearalgebraapplications19.wordpress.com/2019/04/29/food-webs/
```

\fi

</div>

Matice je možné použít k analýze sítí a toků v sítích, kdy sítí rozumíme například potravní řetězec, kaskádu chemických a biochemických reakcí představujících metabolismus živého organismu a podobně. Matice umožňují hledat v sítích zákonitosti a vazby, umožňují modelovat toky mezi uzly v sítích, umožňují provádění experimentů v počítači namísto laboratoře. To zrychluje, zlevňuje a zefektivňuje práci a umožňuje automatizaci a hlubší studium.

Jednoduchá ukázka potravní sítě je na obrázku a tato síť by se dala charakterizovat maticí 
$$A=\begin{pmatrix}
0&1&0&0&0&0&0\\
0&0&0&0&0&0&0\\
0&1&0&0&0&0&0\\
0&1&1&0&1&0&0\\
0&1&1&0&0&0&0\\
1&0&0&1&0&0&0\\
1&0&0&0&1&1&0
\end{pmatrix}$$
Je-li například vektor $v$ sloupcový vektor ze samých jedniček, potom vektor $Av$ udává počet přímých potravních zdrojů pro každý druh v řetězci. Podobně, vektor $A^2v$ udává počet nepřímých potravních zdrojů přes jednoho zprostředkovatele. Více viz [blogový zápisek Food Webs.](https://linearalgebraapplications19.wordpress.com/2019/04/29/food-webs/)

Analogicky bývají studovány metabolické sítě, kde místo vztahů jsou chemické reakce a prvky matice označují, které produkty v jakém množství vstupují do těchto reakcí (stoichiometrické koeficienty). Je-li $X$ sloupcový vektor označující množství jednotlivých metabolitů, $v$ sloupcový vektor označující rychlosti jednotlivých reakcí a $A$ matice stoichiometrických koeficientů, platí
$$\frac{\mathrm dX}{\mathrm dt}=Av,$$
kde derivaci  vektoru chápeme po složkách jako vektor sestavený z derivací jednotlivých komponent. Viz například [Basic concepts and principles of stoichiometric modeling of metabolic networks](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4671265/)

Reálné sítě mají tisíce uzlů a tisíce vztahů mezi nimi a není možné je studovat jinak, než matematickými metodami. Například [model *Escherichia Coli*](http://bigg.ucsd.edu/models/iJO1366), hojně studované bakterie, obsahuje 1805 metabolitů, 2583 reakcí a 1367 genů. Matice umožňují studovat nejenom vztahy ale i intenzitu toku mezi jednotlivými metabolity a umožní studovat vliv vnějších zásahů, například knokautování některých genů nebo umístění bakterie do anaerobního prostředí. V příkladě s potravním řetězcem například můžeme (po dodání dalších informací do modelu) určit, jakým procentem se jednotlivé složky potravy podílí na celkovém jídelníčku a jak se toto složení změní při odstranění nějaké složky potravy. 

````

## Matice jako transformace tvaru

https://youtu.be/7NH8p323zxo

Nyní se na zobrazení pomocí matice podíváme očima geometra, očima materiálového inženýra se na něj podíváme v přednášce o anizotropii. Matici budeme chápat jako objekt, který je možné vynásobit s vektorem a získat jiný vektor. V určitém smyslu jde tedy o zobrazení, kdy vzory i obrazy jsou vektory.

manimp:MatrixMultiplication|Nejdůležitější rolí matic v materiálovém inženýrství je jejich schopnost jistým způsobem transformovat vektory (body) prostoru. Přesněji, zobrazení zachovává rovnoběžnost a dělicí poměr. Rovnoměrně rozmístěná mřížka se zobrazí zase na rovnoměrně rozmístěnou mřížku. (První část prezentace).

<div class='obtekat'>

```{figure} transformace.png

Příklad transformace dané maticí. Zachovává se například rovnoběžnost a středy úseček. Přímky se zobrazují na přímky.
```

```{figure} domecek.png

Transformace 3D objektu do roviny pomocí matice. Koeficienty matice můžou realizovat libovolné natočení.
```

</div>

Je-li $A$ čtvercová matice, můžeme každému vektoru $\vec q$ přiřadit vektor
$Y=A\vec q$ a tím definovat zobrazení $n$-rozměrného prostoru do sebe. Dá
se ukázat, že takto dostaneme všechna zobrazení, která zobrazují úsečky na úsečky, počátek nechávají v počátku  a jsou pěkná v tom smyslu, že zachovávají středy úseček, rovnoběžnost a lineární kombinaci vektorů. [Ukázka zobrazení ve 2D](https://sagecell.sagemath.org/?z=eJxtUU9LwzAUvxf6HQIe1nTPrd2mByGH7SIeCqV4K51kNXPR2FfSON0-vUk71ooN5JGX37_wcjyjPrEgjyAqII8vNbY1mt1BPLt3p663GPW9NfvkRsufIM8XLTuCReGATQ_EsJyvOmi-bEFzEIazWs6Xvpf2xBKboIXodgGNrC5N2N9bl9H7AXvr8skNqTW-i49S-F42lgC3veSPKwzSWiONhjsb39ujJgmRFcnXsIEUMsjCFNIwKx58j9iFO83PJ5Yn4VGUBnUgKXEi6URHN9uiIz4lj6xGWZmgkwApUaFmEy1eJ0AaeRZsFdFpjer0htU4i6v6wJn9GDpVshJjJNrH2T3tItuHXEOu_J36Ev8FXf5FspdKsWf9JQbho_rmgN8kSAZdYO2sqqntYF40NxJZTH8BrAC_iQ==&lang=sage&interacts=eJyLjgUAARUAuQ==).

```{prf:remark} Jak číst matici
:nonumber:
V prvním sloupci matice je obraz vektoru $(1,0)$ a ve druhém sloupci obraz vektoru $(0,1)$. Obrazy ostatních bodů jsou lineární kombinace těchto sloupců.
```

Stačí tedy vědět, kam se zobrazí dva jednotkové vektory, a umíme matici napsat. Jednotkový čtverec se zobrazí na rovnoběžník, jehož strany jsou sloupce matice.

|Transformace|Matice|Obraz bodu $(x,y)$|
|:---|:---:|:---:|
|změna měřítka, $a$krát vodorovně a $b$krát svisle|$\begin{pmatrix}a&0\\0&b\end{pmatrix}$|$(ax,by)$|
|zrcadlení podle osy $x$|$\begin{pmatrix}1&0\\0&-1\end{pmatrix}$|$(x,-y)$|
|zrcadlení podle osy $y$|$\begin{pmatrix}-1&0\\0&1\end{pmatrix}$|$(-x,y)$|
|zkosení ve směru osy $x$|$\begin{pmatrix}1&s\\0&1\end{pmatrix}$|$(x+sy,y)$|
|otočení o $90^\circ$ proti směru hodin|$\begin{pmatrix}0&-1\\1&0\end{pmatrix}$|$(-y,x)$|

Zrcadlení použijeme třeba pro levou a pravou bočnici skříňky. Druhou bočnici není třeba kreslit znovu, stačí jedna matice.

```{admonition} Otázka
:class: tip
Co udělá s jednotkovým čtvercem matice $\begin{pmatrix}2&1\\0&1\end{pmatrix}$?
```

```{admonition} Odpověď
:class: dropdown
Vodorovná strana $(1,0)$ přejde na $(2,0)$, svislá strana $(0,1)$ na $(1,1)$. Čtverec se zobrazí na rovnoběžník s vrcholy $(0,0)$, $(2,0)$, $(3,1)$ a $(1,1)$. Je dvakrát delší a zkosený doprava.
```

(pr-matice-perspektiva)=
````{prf:algorithm} Zobrazení mezi různými dimenzemi, perspektiva
:class: dropdown

Podobně je možné definovat i zobrazení mezi prostory jiných dimenzí. Například [projekce 3D objektu do 2D](https://sagecell.sagemath.org/?z=eJx9UbFugzAU3JH4B492MQFDSSUkDyytOmTtYlkVSklricapQTTp1_fZJqQhqEgY37u75-dj-NHmxLFIaSqpYOPKYE1XBWWrtd15DBwJgxdryN-4gIISIFeCSYl22iCF1B4NlpcoQkIUSf6PJAzCYFP3attw8Vn3Rh2xsAO4EeBI-EpC0UT5kpsD5rmiLq4FKva2mCWZ3c94Wxl56iQ3fpZ0X6bHGTkPNuGFo84cNPLqq5I1uHvbKCobhQ-gDAMEj4uWi-puaLa9NliRS2Zj7BJZuxU_b574Qbend73HjhQl_Cu0U23LH-u2a4jXTR1cgBnN6b0czxvbRLM-aaTKLFIy8vABYAFvzJbaL_jX5Vzopd2H_sYV-QPATFHdHeC6rwaS0JwBPjbd6PwFZwa9tw==&lang=sage&interacts=eJyLjgUAARUAuQ==). Protože zobrazení zachovává rovnoběžnost, není možné takto jednoduše obdržet například perspektivu. Protože se zachovává počátek, není možné zahrnout ani posunutí. V obou případech si pomáháme trikem, že [přidáme další souřadnici](https://sagecell.sagemath.org/?z=eJxtkc9Og0AQh-8kvMMkHspagmD8c9qz8dCbtw1ptjC2I3SH7AIK7-RT-GJuu02r0QObAb6Z78cwzmwnmag8zctUFaez8Gee3adF9nCowr1_J-JoJfe6t_SRqAOd5tljIHx1HyhPlwKuwHNUIXTsBjPEURzxxup5Wu94L1Wyuh6x6tkmipSXkvKOohQCXtkCARkYD9HKOLqCzlKt9whvWBuqmgHedMPQW-wJGt53bND0A2iYyTXaIHgFb9EYAseD1YcuhHEy2vGG_CAXwn19ntOFbFId09yQug2RjlV5yXT5hFMwHLFGP7FmaLTtcXbNVO0u2iyOnldPsmMyfRK6U6i4ZSsXFutFCo5mlHe5WHbcTls2_1O67XZa-h2LZUsG_4NEUPlrGXTHBZ4FZ3bTDvgbDt4T_kptK1_sgD-kf3rdjt8hWWUmqWlLvZO34vQ08SN9p-v8311bv2WWhfgGgVHIOg==&lang=sage&interacts=eJyLjgUAARUAuQ==), více viz Wikipedie a heslo [Grafické transformace](https://cs.wikipedia.org/wiki/Grafick%C3%A9_transformace) nebo [Camera matrix](https://en.wikipedia.org/wiki/Camera_matrix).

````

### Otočení o libovolný úhel

https://youtu.be/7vyBwmZZ3Pg

<div class='obtekat'>

```{figure} otoceni.png
Jednotkové vektory ve směru os pootočíme o úhel $\theta$ a výsledek vyjádříme jako lineární kombinaci původních vektorů.
```

</div>

Ve dvourozměrném vektorovém prostoru uvažujme jednotkové vektory ve směru souřadných os $\vec e_1=(1,0)$ a $\vec e_2=(0,1)$.
Pokud pootočíme vektory o úhel $\theta$ v kladném směru, mají pootočené vektory $\vec f_1$, $\vec f_2$ souřadnice
$$\vec f_1=(\cos \theta,\sin\theta)$$ (plyne přímo z definice funkcí sinus a kosinus na jednotkové kružnici) a
$$\vec f_2=(-\sin\theta,\cos\theta)$$ (plyne z předchozího přičtením úhlu $\frac\pi 2$ a využitím identit $\cos\left(\theta+\frac\pi 2\right)=-\sin\theta$ a $\sin\left(\theta+\frac\pi 2\right)=\cos\theta$). Pomocí lineární kombinace můžeme psát
$$
\begin{aligned}
\vec f_1&=\cos(\theta) \vec e_1 +\sin(\theta)\vec e_2,\\
\vec f_2&=-\sin(\theta)\vec  e_1 +\cos(\theta)\vec e_2.
\end{aligned}
$$

Pootočené vektory zapíšeme do sloupců a dostaneme matici otočení.

Matice $$R_\theta=\begin{pmatrix}  \cos\theta & -\sin \theta\\  \sin\theta & \cos\theta\end{pmatrix}$$
zobrazí vektory $e_1=(1,0)$ a $e_2=(0,1)$ na
$$\begin{pmatrix}  \cos\theta & -\sin \theta\\  \sin\theta & \cos\theta \end{pmatrix}\begin{pmatrix}  1\\0\end{pmatrix} = \begin{pmatrix}  \cos\theta \\  \sin\theta\end{pmatrix}$$
a
$$\begin{pmatrix}  \cos\theta & -\sin \theta\\  \sin\theta & \cos\theta \end{pmatrix}\begin{pmatrix}  0\\1\end{pmatrix} = \begin{pmatrix}  -\sin\theta \\  \cos\theta\end{pmatrix}.$$
Proto matice $R_\theta$ definuje zobrazení, které pootočí rovinu o úhel
$\theta$ a nazývá se matice rotace. Matice malých rotací je (použitím
lineární aproximace $\sin\theta\approx \theta$ a $\cos \theta\approx 1$
v okolí nuly)
$$R_{\theta,0}=\begin{pmatrix}  1 & - \theta\\  \theta & 1\end{pmatrix}.$$
Tuto matici budeme potřebovat při studiu deformace při odvození matematického popisu malých deformací.

**Příklad.** Pro $\theta=30^\circ$ je $\cos\theta\approx 0{,}866$ a $\sin\theta=0{,}5$. Roh desky v bodě $(800,0)$ se po otočení kolem počátku dostane do bodu $(800\cdot 0{,}866;\ 800\cdot 0{,}5)\approx(693;\ 400)$.

````{prf:algorithm} Malé pootočení vektoru
:class: dropdown

Je-li úhel $\theta$ malý, platí $\sin\theta\approx\theta$, $\cos\theta\approx 1$ a dostáváme
$$
\begin{aligned}
\vec f_1&= (1,\theta) = \vec e_1 +\theta\vec  e_2,\\
\vec f_2&= (-\theta,1) = -\theta\vec e_1 +\vec e_2.
\end{aligned}
$$

````

### Skládání transformací

Provedeme-li na bod $\vec x$ nejprve transformaci $A$ a na výsledek transformaci $B$, dostaneme
$$B(A\vec x)=(BA)\vec x.$$
Dvě transformace tedy nahradí jediná matice, a to součin $BA$. **Transformace provedená jako první stojí vpravo**, nejblíže vektoru.

Program tak nemusí na každý bod modelu použít deset matic za sebou. Vynásobí je jednou předem a na statisíce bodů použije jen výsledek.

## Posunutí a homogenní souřadnice

Matice nechává počátek na místě, protože násobení nulového vektoru dá nulový vektor. Posunutí počátek přemístí, a proto se maticí $2\times2$ zapsat nedá. Chceme ale mít všechny operace v jednom tvaru, abychom je mohli skládat násobením. Pomůže malý trik. K bodu $(x,y)$ připíšeme třetí složku $1$.

```{prf:definition} Homogenní souřadnice, matice posunutí
:nonumber:
Bod $(x,y)$ zapíšeme sloupcovým vektorem se složkami $x$, $y$, $1$. Posunutí o $a$ ve směru osy $x$ a o $b$ ve směru osy $y$ je potom násobení maticí
$$\begin{pmatrix}1&0&a\\0&1&b\\0&0&1\end{pmatrix}\begin{pmatrix}x\\y\\1\end{pmatrix}=\begin{pmatrix}x+a\\y+b\\1\end{pmatrix}.$$
```

Ostatní transformace doplníme řádkem a sloupcem jednotkové matice. Otočení o $90^\circ$ a posunutí o $(2,0)$ mají matice
$$R=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix},\qquad P=\begin{pmatrix}1&0&2\\0&1&0\\0&0&1\end{pmatrix}.$$

(pr-matice-otoceni-a-posunuti-na-poradi-zalezi)=
**Příklad (pořadí operací).** Kam se dostane bod $(1,0)$, když ho otočíme o $90^\circ$ a posuneme o $(2,0)$? A kam v opačném pořadí?

**Řešení.** Nejprve otočení, potom posunutí:
$$PR=\begin{pmatrix}0&-1&2\\1&0&0\\0&0&1\end{pmatrix},\qquad PR\begin{pmatrix}1\\0\\1\end{pmatrix}=\begin{pmatrix}2\\1\\1\end{pmatrix}.$$
Nejprve posunutí, potom otočení:
$$RP=\begin{pmatrix}0&-1&0\\1&0&2\\0&0&1\end{pmatrix},\qquad RP\begin{pmatrix}1\\0\\1\end{pmatrix}=\begin{pmatrix}0\\3\\1\end{pmatrix}.$$
V prvním případě skončí bod v $(2,1)$, ve druhém v $(0,3)$. Otáčíme totiž kolem počátku. Dílec, který jsme předtím odsunuli, opíše velký oblouk.

```{figure} poradi.png
Stejný dílec po otočení o 90° a posunutí o dvě jednotky doprava. Vlevo nejprve otočení, vpravo nejprve posunutí. Bod $(1,0)$ je vyznačen kolečkem.
```

(pr-matice-otoceni-kolem-zvoleneho-bodu)=
**Příklad (otočení kolem zvoleného bodu).** Jak otočit dílec o $90^\circ$ kolem jeho rohu $S=(2,0)$, a ne kolem počátku?

**Řešení.** Posuneme roh do počátku, otočíme a posuneme zpět. Matice píšeme odprava v pořadí, v jakém operace provádíme,
$$\begin{pmatrix}1&0&2\\0&1&0\\0&0&1\end{pmatrix}\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}\begin{pmatrix}1&0&-2\\0&1&0\\0&0&1\end{pmatrix}=\begin{pmatrix}0&-1&2\\1&0&-2\\0&0&1\end{pmatrix}.$$
Kontrola: bod $(2,0)$ se zobrazí na $(0+2,\ 2-2)=(2,0)$. Roh tedy zůstal na místě. Volba středu otáčení v programu znamená právě tento výpočet.

V prostoru je postup stejný, jen body mají čtyři složky a matice jsou řádu $4\times4$. Čtvrtá složka navíc umožní i perspektivu, tedy zmenšování vzdálených předmětů.

(pr-matice-bezierova-krivka)=
## Bézierova křivka

Oblé hrany neukládá program jako tisíce bodů. Uloží jen několik *řídicích bodů* a křivku z nich dopočítá lineární kombinací. Křivky pojmenované po Pierru Bézierovi vznikly pro návrh automobilových karoserií. Dnes je najdete v CAD, v grafických programech i v písmech.

```{prf:definition} Kvadratická Bézierova křivka
:nonumber:
Křivka s řídicími body $P_0$, $P_1$, $P_2$ je množina bodů
$$P(t)=(1-t)^2P_0+2t(1-t)P_1+t^2P_2,\qquad 0\leq t\leq 1.$$
```

Koeficienty jsou nezáporné a jejich součet je $\bigl((1-t)+t\bigr)^2=1$. Bod křivky je tedy vážený průměr řídicích bodů. Pro $t=0$ má všechnu váhu $P_0$, pro $t=1$ bod $P_2$. Bod $P_1$ křivku k sobě přitahuje, ale křivka jím obecně neprochází.

**Příklad.** Najděte křivku s řídicími body $P_0=(0,0)$, $P_1=(1,2)$, $P_2=(3,0)$ a její bod pro $t=\frac12$.

**Řešení.** Po složkách dostáváme
$$\begin{aligned}x(t)&=2t(1-t)\cdot1+t^2\cdot3=2t+t^2,\\ y(t)&=2t(1-t)\cdot2=4t-4t^2.\end{aligned}$$
Pro $t=\frac12$ mají body váhy $\frac14$, $\frac12$, $\frac14$ a vychází $P\left(\frac12\right)=(1{,}25;\ 1)$.

```{figure} bezier.png
Bézierova křivka se třemi řídicími body. Tečny na koncích míří ve směru úseček mezi řídicími body.
```

### Tečna a hladké napojení

Bereme-li $t$ jako čas, je $P(t)$ poloha pohybujícího se bodu a její derivace po složkách je rychlost. Ta má směr tečny. Derivováním definice a úpravou dostaneme
$$P'(t)=2(1-t)(P_1-P_0)+2t(P_2-P_1).$$
Na koncích je
$$P'(0)=2(P_1-P_0),\qquad P'(1)=2(P_2-P_1).$$

Křivka tedy z prvního bodu vychází směrem k $P_1$ a do posledního přichází směrem od $P_1$. Pro naši křivku je $P'(t)=(2+2t,\ 4-8t)$. Na začátku má tečna směr $(2,4)$, na konci $(4,-4)$ a pro $t=\frac12$ směr $(3,0)$. Tam je křivka vodorovná a má nejvyšší bod.

```{prf:remark} Napojení bez zlomu
:nonumber:
Druhá křivka navazuje na první bez zlomu, pokud začíná v jejím koncovém bodě a poslední řídicí bod první křivky před napojením, společný bod a první řídicí bod druhé křivky za napojením leží v tomto pořadí na jedné přímce.
```

**Příklad.** Naše křivka končí v bodě $(3,0)$ směrem $P_2-P_1=(2,-2)$. Druhý řídicí bod navazující křivky proto zvolíme na polopřímce z bodu $(3,0)$ v tomto směru, například $(4,-1)$. Její koncový bod můžeme zvolit libovolně.

### Proč se křivky a matice tak dobře snášejí

Křivka je lineární kombinací řídicích bodů a násobení maticí lineární kombinace zachovává,
$$A\bigl((1-t)^2P_0+2t(1-t)P_1+t^2P_2\bigr)=(1-t)^2AP_0+2t(1-t)AP_1+t^2AP_2.$$
Chceme-li křivku otočit, zvětšit nebo zrcadlit, stačí transformovat tři řídicí body. Díky homogenním souřadnicím to platí i pro posunutí. Složitý tvar se tak otočí několika násobeními a nic se při tom nedeformuje.

```{admonition} Otázka
:class: tip
Jaké řídicí body má zrcadlový obraz naší křivky podle osy $x$?
```

```{admonition} Odpověď
:class: dropdown
Zrcadlení mění znaménko druhé souřadnice. Řídicí body jsou $(0,0)$, $(1,-2)$ a $(3,0)$.
```

Stejné násobení maticí použijeme i mimo geometrii. V dalších přednáškách tak zapíšeme odezvu dřeva, které má v každém směru jiné vlastnosti, i velké soustavy rovnic.

## Shrnutí, hlavní myšlenky

* Seznámili jsme se s vektory. S objekty, které umožňují pracovat s veličinami majícími kromě numerické hodnoty i směr. Lineární kombinace je součet násobků zadaných vektorů. Souřadnice bodu i body Bézierovy křivky jsou lineární kombinace.
* Seznámili jsme se s maticemi, s objekty, které umožní pracovat se zobrazením vektorů na vektory, kdy směr vzoru a obrazu nemusí být (na rozdíl od násobení reálným číslem) stejný. Díky tomu dokážeme popsat reakci materiálu na podněty v případě, kdy má materiál v různých směrech různé vlastnosti.
* Součin matice a vektoru je lineární kombinace sloupců matice. Součin matic obecně nelze zaměnit v pořadí.
* Matice umožňují kompaktní zápis soustavy libovolného počtu lineárních rovnic jedinou rovnicí $$AX=B.$$
* Ve sloupcích matice jsou obrazy jednotkových vektorů. Skládání transformací je násobení matic, první provedená operace stojí vpravo.
* Posunutí zapíšeme maticí, když k souřadnicím přidáme jedničku.
* Bézierova křivka je vážený průměr řídicích bodů. Krajní úsečky mezi nimi určují tečny na koncích.

**Ke zkoušce** si odneste součin matic a součin matice s vektorem, zápis soustavy rovnic maticovým součinem, souvislost maticového součinu s fyzikálními zákony a matici rotace. Skládání transformací, homogenní souřadnice a Bézierovy křivky se v písemkách z posledních let neobjevily.

(pisemky-matice)=
### Otázky z písemek

1. Vysvětlete, jak se počítá součin matice a vektoru a jak se počítá součin dvou matic. Stačí popsat slovně nebo ukázat na vhodných příkladech.
1. Vypočtěte maticový součin $$\begin{pmatrix}1&2\\1&4\end{pmatrix}\begin{pmatrix}2&0\\1&3\end{pmatrix}.$$
1. Určete součin matice $A$ a vektoru $\vec u$. $$A=\begin{pmatrix}1&2\\3&-1\end{pmatrix}\qquad\vec u=\begin{pmatrix}2\\-1\end{pmatrix}$$
1. Soustavu rovnic $$\begin{aligned}3x_1-x_2&=4\\x_1+2x_2&=-1\end{aligned}$$ zapište jedním maticovým součinem. Soustavu řešit nemusíte.
1. Vysvětlete, jak je definován součin matice a sloupcového vektoru. Vysvětlete, jak tato vlastnost souvisí s konstitutivními zákony. (Stačí konkrétně pro jeden libovolný konstituční zákon.)
1. Napište matici rotace o úhel $\theta$ proti směru hodinových ručiček a napište matici k ní inverzní. Využijte výsledku k nalezení obrazu vektoru $\vec u=\begin{pmatrix}1\\2\end{pmatrix}$ při otočení o úhel $\theta$ proti směru hodinových ručiček. (Inverzní matice vrací transformaci zpět, podrobněji v další přednášce.)

```{admonition} Odpovědi
:class: dropdown
1. Součin matice a vektoru je lineární kombinace sloupců matice, koeficienty jsou složky vektoru. Vektor musí mít tolik složek, kolik má matice sloupců. Součin $AB$ počítáme po sloupcích, v $j$-tém sloupci je součin matice $A$ s $j$-tým sloupcem matice $B$. Jinak řečeno, prvek v $i$-tém řádku a $j$-tém sloupci je skalární součin $i$-tého řádku matice $A$ a $j$-tého sloupce matice $B$.
1. $\begin{pmatrix}1\cdot2+2\cdot1&1\cdot0+2\cdot3\\1\cdot2+4\cdot1&1\cdot0+4\cdot3\end{pmatrix}=\begin{pmatrix}4&6\\6&12\end{pmatrix}$.
1. $A\vec u=\begin{pmatrix}1\cdot2+2\cdot(-1)\\3\cdot2+(-1)\cdot(-1)\end{pmatrix}=\begin{pmatrix}0\\7\end{pmatrix}$.
1. $\begin{pmatrix}3&-1\\1&2\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}4\\-1\end{pmatrix}$.
1. Součin je lineární kombinace sloupců matice s koeficienty ze složek vektoru a výsledkem je opět vektor, který může mít jiný směr. Konstitutivní zákon spojuje podnět a odezvu. Například u Fourierova zákona $\vec q=-\lambda\nabla T$ je podnětem gradient teploty a odezvou tok tepla. Je-li $\lambda$ matice, popíše zákon i materiál, ve kterém tok nemíří přesně ve směru poklesu teploty.
1. $R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. Inverzní matice otočí o stejný úhel zpět, $R_{-\theta}=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}$. Obraz vektoru je $R_\theta\vec u=\begin{pmatrix}\cos\theta-2\sin\theta\\\sin\theta+2\cos\theta\end{pmatrix}$.
```

### Kontrolní otázky

1. Co udělá s jednotkovým čtvercem matice $\begin{pmatrix}3&0\\0&-1\end{pmatrix}$?
1. Proč nelze posunutí zapsat maticí $2\times2$?
1. Napište matici, která rovinu nejprve zrcadlí podle osy $x$ a potom otočí o $90^\circ$. Vyjde v opačném pořadí totéž?
1. Křivka má řídicí body $(0,0)$, $(0,2)$, $(2,2)$. Najděte bod pro $t=\frac12$ a směry tečen na koncích.
1. Jak navázat dvě Bézierovy křivky bez zlomu?

```{admonition} Odpovědi
:class: dropdown
1. Třikrát ho protáhne vodorovně a překlopí pod osu $x$. Vznikne obdélník s vrcholy $(0,0)$, $(3,0)$, $(3,-1)$, $(0,-1)$.
1. Násobení maticí nechává počátek na místě, posunutí ho přemístí.
1. $\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}1&0\\0&-1\end{pmatrix}=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. V opačném pořadí vyjde $\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$, tedy něco jiného.
1. $P\left(\frac12\right)=\frac14(0,0)+\frac12(0,2)+\frac14(2,2)=(0{,}5;\ 1{,}5)$. Na začátku má tečna směr $(0,2)$, tedy svislý, na konci směr $(2,0)$, tedy vodorovný. Křivka zaobluje roh.
1. Druhá začíná v koncovém bodě první. Společný bod a sousední řídicí body obou křivek leží na jedné přímce, společný bod mezi nimi.
```
