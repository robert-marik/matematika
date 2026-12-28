# Determinant, inverze a vlastní směry

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Nařízneme-li desku podél vláken nebo přesně napříč, chová se předvídatelně. Při šikmém řezu se podnět a odezva rozejdou do různých směrů. Které směry se při zobrazení zachovají a jak je najít, když je na materiálu nevidíme?

Po této přednášce budete umět

* rozhodnout, zda lze transformaci vrátit zpět, a vypočítat inverzní matici $2\times 2$,
* vysvětlit, jak inverzní matice a determinant souvisí s řešením soustavy rovnic,
* vypočítat determinant a vysvětlit, co říká o změně obsahu,
* najít vlastní čísla a vlastní směry matice $2\times 2$ a vysvětlit jejich význam.
```

## Inverze: vrácení transformace

Minule jsme matici chápali jako zobrazení. Vektor na vstupu změní na jiný vektor, například ho otočí nebo natáhne. Lze takovou změnu vrátit?

https://youtu.be/udDtFU4pxkY


U reálných čísel máme doplňkové operace ke sčítání a násobení. Jsou to
odečítání a dělení. Odečítání matic můžeme implementovat jako sčítání
matice s maticí vynásobenou minus jedničkou: $A-B=A+(-B)$. Oproti tomu
operace dělení matic vůbec není implementována. U reálných čísel lze
dělení nahradit násobením převrácenou hodnotou: $\frac
{a}{b}=ab^{-1}$. Tuto proceduru částečně rozšíříme pro
matice. Připomeňme ještě, že roli neutrálního prvku při násobení matic
hraje jednotková matice. Například pro matice $3\times 3$ je
jednotková matice   $$I= \begin{pmatrix}    1&0&0\\    0&1&0\\    0&0&1 \end{pmatrix}.$$

```{prf:definition} Inverzní matice
:nonumber:

Buď $A\in\mathbb R^{n\times n}$ čtvercová matice řádu $n$. Jestliže
existuje čtvercová matice $A^{-1}$ řádu $n$, splňující vztahy
$$A^{-1}A=I=A A^{-1},$$
nazýváme matici $A^{-1}$ *inverzní maticí k matici $A$*.
```


**Poznámka.** Předchozí definice nezaručuje existenci inverzní
matice. K některým čtvercovým maticím inverzní matice existuje, k některým ne. Později uvidíme, že existuje jednoduchá charakterizace
matic, ke kterým inverzní matice existuje, pomocí determinantu matice.

**Příklad (natažení).** Matice $A=\begin{pmatrix}2&0\\0&\frac 12\end{pmatrix}$ zdvojnásobí vodorovné rozměry a svislé zmenší na polovinu. Zpět se dostaneme opačným postupem, tedy maticí $A^{-1}=\begin{pmatrix}\frac 12&0\\0&2\end{pmatrix}$. Součin obou matic je opravdu jednotková matice.

**Příklad (průmět).** Matice $B=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ promítne každý bod výkresu na vodorovnou osu. Body $(3,1)$ a $(3,7)$ skončí ve stejném místě $(3,0)$. Z výsledku už nepoznáme, odkud bod přišel, a inverzní matice proto neexistuje.

(pr-inverzni-matice-rubikova-kostka)=
````{prf:algorithm} Inverze součinu a Rubikova kostka
:class: dropdown

```{prf:theorem} Inverze maticového součinu
:nonumber:

Inverzní matice k součinu dvou matic je součinem jednotlivých inverzních matic, ale v opačném pořadí, tj. $$(AB)^{-1}=B^{-1}A^{-1}.$$
```


\iffalse

<div class='obtekat'>

```{figure} rubik.jpg
Klasickým permutačním hlavolamem je Rubikova kostka. Na něm si můžeme vyzkoušet některé vlastnosti maticového součinu jako nekomutativita nebo nutnost změny pořadí při invertování maticového součinu. Zdroj: congerdesign, pixabay.com.
```

</div>

**Příklad.** Pomocí matic a jejich součinu je možné zapsat libovolnou permutaci konečněprvkové množiny. Známým permutačním hlavolamem je Rubikova kostka. Na ní snadno vidíme, že pokud kostku zamícháme ze složeného stavu tahem v horní stěně a poté v pravé stěně, pro opětovné složení musíme vracet tahy v opačném pořadí, tj. nejdřív vrátit tah v pravé stěně a poté ve stěně horní. Pěkně to jde vidět na [následující animaci](https://alg.cubing.net/?alg=R_U_%0A%2F%2F_dva_tahy,_ka%C5%BEd%C3%BD_je_mo%C5%BEn%C3%A9_reprezentovat_matic%C3%AD_permutace_%0AU-_R-_%0A%2F%2F_vr%C3%A1cen%C3%AD_tah%C5%AF_v_opa%C4%8Dn%C3%A9m_po%C5%99ad%C3%AD_slo%C5%BE%C3%AD_kostku_zp%C4%9Bt), kterou můžete spustit nebo přehrávat po jednotlivých krocích. Na druhou stranu, tato vlastnost se dá využít k vyřešení Rubikovy kostky naprosto bez algoritmů, protože při vhodně zvolených tazích ovlivníme jenom málo kostiček, například [jenom tři](https://alg.cubing.net/?alg=R-_D-_R___%2F%2F_TAH1:_roh_z_horn%C3%AD_steny_presuneme_dolu%0AU___%2F%2F_TAH_2:_pootoceni_horni_steny%0AR-_D_R__%2F%2F_vratime_TAH1%0AU-_%2F%2F_vratime_TAH2). 

\fi

````

### Inverzní matice k rotaci

Matice rotace $$R_\theta=\begin{pmatrix}  \cos\theta & -\sin \theta\\  \sin\theta & \cos\theta\end{pmatrix}$$ otáčí rovinu o úhel $\theta$ proti směru hodinových ručiček. Vrátit otočení znamená otočit o stejný úhel zpět. Protože $\cos(-\theta)=\cos\theta$ a $\sin(-\theta)=-\sin\theta$, platí
$$(R_\theta)^{-1}=R_{-\theta} =\begin{pmatrix}   \cos\theta & \sin \theta\\   -\sin\theta & \cos\theta \end{pmatrix}.$$

## Determinant: kolikrát se změní obsah

https://youtu.be/XMyzmN3cq-Q

Sloupce matice $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ jsou obrazy jednotkových vektorů $(1,0)$ a $(0,1)$. Jednotkový čtverec se tedy zobrazí na rovnoběžník se stranami $(a,c)$ a $(b,d)$. Obsah tohoto rovnoběžníku je až na znaménko roven číslu, které se nazývá *determinant* matice a značí se $\det A$ nebo $|A|$.

### Determinant matice $2\times 2$ (křížové pravidlo)

$$
    \begin{vmatrix}
      a &b\\ c& d
    \end{vmatrix} =ad-bc
$$

Tento determinant je roven nule právě tehdy, když je jeden řádek
matice násobkem druhého a to bude právě tehdy když je jeden sloupec
matice násobkem druhého.

* Absolutní hodnota determinantu udává, kolikrát se zobrazením zvětší nebo zmenší obsah libovolného obrazce.
* Záporné znaménko znamená, že se obrazec navíc překlopil jako v zrcadle.
* Nulový determinant znamená, že se celá rovina zploštila do přímky nebo do bodu.

**Příklad.** Matice $A=\begin{pmatrix}5&2\\2&2\end{pmatrix}$ má determinant $5\cdot 2-2\cdot 2=6$. Každý obrazec zobrazí na obrazec se šestinásobným obsahem.

**Příklad.** Rotace má determinant $\cos^2\theta+\sin^2\theta=1$. Otočením se obsah nemění.

### Kdy inverze existuje

Je-li determinant nulový, rovina se zploštila a původní polohu bodů nelze zjistit. Je-li nenulový, inverzní matice existuje a v rozměru $2\times 2$ pro ni máme vzorec.

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

Prvky na hlavní diagonále se prohodí, zbylé dva změní znaménko a vše se vydělí determinantem. U diagonální matice stačí nahradit čísla na diagonále převrácenými hodnotami, žádné z nich proto nesmí být nula.

**Příklad.** Pro matici $A$ z předchozího příkladu je
$$A^{-1}=\frac 16\begin{pmatrix}2&-2\\-2&5\end{pmatrix},\qquad A^{-1}A=\frac 16\begin{pmatrix}2&-2\\-2&5\end{pmatrix}\begin{pmatrix}5&2\\2&2\end{pmatrix}=\frac 16\begin{pmatrix}6&0\\0&6\end{pmatrix}=I.$$

```{prf:definition} Regulární a  singulární matice
:nonumber:
   Buď $A$ čtvercová matice. Je-li $\det A=0$, říkáme, že matice $A$ je *singulární*, v opačném případě říkáme, že je *regulární*.
```

### Souvislost se soustavami rovnic

Ukázali jsme si, že soustavu lineárních rovnic je možné zapsat pomocí maticového násobení ve tvaru $AX=B$. Pokud by veličiny v této rovnici byly reálná čísla, řešitelnost je značně ovlivněna nulovostí či nenulovostí veličiny $A$. Zobecnění této vlastnosti platí i pro matice a soustavy rovnic, jenom místo nenulového čísla potřebujeme nenulový determinant.

Má-li matice $A$ inverzní matici, vynásobíme jí rovnici zleva. Protože $A^{-1}AX=IX=X$, dostaneme
$$X=A^{-1}B.$$

**Příklad.** Soustava $5x+2y=12$, $2x+2y=6$ má matici $A$ z předchozího příkladu. Její řešení je
$$\begin{pmatrix}x\\y\end{pmatrix}=\frac 16\begin{pmatrix}2&-2\\-2&5\end{pmatrix}\begin{pmatrix}12\\6\end{pmatrix}=\frac 16\begin{pmatrix}12\\6\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}.$$

Pro velké soustavy jsou vhodnější jiné metody. Vztah je ale důležitý tím, že ukazuje, kdy je řešení jediné.

Pojmy lineární algebry spolu krásně souvisí. 

```{prf:theorem} Řešitelnost soustavy souvisí s determinantem a inverzní maticí 
:nonumber:
Buď $A$ čtvercová matice řádu $n$. Následující výroky jsou ekvivalentní:

1. K matici $A$ existuje matice inverzní $A^{-1}$.
1. Matice $A$ je  regulární, tj. $\det A\neq 0$.
1. Soustava lineárních rovnic $$AX=B$$ má pro libovolnou pravou stranu $B$ jediné řešení.
1. Homogenní soustava lineárních rovnic $$AX=0$$ má pouze nulové řešení.
1. Každý vektor z $\mathbb R^n$ lze vyjádřit jako lineární      kombinaci vektorů tvořených řádky (sloupci) matice      $A$, a to jednoznačně, až na pořadí.
```

### Determinant matice $3\times 3$ (Sarrusovo pravidlo)

V prostoru udává determinant změnu objemu.

$$    \begin{vmatrix}      a&b&c\\      i&j&k\\      x&y&z    \end{vmatrix} =ajz+bkx+ciy-(cjx+biz+aky)$$

*Mnemotechnická pomůcka:* opsat první dva řádky pod determinant,
vynásobit hlavní diagonálu a dvě diagonály pod tím, potom vynásobit
vedlejší diagonálu a dvě diagonály pod tím. Příspěvky od hlavní
diagonály a dvou šikmých řad pod ní se sčítají, příspěvky od vedlejší
diagonály a dvou šikmých řad pod ní se odečítají.

```{admonition} Otázka
:class: tip
Grafický program zvětší obdélníkový panel ve vodorovném směru dvakrát, svisle třikrát a potom ho otočí o $20^\circ$. Kolikrát se zvětší obsah panelu? Musíme znát výslednou matici?
```

```{admonition} Odpověď
:class: dropdown
Obsah se zvětší šestkrát. Matici znát nemusíme. Natažení má determinant $2\cdot 3=6$ a otočení obsah nemění.
```

````{prf:algorithm} Obecná definice determinantu
:class: dropdown

```{prf:definition} Determinant
:nonumber:
   Buď $A\in\mathbb R^{n\times n}$ čtvercová matice řádu $n$.   *Determinant matice $A$* je reálné číslo ${\det A}$   přiřazené matici $A$ následujícím způsobem:

  * Je-li $A$ matice řádu $1$, tj. $A=(a_{11})$, je $\det A=a_{11}$.
  * Máme-li definován determinant z matice řádu $(n-1)$ označme
    symbolem $M_{ij}$ determinant matice řádu $(n-1)$, která vznikne
    z matice $A$ vynecháním $i$-tého řádku a $j$-tého sloupce.
    Definujme *algebraický doplněk* $A_{ij}$
    prvku $a_{ij}$ jako součin $A_{ij}=(-1)^{i+j}M_{ij}$.
  * Konečně, definujme determinant řádu $n$ následovně: zvolíme
    libovolný index $i\in\{1,2,\dots n\}$ a definujeme
    $$
     \det A= a_{i1}A_{i1}+ a_{i2}A_{i2}+\cdots+ a_{in}A_{in}.
    $$
```


Uff. Zacházejme výjimečně s touto definicí stejně jako s definicí
limity: vezmeme na vědomí, že nějaká korektní definice existuje,
ale učit se ji nebudeme. Není to totiž tak úplně potřeba. Bude nám
stačit naučit se několik málo speciálních případů.

Determinant matice $A$ označujeme též $|A|$. Je-li
$A=(a_{ij})$ píšeme zkráceně $|a_{ij}|$ místo $|(a_{ij})|$. K záměně
s absolutní hodnotou může dojít jedině v případě, že matice $A$ je
řádu jedna. V praxi se však obvykle s maticemi řádu jedna nepracuje.

````

````{prf:algorithm} Determinant matice ve schodovitém tvaru
:class: dropdown

**Determinant matice ve schodovitém tvaru**

```{prf:definition} Schodovitý tvar
:nonumber:
 
  Řekneme, že matice $A$ je ve *schodovitém tvaru*, jestliže
  případné nulové řádky jsou uspořádány na konci matice a nenulové
  jsou uspořádány tak, že každý následující řádek začíná větším počtem
  nul než řádek předchozí.
```


**Příklad.** Matice
$$\begin{pmatrix}  4& 7 &0\\  0 & -2 & 1\\  0& 0& 5\end{pmatrix}$$
je ve schodovitém tvaru.

```{prf:theorem} Determinant matice ve schodovitém tvaru
:nonumber:
 
   Determinant matice, která je ve  schodovitém tvaru je
   roven součinu prvků v hlavní diagonále.
```


Totéž platí zejména pro matice diagonální, které mají nenulové
prvky jenom v hlavní diagonále a tedy jsou ve schodovitém tvaru.

**Příklad.** Platí
$$\begin{vmatrix}  4& 7 &0\\  0 & -2 & 1\\  0& 0& 5\end{vmatrix}=4\cdot (-2)\cdot 5=-40.$$

````

## Transponovaná, symetrická a ortogonální matice

https://youtu.be/Toqwz-Oxg-4

```{prf:definition} Transponovaná matice
:nonumber:
  Buď $A=(a_{ij})\in\mathbb R^{m\times n}$ matice. Matice, která vznikne
  záměnou řádků matice $A$ za sloupce se nazývá *matice     transponovaná k matici $A$*. Matici
  transponovanou označujeme symbolem $A^T$. Platí tedy
  $A^T\in\mathbb R^{n\times m}$ a
  $$     A^T=(a_{ji}), $$
  kde $a_{ij}$  jsou prvky matice $A$.
```

**Příklad.** Pro $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ je $A^T=\begin{pmatrix}1&3\\2&4\end{pmatrix}$.

Dva druhy matic budeme potřebovat nejčastěji.

* **Symetrická matice** se transponováním nemění, $A^T=A$. Prvky souměrně položené podle hlavní diagonály jsou stejné. Symetrické jsou matice, které popisují vedení tepla, vlhkosti nebo napětí v materiálu.
* **Ortogonální matice** má za inverzní matici matici transponovanou, $A^T=A^{-1}$. Její sloupce jsou navzájem kolmé vektory jednotkové délky. Typickým příkladem je matice rotace.

Pro rotaci jsme odvodili inverzní matici výše a vidíme, že platí
$$(R_\theta)^{-1}=\begin{pmatrix}   \cos\theta & \sin \theta\\   -\sin\theta & \cos\theta \end{pmatrix} =\begin{pmatrix}   \cos\theta & -\sin \theta\\   \sin\theta & \cos\theta \end{pmatrix}^T=(R_\theta)^T,$$
tj. že inverzní a transponovaná matice jsou v případě matice rotace stejné. To je velká náhoda, ale přesto matice s touto vlastností hrají tak důležitou roli, že si vysloužily vlastní název. Je to velmi pohodlné, protože místo počítání inverzní matice stačí zaměnit řádky a sloupce.

````{prf:algorithm} Transponovaná matice: další příklady, symetrická a antisymetrická část
:class: dropdown

**Příklad.** Matice transponovaná k matici $A= \begin{pmatrix}
  1& -2& 3\\
  0& 1 &3\\
  2& 1 &9
\end{pmatrix}$ je $A^T=\begin{pmatrix}  1& 0 &2 \\  -2& 1& 1\\  3 &3 &9 \end{pmatrix}.$

**Příklad.** Skalární součin sloupcových vektorů (chápaných jako matice) $u= \begin{pmatrix}   1\\-2\\ a \end{pmatrix}$
a $v= \begin{pmatrix}   2\\-4\\ 1 \end{pmatrix}$
je možno zapsat jako maticový součin $$u^T v= \begin{pmatrix}   1& -2 & a \end{pmatrix} \begin{pmatrix}   2\\-4\\ 1 \end{pmatrix} =(a+10).$$

**Příklad.** Matice, která se nemění transponováním,
tj. $a_{ij}=a_{ji}$ se nazývá **symetrická**. Matice, která splňuje
$a_{ij}=-a_{ji}$ se nazývá **antisymetrická**. Pro libovolnou čtvercovou
matici $A$ platí
$$A=\frac{A+A^T}2+\frac{A-A^T}2.$$ První matice v tomto součtu je symetrická a druhá antisymetrická. Takto je možné rozložit matici na součet symetrické a antisymetrické matice. Například matice
$$A=\begin{pmatrix}  -4 & 7 \\ -1 & 2\end{pmatrix}$$
má tento rozklad ve tvaru 
$$A=\begin{pmatrix}  -4 & 3 \\ 3 & 2\end{pmatrix}+\begin{pmatrix}  0 & 4 \\ -4 & 0\end{pmatrix}.$$
Tento trik použijeme pro odvození tvaru tenzoru malých deformací, ze zobrazení takto totiž dokážeme odfiltrovat část související s pootočením a část, která s pootočením nesouvisí. Ta druhá nás zajímá, protože popisuje deformaci.

```{prf:theorem} Souvislost transponování matice a maticového součinu
:nonumber:
 Pro matice $A$ a $B$, pro které je definován součin $AB$, platí $$(AB)^T=B^T A^T.$$
```

````

## Vlastní čísla a vlastní vektory

https://youtu.be/-vYq_TzC6jo

U zobrazování vektorů pomocí maticového násobení nás velice zajímá, které směry se zachovávají, tj. kdy bude obrazem vektoru jeho násobek.

```{prf:definition} Vlastní vektor a vlastní hodnota matice
:nonumber:
 Řekneme, že nenulový vektor $\vec u$ je *vlastním vektorem* matice $A$ příslušným *vlastní hodnotě* $\lambda$, jestliže platí $$A \vec u=\lambda \vec u.$$
```


Vlastní čísla se nazývají též vlastní hodnoty matice. Každý nenulový
násobek vlastního vektoru je vlastní vektor příslušný téže
vlastní hodnotě.

Vlastní číslo říká, kolikrát se vektor ve vlastním směru prodlouží. Záporné vlastní číslo znamená, že se vektor zároveň otočí do opačného smyslu.

```{figure} vlastni_smery.png
Jednotková kružnice a její obraz při zobrazení maticí $\begin{pmatrix}5&2\\2&2\end{pmatrix}$. Červený a modrý vektor zachovávají směr, červený se prodlouží šestkrát a modrý se nezmění. Šedý vektor směr mění.
```

```{prf:remark} Vlastní vektory a materiálové inženýrství
:nonumber:
 Vlastní vektory jsou nesmírně důležité, protože definují směry, podél nichž se zobrazení chová "pěkně". Tímto zobrazením může být třeba to, jak se působení vnější síly na těleso projeví na deformaci tohoto tělesa nebo jak se gradient teploty nebo vlhkosti projeví na proudění tepla či vody ve dřevě, půdě nebo jiném materiálu. Často se v aplikacích maticové zobrazení objevuje v *konstitutivních vztazích*, vztazích mezi podnětem a materiálovou odezvou. Vlastní směry jsou tedy směry, ve kterých má odezva stejný směr jako podnět.  

Pro pravidelně rostlé dřevo je snadné tyto směry určit, jsou to anatomické směry dřeva. Pro zkroucené dřevo nebo při studiu proudění vody, vzduchu či ropy v půdě to již tak snadné není a je nutné tyto směry vypočítat. To se naučíme níže.
```

\iffalse

<div class='obtekat'>

```{figure} ../matice/drevo.png
Dřevo není izotropní materiál a nemá stejné vlastnosti v každém směru. Existují ale tři výrazné směry, vzhledem k nimž se dají mechanické a fyzikální vlastnosti popsat snadněji, než vzhledem ke směrům ostatním. Matematicky se jedná o vlastní vektory příslušných maticových fyzikálních veličin. Zdroj: http://woodpoint.sk
```

</div>

manim:Eigenvectors|vfzT25D6Zz8|Vlastní směry z hlediska materiálového inženýrství pro ortotropní materiály.

\fi

**Příklad (ověření vlastního vektoru).** Vektor stačí vynásobit maticí a podívat se, zda vyšel jeho násobek.
$$\begin{pmatrix} 5 & 2\\ 2 & 2 \end{pmatrix} \begin{pmatrix}   2\\1 \end{pmatrix} = \begin{pmatrix}   12\\6 \end{pmatrix}=6\begin{pmatrix}   2\\1 \end{pmatrix},\qquad \begin{pmatrix} 5 & 2\\ 2 & 2 \end{pmatrix} \begin{pmatrix}   1\\0 \end{pmatrix} = \begin{pmatrix}   5\\2 \end{pmatrix}$$
Vektor $(2,1)$ je vlastní a přísluší vlastnímu číslu $6$. Vektor $(1,0)$ vlastní není, protože $(5,2)$ není jeho násobkem.

**Příklad.** Matice rotace nemá žádnou vlastní hodnotu (pokud tedy
  uvažujeme vlastní hodnoty v množině reálných čísel), protože pootočením se
  změní směr všech vektorů. Vlastní hodnoty existují pouze pro otočení o násobky $180^\circ$.

**Příklad.** Matice $\begin{pmatrix} 3 & 0\\ 0 & 3 \end{pmatrix}$ (trojnásobek jednotkové matice) zobrazuje každý vektor na trojnásobek a všechny vektory jsou vlastními vektory této matice. Příslušná vlastní hodnota je $3$.

**Příklad.** Matice $\begin{pmatrix} 3 & 0\\ 0 & 0 \end{pmatrix}$ má vlastní vektor $(1,0)$ příslušný vlastní hodnotě $3$ a
vlastní vektor $(0,1)$ příslušný vlastní hodnotě $0$. Protože vlastními vektory jsou i nenulové násobky, je vlastním vektorem každý nenulový vektor, který má nulovou druhou komponentu (vlastní hodnota je $3$) nebo první komponentu (vlastní hodnota je $0$).

**Příklad.** Platí $\begin{pmatrix} 3 & -2\\ -1 & 4 \end{pmatrix} \begin{pmatrix}   2\\1 \end{pmatrix} = \begin{pmatrix}   4\\2 \end{pmatrix}$
a matice $\begin{pmatrix} 3 & -2\\ -1 & 4 \end{pmatrix}$ má vlastní vektor $(2,1)$ příslušný vlastní hodnotě $2$, protože vektor $(4,2)$ je dvojnásobkem vektoru $(2,1)$. Vlastním vektorem je i každý nenulový násobek vektoru $(2,1)$.

**Diagonální matice.** Předchozí příklady mají společné pravidlo. Ve sloupcích matice jsou obrazy jednotkových vektorů ve směru os. Je-li matice diagonální, zobrazí se každý z nich na svůj násobek. Vlastní směry diagonální matice jsou tedy směry os a vlastní čísla čteme přímo na diagonále. Platí to i obráceně. Mají-li vlastní vektory směr os, musí být mimo diagonálu nuly.

manimp:PumpkinTransform|Popis transformace je jednodušší, pokud jsou osy současně i vlastními směry této transformace.

(pr-inverzni-matice-markovovy-retezce-pagerank-populace)=
````{prf:algorithm} Vlastní vektory v dalších oborech: Markovovy řetězce, PageRank, populace
:class: dropdown

**Příklad.** Stacionární stav Markovova řetězce je vlastním vektorem
matice, která tento řetězec reprezentuje. Příslušná vlastní hodnota je
$1$. To plyne hned z rovnosti $$M\vec q=\vec q.$$ Kromě toho mohou
existovat i další vlastní hodnoty, z praktického hlediska méně
zajímavé.

**Příklad.** Vlastní hodnoty a vektory jsou jedním z hlavních
  stavebních kamenů
  [algoritmu](https://cs.wikipedia.org/wiki/PageRank), kterým Google
  provádí hodnocení důležitosti webových stránek. Vlastní vektory se
  počítají iteračně, odpovídá to vlastně modelu, kdy Markovův řetězec
  začneme v libovolném výchozím stavu a postupným iterováním se
  dostaneme do stacionárního stavu reprezentovaného vlastním vektorem.

**Příklad.** Leslieho matice má jednu kladnou vlastní
hodnotu. Příslušný vlastní vektor definuje rozložení četnosti
zastoupení jednotlivých věkových kategorií u populace ve stacionárním
stavu. (Toto není tvrzení patrné na první pohled, ale dá se dokázat.)

**Příklad.** Pro Markovův řetězec s maticí a sloupcovými vektory $\vec q$ dostaneme transponováním vztahu
$$\vec q_{k+1}=A\vec q_k$$
vztah
$$\vec q^T_{k+1}=\vec q^T_k A^T$$
s řádkovými vektory a maticí, která má součet čísel v každém řádku roven 1. Takto jsou Markovovy řetězce také často zaváděny, například na [Wikipedii](https://cs.wikipedia.org/wiki/Markov%C5%AFv_%C5%99et%C4%9Bzec#Popis_Markovova_%C5%99et%C4%9Bzce).

````

````{prf:algorithm} Vlastní vektory matice a matice inverzní
:class: dropdown

Fyzikální úvaha snadno vede k závěru, že matice a matice inverzní mají
stejné vlastní vektory. To proto, že pokud v některém směru je
materiálová odezva násobkem podnětu, je i opačně podnět násobkem
materiálové odezvy. To, že matice $A$ a $A^{-1}$ mají stejné vlastní
vektory plyne i z toho, že pokud definiční vztah pro vlastní vektor
matice $A$, tj. vztah 
$$A\vec u=\lambda\vec u,$$ 
vynásobíme zleva maticí $\frac 1\lambda A^{-1}$, dostaneme vzhledem k
identitě $\frac 1\lambda A^{-1}A \vec u=\frac 1\lambda I \vec u =\frac
1\lambda \vec u$ rovnici 
$$\frac 1\lambda \vec u=A^{-1}\vec u,$$ 
která vyjadřuje, že $\vec u$ je vlastním vektorem matice $A^{-1}$ s
vlastním číslem $\frac 1\lambda.$

````

## Jak vlastní směry najít

Rovnici $A\vec u=\lambda\vec u$ převedeme na jednu stranu. Použijeme přitom trik s neutrálním prvkem z minulé přednášky a vektor $\vec u$ zapíšeme jako $I\vec u$, aby bylo možné vytknout.
$$\begin{aligned}A\vec u-\lambda \vec u&=\vec 0\\ A\vec u-(\lambda I )\vec u &=\vec 0\\ (A-\lambda I )\vec u &=\vec 0\end{aligned}$$
Pokud chápeme poslední rovnost jako soustavu rovnic s koeficienty
$(A-\lambda I)$, nulovou pravou stranou a nenulovým řešením $\vec u$
(tj. bod 4 věty o řešitelnosti soustavy neplatí), musí být determinant matice
$A-\lambda I$ nulový (tj. bod 2 této věty neplatí). Jinými slovy, kdyby měla matice $A-\lambda I$ inverzní matici, zobrazoval by se na nulu jenom nulový vektor. Tím je
motivována následující definice a dokázána následující věta.

```{prf:definition} Charakteristická rovnice, charakteristický polynom
:nonumber:
 Rovnice
$$\det (A-\lambda I)=0$$ s neznámou $\lambda$ se nazývá
*charakteristická rovnice* matice $A$. Výraz na levé straně této rovnice je polynom proměnné $\lambda$ a nazývá se *charakteristický polynom* matice $A$.
```


```{prf:corollary} Vlastní čísla
:nonumber:
 Vlastní čísla matice $A$ jsou právě řešení charakteristické rovnice. Vlastní vektor $\vec u$ příslušný vlastnímu číslu $\lambda$ je nenulové řešení homogenní soustavy rovnic $$(A-\lambda I)\vec u=0.$$
```

Pro matici $2\times 2$ je charakteristická rovnice kvadratická. Postup má dva kroky.

1. Z rovnice $\det (A-\lambda I)=0$ vypočítáme vlastní čísla.
1. Pro každé vlastní číslo najdeme nenulové řešení soustavy $(A-\lambda I)\vec u=\vec 0$.

### Soustava s nulami na pravé straně

Ve druhém kroku vyjde soustava dvou rovnic o dvou neznámých s nulovými pravými stranami. Protože má matice soustavy nulový determinant, je jedna rovnice násobkem druhé a neříká nic nového. **Stačí tedy vzít jednu nenulovou rovnici** tvaru
$$ax+by=0$$
a jednu neznámou zvolit. Řešením je například vektor $(b,-a)$, protože $ab-ba=0$. Prohodíme koeficienty a u jednoho změníme znaménko. Všechna ostatní řešení jsou jeho násobky.

Pokud při výpočtu druhá rovnice násobkem první nevyjde, je chyba ve vlastním čísle.

### Vyřešený příklad

**Příklad.** Najděte vlastní čísla a vlastní vektory matice $A=\begin{pmatrix}5&2\\2&2\end{pmatrix}$.

**Řešení.** Od prvků na hlavní diagonále odečteme $\lambda$ a determinant položíme roven nule.
$$\begin{vmatrix}5-\lambda&2\\2&2-\lambda\end{vmatrix}=(5-\lambda)(2-\lambda)-4=\lambda^2-7\lambda+6=(\lambda-6)(\lambda-1)=0$$
Vlastní čísla jsou $\lambda_1=6$ a $\lambda_2=1$.

*Pro $\lambda_1=6$* řešíme soustavu
$$\begin{pmatrix}-1&2\\2&-4\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}.$$
Druhá rovnice je $(-2)$násobkem první, takže stačí první rovnice $-x+2y=0$. Volbou $y=1$ dostaneme $x=2$ a vlastní vektor je $\vec u_1=(2,1)$.

*Pro $\lambda_2=1$* řešíme soustavu
$$\begin{pmatrix}4&2\\2&1\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}.$$
Stačí druhá rovnice $2x+y=0$. Volbou $x=-1$ dostaneme $y=2$ a vlastní vektor je $\vec u_2=(-1,2)$.

**Kontrola.** Součet vlastních čísel se vždy rovná součtu prvků na hlavní diagonále a jejich součin determinantu. Zde $6+1=5+2$ a $6\cdot 1=6$.

```{admonition} Otázka
:class: tip
Proč nemá rotace o $30^\circ$ žádný vlastní směr? Co na to řekne charakteristická rovnice?
```

```{admonition} Odpověď
:class: dropdown
Každý vektor se otočí o $30^\circ$, takže žádný nezachová směr. Charakteristická rovnice je $(\cos 30^\circ-\lambda)^2+\sin^2 30^\circ=0$. Součet dvou druhých mocnin, z nichž jedna je kladná, nemůže být nula, a rovnice proto nemá reálné řešení.
```

## Symetrické matice mají kolmé vlastní směry

Vektory $(2,1)$ a $(-1,2)$ z vyřešeného příkladu jsou na sebe kolmé, protože jejich skalární součin je $2\cdot(-1)+1\cdot 2=0$. Není to náhoda.

V aplikacích často bývá matice symetrická a u takové matice vlastní vektory vždy existují. Navíc je lze vždy zvolit tak, aby byly navzájem kolmé.

```{prf:theorem} Vlastní čísla symetrické matice
:nonumber:

Symetrická čtvercová matice $A$  řádu $n$ má $n$ reálných vlastních čísel (počítáno i s případnou násobností).
```

```{prf:theorem} Diagonalizace symetrické matice
:nonumber:

Nechť má symetrická čtvercová matice $A$ řádu $n$ celkem $n$ reálných různých vlastních čísel $\lambda_i$. Označme odpovídající vlastní vektory jednotkové délky $\vec v_i$.

* Matice $P$ sestavená tak, že sloupce této matice jsou tvořeny vektory $\vec v_i$ je ortogonální.
* Matice $D$ definovaná vztahem $$D=P^TAP$$ je diagonální.
* Diagonální prvky matice $D$ jsou právě vlastní čísla $\lambda_i$ a jsou ve stejném pořadí jako odpovídající vlastní vektory v matici $P$.
```

Druhá věta říká, že když osy natočíme do vlastních směrů, zůstanou z matice jen čísla na diagonále. Místo složitého zobrazení máme dvě obyčejná natažení ve dvou kolmých směrech.

Častým úkolem je zapsat vztahy mezi veličinami tak, aby byly co
nejjednodušší a proto jeden z častých úkolů v lineární algebře bývá
takové šikovné osy nalézt. Zpravidla vyjadřujeme zobrazení v osách daných
navzájem kolmými jednotkovými vlastními vektory matice $A$. Sloupce matice $P$ jsou
vlastní vektory matice $A$ a v nových osách zobrazení popisuje matice $P^{-1}AP$. (Proč právě tento součin, uvidíme v přednášce o anizotropii.) Pokud je matice $A$ symetrická, je matice
$P$ navíc ortogonální, její inverze je tedy matice
transponovaná. Tomuto procesu se říká *diagonalizace matice*, protože
$P^{-1}AP$ vychází diagonální a v diagonále vychází právě vlastní
čísla matice.

**Příklad.** Vlastní vektory z vyřešeného příkladu mají délku $\sqrt{2^2+1^2}=\sqrt 5$. Vydělíme je touto délkou a zapíšeme do sloupců.
$$P=\frac 1{\sqrt 5}\begin{pmatrix}2&-1\\1&2\end{pmatrix}$$
Vynásobením dostaneme
$$P^TAP=\frac 15\begin{pmatrix}2&1\\-1&2\end{pmatrix}\begin{pmatrix}5&2\\2&2\end{pmatrix}\begin{pmatrix}2&-1\\1&2\end{pmatrix}=\frac 15\begin{pmatrix}2&1\\-1&2\end{pmatrix}\begin{pmatrix}12&-1\\6&2\end{pmatrix}=\begin{pmatrix}6&0\\0&1\end{pmatrix}.$$
Matice $P$ je zároveň maticí rotace. První sloupec je $(\cos\theta,\sin\theta)$, tedy $\operatorname{tg}\theta=\frac 12$ a osy je potřeba natočit asi o $27^\circ$.

````{prf:algorithm} Role vlastních vektorů při transformaci matic
:class: dropdown

**Role vlastních vektorů při transformaci matic**

https://youtu.be/yqjaeqQu0bE

<div class='obtekat'>

\iffalse

```{figure} eigenvectors.png
Eigenvectors (red) do not change direction when a linear transformation (e.g. scaling) is applied to them. Other vectors (yellow) do. Zdroj: http://www.visiondummy.com. 
```

\fi

</div>

Budeme zkoumat, kdy platí $$P^{-1}AP=D$$ pro čtvercové matice $P$, $A$
a diagonální čtvercovou matici $D$. Vynásobením maticí $P$ zleva
dostaneme
$$AP=PD.$$
Násobíme-li čtvercovou matici zprava maticí diagonální, není
těžké vidět obecný princip, že matice $PD$ má za sloupce násobky
sloupců matice $P$ s odpovídajícím číslem z hlavní diagonály matice
$D$. Například pro první sloupec matice $P$ a první číslo v hlavní
diagonále matice $D$, které označíme $\vec p_1$ a $\lambda_1$, dostáváme
$$A\vec p_1=\lambda_1 \vec p_1,$$
tj. $p_1$ je vlastní vektor matice $A$
příslušný vlastní hodnotě $\lambda_1$. Podobný princip platí pro
všechny sloupce. Je otázkou, jestli vlastních hodnot a vlastních
vektorů je tolik, kolik pro diagonalizaci "potřebujeme". Částečně
pozitivní odpověď na tuto otázku udávají výše uvedené věty o symetrických maticích.

````

````{prf:algorithm} Příklad: diagonalizace s neceločíselnými vlastními čísly
:class: dropdown

Hledejme osy, ve kterých je diagonální matice $$A=\begin{pmatrix}20&30\\30&-10\end{pmatrix}.$$ V mechanice tak může vypadat matice popisující napětí. Vlastní čísla potom udávají největší a nejmenší normálové napětí a vlastní vektory směry, ve kterých působí.

Charakteristická rovnice je
$$(20-\lambda)(-10-\lambda)-30^2=\lambda^2-10\lambda-1100=0$$
a její kořeny jsou $\lambda_{1,2}=5\pm\sqrt{1125}$, tedy $\lambda_1\approx 38{,}54$ a $\lambda_2\approx -28{,}54$.

Pro $\lambda_1$ má první rovnice soustavy tvar $-18{,}54x+30y=0$ a vyhovuje jí vektor $(30;\,18{,}54)$. Druhá rovnice je splněna automaticky, případný malý rozdíl způsobí zaokrouhlení. Po vydělení délkou dostaneme $(0{,}851;\,0{,}526)$. Druhý vlastní vektor je kolmý, $(-0{,}526;\,0{,}851)$. Platí tedy
$$P=\begin{pmatrix}0{,}851&-0{,}526\\0{,}526&0{,}851\end{pmatrix},\qquad P^TAP\approx\begin{pmatrix}38{,}54&0\\0&-28{,}54\end{pmatrix}.$$
V prvním sloupci matice $P$ je kosinus a sinus úhlu pootočení, osy jsou natočeny asi o $32^\circ$.

````

**K čemu je to dobré.** Materiál má často vlastnosti, které jsou jednoduché jen v určitých osách. U rostlého dřeva jsou to podélný, radiální a tangenciální směr. Dokud je vidíme, není co počítat. Pokud známe jen matici naměřenou v osách výrobku, najdou nám tyto směry vlastní vektory. Příště to využijeme u dílce, jehož vlákna nejdou podél hrany.

## Shrnutí, hlavní myšlenky

* Přestože maticový součin nemá všechny vlastnosti na které jsme zvyklí u součinu čísel, jedna vlastnost zůstává: existence "převrácené hodnoty". V případě matic je zobecnění převrácené hodnoty reprezentováno inverzní maticí. Ta vrací transformaci zpět a existuje právě tehdy, když je determinant nenulový.
* Pomocí inverzní matice zapíšeme řešení soustavy $AX=B$ ve tvaru $X=A^{-1}B$.
* Determinant udává, kolikrát se změní obsah (v prostoru objem). Nulový determinant znamená zploštění.
* Inverzní maticí k rotaci je matice transponovaná.
* Vlastní vektor při zobrazení nemění směr, jen se vynásobí vlastním číslem.
* Pro identifikaci vlastních vektorů matice $A$ je nutné řešit soustavu rovnic $(A-\lambda I)\vec u=\vec 0$, ve které figuruje jistým způsobem i vlastní číslo $\lambda$. Tato soustava musí mít nenulové řešení, a proto musí mít matice $A-\lambda I$ nulový determinant. Z této podmínky najdeme vlastní čísla.
* Při transformaci tenzorů se snažíme o to, aby po transformaci byl tenzor co nejjednodušší. Pokud u symetrické matice použijeme souřadnou soustavu s osami ve vlastních směrech (jsou kolmé a tedy je tato volba smysluplná), je tento tenzor diagonální s vlastními čísly v diagonále.

**Ke zkoušce** si odneste definici inverzní matice, podmínku její existence a její využití při řešení soustavy rovnic a při transformaci tenzorů, definici vlastního vektoru a vlastního čísla, ověření vlastního vektoru, výpočet vlastních čísel a směrů matice $2\times 2$ a vlastnosti diagonálních matic. Diagonalizaci stačí umět vysvětlit. Determinant $3\times 3$ a změna obsahu se v písemkách z posledních let neobjevily.

(pisemky-inverzni-matice)=
### Otázky z písemek

1. Napište definici inverzní matice a uveďte alespoň jedno její využití.
1. Napište, jak souvisí soustava lineárních rovnic s maticovým součinem a jak můžeme k řešení této soustavy rovnic využít inverzní matici. Souvislost mezi soustavou a maticovým součinem můžete ukázat na krátkém příkladě, například pro soustavu dvou rovnic o dvou neznámých.
1. Existuje inverzní matice ke každé matici? Pokud ano, vysvětlete, jak je možné inverzní matici najít. Pokud ne, uveďte podmínku, kdy inverzní matice existuje.
1. Napište definici vlastního vektoru a vlastního čísla matice. Uvažujte matici $A$ a vektor $\vec u$ $$A=\begin{pmatrix}4&1\\2&3\end{pmatrix},\qquad\vec u=\begin{pmatrix}1\\1\end{pmatrix}$$ a rozhodněte, zda je vektor $\vec u$ vlastním vektorem matice $A$. Pokud ano, určete příslušné vlastní číslo.
1. Najděte vlastní čísla a vlastní vektory matice $$\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$
1. Uveďte příklad matice, která nemá žádný vlastní směr. Vysvětlete proč.
1. Napište, jak vypadá nejobecnější $2\times2$ matice, která má vlastní vektory ve směru souřadných os a obě vlastní čísla má kladná.
1. Inverzní matici je možno použít k transformaci některých matic (tenzorů) na diagonální tvar. Jak? Dále napište, u jakých matic je zaručeno, že postup funguje.

```{admonition} Odpovědi
:class: dropdown
1. Inverzní matice ke čtvercové matici $A$ je matice $A^{-1}$ stejného řádu, pro kterou platí $A^{-1}A=I=AA^{-1}$. Využití: řešení soustavy $AX=B$ ve tvaru $X=A^{-1}B$, vrácení transformace, přechod mezi soustavami souřadnic.
1. Soustava $5x+2y=12$, $2x+2y=6$ má maticový zápis $\begin{pmatrix}5&2\\2&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}12\\6\end{pmatrix}$, obecně $AX=B$. Vynásobením inverzní maticí zleva dostaneme $X=A^{-1}B$. Matice $A$ musí mít nenulový determinant.
1. Ne. Matice musí být čtvercová a musí mít nenulový determinant.
1. Vlastní vektor je nenulový vektor $\vec u$, pro který platí $A\vec u=\lambda\vec u$. Číslo $\lambda$ je příslušné vlastní číslo. Zde $A\vec u=\begin{pmatrix}4+1\\2+3\end{pmatrix}=\begin{pmatrix}5\\5\end{pmatrix}=5\vec u$. Vektor $\vec u$ je vlastní a vlastní číslo je $5$.
1. Rovnice $(2-\lambda)^2-1=0$ má řešení $\lambda_1=3$ a $\lambda_2=1$. Pro $\lambda_1=3$ je $-x+y=0$ a vlastní vektor $(1,1)$. Pro $\lambda_2=1$ je $x+y=0$ a vlastní vektor $(1,-1)$. Vlastními vektory jsou i jejich nenulové násobky.
1. Například matice otočení o $90^\circ$, $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Otočením se změní směr každého vektoru, a žádný se proto nezobrazí na svůj násobek. Také charakteristická rovnice $\lambda^2+1=0$ nemá reálné řešení.
1. $\begin{pmatrix}a&0\\0&b\end{pmatrix}$, kde $a>0$ a $b>0$. Obrazy vektorů $(1,0)$ a $(0,1)$ jsou sloupce matice a mají být násobky těchto vektorů, mimo diagonálu jsou proto nuly. Vlastní čísla jsou $a$ a $b$.
1. Do sloupců matice $P$ zapíšeme vlastní vektory matice $A$. Matice $P^{-1}AP$ je potom diagonální a na diagonále má vlastní čísla. Zaručeno je to u symetrických matic. Vlastní vektory lze u nich zvolit navzájem kolmé a jednotkové a potom stačí místo inverzní matice transponovaná.
```

### Kontrolní otázky

1. Vypočtěte determinant matice $\begin{pmatrix}4&1\\2&3\end{pmatrix}$. Kolikrát se zobrazením změní obsah obrazce? Existuje inverzní matice?
1. Co znamená nulový determinant pro obrazec v rovině a co pro možnost vrátit zobrazení zpět?

```{admonition} Odpovědi
:class: dropdown
1. Determinant je $4\cdot 3-1\cdot 2=10$. Obsah se zvětší desetkrát. Inverzní matice existuje, protože determinant není nulový.
1. Obrazec se zploští do úsečky nebo do bodu a má nulový obsah. Zobrazení nelze vrátit, inverzní matice neexistuje.
```
