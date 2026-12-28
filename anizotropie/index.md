# Anizotropie

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Dřevo vede teplo i vlhkost podél vláken lépe než napříč. Co se stane, když vlákna nejdou podél hrany dílce, ale šikmo? Kudy potom teplo a voda potečou?

Po této přednášce budete umět

* vypočítat gradient a vysvětlit, co říká o rozložení teploty nebo vlhkosti,
* rozhodnout, kdy materiálu stačí jedno číslo a kdy potřebuje matici,
* přepočítat vlastnosti materiálu z os vláken do os výrobku a naopak.
```

## Gradient: kam veličina roste nejrychleji

https://youtu.be/trdMQ6WOGlk

Pokud nerovnoměrnost v prostorovém rozložení skalární veličiny iniciuje nějaký děj, je nutné znát směr, ve kterém tato veličina roste nebo klesá. Například nerovnoměrnost v prostorovém rozložení teploty dává vznik toku tepla. V jednorozměrném případě je situace jednoduchá a stačí se řídit znaménkem derivace. Ve dvourozměrném nebo trojrozměrném případě je bohužel situace složitější ale i zde máme nástroj pro detekci směrů ve kterých veličina roste nebo klesá a také intenzity tohoto růstu nebo poklesu.

Teplota v desce závisí na poloze, $T=T(x,y)$. Parciální derivace $\frac{\partial T}{\partial x}$ říká, jak se teplota mění ve vodorovném směru, a $\frac{\partial T}{\partial y}$, jak se mění ve svislém směru. Když obě čísla zapíšeme do jednoho vektoru, dostaneme informaci o změně ve všech směrech najednou.

```{prf:definition} Gradient
:nonumber:
 Buď $f(x,y)$ funkce dvou proměnných, která má
parciální derivace. *Gradientem* funkce $f$ rozumíme
vektor
$$\nabla f:=\left(\frac{\partial f}{\partial
    x},\frac{\partial f}{\partial y}\right).$$
```

```{prf:remark} Fyzikální význam gradientu
:nonumber:
 Gradient skalární veličiny $f$ je vektorová veličina, která vyjadřuje směr a intenzitu maximálního růstu veličiny $f$. Přesněji, výsledkem gradientu je vektor ve směru maximálního růstu veličiny $f$. Délka tohoto vektoru je nárůst veličiny $f$ na intervalu jednotkové délky. Pro rovnoměrně rozloženou veličinu  v prostoru (konstantní) je gradient nulový. Proto je možné gradient chápat jako míru nerovnoměrného rozložení veličiny v prostoru. Řada fyzikálních dějů probíhá tak, že tato nerovnoměrnost vyvolá proudění, které se snaží tuto nerovnoměrnost vyrovnat, například vedení tepla nebo difuze. V praxi nás proto většinou zajímá směr maximálního poklesu, tj. $-\nabla f$.
```

**Příklad.** Teplota v desce je $T(x,y)=60-3x-4y$, kde teplota je ve stupních Celsia a souřadnice v centimetrech. Kam a jak rychle teplota klesá?

**Řešení.** Gradient je $\nabla T=(-3,-4)$. Teplota roste nejrychleji ve směru $(-3,-4)$, tedy doleva dolů. Nejrychleji klesá v opačném směru $-\nabla T=(3,4)$. Délka gradientu je $\sqrt{3^2+4^2}=5$, takže v tomto směru klesne teplota o $5\,^\circ\mathrm C$ na každém centimetru.

Čáry spojující místa se stejnou teplotou se nazývají *izotermy*. Podél izotermy se teplota nemění, a gradient je proto na ni kolmý.

````{prf:algorithm} Vektorové funkce a operátor nabla
:class: dropdown

Výstupem vektorové funkce je vektor. Vstupem je buď reálné číslo (funkce jedné proměnné), nebo vektor. V prvním případě se jedná o parametrickou křivku v [rovině](https://sagecell.sagemath.org/?z=eJxTVghILErMTS0pykzOrlSoSkxJzEtUyC7KLMtO5OXi5SqxLUss0lAvUdfk5SqAq4wvyMkv0YhOzi_WKNHUUSjOzAPSsToKGgY6BZmamgDCkhs_&lang=sage&interacts=eJyLjgUAARUAuQ==) nebo v [prostoru](https://sagecell.sagemath.org/?z=eJxTVghILErMTS0pykzOrlSoSkxJzEtUyC7KLMtO5OXi5SqxLUss0lAvUdfk5SqAq4wvyMkvMU7RiC7RSs4v1ijR1FEo0SrOzAOxSmJ1FDQMdMy0CjI1NQHngx4S&lang=sage&interacts=eJyLjgUAARUAuQ==), ve druhém případě bývá zpravidla na vstupu stejný počet veličin jako na výstupu a jedná se o vektorové pole (každému bodu v rovině je přiřazen [rovinný vektor](https://sagecell.sagemath.org/?z=eJyr0KnUqbItSyzSUK9QqFSoUtfk5SrIyS-JL0tNLskvik_LTM1J0dDQrdSp0NRR0KjQ0TXUMQSxKqGsxOICoMr4osSSzHxbQ00A7BcYPA==&lang=sage&interacts=eJyLjgUAARUAuQ==) nebo každému bodu v prostoru je přiřazen prostorový vektor). Vektory zapisujeme pomocí jejich komponent následovně.
$$\vec F=(P,Q,R)=P\vec i+Q\vec j+R\vec k = P\vec e_1+Q\vec e_2+R\vec e_3$$

**Poznámka.** Formálně též často píšeme
$$\left(\frac{\partial}{\partial x},\frac\partial{\partial y}\right)f,$$
kde
$\nabla=\left(\frac{\partial}{\partial x},\frac\partial{\partial
    y}\right)$ je operátor, se kterým pracujeme jako s
vektorem. Nazývá se *nabla* nebo *Hamiltonův operátor*. 

````

## Podnět a odezva

Nerovnoměrné rozložení teploty je *podnět*, který vyvolá *odezvu*, tok tepla. U nerovnoměrné vlhkosti je odezvou tok vody. Podnět i odezva mají velikost a směr, a jsou to tedy vektory.

V první přednášce jsme pro tok tepla v jednom směru používali Fourierův zákon $q=-\lambda\frac{\mathrm dT}{\mathrm dx}$. V rovině nahradí derivaci gradient. Aby se vodivost nepletla s vlastním číslem $\lambda$, budeme ji zde značit $k$ a píšeme
$$\vec q=-k\nabla T.$$
Záporné znaménko vyjadřuje, že gradient míří k vyšší teplotě, ale teplo teče k nižší. Tok míří přesně tam, kam teplota nejrychleji klesá. Ve dřevě to ale tak jednoduché není.

\iffalse 

<div class='obtekat'>

```{figure} ../matice/pole.jpg
Na poli voda teče v podstatě z kopce, ale brázdy tvořící strukturu pole můžou směr stáčet a případně tok zpomalovat. Totéž se může dít a děje v řadě porézních materiálů. Zdroj: pixino.com
```

</div>

\fi

Matice chápejme jako zobrazení, které má na vstupu vektor a na výstupu opět vektor. Vstupem bývá většinou podnět, kde rozhodující je nejenom síla podnětu, ale i jeho směr. Například nerovnováha tlaku. Výstupem bývá odezva, například proudění vyvolané nerovnováhou tlaku. Tato odezva v izotropním prostředí má směr podnětu, v prostředí s určitou strukturou by se však směr odezvy mohl odchýlit. 

Užitečnost maticového součinu v materiálovém inženýrství si můžeme znázornit na proudění vody po povrchu země. Voda teče z kopce dolů, tento směr však můžeme ovlivnit vyoráním brázd. Hnací síla je gravitace, která směřuje z kopce dolů. Odezvou na gravitaci je tok vody, který směřuje velkou rychlostí dolů, pokud je pooráno po spádnici, malou rychlostí dolů, pokud je pooráno po vrstevnici a pokud je pooráno našikmo, tak něco mezi směrem dolů a směrem brázdy. V materiálu se může odehrávat totéž. 

Výše popsané chování pozorujeme i u proudění podzemní vody, kde hnací silou kromě hladiny podzemní vody může být tlak, nebo u proudění vody ve dřevě, kde hnací silou definující pojem "z kopce dolů" je nerovnoměrnost v rozložení koncentrace vody ve dřevě (jedna část dřeva má větší vlhkost než jiná část) nebo  nerovnoměrnost v teplotě (termodifuze, Soretův efekt, transport vlhkosti vyvolaný rozdílem teplot). Výsledné proudění však nemusí přesně sledovat pokles koncentrace vlhkosti. Například dřevo vede podélně vlhkost zpravidla více než desetkrát lépe než v jiných směrech a chová se tedy, jako by v něm byly brázdy odklánějící vodu do podélného směru.

**Matematický prostředek, který umožňuje snadno vektoru změnit velikost nebo i směr je právě tenzor (matice) a maticový součin.**

Místo jednoho čísla $k$ tedy použijeme matici $K$.

$$\vec q=-K\nabla T$$ (anizotropie-fourier)

```{prf:remark} Tenzor
:nonumber:
 Pod pojmem *tenzor* si můžeme představit veličinu, která figuruje v nějakém fyzikálním zákoně spojujícím dvě vektorové veličiny (podnět a odezvu na podnět) a násobení tenzorem definuje vztah mezi nimi. Pokud jsou podnětem a odezvou vektory, které mají stejný směr, stačí toto násobení provést pomocí skalární veličiny. Pokud však směr vektoru udávajícího odezvu není stejný jako směr vektoru udávajícího podnět, je nutné použít postup, který si s jiným směrem vektoru na vstupu a na výstupu poradí. A tímto postupem je právě maticový součin. Zatímco tedy například tok tepla v izotropních materiálech můžeme studovat pomocí skalárních materiálových charakteristik, tok tepla v anizotropních materiálech už musíme popisovat pomocí tenzorových materiálových charakteristik. Proto například u vedení tepla ve dřevě udáváme součinitele vedení tepla $\lambda_L$, $\lambda_R$ a $\lambda_T$ pro každý anatomický směr samostatně a z těchto veličin poté sestavujeme tenzor tepelné vodivosti $$\begin{pmatrix}\lambda_L &0&0 \cr 0&\lambda_R&0\cr 0&0&\lambda_T\end{pmatrix}.$$ 
```

## Izotropní, ortotropní a anizotropní materiál

* **Izotropní materiál** má ve všech směrech stejné vlastnosti. Stačí jedno číslo a odezva má vždy směr podnětu. Příkladem je sklo, kov nebo plast. V rovině desky se tak přibližně chová i MDF.
* **Ortotropní materiál** má navzájem kolmé význačné směry s různými vlastnostmi. Takové je dřevo, překližka nebo tkanina s kolmými vlákny. V osách mířících do těchto směrů je matice diagonální a na diagonále má pro každý směr jedno číslo.
* **Anizotropní materiál** má vlastnosti závislé na směru. Je to nejobecnější případ a ortotropní materiál je jeho zvláštním případem.

Matice ortotropního materiálu je diagonální jen ve správně zvolených osách. Pokud osy výkresu nemíří podél vláken, vypadá matice jinak, i když je materiál stále stejný.

(pr-anizotropie-tok-tepla-podel-a-napric-vlakny)=
**Příklad (vlákna podél hrany).** Dřevo má podél vláken vodivost $0{,}30$ a napříč $0{,}15\,\mathrm{W}/(\mathrm{m\cdot K})$. Osa $x$ míří podél vláken, a proto
$$K=\begin{pmatrix}0{,}30&0\\0&0{,}15\end{pmatrix}.$$
Pokud teplota klesá ve směru $x$ nebo ve směru $y$, teče teplo stejným směrem. Klesá-li ale stejně rychle v obou směrech, je podnět $-\nabla T$ násobkem vektoru $(1,1)$ a odezva násobkem vektoru $(0{,}30;\,0{,}15)$. Teplo teče víc podél vláken.

## Vlákna šikmo k hraně

Chování libovolného systému nezávisí na souřadné soustavě, ve které tento systém popisujeme. Opravdu, dřevo neví, jak jsme si zvolili osy  soustavy souřadnic. Ani, zda používáme pravoúhlou soustavu či jinou. Už vůbec dřevo nepozná, zda úlohu řešíme v pravotočivé či levotočivé soustavě souřadnic. Vhodná volba souřadné soustavy přirozeně neovlivní chování systému. Může ale značně usnadnit výpočty. Proto například při studiu obdélníkového objektu volíme osy ve směru hran. Proto například při studiu dřeva volíme souřadné osy v anatomických směrech dřeva. Tyto dva požadavky jsou částečně proti sobě v případě, že studujeme obdélníkový materiál s hranami jdoucími jiným směrem, než jsou anatomické směry dřeva. Naučíme se s tímto problémem vypořádat. Naučíme se používat matice k přechodu mezi souřadnými soustavami. Naučíme se transformovat fyzikální vlastnosti popsané maticemi z jedné soustavy do druhé.

V inženýrských problémech je častou aplikací lineární algebry
transformace úlohy do vhodných souřadnic, ve kterých je popis
jednodušší. Zpravidla se jedná o prosté otočení. Toto se používá při
studiu dřeva, které má anatomicky význačné směry, při studiu
vrstvených materiálů, při studiu chování vodorovně uložených
geologických vrstev. Nemusí však vždy jít jenom o materiál s
charakteristickými směry. Transformace mezi souřadnicemi se používá
například v letectví, kdy je jedna souřadná soustava spojena s trupem
a další dvě jsou pootočené ve směru křídel šípovitě připojených k
trupu.

Nyní dílec vyřízneme tak, že vlákna svírají s hranou, tedy s osou $x$, úhel $\theta=30^\circ$ proti směru hodinových ručiček. Vlastnosti známe v osách vláken, ale pokles teploty a tok chceme v osách dílce. Musíme mezi nimi přecházet.

https://youtu.be/uOmV6DGMPbw

Slouží k tomu matice rotace
$$R=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.$$
Její první sloupec je jednotkový vektor ve směru vláken a druhý sloupec jednotkový vektor kolmo na vlákna, oba zapsané v osách dílce. Násobením maticí $R$ proto převedeme souřadnice **z os vláken do os dílce**. Zpátky, z os dílce do os vláken, vede inverzní matice $R^{-1}=R^T$.

````{prf:algorithm} Matice přechodu mezi souřadnými soustavami
:class: dropdown

\iffalse

manimp:MatrixMultiplication|Pomocí maticového násobení můžeme snadno přecházet od jedné soustavy souřadnic k jiné. (Poslední část prezentace).

<div class='obtekat'>

```{figure} ../inverzni_matice/souradnice.png
Matice rotace a maticové násobení umožňuje vyjádření souřadnic v různých vzájemně pootočených souřadných soustavách.
```

</div>

\fi

Ukážeme si, že pomocí matic je možné přepočítávat souřadnice mezi jednotlivými souřadnými soustavami. Praktické využití je studium ortotropních materiálů v situacích, kdy pro matematický popis jsou výhodné směry os, ale roviny symetrie neodpovídají souřadným rovinám. Například dřevěný kvádr je vhodné studovat tak, že hrany kvádru jsou rovnoběžné se souřadnými osami. Materiálové vlastnosti jsou známy v anatomických směrech dřeva. Pokud tyto směry nejsou rovnoběžné s osami (kvádr je nařezaný našikmo), je potřeba mezi souřadnými soustavami přecházet. To se dá elegantně udělat pomocí maticového násobení a inverzní matice. 

Předpokládejme, že v rovině jsou dány dvě kartézské soustavy souřadnic $\mathcal B$ a $\mathcal B'$, které jsou vzájemně pootočené o úhel $\theta$. V těchto soustavách budou souřadnice $(x,y)^T$ a $(x',y')^T$. Je-li soustava $\mathcal B'$ otočená oproti soustavě $\mathcal B$ o úhel $\theta$ proti směru hodinových ručiček, má (viz obrázek) jednotkový vektor ve směru osy $x'$ v bázi $\mathcal B$ souřadnice $(\cos(\theta),\sin(\theta))^T$ a jednotkový vektor ve směru osy $y'$ má v bázi $\mathcal B$ souřadnice $(-\sin(\theta),\cos(\theta))^T$. Proto je vztah mezi souřadnicemi dán maticovým součinem $$\begin{pmatrix}x\\y\end{pmatrix}_{\mathcal B}=\begin{pmatrix}  \cos\theta & -\sin \theta\\  \sin\theta & \cos\theta\end{pmatrix}\begin{pmatrix}x'\\y'\end{pmatrix}_{\mathcal B'}.$$
Matice $$R=\begin{pmatrix}  \cos\theta & -\sin \theta\\  \sin\theta & \cos\theta\end{pmatrix}$$ je matice, kterou jsme poznali jako matici rotace. Je to matice, která svým působením pootočí vektor který ji násobí zprava o úhel $\theta$ proti směru hodinových ručiček.
Ve výše uvedeném kontextu se tato matice nazývá maticí přechodu mezi oběma uvažovanými souřadnými systémy. Matice přechodu umožňuje najít souřadnice
vektoru v jedné souřadné soustavě pomocí souřadnic vektoru v souřadné soustavě vzniklé pootočením díky vztahu $$\begin{pmatrix}x\\y\end{pmatrix}_{\mathcal B}=R\begin{pmatrix}x'\\y'\end{pmatrix}_{\mathcal B'}.$$
Tato matice má inverzní matici a proto evidentně můžeme mezi souřadnicemi přecházet i v opačném směru vztahem $$R^{-1}\begin{pmatrix}x\\y\end{pmatrix}_{\mathcal B} = \begin{pmatrix}x'\\y'\end{pmatrix}_{\mathcal B'}.$$

Matici transformace popisující otočení souřadnic budeme zkráceně označovat $R$, pokud budeme potřebovat zdůraznit velikost úhlu, použijeme $R(\theta)$ a pokud budeme potřebovat matici rozepsat ve složkách, budeme zkracovat výrazy $\cos\theta$ a $\sin\theta$ na $C$ a $S$ a psát
$$R= \begin{pmatrix}  C & -S \\ S & C\end{pmatrix}.$$
Potom například platí
$$R^{-1}=\begin{pmatrix}  C & S \\ -S & C\end{pmatrix}.$$

````

(pr-anizotropie-tok-tepla-pri-sikmych-vlaknech)=
### Výpočet ve třech krocích

**Příklad.** Teplota v dílci klesá ve směru osy $x$ o $1\,^\circ\mathrm C$ na každém centimetru, tj. o $100\,^\circ\mathrm C$ na metr. Jaký je tok tepla?

**Řešení.** Podnět v osách dílce je $-\nabla T=(100,0)$.

1. *Podnět převedeme do os vláken.*
 $$R^T\begin{pmatrix}100\\0\end{pmatrix}=\begin{pmatrix}100\cos 30^\circ\\-100\sin 30^\circ\end{pmatrix}\approx\begin{pmatrix}86{,}6\\-50\end{pmatrix}$$
1. *V osách vláken vypočítáme tok.* Zde je matice diagonální a každou složku stačí vynásobit její vodivostí.
 $$\begin{pmatrix}0{,}30&0\\0&0{,}15\end{pmatrix}\begin{pmatrix}86{,}6\\-50\end{pmatrix}\approx\begin{pmatrix}26{,}0\\-7{,}5\end{pmatrix}$$
1. *Tok převedeme zpět do os dílce.*
 $$R\begin{pmatrix}26{,}0\\-7{,}5\end{pmatrix}\approx\begin{pmatrix}26{,}3\\6{,}5\end{pmatrix}$$

Tok má i svislou složku, přestože se teplota ve svislém směru nemění. Od osy $x$ je odchýlený o úhel, pro který platí $\operatorname{tg}\varphi=\frac{6{,}5}{26{,}3}$, tedy asi o $14^\circ$ směrem k vláknům.

```{figure} vlakna_tok.png
Teplota klesá zleva doprava, izotermy jsou svislé (tečkovaně). Vlákna odkloněná o $30^\circ$ stáčejí tok tepla asi o $14^\circ$.
```

Stejný postup se používá, i když chceme najít deformaci vyvolanou působícím napětím. Protože konstanty udávající materiálovou odezvu máme změřeny v anatomických směrech dřeva, je nutno nejprve zjistit, jaké namáhání je v těchto směrech, pomocí materiálových konstant zjistíme, jaká je deformace v těchto směrech a poté zpětnou transformací přepočítáme tuto deformaci do původních souřadnic.

### Jedna matice místo tří kroků

Postup platí pro jakýkoliv podnět. Tři násobení za sebou proto můžeme spojit do jedné matice.

```{prf:theorem} Matice materiálu v osách dílce
:nonumber:
Jsou-li vlastnosti materiálu v osách vláken popsány maticí $K$ a vlákna jsou odkloněna od osy $x$ dílce o úhel $\theta$ proti směru hodinových ručiček, popisuje materiál v osách dílce matice
$$K'=RKR^T,\qquad R=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.$$
Zpět do os vláken vede vztah $K=R^TK'R$.
```

Vzorec čteme zprava doleva: převeď podnět do os vláken, vynásob vodivostmi, převeď výsledek zpět. Pro náš dílec vychází
$$K'=R\begin{pmatrix}0{,}30&0\\0&0{,}15\end{pmatrix}R^T\approx\begin{pmatrix}0{,}263&0{,}065\\0{,}065&0{,}188\end{pmatrix}.$$
První sloupec je odezva na jednotkový podnět ve směru $x$. Po vynásobení stem dostaneme stejný tok $(26{,}3;\,6{,}5)$ jako předtím.

**Pozor na směr otáčení.** V literatuře i ve sbalených blocích níže najdete také vzorec $R^TAR$. Není v tom rozpor, jen se přechází opačným směrem, z původních os do pootočených. Zaměnit oba vzorce je snadné, a výsledek proto vždy zkontrolujte.

* Větší číslo na diagonále patří té ose dílce, která je blíž k vláknům.
* Pokud vlákna stoupají zleva doprava a podél vláken je vodivost větší, jsou čísla mimo diagonálu kladná. Klesají-li, jsou záporná.
* Součet čísel na diagonále se otočením nemění, zde $0{,}263+0{,}188\approx 0{,}30+0{,}15$. Nemění se ani determinant.

Transformace tenzorů je užitečná a důležitá činnost. Bohužel však vzorce s touto transformací spojené nejsou natolik zapamatovatelné, aby bylo obvyklé s nimi pracovat. Možnosti jsou v zásadě tři.

* Mít vzorce v psané podobě po ruce a pouze do nich dosazovat.
* Mít k dispozici jednoduše zapamatovatelný postup, jak s transformacemi pracovat. Takový postup existuje, nazývá se [Mohrova kružnice](https://cs.wikipedia.org/wiki/Mohrova_kru%C5%BEnice) a po zapracování se jedná o efektivní grafickou metodu pro transformaci tenzorů. Zpravidla je v literatuře popsána pro tenzor napětí, funguje však obecně.
* Pracovat pouze s elementárními prostředky lineární algebry. Na rozdíl od předchozích bodů máme přehled o tom, co a proč děláme (oproti vzorcům) a nemusíme se učit další metodu (oproti Mohrově kružnici).

````{prf:algorithm} Zobrazení v různých soustavách souřadnic
:class: dropdown

Ukážeme si důležité využití matice přechodu. Předpokládejme, že máme
zobrazení $f\colon X\to Y$, které je možno charakterizovat maticemi.  Na
vstupu i výstupu je tedy vektor.
Může se jednat třeba o zobrazení, které působícím silám přiřadí
deformaci tělesa, což uvidíme v Hookově zákoně později. Může
se jednat také o zobrazení, které vektoru charakterizujícímu změnu tlaku v
podzemní vodě nebo změnu koncentrace vody ve dřevě přiřadí směr proudění. (Směr podnětu a výsledného proudění si nemusí odpovídat,
protože voda je poháněna rozdílem tlaků ve směru největšího poklesu
tlaku nebo rozdílem koncentrací ve směru největšího poklesu koncentrace, ale současně si v anizotropním prostředí hledá cestu nejmenšího
odporu).

Nechť je naše zobrazení vyjádřeno v nějaké souřadné soustavě $\mathcal
B$ maticí $A$, tj. $$Y=AX,$$ kde $X$ a $Y$ jsou souřadnice vzoru a
obrazu v souřadné soustavě $\mathcal B$. Budeme chtít toto zobrazení
vyjádřit v jiné soustavě. Například v soustavě $\mathcal B'$ takové,
že platí $X=PX'$ a $Y=PY'$, kde čárkovaná písmena jsou souřadnice v
čárkované souřadné soustavě $\mathcal B'$. Dosazením získáme $$PY'=APX'$$ a po
vynásobení inverzní maticí $$P^{-1}(PY')=P^{-1}(APX'),$$ tj.
$$Y'=(P^{-1}AP)X'.$$ V pootočených souřadnicích $\mathcal B'$ je tedy zobrazení charakterizováno
maticí $P^{-1}AP$. Pro vhodně zvolenou matici $P$ může být matice v
nové bázi podstatně jednodušší než matice v bázi původní.


Stejným způsobem se transformují i fyzikální veličiny popisované maticemi, nazývané tenzory.

\iffalse

* [Ukázka Sage](https://sagecell.sagemath.org/?z=eJytkU1v2zAMhu8G_B8INEWkRM3ioOlNB5-GHQb4sJuRFYqtzmoV0ZNlr_Gw_z469ryP9lJgBkzT4ks9fMFUnlTw5pnl-V7sDiLfUTxwuAI6N4WOo-y3InnXfPWB7bm42f1Kh5b5eBbQFZvglWtqbDTjMN8HtddFhWULJUJjnrBzGo6q1xBHVxAUHWA7FSihioFGg1NtYU4aKqtLFaDGvtSPJo7iqKnwG7AqnCzzy0Uqr5uFgEU2fJfXzKqgn1nKxZhknB6apVelcqbr0Z8ly7diSy6SKSYUt5u9SDZ3Qzb-U43_y8o-f79JfqQTagSwbGNcp_1gmq_SVTbyJu8dOOwudi-jv5n_P1YRR3j0qj_LPFt1ugjomeHwgB4MGAeXmQ5x9OHje1mjcYGNcgEFWvRy6XW5FLSgXsvbLV_XaM9f0L2uUraulCQzfG2N06-J-Iiidz3iLgPMgFl7tK3-WzxyJ_mDsVZ-8q3-A_qid1gfo2bSNDVZv_e0FpQJ_wkl8e8J&lang=sage&interacts=eJyLjgUAARUAuQ==)
* [Ukázka Python](https://sagecell.sagemath.org/?z=eJyNUk2umzAQ3iNxhxFvAwhogpTuWHADFlU30WvlBCs4gMe1DS25Qw_SQ3TVHqxjQvJI36vUjTU_33zfNyM_gegVagutFA2OXIIcejUBg56pDm0nDr63QJaOAanutZ7ZBZapyUWurzrre08gmbGMKAUozY1EYwXxKkKzo6uOvObHloNESwUCCbDCtAM0WFPN96TKDLefqSEtKitQmpCojsJQWOwSMINy1Kb4oAceOc0SztyZEkR4wYNmF1LyvbIgLipr8S3c73dJ_pzsc3qf56FqNeT4SX-AGsGIFkfJ4UAs4ICWUQGHpUEBdQQYWoENR9FzaDpeM0s7Xmp-Jt3qQXf7zm30RdtwFyVpvsqcnXVzjSSTmdVMGoWGhxGQk_kiYVAWQVJG97SitJoX-ri2Lt46CdSCnVCyzl2HLqDHdoJe9EgrsHHVH-BsaFGlWUsMBJJDR__kRfRTmG6juIxn9Ti-ZeTD98YL6unhBJtkQ7tul3dL7ybbJdvsvYuuOfUeN_a92fVUlPFMeGfOoYDqVrti8hsodyj6iJn7lGFMHpjWbArnZpQEKQYJdOzAuyKosee_v_M2iN4cuTL_NTMX4TrZDv-YvDqhSUzT1ahFUpO_fsJ_Cb-en6VvLD8afGWj4ycu63DJTlrcY9Pg1zD6A0mFUhA=&lang=python&interacts=eJyLjgUAARUAuQ==)

\fi

````

````{prf:algorithm} Transformace tenzoru napětí do směrů dřeva a do roviny lepeného spoje
:class: dropdown

https://youtu.be/7Oi3ruVNUzI

\iffalse

<div class='obtekat'>

```{figure} ../inverzni_matice/pozgaj.jpg
Úloha na transformaci tenzoru napětí do anatomických směrů dřeva. Znázorněná krychlička je jenom reprezentující element většího tělesa. Zdroj: A. Požgaj a kol., Štruktúra a vlastnosti drevá. 
```

```{figure} ../inverzni_matice/kytara_leta.png
Stejná úloha jako výše (leta ve dřevě jdou pod úhlem 30 stupňů a transformujeme do tohoto směru) méně inženýrským přístupem.
```

```{figure} ../inverzni_matice/spoj_drevo_sikmy.jpg
U šikmého lepeného spoje se používá transformace do roviny spoje k posouzení únosnosti tohoto spoje. Lepidlo má definovanou pevnost spoje při normálovém a smykovém namáhání a transformace nám prozradí, jak se předpokládané namáhání projeví v těchto směrech a zda lepidlo spoj udrží.
```

</div>

\fi

V knize A. Požgaj a kol., Štruktúra a vlastnosti drevá, je následující
úloha (str. 322, vydání 1997, ISBN 80-07-00960-4). Dřevo v konfiguraci podle obrázku je namáháno pouze tahovou
silou svisle, tedy tenzor napětí má jenom jednu nenulovou
složku. Naším cílem je pootočit souřadnou soustavu tak, aby byl tenzor
napětí vyjádřen v anatomických směrech dřeva. Úloha je v knize vyřešena pomocí směrových kosinů. Ukážeme si alternativní způsob, který je výhodný v tom, že využívá pouze základní aparát lineární algebry. Původní souřadnice
$(x_1,x_2)$ označíme $(x,y)$, osa $x$ směřuje vodorovně vpravo (v obrázku $x_2$) a osa $y$ nahoru (v obrázku $x_1$). Tenzor napětí je $A=\begin{pmatrix}  0 & 0\\0& 10\end{pmatrix}$ (tah pouze ve směru osy $y$). Souřadnice je nutno pootočit o $30$ stupňů po směru hodinových ručiček, tj. v záporném směru. Nový tenzor napětí (viz [Sage](https://sagecell.sagemath.org/?z=eJx9ULtuwzAM3A34HwhkiCzIrVwXQRcPSZYODVB4NTIorhArsSVDD6PJH_U7-mOVH6mRoQUX8ng83HEBb0JypqUAVh_5QTMCrVJWldxDClIKxrpWOo-Cabh28JqHQcc0WtqKW7aMwiDPGma1-ERFUSqDBjwisRFy6vekmAcyc_Z7f72brymhnkpJQoeNq3idxSl9TF4obkUYtFpIC0gilD8Yd5hksrgnRhHe4Xt8hCOv1NcC3tX1yE59wEaVYoijuktZwVl5e47ASUh2hmunai6_v0CZSxho9pG1orcQBuv7oGlKsV-PiVZj7_3309PzvIJf4pBq84_I7WxSWf0psp1FktvXxqdJtMZbvIl-AGVpkmc=&lang=sage&interacts=eJyLjgUAARUAuQ==) nebo [Python](https://sagecell.sagemath.org/?z=eJxVjj0OwyAMhXck7sBoIoioulXKEbKwogyooQpScRA_Unv7koih8fQ--z3bPsQ9FYY1xC-zmWGkhJK6ufeEcUx29RYzyLviR391L6ahbK5Y_qCEtUqu1IQtNwZbkv-AMU0_99xtQjbMHjsuwlxYXMzLcp6Zp_91SqiWUuKm-jgmjwU0yONNPsyDhlPxHzCvP64=&lang=python&interacts=eJyLjgUAARUAuQ==)) je $$R(30^\circ)AR(-30^\circ)=\begin{pmatrix}   2.5 & -4.3\\-4.3&  7.5\end{pmatrix}.$$ V nových souřadnicích je směr $y'$ podélný a proto $\sigma_{RR}=2.5$
a $\sigma_{LL}=7.5$. Mimodiagonální složka udává komponentu $\sigma_{RL}=-4.3$, smykové napětí. Tento výsledek je stejný, jako výsledek získaný jiným postupem v knize, pomocí směrových kosinů. Použili jsme však jenom základní nástroje lineární algebry.

Výše uvedený výpočet používáme, pokud se snažíme transformovat působící napětí při posouzení, jaké smykové a jaké normálové napětí působí na šikmý lepený spoj. Pokud je spoj pod úhlem $30$ stupňů a v ose $y$ působí tahové napětí $10\,\mathrm{MPa}$, potom  normálové napětí namáhající tento spoj je $7.5\,\mathrm{MPa}$ a smykové napětí $4.3\,\mathrm{MPa}$.

````

````{prf:algorithm} Obecné vzorce pro transformaci tenzoru
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} ../inverzni_matice/jatawood.jpg
Schopnost transformovat tenzory napětí nebo deformace  je důležitá u studia vrstvených materiálů. Ty umožní anizotropii potlačit (překližka) nebo zvýraznit (lyže, luk). Někdy vrstvíme jen tak, pro krásu. Na obrázku Jatawood, pro výrobu rukojetí nožů. Zdroj: jatagan.eu
```

</div>

\fi

Úloha na transformaci tenzoru, kterou jsme řešili v předchozím bloku, je
v aplikacích velmi důležitá. Proto existuje řada grafických nebo
inženýrských metod na řešení tohoto úkolu. Tyto metody jsou důvtipné a názorné, například metoda Mohrovy kružnice, oproti lineární algebře však mají zásadní nevýhodu: uživatel se musí stále učit něco nového a dostává návod "jak", nikoliv "proč". Použitím aparátu lineární algebry, stejně jako dokážeme v pootočených souřadnicích vyjádřit libovolné zobrazení, dokážeme vyjádřit v pootočených souřadnicích i libovolný tenzor. Vzorce jsou stejné a navíc při otočení v rovině je matice rotace ortogonální, tj. inverzní matice je maticí transponovanou. Pro symetrický tenzor $A=\begin{pmatrix}  a_{11} & a_{12} \\ a_{12} & a_{22}\end{pmatrix}$
dostáváme v souřadnicích otočených o úhel $\theta$ proti směru hodinových ručiček
$$\begin{pmatrix}  a'_{11} & a'_{12} \\ a'_{12} & a'_{22}\end{pmatrix} = \begin{pmatrix}  C&S\\-S&C\end{pmatrix}\begin{pmatrix}  a_{11} & a_{12} \\ a_{12} & a_{22}\end{pmatrix}\begin{pmatrix}  C&-S\\S&C\end{pmatrix},$$
kde [po výpočtu](https://sagecell.sagemath.org/?z=eJyFUMGKgzAQvQv-Q_DSKImsHhc8FI8LPZi9qbukRWlAJxJTWfv1O7Fsa2WXDZkkvMl7M_MmaejOnhsriUwSjJTINCVHB-RE7ELf870i66U16ouWZc64qFkpWF7XmNs_Mkhnjo9ZPBmqLD98bzAKLKHBu5Ewttr0epIwE9vAVZvXCvivK0DuIaO0iK3jDXpsaBhG-6gI41H1Q6fa-bO9dB0N7yUOj2dQwZvuBw0N2HlTJFgxypca9xpIatybH8nzJBXcZ5EnUAQ9UKfmz1F4QHChwsJaefmRMoGRRiLKnan4dhj_AThezAWiHLNoqFO6N7LobWYGa3QniYKpMVfQo_2_vecmfe-mG4-X40hFxkUY3Qptff8GTrag5g==&lang=sage&interacts=eJyLjgUAARUAuQ==)
$$\begin{aligned}a'_{11}&=C^2a_{11}  + S^2a_{22} + 2CSa_{12},\\a'_{22}&=S^2a_{11}  + C^2a_{22} - 2CSa_{12},\\a'_{12}&=-CSa_{11} + CSa_{22} + (C^2 - S^2)a_{12}.\end{aligned}$$
Tento vztah je lineární vzhledem ke všem komponentám a je možné jej zapsat pomocí maticového násobení
$$\begin{pmatrix}  a'_{11}\\a'_{22}\\a'_{12}\end{pmatrix}=\begin{pmatrix}  C^2 & S^2 & 2CS\\  S^2 & C^2 & -2CS\\  -CS  & CS & C^2-S^2\end{pmatrix}\begin{pmatrix}  a_{11}\\a_{22}\\a_{12}\end{pmatrix}.$$
Tento vztah je uveden i v literatuře A. Požgaj a kol., Štruktúra a vlastnosti
drevá, a v e-opoře [Fyzikální a mechanické vlastnosti
dřeva](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9178). Zde
je také uvedena jedna z aplikací, transformace tenzoru deformací
naměřených při bobtnání dřeva. V této úloze je nutno tenzor deformací transformovat do anatomických směrů dřeva. To je
možné udělat po změření sklonu vláken a pootočení tenzoru o příslušný
úhel.


Inverzní operací je pootočení o úhel $-\theta$ a proto je snadné najít inverzní transformaci: vzhledem k sudosti funkce $\cos$ a lichosti funkce $\sin$ stačí změnit znaménko u členů s $S$, tj. 
$$\begin{pmatrix}  a_{11}\\a_{22}\\a_{12}\end{pmatrix}=\begin{pmatrix}  C^2 & S^2 & -2CS\\  S^2 & C^2 & 2CS\\  CS  & -CS & C^2-S^2\end{pmatrix}\begin{pmatrix}  a'_{11}\\a'_{22}\\a'_{12}\end{pmatrix}.$$

**Poznámka.** Pokud vypočteme derivaci členů $a'_{11}$ a $a'_{22}$ podle $\theta$, dostaneme použitím
$$\frac{\mathrm d}{\mathrm d\theta}C^2=\frac{\mathrm d}{\mathrm d\theta}\cos^2\theta=2\cos\theta(-\sin\theta)=-2CS,$$
a analogicky
$\frac{\mathrm d}{\mathrm d\theta}S^2=2SC$, $\frac{\mathrm d}{\mathrm d\theta}CS=-S^2+C^2$ derivace 
$$
\begin{aligned}
  \frac{\mathrm d a'_{11}}{\mathrm d\theta}&=   -2CSa_{11}+2SCa_{22}+2(C^2-S^2)a_{12}=2a'_{12},\\
  \frac{\mathrm d a'_{22}}{\mathrm d\theta}&=   2SCa_{11}-2CSa_{22}+2(S^2-C^2)a_{12}=-2a'_{12}.\\
\end{aligned}
$$
To znamená, že lokální extrémy diagonálních prvků nastávají v
okamžiku, kdy jsou prvky mimo diagonálu nulové. Toto pozorování
perfektně ladí s výsledky, které známe v lineární algebře i bez hledání
lokálních extrémů a bez derivací. Náznak tohoto konceptu uvidíme níže u anatomických směrů. Souvisí s vlastními
vektory matice.

**Pozor.** V případě tenzoru deformace se někdy namísto
mimodiagonální komponenty bere její dvojnásobek, protože ten má
názorný význam jako úhel smyku. Proto se někdy v literatuře uvádí
transformační vzorec pro deformace v upraveném tvaru, kdy u složek se
součinem $CS$ ve třetím sloupci není koeficient $2$ a u odpovídajících
složek ve třetím řádku tento koeficient naopak figuruje. Je proto
potřeba dávat pozor na to, s jakými komponentami je tenzor malých
deformací uvažován.

````

### Co říkají čísla mimo diagonálu

Čísla mimo diagonálu vyjadřují, že podnět v jedné ose vyvolá odezvu také ve druhé ose. Jsou-li nulová, míří osy do význačných směrů materiálu. Jsou-li nenulová, stáčí se odezva stranou.

|Úhel vláken|Matice $K'$|Odchylka toku|
|:---|:---:|---:|
|$0^\circ$|$\begin{pmatrix}0{,}300&0\\0&0{,}150\end{pmatrix}$|$0^\circ$|
|$30^\circ$|$\begin{pmatrix}0{,}263&0{,}065\\0{,}065&0{,}188\end{pmatrix}$|$14^\circ$|
|$45^\circ$|$\begin{pmatrix}0{,}225&0{,}075\\0{,}075&0{,}225\end{pmatrix}$|$18^\circ$|
|$60^\circ$|$\begin{pmatrix}0{,}188&0{,}065\\0{,}065&0{,}263\end{pmatrix}$|$19^\circ$|
|$90^\circ$|$\begin{pmatrix}0{,}150&0\\0&0{,}300\end{pmatrix}$|$0^\circ$|

U vlhkosti bývá rozdíl mezi podélným a příčným směrem mnohem větší než dvojnásobný, a stáčení je proto výraznější.

```{admonition} Otázka
:class: tip
Pro dílec s vlákny pod úhlem $45^\circ$ jsou obě čísla na diagonále stejná. Je tedy materiál v osách dílce izotropní?
```

```{admonition} Odpověď
:class: dropdown
Není. Čísla mimo diagonálu nejsou nulová a tok se od směru poklesu teploty odchyluje asi o $18^\circ$. O izotropní materiál by šlo, jen kdyby byla matice násobkem jednotkové matice.
```

## Anatomické směry jako vlastní směry

Teče-li teplo přesně ve směru poklesu teploty, je $K'\vec u$ násobkem $\vec u$. To je definice vlastního vektoru z minulé přednášky. **Význačné směry materiálu jsou vlastní směry jeho matice a vlastní čísla jsou vodivosti v těchto směrech.**

Pro náš dílec to ověříme na směru vláken $(\cos 30^\circ,\sin 30^\circ)\approx(0{,}866;\,0{,}5)$.
$$\begin{pmatrix}0{,}263&0{,}065\\0{,}065&0{,}188\end{pmatrix}\begin{pmatrix}0{,}866\\0{,}5\end{pmatrix}\approx\begin{pmatrix}0{,}260\\0{,}150\end{pmatrix}\approx 0{,}30\begin{pmatrix}0{,}866\\0{,}5\end{pmatrix}$$
Vlastní číslo je opravdu $0{,}30$. Kolmý směr má vlastní číslo $0{,}15$.

Úlohu lze i obrátit. Změříme-li materiál, u kterého vlákna nevidíme, například slisovaný kompozit nebo dýhovanou desku, najdeme z naměřené symetrické matice směr vláken i obě vodivosti výpočtem vlastních vektorů a vlastních čísel.

```{prf:remark} Diagonální tvar materiálových vlastností dřeva
:nonumber:
 Typickým ortotropním materiálem je dřevo. Pokud transformujeme tenzor difuzní matice pro dřevo na diagonální tvar, jsou diagonální prvky v poměru přibližně $D_L:D_R:D_T=35:3:2$ (P. Horáček, Fyzikální a mechanické vlastnosti dřeva, 2008 , str. 65). Ortotropní charakter má však nejenom transport tekutin, ale i sesychání a bobtnání. V tomto případě však naopak v podélném směru dřevo bobtná nejméně a tenzor popisující bobtnání má po transformaci na diagonální tvar v diagonále prvky v poměru přibližně $\alpha_T:\alpha_R:\alpha_L=20:10:1$ (P. Horáček, Fyzikální a mechanické vlastnosti dřeva, 2008 , str. 38).
```

Stejně jako vodivost se chovají i další vlastnosti dřeva, zejména sesychání a bobtnání. Dílec s vlákny podél hrany při změně vlhkosti změní rozměry, ale zůstane pravoúhlý. Šikmo vyříznutý dílec se navíc zkosí a jeho rohy už pravoúhlé nebudou.

````{prf:algorithm} Diagonální tvar a znaménko determinantu
:class: dropdown

\iffalse 

<div class='obtekat'>

```{figure} ../inverzni_matice/rubik.svg
Pokud je tenzor spojený s materiálovou charakteristikou v diagonálním tvaru, redukuje se složitost problému. Podobná redukce složitosti je i při jiných příležitostech, například při skládání Rubikovy kostky pomocí metody [Human Thistlethwaite Algorithm](https://www.speedsolving.com/wiki/index.php/Human_Thistlethwaite_Algorithm). V této metodě se úloha nejprve redukuje na jednodušší úlohu, kdy každá barva je buď ve svojí straně nebo protilehlé. Tak je možné složit kostku buď bez nepříjemného učení se umělých algoritmů (člověk), nebo do 20 tahů (stroj a nejlepší lidé).
```

</div>

\fi

Matice transformace $P$ z věty o diagonalizaci symetrické matice (minulá přednáška) je ortogonální (její
transponovaná matice je současně její inverzní matice) a její
determinant je roven $1$
nebo $-1$. Pokud je determinant kladný,
reprezentuje matice pootočení soustavy souřadnic. Pokud je determinant
záporný, jedná se o pootočení spojené se zrcadlením jedné osy. Protože
tento případ většinou z fyzikálních důvodů nepreferujeme, sestavujeme
matici transformace tak, aby měla determinant kladný. V případě
záporného determinantu stačí prohodit dva vektory (sloupce matice
transformace) mezi sebou, nebo jeden vynásobit faktorem $-1$.

Pro kontrolu je zajímavé vědět, že determinant matice se pootočením
nemění a je tedy stejný pro původní i transformovanou matici. Totéž
platí pro součet prvků v hlavní diagonále (v lineární algebře se
nazývá stopa matice), pro charakteristický polynom a pro vlastní
hodnoty. Tenzor, jak jej uvažujeme v tomto textu, je matice, která má
navíc fyzikální význam a vzhledem ke své povaze pro ni platí speciální
transformační pravidla. Nicméně je to mimo jiné i matice a proto vše
výše uvedené platí i pro tenzory.

````

## Překližka a kompozit: anizotropie na míru

Známe-li matici jedné vrstvy, můžeme navrhnout celou desku. Mají-li vrstvy stejnou tloušťku a teplo teče v rovině desky, je matice desky průměrem matic jednotlivých vrstev.

(pr-anizotropie-deska-z-vrstev-krizem)=
**Příklad (vrstvy křížem).** Deska má stejný počet vrstev s vlákny ve směru $x$ a ve směru $y$.
$$\frac 12\begin{pmatrix}0{,}30&0\\0&0{,}15\end{pmatrix}+\frac 12\begin{pmatrix}0{,}15&0\\0&0{,}30\end{pmatrix}=\begin{pmatrix}0{,}225&0\\0&0{,}225\end{pmatrix}$$
Vyšel násobek jednotkové matice. Deska se v rovině chová pro vedení tepla izotropně, i když je složená z ortotropních vrstev.

(pr-anizotropie-trivrstva-preklizka)=
**Příklad (třívrstvá překližka).** Skutečné překližky mívají lichý počet vrstev, aby byly souměrné podle prostřední vrstvy a nekroutily se. Pro tři stejné vrstvy ve směrech $x$, $y$, $x$ vyjde diagonální matice s čísly
$$\frac{0{,}30+0{,}15+0{,}30}3=0{,}25,\qquad \frac{0{,}15+0{,}30+0{,}15}3=0{,}20.$$
Rozdíl mezi směry je mnohem menší než u masivu, ale úplně nezmizel.

Křížením se vyrovnává i bobtnání a tuhost. U nich ale nestačí jednoduchý průměr, protože se slepené vrstvy navzájem drží a na ohybu se nejvíc podílejí vnější vrstvy. Základní myšlenka je však stejná, co jedna vrstva v daném směru neumí, doplní sousední.

Vrstvením se dá anizotropie také využít. U lyže, luku nebo kompozitového rámu klademe vlákna záměrně tam, kde má být výrobek tuhý, a jinde materiálem šetříme.

```{admonition} Otázka
:class: tip
Kompozit má polovinu vrstev s vlákny pod úhlem $+30^\circ$ a polovinu pod úhlem $-30^\circ$ k hraně. Budou v matici celé desky nenulová čísla mimo diagonálu?
```

```{admonition} Odpověď
:class: dropdown
Nebudou. Vrstvy s opačným sklonem mají mimo diagonálu opačná čísla $0{,}065$ a $-0{,}065$ a v průměru se vyruší. Deska má matici s čísly $0{,}263$ a $0{,}188$ na diagonále, je tedy ortotropní s význačnými směry podél hran.
```

## Shrnutí, hlavní myšlenky

* Gradient je vektor parciálních derivací. Míří tam, kam veličina nejrychleji roste, a jeho délka udává, jak rychle.
* U izotropního materiálu stačí jedno číslo a odezva má směr podnětu. U anizotropního materiálu je potřeba matice a odezva se může stočit.
* Vlastnosti přepočítáme z os vláken do os dílce vztahem $K'=RKR^T$ a zpět vztahem $K=R^TK'R$.
* Nuly mimo diagonálu znamenají, že osy míří do význačných směrů materiálu. Tyto směry jsou vlastními směry matice.
* Kladením vrstev křížem anizotropii potlačíme, kladením jedním směrem ji využijeme.

**Ke zkoušce** si odneste výpočet toku pro zadaný gradient a matici včetně směru a vysvětlení záporného znaménka, rozhodnutí, kdy stačí skalár a kdy je potřeba matice, způsob, jak získat diagonální tvar matice, a využití matice rotace. Rozdíl mezi izotropním a anizotropním materiálem se zkouší také u difuzní rovnice. Vztah $K'=RKR^T$ stačí umět vysvětlit po krocích.

(pisemky-anizotropie)=
### Otázky z písemek

1. Gradient teploty $\nabla T$ a součinitel tepelné vodivosti $\lambda$ jsou $$\nabla T=\begin{pmatrix}-1\\2\end{pmatrix}\quad\text{a}\quad\lambda=\begin{pmatrix}1&0{,}4\\0{,}4&2\end{pmatrix}.$$ Vypočtěte tok tepla $-\lambda\nabla T$ a rozhodněte, kterým směrem teplo teče. (Zda doprava, doleva nahoru, doprava a mírně dolů a podobně.)
1. Tenzorový součinitel tepelné vodivosti $A$ a gradient teploty $\vec u$ jsou $$A=\begin{pmatrix}2&-0{,}1\\-0{,}1&3\end{pmatrix}\qquad\text{a}\qquad\vec u=\begin{pmatrix}2\\-1\end{pmatrix}.$$ Určete tok tepla $-A\vec u$ a vysvětlete, proč je v tomto vzorci záporné znaménko.
1. Fourierův zákon popisuje, jaký tok tepla je vyvolán spádem teploty: tok je součinem součinitele tepelné vodivosti $\lambda$ a spádu teploty. V jakých případech stačí pracovat se skalární hodnotou $\lambda$ a v jakých případech musí být $\lambda$ matice?
1. Když už matice v konstitučních zákonech musíme použít, jak se zpravidla zajišťuje, aby matice byly diagonální?
1. Předpokládejme, že studujeme difuzi vody ve dřevě a známe matici difuzních koeficientů. Jakou výhodu získáváme, když volíme osy soustavy souřadnic ve směru vlastních vektorů této matice?
1. Napište, jak vypadá matice popisující rotaci v dvourozměrném prostoru. Napište, jak vypadá matice inverzní a jak je možno tyto matice využít k transformaci tenzorů do jiné soustavy souřadnic.

```{admonition} Odpovědi
:class: dropdown
1. $-\lambda\nabla T=-\begin{pmatrix}-1+0{,}8\\-0{,}4+4\end{pmatrix}=\begin{pmatrix}0{,}2\\-3{,}6\end{pmatrix}$. Teplo teče dolů a mírně doprava.
1. $-A\vec u=-\begin{pmatrix}4+0{,}1\\-0{,}2-3\end{pmatrix}=\begin{pmatrix}-4{,}1\\3{,}2\end{pmatrix}$. Gradient míří ve směru růstu teploty, ale teplo teče z teplejšího místa do chladnějšího, tedy ve směru poklesu.
1. Skalární hodnota stačí v izotropním materiálu, který má ve všech směrech stejné vlastnosti. Tok má potom vždy směr poklesu teploty. V anizotropním materiálu, například ve dřevě, se směr toku a směr poklesu teploty mohou lišit a $\lambda$ musí být matice.
1. Osy soustavy souřadnic volíme ve směru vlastních vektorů matice, tedy ve význačných směrech materiálu. U dřeva jsou to anatomické směry. Známe-li matici v jiných osách, najdeme její vlastní vektory a do nových os ji přepočítáme.
1. Matice je v těchto osách diagonální a na diagonále má vlastní čísla, tedy difuzní koeficienty v jednotlivých směrech. Pokles koncentrace ve směru osy vyvolá tok jen ve směru téže osy. Výpočty i zápis rovnic se tím zjednoduší.
1. $R=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$, $R^{-1}=R^T=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}$. Tenzor $A$ má v osách pootočených o úhel $\theta$ vyjádření $R^{-1}AR$. Zpět do původních os přejdeme opačným postupem, matici v pootočených osách násobíme zleva maticí $R$ a zprava maticí $R^{-1}$.
```

### Kontrolní otázky

1. Teplota v desce je $T(x,y)=50-2x+y$. Určete gradient a směr, ve kterém teplota nejrychleji klesá.
1. Materiál má v osách dílce matici $K=\begin{pmatrix}0{,}25&0{,}05\\0{,}05&0{,}25\end{pmatrix}$ a teplota klesá ve směru $x$. Bude mít tok svislou složku? Pod jakým úhlem půjdou význačné směry?
1. Co prozradí nuly mimo diagonálu v matici materiálu?
1. Proč se vrstvy překližky kladou křížem?

```{admonition} Odpovědi
:class: dropdown
1. Gradient je $(-2,1)$. Teplota nejrychleji klesá ve směru $(2,-1)$.
1. Ano. Odezva na podnět $(1,0)$ je $(0{,}25;\,0{,}05)$, tok se odchýlí asi o $11^\circ$. Vlastní vektory jsou $(1,1)$ a $(1,-1)$, význačné směry tedy svírají s hranou úhel $45^\circ$. Vodivosti v nich jsou $0{,}30$ a $0{,}20$.
1. Osy, ve kterých je matice zapsaná, míří do význačných směrů materiálu. Podnět podél osy vyvolá odezvu jen podél stejné osy.
1. Vlastnosti jednotlivých vrstev se zprůměrují a rozdíl mezi podélným a příčným směrem se zmenší. Deska pak méně pracuje a její vlastnosti méně závisejí na směru.
```
