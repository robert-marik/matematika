# Anizotropie a transformace tenzoru

> * Naučíme se vypočítat tok v materiálu s vlákny a přepočítat vlastnosti materiálu mezi osami dílce a osami vláken.
> * Ve všech úlohách je $R=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, kde $\theta$ je úhel vláken měřený od osy $x$ proti směru hodinových ručiček. Z os vláken do os dílce přecházíme vztahem $K'=RKR^T$, zpět vztahem $K=R^TK'R$.

(pr-cv10-gradient-teploty-a-smer-toku)=
## Gradient teploty a směr toku

Teplota v desce je $T(x,y)=40-0{,}1x^2-2y$, kde souřadnice jsou v centimetrech a teplota ve stupních Celsia.

1. Vypočtěte gradient v bodě $(10,5)$.
1. Určete směr nejrychlejšího poklesu teploty v tomto bodě a jak rychle zde teplota klesá.
1. Kterým směrem poteče teplo v desce z MDF, kterou považujeme v rovině desky za izotropní, a kterým ve dřevě s vlákny ve směru osy $x$, je-li podélná vodivost $0{,}30$ a příčná $0{,}15\,\mathrm W/(\mathrm{m\cdot K})$?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Parciální derivace jsou $\frac{\partial T}{\partial x}=-0{,}2x$ a $\frac{\partial T}{\partial y}=-2$. V bodě $(10,5)$ je $\nabla T=(-2,-2)$.
1. Teplota nejrychleji klesá ve směru $-\nabla T=(2,2)$, tedy pod úhlem $45^\circ$ doprava nahoru. Klesá o $\sqrt{2^2+2^2}\approx 2{,}8\,^\circ\mathrm C$ na centimetr.
1. V MDF teče teplo ve směru poklesu, pod úhlem $45^\circ$. Ve dřevě je tok násobkem vektoru $$\begin{pmatrix}0{,}30&0\\0&0{,}15\end{pmatrix}\begin{pmatrix}2\\2\end{pmatrix}=\begin{pmatrix}0{,}6\\0{,}3\end{pmatrix}.$$ S vlákny svírá úhel, pro který je $\operatorname{tg}\varphi=\frac{0{,}3}{0{,}6}$, tedy asi $27^\circ$. Teplo se stáčí k vláknům.
```

(pr-cv10-matice-zachovavajici-vyznacne-smery)=
## Matice, zachovávající význačné směry

Dřevo má tři výrazné
směry a pokud máme možnost zvolit souřadnou soustavu tak, aby tyto
směry byly dány vektory $(1,0,0)^T$, $(0,1,0)^T$ a $(0,0,1)^T$, formulace
fyzikálních zákonů se zjednoduší. Nyní si ukážeme proč. Najděte

1.  nejobecnější matici $3\times 3$, která zachovává směr vektoru $(1,0,0)^T$,
1.  nejobecnější symetrickou matici $3\times 3$, která zachovává směr vektoru $(1,0,0)^T$,
1.  nejobecnější symetrickou matici $3\times 3$, která zachovává směr vektorů $(1,0,0)^T$, $(0,1,0)^T$, $(0,0,1)^T$.

_V tomto příkladě uvidíme, že matice zachovávající směr os souřadnic jsou v určitém smyslu pěkné._

```{prf:example} Řešení
:class: dropdown
:nonumber:

ad 1.
$$  \begin{pmatrix}    a & b & c \\ d & e & f \\ g& h& i \end{pmatrix}  \begin{pmatrix}    1\\0\\0  \end{pmatrix}   =   \begin{pmatrix}    a \\ d \\g  \end{pmatrix}$$ 
a vektory $(1,0,0)^T$
a $(a,d,g)^T$ musí mít stejný směr. Proto $d=g=0$ a nejobecnější matice s danou vlastností je matice, která ve druhém a třetím řádku začíná nulou.
$$     \begin{pmatrix}    a & b & c \\ 0 & e & f \\ 0& h& i \end{pmatrix}$$
ad 2. Jako minulý případ, ale aby byla matice symetrická, musí být také $b=c=0$ a $h=f$, tj.
$$     \begin{pmatrix}    a & 0 & 0 \\ 0 & e & f \\ 0& f& i \end{pmatrix}.$$

ad 3. Jako minulý případ, ale ještě se musí zachovávat směry vektorů $(0,1,0)^T$ a $(0,0,1)^T$. Platí
$$    \begin{pmatrix}    a & 0 & 0 \\ 0 & e & f \\ 0& f& i \end{pmatrix}  \begin{pmatrix}    0 \\1\\0  \end{pmatrix}   =   \begin{pmatrix}    0 \\ e\\f  \end{pmatrix},\quad    \begin{pmatrix}    a & 0 & 0 \\ 0 & e & f \\ 0& f& i \end{pmatrix}  \begin{pmatrix}    0 \\0\\1  \end{pmatrix}   =   \begin{pmatrix}    0 \\ f\\i \end{pmatrix}$$
a aby vzor a obraz měly stejný směr, musí být $f=0$. Nejobecnější symetrická matice, která zachovává směr všech tří základních bázových vektorů, je matice, která má mimo hlavní diagonálu nuly.
```

(pr-cv10-sikmo-vyriznuty-dilec)=
## Šikmo vyříznutý dílec

Dřevo má podél vláken vodivost $0{,}30$ a napříč $0{,}15\,\mathrm W/(\mathrm{m\cdot K})$. Dílec je vyříznutý tak, že vlákna svírají s osou $x$ úhel $45^\circ$.

1. Vypočtěte matici vodivosti v osách dílce.
1. Teplota klesá ve směru osy $x$. O jaký úhel se tok odchýlí?
1. Jak se výsledek změní, když budou vlákna pod úhlem $-45^\circ$? Zkuste odpovědět bez dlouhého výpočtu.
1. Kterým směrem musí teplota klesat, aby tok měl směr poklesu?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Protože $\sin 45^\circ=\cos 45^\circ=\frac 1{\sqrt 2}$, vytkneme z obou matic rotace tento činitel. Dohromady dají $\frac 12$. $$\begin{aligned}K'&=\frac 12\begin{pmatrix}1&-1\\1&1\end{pmatrix}\begin{pmatrix}0{,}30&0\\0&0{,}15\end{pmatrix}\begin{pmatrix}1&1\\-1&1\end{pmatrix}\\&=\frac 12\begin{pmatrix}0{,}30&-0{,}15\\0{,}30&0{,}15\end{pmatrix}\begin{pmatrix}1&1\\-1&1\end{pmatrix}=\begin{pmatrix}0{,}225&0{,}075\\0{,}075&0{,}225\end{pmatrix}\end{aligned}$$
1. Odezva na podnět $(1,0)$ je první sloupec, tedy $(0{,}225;\,0{,}075)$. Platí $\operatorname{tg}\varphi=\frac{0{,}075}{0{,}225}=\frac 13$ a $\varphi\approx 18^\circ$. Tok se stáčí nahoru, k vláknům.
1. Dílec je zrcadlovým obrazem předchozího. Čísla na diagonále zůstanou, čísla mimo diagonálu změní znaménko. Tok se odchýlí o $18^\circ$ dolů.
1. Musí to být vlastní směr matice $K'$, tedy směr vláken $(1,1)$ nebo směr kolmý $(1,-1)$. Opravdu platí $K'\begin{pmatrix}1\\1\end{pmatrix}=0{,}30\begin{pmatrix}1\\1\end{pmatrix}$ a $K'\begin{pmatrix}1\\-1\end{pmatrix}=0{,}15\begin{pmatrix}1\\-1\end{pmatrix}$.
```

(pr-cv10-hledani-smeru-vlaken-z-namerene-matice)=
## Hledání směru vláken z naměřené matice

Deska je překrytá fólií a vlákna nejsou vidět. Měřením v osách desky jsme zjistili matici vodivosti
$$K'=\begin{pmatrix}0{,}26&0{,}06\\0{,}06&0{,}17\end{pmatrix}.$$

1. Najděte vodivost podél vláken a napříč.
1. Určete úhel, který svírají vlákna s osou $x$.
1. Ověřte, že v osách vláken je matice diagonální.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Vodivosti jsou vlastní čísla. Charakteristická rovnice je $$(0{,}26-\lambda)(0{,}17-\lambda)-0{,}06^2=\lambda^2-0{,}43\lambda+0{,}0406=0.$$ Diskriminant je $0{,}43^2-4\cdot 0{,}0406=0{,}0225=0{,}15^2$, a proto $\lambda_{1,2}=\frac{0{,}43\pm 0{,}15}2$. Podél vláken je vodivost $0{,}29$, napříč $0{,}14\,\mathrm W/(\mathrm{m\cdot K})$.
1. Směr vláken je vlastní vektor pro větší vlastní číslo. První rovnice soustavy $(K'-0{,}29I)\vec u=\vec 0$ je $-0{,}03x+0{,}06y=0$, takže $\vec u=(2,1)$. Platí $\operatorname{tg}\theta=\frac 12$ a $\theta\approx 27^\circ$.
1. Vektor $(2,1)$ má délku $\sqrt 5$, takže $\cos\theta=\frac 2{\sqrt 5}$ a $\sin\theta=\frac 1{\sqrt 5}$. Zpětná transformace je $$\begin{aligned}R^TK'R&=\frac 15\begin{pmatrix}2&1\\-1&2\end{pmatrix}\begin{pmatrix}0{,}26&0{,}06\\0{,}06&0{,}17\end{pmatrix}\begin{pmatrix}2&-1\\1&2\end{pmatrix}\\&=\frac 15\begin{pmatrix}2&1\\-1&2\end{pmatrix}\begin{pmatrix}0{,}58&-0{,}14\\0{,}29&0{,}28\end{pmatrix}=\begin{pmatrix}0{,}29&0\\0&0{,}14\end{pmatrix}.\end{aligned}$$
```

(pr-cv10-navrh-preklizky)=
## Návrh překližky

Dýhy stejné tloušťky mají podél vláken vodivost $0{,}30$ a napříč $0{,}15\,\mathrm W/(\mathrm{m\cdot K})$. Matice celé desky pro tok v její rovině je průměrem matic vrstev.

1. Určete matici pětivrstvé překližky s vrstvami střídavě ve směrech $x,y,x,y,x$.
1. Porovnejte poměr vodivostí ve směrech $x$ a $y$ pro samotnou dýhu, třívrstvou a pětivrstvou překližku.
1. O jaký úhel se v pětivrstvé desce stočí tok, klesá-li teplota ve směru $(1,1)$?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Ve směru $x$ má podélná vlákna tři vrstvy z pěti, ve směru $y$ dvě. $$\frac{3\cdot 0{,}30+2\cdot 0{,}15}5=0{,}24,\qquad \frac{3\cdot 0{,}15+2\cdot 0{,}30}5=0{,}21,\qquad K=\begin{pmatrix}0{,}24&0\\0&0{,}21\end{pmatrix}$$
1. Pro dýhu je poměr $2:1$. Třívrstvá překližka má vodivosti $0{,}25$ a $0{,}20$, tedy poměr $1{,}25:1$. U pětivrstvé je poměr $\frac{0{,}24}{0{,}21}\approx 1{,}14:1$. S rostoucím počtem vrstev se deska blíží izotropní.
1. Tok má směr $(0{,}24;\,0{,}21)$ a svírá s osou $x$ úhel, pro který je $\operatorname{tg}\varphi=0{,}875$, tedy asi $41^\circ$. Od směru poklesu se odchýlil jen o $4^\circ$. U samotné dýhy by to bylo $18^\circ$.
```

(pr-cv10-proc-se-sikmo-vyriznuta-deska-zkosi)=
## Proč se šikmo vyříznutá deska zkosí

Zvýší-li se vlhkost bukového dílce o $4$ procentní body, zvětší se jeho rozměr podél vláken přibližně o $0{,}04\,\%$ a napříč o $1\,\%$. Přírůstky poloh bodů popisuje v osách vláken matice $B=\begin{pmatrix}0{,}0004&0\\0&0{,}01\end{pmatrix}$. Bod s polohou $\vec x$ se tedy posune do $\vec x+B\vec x$. Čísla jsou orientační.

Čtvercový dílec $500\times 500\,\mathrm{mm}$ má vlákna pod úhlem $45^\circ$ k hraně.

1. Vypočtěte matici $B'=RBR^T$ v osách dílce.
1. Kam se posunou vrcholy $(500,0)$ a $(0,500)$? Zůstane úhel u počátku pravý?
1. Truhlář kontroluje pravoúhlost porovnáním úhlopříček. O kolik se budou lišit?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Stejně jako u vodivosti pro $45^\circ$ je na diagonále průměr obou čísel a mimo diagonálu polovina jejich rozdílu, $$B'=\begin{pmatrix}0{,}0052&-0{,}0048\\-0{,}0048&0{,}0052\end{pmatrix}.$$ Čísla mimo diagonálu jsou záporná, protože se dřevo podél vláken mění méně než napříč.
1. Vrchol $(500,0)$ se posune o $500\cdot(0{,}0052;\,-0{,}0048)=(2{,}6;\,-2{,}4)$ do bodu $(502{,}6;\,-2{,}4)$, vrchol $(0,500)$ do bodu $(-2{,}4;\,502{,}6)$. Obě hrany se pootočí asi o $\frac{2{,}4}{502{,}6}\,\mathrm{rad}\approx 0{,}27^\circ$, každá na opačnou stranu. Úhel u počátku se zvětší přibližně na $90{,}5^\circ$.
1. Úhlopříčky měly délku $500\sqrt 2\approx 707{,}1\,\mathrm{mm}$ a míří do směrů $(1,1)$ a $(-1,1)$, tedy podél vláken a napříč. První se prodlouží o $0{,}04\,\%$ na $707{,}4\,\mathrm{mm}$, druhá o $1\,\%$ na $714{,}2\,\mathrm{mm}$. Liší se asi o $7\,\mathrm{mm}$.
```

(pr-cv10-sikmy-lepeny-spoj)=
## Šikmý lepený spoj

Stejným způsobem se přepočítává i napětí, tedy síla připadající na jednotku plochy. Popisuje ho symetrická matice $\sigma$. Čísla na diagonále jsou normálová napětí (tah nebo tlak) ve směru os a číslo mimo diagonálu je smykové napětí. Podrobněji se napětí budeme věnovat v pozdější přednášce, zde stačí tento popis a pravidlo pro otočení os.

Uvažujme tyč ve směru osy $x$ namáhanou v ose tahem, při kterém vzniká jednotkové tahové napětí. Tyč je slepena spojem, který svírá s kolmicí na osu úhel $\theta$. (Nakreslete si obrázek.) Normálovým napětím rozumíme napětí ve směru kolmém na spoj.

1. Ukažte, že pro nenulový úhel $\theta$ je normálové napětí ve
  spoji menší, než by odpovídalo normálovému napětí pro spoj kolmý na osu tyče.
1. Ukažte, že normálové napětí je klesající funkcí úhlu $\theta$ na intervalu od nuly do $\frac \pi2$.
1. Určete normálové a smykové napětí pro extrémní případ $\theta=\frac \pi 2$ a popište, jak by takový spoj vypadal.
1. Určete smykové napětí ve spoji a určete, pro jakou hodnotu úhlu je smykové napětí největší.
1. Určete, jestli je v tomto případě z hlediska působícího napětí výhodnější udělat šikmý spoj po směru nebo proti směru hodinových ručiček.  

````{prf:example} Řešení
:class: dropdown
:nonumber:

V souřadné soustavě podle zadání je tah ve směru osy $x$ roven jedné a další komponenty jsou nulové. Tedy $\sigma=\begin{pmatrix}  1 & 0 \\ 0& 0\end{pmatrix}.$ Osy otočíme proti směru hodinových ručiček, tj. o kladný úhel $\theta$. Přecházíme z os tyče do os spoje, a proto použijeme vztah $R^T\sigma R$ (je $R^{-1}=R^T$).

Dostáváme (při zkráceném označení $S=\sin\theta$ a $C=\cos\theta$)
$$\begin{aligned} R^{-1}\sigma R &=  \begin{pmatrix}    C & S\\ -S&C  \end{pmatrix}\begin{pmatrix}  1 & 0 \\ 0& 0\end{pmatrix}  \begin{pmatrix}    C & -S\\ S&C  \end{pmatrix}  \\&=  \begin{pmatrix}    C & S\\ -S&C  \end{pmatrix}\begin{pmatrix}  C & -S \\ 0& 0\end{pmatrix}=\begin{pmatrix}  C^2 & -CS \\ -CS& S^2\end{pmatrix}\end{aligned}$$
a normálová a smyková složka napětí jsou po řadě $\cos^2\theta$ a $-\sin\theta \cos\theta = -\frac 12 \sin(2\theta).$

Odsud již dostaneme odpovědi na všechny uvedené otázky.

1. Normálové napětí udává funkce $$\cos^2\theta.$$ Ta je rovna jedné pro $\theta=0$, tj. pro nulový sklon spoje. Pro nenulový sklon je menší než jedna (uvažujeme sklon maximálně do 90 stupňů).
1. Derivace normálového napětí pro $\theta$ z intervalu od $0$ do $\frac \pi2$ je $$\frac{\mathrm d}{\mathrm d\theta}\cos^2{\theta}=2\cos\theta (-\sin\theta)=-\sin(2\theta)<0.$$ Záporná derivace značí klesající funkci. 
1. Pro $\theta=\frac \pi 2$ by normálové napětí bylo nulové a smykové také nulové. Jednalo by se vlastně o podélně spojené kusy materiálu a při uvedeném namáhání by bylo jedno, jestli jsou slepené nebo ne. 
1. Smykové namáhání je prvek v matici mimo hlavní diagonálu. V našem případě $-\frac 12 \sin(2\theta)$. Smykové namáhání je maximální, pokud má tato funkce maximum nebo minimum. Takový extrém je pro $2\theta=\frac \pi 2$, tj. pro $\theta = \frac\pi4.$ Maximální smykové namáhání je pro spoj skloněný pod úhlem 45 stupňů.
1. Nezáleží. Změnou znaménka u úhlu $\theta$ se napětí ve směru kolmo na spoj ani podél spoje nemění, funkce $\cos^2\theta$ i $\sin^2\theta$ jsou obě sudé. U smykového napětí se mění znaménko, ale to jenom znamená namáhání v opačném smyslu (Pokud si na stěnu materiálu nakreslíme čtvereček s jednou stranou podél spoje a s druhou stranou kolmo na spoj, podle směru sklonu spoje máme dva zrcadlové případy, jak se tento čtvereček deformuje. Tomu odpovídá opačné znaménko smykového napětí.)

\iffalse

Snadno je odpověď patrná i z obrázku, kde jsou vyneseny funkce z jednotlivých komponent transformovaného tenzoru. 

```{figure} namahani.png
Napětí v šikmém lepeném spoji pro jednotkový tah v ose tyče v závislosti na úhlu spoje.
```

[Kód pro vygenerování obrázku](https://sagecell.sagemath.org/?z=eJyFUD1ugzAU3pG4wxMTRA6NsnOLTo0ymOCCW2NbfobCIXoIxgy9QKVO7sFqh1KBMtSL38_3Z_NWK2NBdq0egSJIHUd8nrXUaqGs4GWux1CFvRY2juLINsxSKDw8F1yipheW7n2j-cORLPfxcMjiqKILkhpDx_TkK-QyvUlku90Nf1G4Guy3kM3-nOWPIcEzrwnQwSv7SDl2ZUiIqTcMfWhmAtkYb33ukvxnTCCO4PcIWjJRnBKpTOsmoXr3BZY20IM2vXQfoJAlBO73DCrTNe66ALAdX_32CpJ6YOMmT07O_iF0yJHZdJidEvfZMAFaKau-31kAEbDcClYkT27qOQqFdi3ia_Ak0a1JgFq9sGSWrw2vli8TrGbyr8NGvaXZD-3IwKg=&lang=python&interacts=eJyLjgUAARUAuQ==)

\fi

````
