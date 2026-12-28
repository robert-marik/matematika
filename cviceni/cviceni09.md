# Determinanty, inverze, vlastní čísla a směry

> * Naučíme se počítat determinanty a inverzní matice $2\times 2$ a najít vlastní čísla a vlastní směry.
> * Vlastní čísla umí numericky najít počítače, WolframAlpha, Python, Matlab, ... Ručně počítáme jen malé matice, abychom výsledkům rozuměli.
> * Některé výpočty jsou v [zápisníku pro Python](https://gist.github.com/robert-marik/87a5c146c98a8dc0840633e96a417214).

(pr-cv09-obsah-dilce-z-vykresu)=
## Obsah dílce z výkresu

1. Trojúhelníková police do rohu má na výkresu vrcholy $(0,0)$, $(80,20)$ a $(30,60)$ v centimetrech. Vypočtěte její obsah pomocí determinantu.
1. Výkres dílce o obsahu $0{,}4\,\mathrm{m}^2$ upravíme v grafickém programu maticí $\begin{pmatrix}1{,}5&0{,}5\\0&2\end{pmatrix}$. Jaký obsah bude mít upravený dílec?
1. Studentka omylem použila matici $\begin{pmatrix}2&4\\1&2\end{pmatrix}$ a z výkresu zbyla jediná čára. Vysvětlete proč.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Vektory stran vycházejících z počátku jsou $(80,20)$ a $(30,60)$. Rovnoběžník s těmito stranami má obsah $$\begin{vmatrix}80&30\\20&60\end{vmatrix}=80\cdot 60-30\cdot 20=4200.$$ Trojúhelník je jeho polovina, police má tedy obsah $2100\,\mathrm{cm}^2=0{,}21\,\mathrm{m}^2$.
1. Determinant je $1{,}5\cdot 2-0{,}5\cdot 0=3$. Obsah se zvětší třikrát na $1{,}2\,\mathrm{m}^2$.
1. Determinant je $2\cdot 2-4\cdot 1=0$. Oba sloupce jsou násobkem vektoru $(2,1)$, takže se každý bod zobrazí na přímku s tímto směrem. Obsah je nulový a úpravu nelze vrátit zpět.
```

(pr-cv09-vypocet-determinantu)=
## Výpočet determinantů

Určete následující determinanty.

1. $D_1=  \begin{vmatrix}    2 & -1 \\ 4 &3  \end{vmatrix}$
1. $D_2=  \begin{vmatrix}    2 & -1 \\ x-4 &y-3  \end{vmatrix}$
  ($D_2=0$ je přímka daná bodem $(4,3)$ a směrovým vektorem $(2,-1)$)
1. $D_3=  \begin{vmatrix}    2-\lambda & -1 \\ 4 & 3-\lambda  \end{vmatrix}$ (charakteristický polynom matice z prvního bodu)
1. $D_4=  \begin{vmatrix}    1 & -1 & 0\\ 2 & 3 & 1 \\ -1 &-1 & 2\end{vmatrix}$
1. $D_5=  \begin{vmatrix}    a & -1 & 0\\ 2 & 3 & 1 \\ -1 &-1 & 2\end{vmatrix}$  
1.  $D_6=  \begin{vmatrix}    2-\lambda & 0 & 0\\ 0 & 3-\lambda & 0 \\ 0 & 0& 7-\lambda \end{vmatrix}$  (charakteristický polynom diagonální matice)

```{prf:example} Řešení
:class: dropdown
:nonumber:

$$
  \begin{aligned}
    D_1&=2\cdot 3 - (-1)\cdot 4=6+4=10\\
    D_2&=2\cdot(y-3)-(-1)\cdot (x-4)=2y-6+x-4=x+2y-10\\
    D_3&=(2-\lambda)\cdot(3-\lambda)-(-1)\cdot 4 = \lambda^2-5\lambda+10\\
    D_4&=1\cdot 3\cdot 2+2\cdot(-1)\cdot 0+(-1)\cdot(-1)\cdot 1\\&\quad-\bigl[0\cdot 3\cdot(-1)+1\cdot(-1)\cdot 1+2\cdot(-1)\cdot 2\bigr]=7+5=12\\
    D_5&=6a+0+1-(0-a-4)=7a+5\\
    D_6&=(2-\lambda)(3-\lambda)(7-\lambda)
\end{aligned}
$$

```

(pr-cv09-vraceni-transformace)=
## Vrácení transformace

Dílec na výkresu jsme upravili maticí $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$.

1. Najděte inverzní matici a ověřte ji vynásobením.
1. Otvor pro šroub má po úpravě souřadnice $(7,5)$. Kde byl před úpravou?
1. Která matice vrátí otočení o $90^\circ$ proti směru hodinových ručiček?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Determinant je $2\cdot 1-1\cdot 1=1$. Prvky na hlavní diagonále prohodíme, zbylým změníme znaménko a vydělíme determinantem. $$A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix},\qquad A^{-1}A=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\begin{pmatrix}2&1\\1&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$
1. Původní poloha je $$A^{-1}\begin{pmatrix}7\\5\end{pmatrix}=\begin{pmatrix}7-5\\-7+10\end{pmatrix}=\begin{pmatrix}2\\3\end{pmatrix}.$$ Kontrola: $A\begin{pmatrix}2\\3\end{pmatrix}=\begin{pmatrix}7\\5\end{pmatrix}$.
1. Otočení má matici $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Matice rotace je ortogonální, stačí ji tedy transponovat, $R^{-1}=R^T=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Je to otočení o $90^\circ$ po směru hodinových ručiček.
```

(pr-cv09-vektor-ktery-neni-vlastnim-smerem)=
## Vektor, který není vlastním směrem

Ukažte, že vektor $\vec a=  \begin{pmatrix}    1\\2  \end{pmatrix}$
není vlastním směrem matice $$A=\begin{pmatrix}  3& 0 \\ 2 &4\end{pmatrix}.$$

```{prf:example} Řešení
:class: dropdown
:nonumber:

Pomocí maticového násobení vidíme, že platí
$$ A\vec a=\begin{pmatrix}  3& 0 \\ 2 &4\end{pmatrix}\begin{pmatrix}  1\\2\end{pmatrix}=\begin{pmatrix}  3\\2\end{pmatrix}+2\begin{pmatrix}  0\\4\end{pmatrix}=\begin{pmatrix}  3\\10\end{pmatrix}.$$

Výsledkem zobrazení vektoru pomocí matice je vektor, který není násobkem původního vektoru (podle první komponenty by se muselo jednat o trojnásobek, ale to nekoresponduje s druhou komponentou) a proto se nejedná o vlastní vektor matice.

```

(pr-cv09-vektor-ktery-je-vlastnim-smerem)=
## Vektor, který je vlastním směrem

Ukažte, že vektor $\vec a=  \begin{pmatrix}    2\\3  \end{pmatrix}$  je vlastním směrem matice $$A=\begin{pmatrix}  6& 0 \\ 3 &4\end{pmatrix}$$  a určete příslušné vlastní číslo.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Pomocí maticového násobení vidíme, že platí
$$A\vec a=\begin{pmatrix}  6& 0 \\ 3 &4\end{pmatrix}\begin{pmatrix}  2\\3\end{pmatrix}=2\begin{pmatrix}  6\\3\end{pmatrix}+3\begin{pmatrix}  0\\4\end{pmatrix}=\begin{pmatrix}  12\\18\end{pmatrix}.$$

Výsledkem zobrazení vektoru $\vec a$ pomocí matice je vektor $\begin{pmatrix}  12\\18\end{pmatrix},$ který je šestinásobkem původního vektoru $\begin{pmatrix}  2\\3\end{pmatrix}$.
Protože je obraz násobkem vzoru, jedná se o vlastní vektor matice. Příslušné vlastní číslo je $6$, protože se vektor zobrazuje na svůj šestinásobek.

```

(pr-cv09-soustava-s-nulami-na-prave-strane)=
## Soustava s nulami na pravé straně

Při hledání vlastních vektorů řešíme soustavy, které mají na pravé straně samé nuly. Najděte všechna řešení následujících soustav.

1. $\begin{pmatrix}3&-6\\-1&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$
1. $\begin{pmatrix}3&-6\\1&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Determinant je $3\cdot 2-(-6)\cdot(-1)=0$. První rovnice je $(-3)$násobkem druhé, takže stačí druhá rovnice $-x+2y=0$. Volbou $y=1$ dostaneme $x=2$. Řešením je vektor $(2,1)$ a každý jeho násobek, tedy $(2t,t)$ pro libovolné reálné $t$.
1. Determinant je $3\cdot 2-(-6)\cdot 1=12\neq 0$. Jediným řešením je $x=0$, $y=0$. Ověříme to i přímo. Z první rovnice je $x=2y$ a po dosazení do druhé $4y=0$.
```

(pr-cv09-soustava-s-nekonecne-mnoha-resenimi)=
````{prf:algorithm} Soustava lineárních rovnic s nekonečně mnoha řešeními
:class: dropdown

Vyřešte soustavu rovnic.

$$
  \begin{pmatrix}
3 &-1 &-1 &-1\\ 
2 &1 &1 &-2 \\
1 &-2 &-2 &1 \\
3 &-1 &-1 &1 \\
\end{pmatrix}
\begin{pmatrix}
  x_1 \\ x_2 \\x_3\\x_4
\end{pmatrix} =  \begin{pmatrix}
  0 \\ 0 \\0\\0
\end{pmatrix}
$$

_Soustava s nekonečně mnoha řešeními typicky vychází při
  hledání vlastních vektorů matice. Na tomto příkladě si osaháme případ
  homogenní soustavy a jednoparametrického řešení, tj. případ, který
  při výpočtu vlastních vektorů vychází nejčastěji._

```{prf:example} Řešení
:class: dropdown
:nonumber:

První a čtvrtá rovnice mají stejnou levou stranu až na poslední člen. Zapíšeme je jako
$$3x_1-x_2-x_3=x_4,\qquad 3x_1-x_2-x_3=-x_4.$$
Musí tedy platit $x_4=-x_4$, neboli $x_4=0$. Zbývají rovnice
$$3x_1-(x_2+x_3)=0,\qquad 2x_1+(x_2+x_3)=0,\qquad x_1-2(x_2+x_3)=0.$$
Sečtením prvních dvou dostaneme $5x_1=0$, tedy $x_1=0$. Potom $x_2+x_3=0$ a třetí rovnice je také splněna. Zvolíme $x_2=t$ a všechna řešení jsou
$$(x_1,x_2,x_3,x_4)=(0,t,-t,0),\qquad t\in\mathbb R.$$
Řešení tvoří násobky jediného nenulového vektoru $(0,1,-1,0)$, stejně jako u vlastních vektorů.
```

````

(pr-cv09-vlastni-cisla-a-vektory-matice-22)=
## Vlastní čísla a vektory matice $2\times 2$

Najděte vlastní čísla matice $$A=\begin{pmatrix}  -2 & 2 \\ 2 &1\end{pmatrix}$$
a jim příslušné vlastní vektory.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Vlastní čísla jsou nulovými body determinantu
$$\begin{vmatrix}  -2-\lambda &2 \\ 2 & 1-\lambda\end{vmatrix}=(-2-\lambda)(1-\lambda)-(2)(2)=\lambda^2+\lambda-6=(\lambda-2)(\lambda+3).$$

**Vlastní číslo $\lambda_1=2$.**
Protože platí $$A-2 I=\begin{pmatrix}  -2 & 2\\2&1\end{pmatrix}-\begin{pmatrix}  2&0\\0&2\end{pmatrix}=\begin{pmatrix}  -4 & 2\\ 2 &-1\end{pmatrix},$$
řešíme soustavu 
$$\begin{pmatrix}-4 & 2\\ 2 &-1\end{pmatrix}\begin{pmatrix}  x_1\\x_2\end{pmatrix}=\begin{pmatrix}  0\\0\end{pmatrix},$$
která má nekonečně mnoho řešení. Musíme najít alespoň jedno nenulové řešení. Pokud zapíšeme jako soustavu rovnic, dostáváme druhou rovnici ve tvaru
$$2x_1-x_2=0$$ a první rovnice je jejím násobkem. Volbou $x_1=1$ dostáváme $x_2=2x_1=2$ a vlastní vektor příslušný vlastnímu číslu $\lambda_1=2$ je $\vec e_1= \begin{pmatrix}
  1\\2
\end{pmatrix}.$ Tento vektor je dán jednoznačně až na nenulový konstantní násobek.

**Vlastní číslo $\lambda_2=-3$.**
Protože platí $$A-(-3) I=\begin{pmatrix}  -2 & 2\\2&1\end{pmatrix}+\begin{pmatrix}  3&0\\0&3\end{pmatrix}=\begin{pmatrix}  1 & 2\\ 2 &4\end{pmatrix},$$řešíme soustavu $$\begin{pmatrix}1 & 2\\ 2 &4\end{pmatrix}\begin{pmatrix}  x_1\\x_2\end{pmatrix}=\begin{pmatrix}  0\\0\end{pmatrix},$$
která má nekonečně mnoho řešení. Musíme najít alespoň jedno nenulové řešení. Pokud zapíšeme jako soustavu rovnic, dostáváme první rovnici ve tvaru
$$x_1+2x_2=0$$ a druhá rovnice je jejím násobkem. Volbou $x_2=1$ dostáváme $x_1=-2x_2=-2$ a vlastní vektor příslušný vlastnímu číslu $\lambda_2=-3$ je $\vec e_2=\begin{pmatrix}   -2\\1\end{pmatrix}.$ Tento vektor je dán jednoznačně až na nenulový konstantní násobek.

**Poznámka.** Protože je matice symetrická, jsou vlastní vektory na sebe kolmé. Proto není nutné druhý vektor počítat, ale stačí vzít libovolný vektor kolmý k prvnímu vlastnímu vektoru. V praxi tedy stačí vektoru $\vec e_1$ prohodit komponenty a na první nebo druhé pozici změnit znaménko. Tím dostaneme vektor $\vec e_2$.

```

(pr-cv09-transformace-na-diagonalni-tvar)=
## Transformace matice $2\times 2$ na diagonální tvar

Uvažujme symetrickou matici
$$ A=  \begin{pmatrix}  3 & 1\\  1 & 3\end{pmatrix}.$$

1. Určete vlastní čísla a jednotkové vlastní vektory této matice.
1. Sestavte matici $P$ tak, aby ve sloupcích obsahovala jednotkové vlastní vektory.
Pokud je to možné, napište matici $P$ tak, aby její determinant byl kladný.
1. Ověřte, že  $P^TAP=D$  je diagonální matice.

_Návod: Vlastní vektory příslušné různým vlastním číslům jsou na sebe kolmé._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Charakteristický polynom je
$$  \begin{vmatrix}    3-\lambda & 1\\1 & 3-\lambda  \end{vmatrix}  =(3-\lambda)^2-1=9-6\lambda+\lambda^2-1=\lambda^2-6\lambda+8=(\lambda-4)(\lambda-2)$$
a vlastní čísla jsou $\lambda_1=2$ a $\lambda_2=4$.
Protože platí
$$A-\lambda_1 I  =  \begin{pmatrix}    3-2 & 1 \\    1 &3-2  \end{pmatrix}  =    \begin{pmatrix}    1 & 1 \\    1 &1  \end{pmatrix},$$
je vlastní vektor příslušný vlastní hodnotě $\lambda_1$ řešením soustavy
$$\begin{pmatrix}    1 & 1 \\ 1 &1  \end{pmatrix}\begin{pmatrix}  x_1\\x_2\end{pmatrix}=  \begin{pmatrix}    0\\0  \end{pmatrix}$$
To je vlastně dvakrát zopakovaná rovnice
$$  x_1+x_2=0,$$
která má řešení například $x_1=1$ a $x_2=-1$. Protože délka vektoru $(1,-1)$ je $\sqrt{1^2+(-1)^2}=\sqrt 2$, jednotkový vlastní vektor je $e_1=\left(\frac 1{\sqrt 2}, -\frac 1 {\sqrt 2}\right)^T$. Podobně by se dal najít jednotkový vlastní vektor příslušný druhé vlastní hodnotě, ale protože oba vektory musí být na sebe kolmé, stačí vzít jednotkový vektor, který je k $e_1$ kolmý, například
$e_2=\left(\frac 1{\sqrt 2}, \frac 1 {\sqrt 2}\right)^T$. Matici $P$ můžeme vzít
s $e_1$ v prvním a $e_2$ ve druhém sloupci, tj.
$$    P=  \begin{pmatrix}      \frac 1{\sqrt 2} & \frac 1{\sqrt 2}\\      -\frac {1}{\sqrt 2} & \frac 1{\sqrt 2}    \end{pmatrix}.  $$
  Rychlý výpočet ukazuje, že matice $P$ má determinant roven jedné. Kdyby vyšel roven minus jedné, stačí prohodit sloupce nebo jeden sloupec vynásobit faktorem $-1$.

Pokud ještě před násobením matic vytkneme opakující se faktor z obou matic, násobením dostáváme
$$  \begin{aligned}  P^TAP&=\begin{pmatrix}      \frac 1{\sqrt 2} & -\frac 1{\sqrt 2}\\      \frac {1}{\sqrt 2} & \frac 1{\sqrt 2}    \end{pmatrix}        \begin{pmatrix}    3 & 1 \\ 1 &3  \end{pmatrix}  \begin{pmatrix}      \frac 1{\sqrt 2} & \frac 1{\sqrt 2}\\      -\frac {1}{\sqrt 2} & \frac 1{\sqrt 2}    \end{pmatrix}\\&    =\frac 1{\sqrt 2}\frac 1{\sqrt 2}    \begin{pmatrix}      1 & -1 \\ 1 &1    \end{pmatrix}        \begin{pmatrix}    3 & 1 \\ 1 &3  \end{pmatrix}    \begin{pmatrix}      1 & 1 \\ -1 &1    \end{pmatrix}    \\&=    \frac 1{2}    \begin{pmatrix}      1 & -1 \\ 1 &1    \end{pmatrix}    \begin{pmatrix}      2 & 4 \\-2 & 4    \end{pmatrix}    \\&=    \frac 1{ 2}    \begin{pmatrix}      4& 0 \\ 0& 8    \end{pmatrix}=    \begin{pmatrix}      2& 0 \\0& 4    \end{pmatrix}.  \end{aligned}$$
Podle očekávání vyšla diagonální matice s vlastními hodnotami v hlavní diagonále.

```

(pr-cv09-pomer-delky-vzoru-a-obrazu-vektoru)=
````{prf:algorithm} Poměr délky vzoru a obrazu vektoru
:class: dropdown

Pro matici $$A= \begin{pmatrix}   3&1\\1&3 \end{pmatrix}$$ z příkladu o transformaci na diagonální tvar a vektor $$\vec u=\begin{pmatrix}  -1\\2\end{pmatrix}$$
určete podíl délky obrazu $A\vec u$ a vzoru $\vec u$ při zobrazení pomocí matice $A$. Ověřte, že tento podíl leží mezi menší a větší vlastní hodnotou, které vyšly v tomto příkladě.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Platí
$$A\vec u=\begin{pmatrix}  3&1\\1&3\end{pmatrix}\begin{pmatrix}  -1\\2\end{pmatrix}=-\begin{pmatrix}  3\\1\end{pmatrix}+2\begin{pmatrix}  1\\3\end{pmatrix}=\begin{pmatrix}  -1\\5\end{pmatrix}$$
a výpočtem délek vektorů
dostáváme
$$||\vec u||=\sqrt{(-1)^2+(2)^2}=\sqrt 5$$
a 
$$||A\vec u||=\sqrt{(-1)^2+(5)^2}=\sqrt {26}.$$
Podíl délek je
$$\frac{||A\vec u||}{||\vec u||}=\frac{\sqrt {26}}{\sqrt 5}\approx 2.28$$
což je podle očekávání hodnota mezi menší a větší vlastní hodnotou, tedy mezi čísly $2$ a $4$.

```

````

(pr-cv09-vlastni-cisla-a-vektory-matice-33)=
````{prf:algorithm} Vlastní čísla a vektory matice 3×3
:class: dropdown

Nejobecnější symetrická matice zachovávající směr vektoru  $(1,0,0)^T$ má v prvním řádku a prvním sloupci jenom jeden nenulový prvek, prvek v hlavní diagonále.

Uvažujme matici
$$A=  \begin{pmatrix}  5 & 0 & 0\\  0 & 2 & 2\\  0 & 2 & 5\end{pmatrix},$$
která je tohoto typu.
Určete vlastní čísla a zbylé vlastní vektory matice.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Podle zadání víme, že jeden z vlastních vektorů je $e_1=(1,0,0)^T$ a protože se zobrazí na pětinásobek, je příslušná vlastní hodnota $\lambda_1=5$. Charakteristický polynom je
$$  \begin{aligned}  \begin{vmatrix}  5-\lambda & 0 & 0\\  0 & 2-\lambda & 2\\  0 & 2 & 5-\lambda\end{vmatrix}&=(5-\lambda)(2-\lambda)(5-\lambda)-(5-\lambda)\times 2\times 2\\& =(5-\lambda)\Bigl[(2-\lambda)(5-\lambda) -4\Bigr]\\&=(5-\lambda)(\lambda^2 -7\lambda +6)=(5-\lambda)(\lambda-1)(\lambda-6)\end{aligned}$$
Další dvě vlastní hodnoty jsou $\lambda_2=1$ a $\lambda_3=6$.

Uvažujme matici
$$  A-1 I=  \begin{pmatrix}    4 & 0 & 0\\    0 & 1 & 2\\    0 & 2& 4  \end{pmatrix}.$$
Soustava
$$  \begin{pmatrix}    4 & 0 & 0\\    0 & 1 & 2\\    0 & 2& 4  \end{pmatrix}  \begin{pmatrix}    x_1\\x_2\\x_3  \end{pmatrix}  =  \begin{pmatrix}    0 \\0\\0  \end{pmatrix}$$
má řešení $x_1=0$ (plyne z první rovnice) a například $x_2=2$ a $x_3=-1$ (plyne z druhé a třetí rovnice, které jsou jedna násobkem druhé). Vlastní vektor příslušný vlastní hodnotě $\lambda_2=1$ je $e_2=(0,2,-1)^T$.

Uvažujme matici
$$  A-6 I=  \begin{pmatrix}    -1 & 0 & 0\\    0 & -4 & 2\\    0 & 2& -1  \end{pmatrix}.$$
Soustava
$$  \begin{pmatrix}    -1 & 0 & 0\\    0 & -4 & 2\\    0 & 2& -1  \end{pmatrix}  \begin{pmatrix}    x_1\\x_2\\x_3  \end{pmatrix}  =  \begin{pmatrix}    0 \\0\\0  \end{pmatrix}$$
má řešení $x_1=0$ (plyne z první rovnice) a například $x_2=1$ a $x_3=2$ (plyne z druhé a třetí rovnice, které jsou jedna násobkem druhé). Vlastní vektor příslušný vlastní hodnotě $\lambda_3=6$ je $e_3=(0,1,2)^T$.

```

````
