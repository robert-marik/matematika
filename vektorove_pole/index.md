# Teplo a vlhkost v materiálu

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Stěna z dřevěné desky a izolace dělí teplou místnost od chladného okolí. Kolik tepla jí proteče a na které vrstvě teplota klesne nejvíc? A proč silný dílec schne tak neúměrně déle než tenký?

Po této přednášce budete umět

* spočítat ustálený tok tepla vrstvenou stěnou,
* vysvětlit, co udává divergence toku, a v jednoduchém případě ji spočítat,
* přečíst rovnici vedení tepla a difuzní rovnici jako bilanci,
* poznat z tvaru difuzní rovnice, pro jaký děj a materiál platí, a naopak pro zadaný děj a materiál rovnici napsat,
* zapsat, co se děje na povrchu materiálu.
```

https://youtu.be/DonzhFhcyQ4

````{prf:algorithm} Připomenutí derivací
:class: dropdown

Derivace umožňují studovat a popisovat změny veličin, vyjadřovat kvantitativně jejich vzájemné souvislosti.

**(Obyčejná) derivace $\frac{\mathrm df}{\mathrm dt}$.**

* S touto derivací se pracuje u funkce jedné proměnné $f(t)$. Např. $f(t)=kt^2$, kde $k$ je parametr (reálné číslo).
* Derivace je okamžitá rychlost změny veličiny $f$ vzhledem k $t$, tj. nárůst veličiny $f$ vyvolaný jednotkovým nárůstem veličiny $t$. (Prakticky však veličinu $t$ změníme o malou hodnotu a nárůst přepočítáme na jednotkovou změnu.)
* Jednotka derivace je stejná, jako bychom veličiny $f$ a $t$ dělili.
* V modelech a při praktickém využití pracujeme s definicí derivace jako s rychlostí změny. Při výpočtu ale využíváme dostupné vzorce pro výpočet derivace. Například pro funkci z prvního bodu platí $\frac{\mathrm df}{\mathrm dt}=2kt.$

**Parciální derivace $\frac{\partial f}{\partial t}$, $\frac{\partial f}{\partial x}$, $\dots$.**

* S touto derivací se pracuje u funkce více proměnných, typicky $f(x,y,z,t)$. Např. $f(x,y,z,t)=xt^2$
* Jedná se o obyčejnou derivaci podle jedné proměnné, přičemž ostatní proměnné považujeme za parametry. Tj. v případě funkce z minulého bodu je $\frac{\partial f}{\partial t}=2xt$, $\frac{\partial f}{\partial x}=t^2$,  $\frac{\partial f}{\partial y}=\frac{\partial f}{\partial z}=0$.
* Pro jednotku a výpočet platí totéž co u obyčejné derivace. 
* Při aplikacích často pracujeme s gradientem, tj. s vektorem sestaveným z parciálních derivací podle jednotlivých prostorových proměnných. Pro funkci tří proměnných $x$, $y$ a $z$ a pro 
potřeby matematické formulace fyzikálních zákonů gradient uvažujeme jako sloupcový
vektor
$$\nabla f =\begin{pmatrix}\frac{\partial f}{\partial x}\\\mathstrut \frac{\partial f \mathstrut}{\partial y \mathstrut}\\\frac{\partial f}{\partial z}\end{pmatrix}.$$
Pro úsporu místa jej někdy píšeme v transponovaném tvaru
$$\nabla f =\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\frac{\partial f}{\partial z}\right)^T.$$ Gradient je vektor, který má směr odpovídající směru nejrychlejšího růstu skalární veličiny a velikost odpovídá změně veličiny na jednotku délky.

````

## Tok a jeho příčina

https://youtu.be/ULoUeHincbM

Příroda "nemá ráda" nerovnoměrné rozložení celé řady veličin, jako je koncentrace vody ve dřevě nebo různá teplota dotýkajících se objektů (jiná hustota vnitřní energie). Proto se snaží případnou nerovnost vyrovnávat *transportními ději*, jako je difuze nebo vedení tepla. Teplo teče z teplého místa do chladného a voda ve dřevě z vlhkého místa do suchého. Podstata těchto dějů je často odlišná, přesto mají navenek podobné chování a tím je umožněn jednotný přístup při matematickém modelování. Popíšeme je jedním společným způsobem a potom jen vyměníme názvy veličin.

*Hustota toku* $\vec q$ je vektor. Jeho směr říká, kudy veličina teče, a velikost, kolik jí za jednotku času projde jednotkovou plochou postavenou kolmo na tok. U tepla ji měříme ve wattech na metr čtvereční. Není-li plocha kolmá na tok, počítá se jen složka toku ve směru její jednotkové normály $\vec n$, tedy skalární součin $\vec q\cdot\vec n$.

https://youtu.be/xUhAudBfGLo

```{prf:remark} Konstitutivní zákony
:nonumber:
 V aplikacích často formulujeme
zákony nebo vztahy mezi fyzikálními veličinami specifickými pro danou látku nebo materiál a udávají odezvu tohoto materiálu na externí stimul. Tyto zákony se nazývají *konstitutivní zákony* a formulujeme je pomocí gradientu a toku vektorového pole. Viz též [Wikipedie](https://en.wikipedia.org/wiki/Constitutive_equation).
```

\iffalse

<div class='obtekat'>

```{figure} vitr.jpg
Tok si snadno představíme mechanickým modelem. Například větru nebo vody. Zdroj: pixabay.com
```

</div>

\fi

Například vítr (tok
molekul vzduchu) je vyvolán nerovnoměrným rozložením vzduchu (jeho
hustoty a tím i tlaku) v prostoru a směřuje z míst s vyšším tlakem do
míst s tlakem nižším.  Větší rozdíl tlaků způsobí "větší vítr" a tím
větší tok vzduchu. Toto platí i pro jiné proudění, jak ukážeme dále.

Nerovnoměrnost v prostorovém rozložení charakterizuje gradient, který známe z minulé přednášky.
V ustáleném stavu je pro široké rozmezí fyzikálních problémů závislost
intenzity toku na gradientu lineární. Vyplývá to z lineární aproximace, která je pro malé podněty dostatečně přesná. A protože nulovému gradientu (nulovému stimulu) odpovídá nulový tok (nulová odezva),
bude tato lineární funkce přímou úměrností. Pro teplo a vlhkost to říkají dva zákony.

|Zákon|Co teče|Co tok vyvolá|Vztah|
|:---|:---|:---|:---|
|Fourierův|teplo|spád teploty $T$|$\vec q=-\lambda\nabla T$|
|Fickův|vlhkost|spád koncentrace vody $c$|$\vec J=-D\nabla c$|

Gradient míří tam, kde veličina roste. Záporné znaménko proto znamená, že tok směřuje tam, kde veličina klesá. *Tepelná vodivost* $\lambda$ a *difuzní koeficient* $D$ jsou vlastnosti materiálu. Konstanta úměrnosti je obecně pouze konstantou pro daný
problém a dané hodnoty parametrů. Může se měnit s fyzikálními vlastnostmi prostředí, například s vlhkostí dřeva.

**Kdy stačí číslo a kdy je nutná matice.** Konstanta úměrnosti zprostředkovává vztah mezi dvěma
vektory. Jedná se tedy z matematického pohledu o matici, která umožní
nejenom změnit délku vektoru a jeho jednotku, ale i směr. Například při
studiu pohybu vody ve dřevě se voda řídí nejen směrem maximálního
poklesu vlhkosti, ale stáčí se současně do podélného směru, ve kterém dřevo
vede vlhkost nejlépe. V takovém případě je $D$ matice. Moderní formulace konstitutivních zákonů proto vychází z tenzorového (maticového) tvaru, aby bylo možno modelovat i chování anizotropních látek. Pokud tok a gradient leží v jedné přímce, stačí číslo. Tak je tomu vždy u izotropního materiálu. U dřeva se snažíme zvolit osy ve směru vláken a napříč vlákny. Matice je potom diagonální a stačí znát vodivost podél vláken a napříč vlákny.

V jednom směru se z gradientu stane obyčejná derivace a vrátíme se ke vztahu $q=-\lambda\frac{\mathrm dT}{\mathrm dx}$ z první přednášky.

````{prf:algorithm} Konstitutivní zákony: tok a gradient
:class: dropdown

V dalším shrneme důležité praktické příklady, kdy je tok úměrný
gradientu.  Konstanta úměrnosti je obecně pouze konstantou pro daný
problém a dané hodnoty parametrů. Může se měnit s velikostí
studovaného objektu (například obsah průřezu geologické vrstvy, kterou
proudí voda), s fyzikálními vlastnostmi proudící látky
(např. viskozita nebo hustota tekutiny, stlačitelnost vzduchu), s fyzikálními vlastnostmi prostředí (např. velikost pórů v pórovitém
prostředí nebo vlhkost dřeva). Proto je možné tyto zákony najít v různých tvarech, s různými členy a případnými přídavnými konstantami,
které například odseparují vliv vlastností proudící látky a vliv vlastností prostředí. Vždy
záleží na konkrétní situaci, zvyklostech v příslušném podoboru, nebo
na přístupu autora. Není proto naší ambicí vést výklad dopodrobna,
všímejme si jenom základních myšlenek.

Zákony uvedené níže byly často odvozeny v jednorozměrném případě a letmo zmíněny v přednášce Derivace II. V moderní formulaci používáme obecný vektorový zápis, který zohledňuje i směr, a konstanta úměrnosti je matice. Tato matice
se navíc při změně báze transformuje speciálním způsobem, tak jako
vektory. Takové objekty nazýváme **tenzory**. Níže budeme pojmem
tenzor rozumět matici $3\times 3$ nebo $2\times 2$, podle
kontextu. (Obecněji je možno považovat skalární veličiny a vektory za
tenzory nižších řádů, toto my však dělat nebudeme.)

[Vizualizace toku a vrstevnic pro anizotropní materiál, kdy tok není vždy kolmý na směr maximálního spádu stavové veličiny.](https://sagecell.sagemath.org/?z=eJxlT89ugyAcvpv4DqSpEVvs1K2Xpexkeu5h2cV1hlmorCgN0E76TnuKvdhQu6zJOPwI34_vH4MdshHOZt1bNr-fWTc738txQ4ziHSyKJUq2qEhQut1GvmfkAcf5jC32iuw4bQ0sHL_fNPRCO-zU4sUSZYvlFbIYWhSnKHPvWjhOa_FD4nu6lp-wNo2Ak1WdPb0obei55RUFBDiT1Z0DwfrUHir6CKaAjTFBoMF0EgBBDO3gCLpzK6fCnLPTpf3-Aq4DH-g5DvQ0DEZW_o_wLA_uU5y_tuRdkF-vG4oL9GflextcydbIkyqPQhrI0NB9mBaB607ja12HNOSIww9qQgQYFwKvidA06oU2816iPNPKSFUyTsWud0NglBwuO5gOgTe9wF7zC8VpggDRR0cslespcRr9AMQpj4Y=&lang=sage&interacts=eJyLjgUAARUAuQ==) 

V roce 1855 německý lékař A. Fick objevil, že difuzní tok $\vec J$
(množství látky které projde při difuzi jednotkovou plochou za
jednotku času) je úměrný gradientu koncentrace $c$ této
látky. Matematicky vyjádřeno pomocí moderní terminologie to znamená, že platí
$$\vec J=-D\nabla c. $$
Veličina $D$ se nazývá difuzní koeficient. Pokud má $\vec J$ stejný
směr jako $\nabla c$, je $D$ skalární veličina. Pokud směry nejsou
stejné, je $D$ tenzor. Z fyzikálních důvodů je tenzor $D$ symetrický.

Difuzí se například dřevo zbavuje vlhkosti při vysoušení.

\iffalse

<div class='obtekat'>

```{figure} rozhrani.png
Na hranici tělesa je tok tepla dán okrajovou podmínkou vyjádřenou Fourierovým zákonem.  Zdroj: Cengel, Ghajar: Heat and Mass Transfer.
```

</div>

\fi

Fourierův zákon se týká vedení tepla a vyjadřuje, 
že vektor hustoty tepelného toku $\vec q$ vyvolaného gradientem teploty $\nabla T$
je dán vztahem 
$$\vec q=-k\nabla T.$$ 
Je-li materiál anizotropní, což je nejobecnější
případ, je veličina $k$ symetrickým
tenzorem. Je-li materiál izotropní, je
$k$ skalární veličinou, případně skalární veličina násobená
jednotkovou maticí, pokud potřebujeme zachovat její maticový charakter.

````

(pr-vektorove-pole-darcyho-zakon)=
````{prf:algorithm} Darcyho zákon (proudění podzemní vody)
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} karany.jpg
Vodárna [Káraný](http://www.vodarnakarany.cz/) infiltruje vodu do podzemí. Znalost, co se tam s vodou děje a kudy a jak teče je nezbytná. Základním zákonem pro popis tohoto děje je Darcyho zákon. Zdroj: nase-voda.cz, Nina Havlová
```

</div>

\fi

V letech 1855 a 1856 francouzský inženýr H. Darcy pokusy prokázal
přímou úměru mezi rozdílem tlaků na koncích
trubice naplněné porézní zeminou (jednalo se vlastně o rozdíl výšek
pro šikmou trubici) a rychlostí proudění vody touto trubicí. Tok
(množství vody, která proteče jednotkovou plochou za jednotku času) je
dán vztahem $$\vec q=-K\nabla p,$$ kde $p$ je tlak a $K$ je koeficient
vodivosti (někdy též koeficient filtrace), v obecném případě
symetrický tenzor, v izotropním případě, kdy $\vec q$ a $\nabla p$
mají stejný směr, veličina skalární.

Někdy se tento zákon neformuluje pomocí gradientu tlaku, ale pomocí
gradientu jiné veličiny, kterou zavádíme v hydrologii pro názorné
studium efektů, souvisejících s prouděním vody. Nejčastěji se jedná o
*vodní potenciál* a  hydraulickou výšku či 
[piezometrickou hladinu](https://cs.wikipedia.org/wiki/Hladina_podzemn%C3%AD_vody). Piezometrická hladina je veličina používaná k tomu, abychom do jednoho
jednoduše modelovatelného faktoru (má rozměr stejný jako délka)
započítali všechny veličiny mající vliv na proudění podzemní vody, od
rozdílu nadmořských výšek, přes kapilární a osmotické jevy až po
vnější síly vyvolané tlakem geologických vrstev a jiné. Jedná se
vlastně o celkovou energii vody s tím, že některé části považujeme za
zanedbatelné. Například často neuvažujeme
kinetickou energii nebo osmózu a kapilární jevy.

````

````{prf:algorithm} Soretův efekt (termodifuze)
:class: dropdown

Tok tepla je vyvolaný nerovnoměrným rozložením teploty. Difuze chemické
látky je vyvolána nerovnoměrným rozložením koncentrace této
látky. Většinou je hybatelem procesu nerovnoměrnost v rozložení látky,
která se tímto procesem transportuje. Nemusí to však být
vždy. Příkladem je termodifuze, což je pohyb prvků vyvolaný
nerovnoměrným rozložením teploty. Například při difúzi vody ve dřevě s nerovnoměrným rozložením teploty je tok dán vztahem $$\vec J=-D\nabla c - sD\nabla T, $$
kde $s$ je koeficient termodifuze. 

Rozeznáváme kladný a záporný Soretův efekt. Při kladném dochází k transportu ve směru klesající teploty, při záporném naopak ve směru rostoucí teploty. To je v kontrastu s ostatními konstitutivními zákony, kde tok proudí vždy jenom do míst s menší hustotou stavové veličiny. Viz Wikipedia a heslo Thermophoresis.

````

````{prf:algorithm} Tok ve složkách pro anizotropní, ortotropní a izotropní materiál
:class: dropdown

Uvažujme vztah mezi gradientem a tokem ve tvaru $$\vec j=-K\nabla u ,$$ kde $K$ je symetrický tenzor. Gradient má ve trojrozměrném případě vyjádření $$\nabla u  =\left(\frac{\partial u }{\partial x},\frac{\partial u }{\partial y},\frac{\partial u }{\partial z}\right)^T$$ a ve 2D $$\nabla u  =\left(\frac{\partial u }{\partial x},\frac{\partial u }{\partial y}\right)^T,$$ kde horní index $T$ značí transponovanou matici, tj. jedná se o sloupcový vektor.

**Obecný případ (anizotropní)**

Veličina $K$ je matice $$K=\begin{pmatrix}  k_{11}& k_{12} & k_{13}\\  k_{21}& k_{22} & k_{23}\\  k_{31}& k_{32} & k_{33}\end{pmatrix}$$ jejíž komponenty splňují $k_{ij}=k_{ji}$. Často jsou všechny veličiny kladné a prvky v hlavní diagonále jsou dominantní.

Komponenty vektoru $\vec j=(j_x, j_y, j_z)^T$ jsou $$\begin{aligned}  j_x&=-k_{11}\frac{\partial u }{\partial x}-k_{12}\frac{\partial u }{\partial y}-k_{13}\frac{\partial u }{\partial z},\\  j_y&=-k_{21}\frac{\partial u }{\partial x}-k_{22}\frac{\partial u }{\partial y}-k_{23}\frac{\partial u }{\partial z},\\  j_z&=-k_{31}\frac{\partial u }{\partial x}-k_{32}\frac{\partial u }{\partial y}-k_{33}\frac{\partial u }{\partial z},\end{aligned}$$ což zjistíme prostým maticovým násobením. Prostor pro další úpravu není.

**Ortotropní případ, vhodně zvolené osy**

\iffalse

<div class='obtekat'>

```{figure} lepenka.jpg
Ortotropní materiál je typicky materiál z jednotlivých vrstev. Typicky dřevo, půda z různých vrstev, lepenka. Zdroj: pixabay.com
```

</div>

\fi

V obecném případě je zpravidla možné transformovat soustavu souřadnic tak, aby tenzor $K$ byl diagonální. Pro praktické výpočty se toto však často nevyplatí. Pokud však je studovaný problém ortotropní, má charakteristické směry (přesněji, má tři roviny symetrie materiálových vlastností), je možné zvolit souřadnice v souladu s těmito směry a matice $K$ je diagonální. 

$$K= \begin{pmatrix}
  k_{11}& 0 & 0\\
 0& k_{22} & 0\\
  0& 0 & k_{33}
\end{pmatrix}
$$

Komponenty vektoru $\vec j$ jsou
$$
\begin{aligned}
  j_x&=-k_{11}\frac{\partial u }{\partial x},\\
  j_y&=-k_{22}\frac{\partial u }{\partial y},\\
  j_z&=-k_{33}\frac{\partial u }{\partial z}.
\end{aligned}
$$

S diagonální maticí se pracuje velmi dobře, protože má v hlavní
diagonále vlastní čísla. Tato vlastní čísla jsou fyzikální
charakteristikou úlohy. Například největší vlastní číslo a odpovídající
vlastní směr charakterizují směr, ve kterém je odezva materiálu na
vnější podnět maximální a vlastní číslo udává velikost této
reakce. Tyto fyzikální charakteristiky nemohou být závislé na volbě
souřadné soustavy, ve které úlohu popisujeme. Co se mění s volbou
souřadné soustavy jsou pouze souřadnice vlastního vektoru. Vlastní
čísla jsou však skalární a proto jsou invariantní při otočení soustavy
souřadnic. Pokud bychom neměli možnost zvolit
soustavu souřadnic tak, aby matice byla diagonální, máme alespoň
jistotu, že vlastní čísla zůstanou stejná. 

**Ortotropní případ ve 2D**

Stejné jako ve 3D, pouze chybí třetí rovnice.

**Izotropní případ**

Stejné jako ortotropní případ, ale navíc platí $k_{11}=k_{22}=k_{33}=k.$ Potom
$\vec j=-k\nabla u$, kde $k$ je konstanta a vektory toku a gradientu mají opačný směr.

````

(pr-vektorove-pole-stena-ze-dreva-a-izolace)=
## Ustálený tok stěnou

Začneme nejjednodušší situací. Povrchy stěny mají dlouho stálé teploty a uvnitř se už nic nemění. Tomu říkáme *ustálený* neboli *stacionární* stav. Teplo se ve stěně nehromadí, a proto každou vrstvou protéká stejný tok.

V homogenní vrstvě tloušťky $d$ je při stálém toku stálý i spád teploty. Teplota se mění lineárně a platí
$$q=\lambda\frac{\Delta T}{d},\qquad\text{neboli}\qquad \Delta T=q\,\frac{d}{\lambda}=qR.$$
Podíl $R=\frac d\lambda$ se nazývá *tepelný odpor* vrstvy. U vrstev za sebou se poklesy teploty sčítají, a proto se sčítají i odpory.

\iffalse

<div class='obtekat'>

```{figure} rezistory.png
Formálně jsou všechny konstitutivní zákony stejné a jsou stejné i jako zákon mezi elektrickým proudem a napětím. Proto je možné izolační vrstvy modelovat pomocí elektrických obvodů, rezistorů a vzorců pro jejich spojování z Ohmova zákona. Na obrázku je řez stěnou z dutých cihel a izolace. Zdroj: Cengel, Ghajar: Heat and Mass Transfer.
```

</div>

\fi

**Příklad (dřevo a izolace).** Stěna má dřevěnou desku tloušťky $20\,\mathrm{mm}$ s vodivostí $\lambda=0{,}15\,\mathrm W/(\mathrm m\,\mathrm K)$ a izolaci tloušťky $100\,\mathrm{mm}$ s vodivostí $0{,}04\,\mathrm W/(\mathrm m\,\mathrm K)$. Povrch dřeva má teplotu $20\,^\circ\mathrm C$ a povrch izolace $0\,^\circ\mathrm C$. Určete tok tepla a teplotu na rozhraní.

**Řešení.** Odpory vrstev jsou
$$R_1=\frac{0{,}02}{0{,}15}\approx 0{,}133,\qquad R_2=\frac{0{,}1}{0{,}04}=2{,}5,\qquad R=R_1+R_2\approx 2{,}633\,\mathrm m^2\mathrm K/\mathrm W.$$
Tok je
$$q=\frac{20}{2{,}633}\approx 7{,}6\,\mathrm W/\mathrm m^2.$$
Na dřevě klesne teplota o $qR_1\approx 1{,}0\,^\circ\mathrm C$, na izolaci o $qR_2\approx 19{,}0\,^\circ\mathrm C$. Na rozhraní je tedy asi $19\,^\circ\mathrm C$.

```{figure} stena.png
Teplota ve stěně v ustáleném stavu. Tok je v obou vrstvách stejný. V izolaci je proto spád teploty strmější, protože má menší vodivost.
```

Celý odpor stěny určuje téměř jen izolace. Dvakrát silnější dřevo by tok snížilo o necelých $5\,\%$, dvakrát silnější izolace skoro na polovinu.

```{admonition} Otázka
:class: tip
Pořadí vrstev otočíme. Změní se tok tepla? Změní se teplota na rozhraní?
```

```{admonition} Odpověď
:class: dropdown
Součet odporů se nezmění, a proto se nezmění ani tok. Teplota na rozhraní se však změní výrazně. Na izolaci, která je teď na teplé straně, klesne o $19\,^\circ\mathrm C$ a na rozhraní bude jen asi $1\,^\circ\mathrm C$. Dřevo by bylo celé v chladu a mohla by na něm kondenzovat vlhkost. Proto na pořadí vrstev záleží.
```

## Když se teplota mění: bilance

https://youtu.be/22F5frFRI60

```{prf:remark} Poznámka
:nonumber:
Potřebujeme fyzikální zákony řídící vedení tepla.  Bez nich matematika
model vedení tepla nemá jak naformulovat. Tyto zákony je potřeba matematice dodat "zvenku", z aplikované vědy. Tou je v tomto případě fyzika, jindy může být biologie nebo geologie. Jakmile jsou potřebné zákony a případně materiálové vztahy k dispozici, stává se problém čistě matematickým a fyzika přijde ke slovu při závěrečné interpretaci. Použijeme následující fyzikální fakta. 

* Rozdílem teplot je způsoben tok tepla. Velikost toku tepla je úměrná
teplotnímu rozdílu a teplo teče z místa s větší teplotou do místa s menší teplotou.
* Teplota se zvyšuje dodáním tepla. Změna teploty je úměrná dodanému teplu.
```

Při zahřívání se tok od místa k místu liší. Pokud do daného místa přitéká teplo stejnou rychlostí jako odtéká, teplota se nemění a dané místo se ani neohřívá ani neochlazuje. Jinak si to můžeme představit tak, že z tepla, které do daného místa přiteče, se část "oddělí" a přispěje k navýšení teploty a zbytek teče dál. Sledujme úsek dílce, do kterého zleva vtéká $10$ joulů za sekundu a zprava odtéká jen $8$ joulů. Rozdíl, tedy $2$ jouly za sekundu, v úseku zůstává a materiál se ohřívá.

> Kolik do místa přiteče a neodteče, to v něm zůstane.

manim:Heat|1tbe5YUvoqg|Rovnice vedení tepla. Animace jak se chová teplo při jednorozměrném transportu a odvození rovnice vedení tepla.

Mluvíme o teple, ale jako mechanický model si můžeme představit proudění tekutiny (pro jednoduchou představu) nebo proudění vlhkosti (pro odvození rovnice difuze namísto rovnice vedení tepla).

Teplota je funkcí dvou proměnných, polohy a času, a proto má dvě parciální derivace. Každá odpovídá na jinou otázku.

* Je-li například parciální derivace $\frac{\partial T}{\partial t}$ rovna $2\,^\circ\mathrm C/\mathrm{min}$, znamená to, že v daném místě roste teplota v čase rychlostí dva stupně Celsia za minutu. Záporná hodnota znamená, že teplota v tomto místě klesá.
* Je-li parciální derivace $\frac{\partial T}{\partial x}$ rovna $2\,^\circ\mathrm C/\mathrm{cm}$, znamená to, že v daném místě roste teplota ve směru osy $x$ tak, že na každém centimetru naroste o dva stupně Celsia. Záporná hodnota znamená, že teplota ve směru osy $x$ klesá. Teplo potom teče ve směru osy $x$ a tok $q=-\lambda\frac{\partial T}{\partial x}$ je kladný.

Přepíšeme teď bilanci do derivací. Derivace $\frac{\partial q}{\partial x}$ říká, jak tok podél osy $x$ zesiluje. Materiálu přibývá teplo tam, kde tok *slábne*, tedy rychlostí $-\frac{\partial q}{\partial x}$. Rychlost ohřívání $\frac{\partial T}{\partial t}$ je této hodnotě úměrná. Na ohřátí jednotkového objemu o jeden stupeň je třeba teplo $\varrho c$, kde $\varrho$ je hustota a $c$ měrná tepelná kapacita. Dostáváme
$$\varrho c\frac{\partial T}{\partial t}=-\frac{\partial q}{\partial x}.$$
Dosadíme Fourierův zákon $q=-\lambda\frac{\partial T}{\partial x}$ a oba zápory se zruší. Výsledkem je **rovnice vedení tepla**

$$\varrho c\frac{\partial T}{\partial t}=\frac{\partial}{\partial x}\left(\lambda\frac{\partial T}{\partial x}\right).$$ (vp-teplo1d)

V odvození vidíme, že rovnice vedení tepla je vlastně
bilance toku tepla. Hodnota o kolik se v daném místě snižuje tok tepla
udává, kolik tepla se v daném místě spotřebovalo. Tato spotřeba tepla
se projeví zvýšením teploty v daném bodě.

|Část rovnice vedení tepla|Slovní interpretace|
|:---|:---|
|$\color{red}\displaystyle\frac{\partial T}{\partial t}$|Rychlost s jakou roste v daném místě teplota jako funkce času.|
|$\displaystyle\frac{\partial T}{\partial x}$|Rychlost s jakou roste v daném okamžiku teplota podél tyče.|
|$\displaystyle-\frac{\partial T}{\partial x}$|Rychlost s jakou klesá v daném okamžiku teplota podél tyče. Záporně  vzatá rychlost růstu.|
|$\displaystyle-\lambda\frac{\partial T}{\partial x}$|Tok tepla. Podle Fourierova zákona je úměrný rychlosti s jakou klesá teplota.|
|$\displaystyle\frac{\partial}{\partial x}\left(-\lambda\frac{\partial T}{\partial x}\right)$|Rychlost s jakou roste tok tepla podél tyče.|
|$\displaystyle-\frac{\partial}{\partial x}\left(-\lambda\frac{\partial T}{\partial x}\right)$|Rychlost s jakou klesá tok tepla podél tyče. Toto teplo zůstává v daném místě tyče a projeví se nárůstem teploty v tomto místě.|
|$\color{red}\displaystyle\frac{\partial}{\partial x}\left(\lambda\frac{\partial T}{\partial x}\right)$|Upravený výraz z předchozího řádku. Rychlost s jakou klesá tok tepla podél tyče.|
|Rovnice vedení tepla|Červené výrazy jsou si úměrné.|

\iffalse

<div class='obtekat'>

```{figure} ../derivace_I/domek.png
Jednorozměrná je například úloha, kde tok v jednom směru je dominantní a toky jiným směrem zanedbatelné. Například okno nebo stěna domu. Zdroj: Cengel, Ghajar: Heat and Mass Transfer.
```

```{figure} ../derivace_I/octave.png
Ukázka možného výstupu z rovnice vedení tepla. Vodorovně je poloha v tyči, svisle čas, barva označuje teplotu. Dole je počáteční stav, nulová teplota podél celé tyče. Po ohřátí pravého konce na 100 stupňů a udržování levého konce na nulové teplotě se postupně nastolí rovnováha s lineárním teplotním profilem (teplota rovnoměrně roste doprava). Časový průběh toho, jak se od pravého konce postupně ohřívají jednotlivé části tyče, získáme řešením rovnice vedení tepla. Teplotní profily pro jednotlivé časy získáme na vodorovných řezech v obrázku. Vývoj teploty v pevně sledovaných bodech získáme na svislých řezech.
```

</div>

\fi

```{prf:remark}
:nonumber:
Vyřešit rovnici vedení tepla je bohužel možné jenom v poměrně speciálních případech, které jsou z praktického hlediska málo významné. Existuje však řada numerických metod jak tuto rovnici vyřešit přibližnými metodami. Tato rovnice je potom "schována" například v softwarech umožňujících vizualizovat tepelné namáhání v okolí kritických prvků staveb, jako jsou okna. Všimněte si univerzálnosti této rovnice. Stejná rovnice, jakou můžeme použít pro posouzení teplotního komfortu ve stavbě, dokáže modelovat například vliv stromu na tepelnou pohodu v městském prostředí nebo prostup tepla do dřeva při jeho tepelné modifikaci.
```

````{prf:algorithm} Rovnice vedení tepla v 1D krok za krokem
:class: dropdown

Studujme vedení tepla v jednorozměrné tyči. Teplota je funkcí dvou
proměnných, polohy a času. Tedy $T=T(t,x).$ Parciální derivace $\frac{\partial T}{\partial t}$ udává jak rychle (například ve stupních Celsia za hodinu) roste v daném místě teplota. V různých částech tyče může být tato veličina jiná a vždy se vztahuje k danému bodu. Přirozeně se mění i v čase, například  v prostředí s konstantní teplotou postupně systém dospěje do stavu se stacionárním rozložením teploty, kdy teplota v žádném místě ani neroste ani neklesá a parciální derivace podle času je nulová. Derivace $\frac{\partial T}{\partial x}$ udává jak prudce (například ve stupních Celsia na centimetr) roste teplota ve směru osy $x$. 

V dalším už nastupuje matematický popis a ve vhodných chvílích vždy
použijeme výše uvedené fyzikální zákony. Mluvíme o teple, ale jako
mechanický model si můžeme představit proudění tekutiny (pro
jednoduchou představu) nebo proudění vlhkosti (pro odvození rovnice
difuze namísto rovnice vedení tepla). Budeme uvažovat libovolné místo materiálu a budeme matematicky vyjadřovat děje, které přispívají ke změně teploty.

* Rychlost s jakou v daném místě roste teplota (v čase) je $$\frac{\partial T}{\partial t}$$ a měříme ji například ve stupních Celsia za minutu. Tato rychlost je úměrná rychlosti s jakou do daného místa dodáváme teplo. Proto v dalším budeme hledat rychlost dodávání tepla do daného místa a poté se sem vrátíme a dáme tuto rychlost do souvislosti s rychlostí růstu teploty.
  * Je-li například parciální derivace $\frac{\partial T}{\partial t}$ rovna $2^{\circ}\mathrm{C}/\mathrm{min}$, znamená to, že v daném místě roste teplota v čase rychlostí dva stupně Celsia za minutu. 
  * Pokud je parciální derivace záporná a rovna například hodnotě $-2^{\circ}\mathrm{C}/\mathrm{min}$, znamená to, že teplota v tomto místě klesá rychlostí dva stupně Celsia za minutu.
* Rychlost s jakou v daném místě roste teplota jako funkce polohy je $\frac{\partial T}{\partial x}$ a měříme ji například ve stupních Celsia na centimetr. 
  * Je-li například parciální derivace $\frac{\partial T}{\partial x}$ rovna $2^{\circ}\mathrm{C}/\mathrm{cm}$, znamená to, že v daném místě roste teplota ve směru osy $x$ tak, že na každém centimetru naroste o dva stupně Celsia. 
  * Pokud je parciální derivace záporná a rovna například hodnotě $-2^{\circ}\mathrm{C}/\mathrm{cm}$, znamená to, že ve směru osy $x$ teplota klesá a na každém centimetru klesne o dva stupně Celsia.
* Pro přepočet nerovnoměrného rozložení teploty na tok tepla nás zajímá nikoliv jak teplota v prostoru roste, ale jak klesá. Proto musíme vzít derivaci podle prostorové proměnné záporně, abychom dostali pokles teploty. Tento pokles vynásobíme konstantou, která převede spád teploty na tok tepla. Tuto konstantu označíme $k$ (nazývá se součinitel tepelné vodivosti a dodá nám ji fyzika, přesněji Fourierův zákon) a tok tepla $q$ ve směru osy $x$ je $$q=-k\frac{\partial T}{\partial x}.$$ To je veličina, která udává, kolik joulů tepla proteče průřezem za jednotku času. 
  * Je-li $q$ rovno $7\,\mathrm{J}/\mathrm{min}$ znamená to, že průřezem proteče ve směru osy $x$ sedm joulů za minutu. 
  * Je-li $q$ záporné a rovno $-7\,\mathrm{J}/\mathrm{min}$, znamená to, že sedm joulů za minutu proteče v daném místě proti směru osy $x$.
* Pokud do daného místa přitéká teplo stejnou rychlostí jako odtéká, teplota se nemění a dané místo se ani neohřívá ani neochlazuje. Intenzita ochlazování je dána bilancí mezi přítokem a odtokem. Pro zjištění, kolik tepla se z toku "oddělí" a způsobí v daném místě navýšení teploty potřebujeme vědět, jak rychle v daném místě tok klesá jako funkce proměnné $x$. Nárůst určíme derivací podle $x$ a pokles z nárůstu uděláme změnou znaménka. Pokles toku tepla je tedy $$-\frac{\partial q}{\partial x}= -\frac{\partial }{\partial x}\left(-k\frac{\partial T}{\partial x}\right)= \frac{\partial }{\partial x}\left(k\frac{\partial T}{\partial x}\right).
$$ 
  * Například pokles $-\frac{\partial q}{\partial x}=2\,\mathrm{J}/(\mathrm{min}\,\mathrm{cm})$ toku $q=10\,\mathrm{J}/\mathrm{min}$ znamená, že o centimetr dál ve směru osy $x$ proteče průřezem směrem doprava už nikoliv deset, ale pouze osm joulů za minutu. 
  * Stejný pokles u toku $q=-10\,\mathrm{J}/\mathrm{min}$ znamená, že v daném místě proteče směrem doleva deset joulů za minutu, ale o centimetr více vpravo je o $2$ méně, tj. $-10-2=-12$ a směrem doleva teče dvanáct joulů za minutu. 
  * V obou případech intenzita toku klesá podél tohoto toku. Tok slábne.
* Pokles toku vypočtený v předchozím bodě je úměrný rychlosti růstu teploty. Příslušné konstanty úměrnosti dodá fyzika a platí
$$\frac{\partial}{\partial x}\left(k\frac{\partial T}{\partial x}\right)=\rho c\frac{\partial T}{\partial t},$$
kde $c$ je měrná tepelná kapacita a $\rho$ je hustota. (V tomto případě je hustota vztažena ne k jednotce objemu, jak jsme zvyklí, ale k jednotce délky. Jedná se tedy o lineární hustotu, tj. v gramech na centimetr. Měrná tepelná kapacita je jako obvykle vztažena k jednotce hmotnosti.) 
  * Například pokles $-\frac{\partial q}{\partial x}=2\,\mathrm{J}/(\mathrm{min}\,\mathrm{cm})$ toku $q=10\,\mathrm{J}/\mathrm{min}$ znamená, že o centimetr dál ve směru osy $x$ proteče průřezem směrem doprava už nikoliv deset, ale pouze osm joulů za minutu. Tedy každou minutu se v jednom centimetru délky od toku "odpojí" energie o velikosti dva jouly a ta se "uloží" do materiálu. Navenek se to projeví ohřevem, přičemž hrají roli fyzikální vlastnosti materiálu.
* Rovnice odvozená v předchozím kroku se nazývá **rovnice vedení tepla** a dokáže modelovat například prostup tepla stěnou domu. Tato rovnice zachycuje matematicky to, jak funguje vedení tepla. 

````

````{prf:algorithm} Transportní jevy podrobněji
:class: dropdown

\iffalse 

<div class='obtekat'>

```{figure} 3d_pole.png
Pro popis proudění je vhodné vektorové pole. Zde je ve 3D a vykreslené v náhodných bodech v prostoru.
```

</div>

\fi

  Pochopení a modelování transportních dějů je
  důležité pro většinu technických oborů. Podstata těchto dějů je často
  odlišná, přesto mají navenek podobné chování a tím je umožněn
  jednotný přístup při matematickém modelování.

Příklady veličin podléhajících transportním dějům

* povrchová voda
* podzemní voda
* teplo
* voda ve dřevě

Obecná bilance veličiny, která má zdroje a spotřebiče a je přenášena tokem vypadá následovně.

* Existuje veličina, spojitě rozložená v prostoru, charakterizující stav systému. Tuto veličinu budeme nazývat
    *stavovou veličinou* a její hustotu označíme $u$.
* Stavová veličina se může v prostoru přemisťovat *tokem* $\vec
    \jmath$.
* Stavová veličina může vznikat a zanikat.
    *Zdroje* i *spotřebiče* budeme
    uvažovat společně a jejich vydatnost rozlišíme
    znaménkem: spotřebiče budou zdroje se zápornou vydatností. Celkovou vydatnost zdrojů a spotřebičů v daném místě, tj.
    množství veličiny vygenerované na jednotku objemu (nebo plochy,
    nebo délky, podle počtu dimenzí v úloze) za jednotku času,
    označíme $\sigma$.

Zákon zachování (se zohledněním toku a zdrojů) je vlastně celková
bilance stavové veličiny. Přirozeným jazykem je možno tuto bilanci
formulovat následovně.  

> Přírůstek množství veličiny je součtem přírůstku ze zdrojů a přírůstku způsobeného tokem.

Toto je jednoduchý, ale přitom neuvěřitelně silný nástroj, který
umožní popsat řadu zcela odlišných dějů. Pro použití v matematickém
modelu ale musíme jednotlivé pojmy kvantifikovat. Měřit rychlost, s
jakou se mění množství veličiny v daném místě umíme pomocí derivace
podle času. Měřit změny v toku přenášejícím sledovanou veličinu jsme
se naučili jako jednu z aplikací parciálních derivací: jedná se o
záporně vzatou derivaci podle prostorové proměnné vynásobenou
fyzikální materiálovou konstantou. Ještě se musíme naučit měřit intenzitu toku a její změny ve dvou nebo třech dimenzích.

````

## Divergence

https://youtu.be/wrYpaPerg3M

V desce nebo v hranolu teče teplo více směry najednou. Zesílení toku musíme sečíst přes všechny směry. Pro tok $\vec q=(P,Q,R)$ přispívá směr $x$ hodnotou $\frac{\partial P}{\partial x}$, směr $y$ hodnotou $\frac{\partial Q}{\partial y}$ a směr $z$ hodnotou $\frac{\partial R}{\partial z}$.

\iffalse

<div class='obtekat'>

```{figure} divergence.png
Divergence a tok pole $\vec q=(0,Q, R)$ tělesem nenulového objemu. Tok je zobrazen vždy ve středu stěny. Červené vektory vstupují do krychle a příslušné toky se počítají záporně. Modré vystupují ven a počítají se kladně. V tomto případě je celková bilance kladná, z objemu více vyteče, než vteče dovnitř. Divergence je kladná. Pokud v krychli množství veličiny neubývá, musí tam být zdroj této veličiny.
```

</div>

\fi

```{prf:definition} Divergence
:nonumber:
 *Divergence* vektorového pole $\vec F$ v daném bodě je převis toku vektorového pole z tohoto místa nad tokem do tohoto místa. Tento tok se počítá přes hranici infinitezimálně malého referenčního tělesa a je vztažený na jednotku objemu. Divergenci vektorového pole $\vec F$ označujeme $\nabla\cdot\vec F$ nebo $\mathop{\mathrm{div}} \vec F$.
```


```{prf:theorem} Výpočet divergence
:nonumber:

Pro vektorovou funkci $$\vec F=(P,Q,R)=P\vec i + Q\vec j + R\vec k,$$ kde $P$, $Q$ a $R$ jsou funkce tří proměnných $x$, $y$ a $z$ vypočteme divergenci vztahem 	  $$\nabla\cdot\vec F=\mathop{\mathrm{div}}\vec F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}.$$
Pro vektorovou funkci dvou proměnných vypočteme divergenci analogicky, pouze chybí třetí člen. 
```

Divergence je číslo přiřazené každému místu. Je-li kladná, z místa více vytéká, než do něj vtéká. Je-li záporná, je tomu naopak. Jestli se v případě nerovnováhy v daném místě může proudící veličina tvořit nebo spotřebovávat nebo akumulovat nebo jestli v daném místě může ubývat z tohoto rozboru nezjistíme. Záleží na charakteru proudící veličiny a na okolnostech s tímto prouděním spojených. Tuto informaci nám pro další popis musí dodat externí věda, například fyzika nebo nauka o materiálu.

```{prf:remark} Fyzikální interpretace divergence
:nonumber:
 Vektorové pole používáme k modelování toku veličin, které nás zajímají (teplo v materiálu, tekutina nebo chemická látka v materiálu, voda nebo plyn v půdě a podobně). Divergence vektorového pole udává tok z jednotkového objemu látky v daném místě. Udává, jestli v daném místě a čase tok nabývá na intenzitě (kladná divergence) nebo ustává (záporná divergence). Tento efekt může být způsoben tím, že veličina přenášená tímto polem se v daném místě buď kumuluje, nebo ubývá a také tím, že daná veličina v bodě může vznikat nebo zanikat.
```

```{prf:remark} Fyzikální interpretace divergence v měřitelných pojmech
:nonumber:
 Protože tok přes hranici umíme měřit u těles, představíme si okolo bodu který nás zajímá, těleso. Například kouli nebo krychli. Poté určíme tok přes hranici. Tok hranicí ven počítáme kladně a dovnitř záporně. Celkový tok hranicí určíme jako součet přes všechny části hranice. Podíl celkového toku přes hranici tělesa a objemu tohoto tělesa je odhad pro divergenci v daném bodě.
```

Pokud se v daném místě množství veličiny nemění s časem, tj. žádná veličina se tam neakumuluje ani neubývá, mluvíme o stacionárním proudění a stacionárním poli. Situace se zjednoduší, protože potom divergence souvisí jenom s přítomností zdrojů a spotřebičů.

```{prf:remark} Praktická interpretace divergence stacionárního pole
:nonumber:
 Pokud při ustáleném proudění je v některém místě divergence kladná, znamená to, že v tomto místě musí být zdroj této veličiny. Pokud je záporná, je v daném místě spotřebič. Pro pohodlí při popisu toku bereme spotřebiče jako záporné zdroje. Vektorové pole, jehož divergence je rovna nule, se nazývá **nezřídlové pole**. To proto, že pokud toto pole popisuje ustálený tok, tak se jedná o tok v prostředí bez zdrojů a spotřebičů.
```

````{prf:algorithm} Divergence podrobněji
:class: dropdown

Budeme sledovat tok vektorového pole a bude nás zajímat, o kolik se tok v daném místě mění.

* Pro jednoduchost rozdělíme tok na tři nezávislé části ve směru jednotlivých os a vztáhneme vše k jednotkám času a průřezu, tj. budeme uvažovat hustotu toku nějaké fyzikální veličiny.
* Je-li tato hustota toku popsána vektorovým polem  $\vec q=(P,Q,R)$ v jednotkách kilogram na metr čtvereční za sekundu, znamená to, že kolmým průřezem jednotkového obsahu projde za jednotku času $P$ kilogramů sledované látky, jejíž tok popisujeme. Často se pracuje i s objemovým tokem, kdy množství neměříme v kilogramech ale v metrech krychlových a například při ustáleném proudění v trubici (hydrodynamika) je tok roven vektoru rychlosti a při proudění porézním materiálem (proudění podzemní vody) je roven filtrační rychlosti.
* Derivace $\frac{\partial P}{\partial x}$ udává, o kolik studovaný tok v daném místě vzroste ve směru osy $x$ a tento nárůst je vztažený na jednotku délky.
* Ve směru osy $y$ máme tok vyjádřený veličinou $Q$ a proto nás podobně zajímá $\frac{\partial Q}{\partial y}$.
* Analogicky $\frac{\partial R}{\partial z}$.
* Celková změna toku bude součtem všech tří příspěvků. Pokud je kladná, znamená to, že z daného místa více veličiny vytéká, než kolik teče dovnitř. Pokud je záporná, je tomu naopak.
* Při preciznější argumentaci dávající do souvislosti parciální derivace jednotlivých komponent toku s tím, co se reálně s vektorovým polem děje, je nutné si pomoci stejně jako u derivací, tj. uvažovat ne dané místo, ale jistý konečně velký objem (viz obrázek), vztáhnout dané veličiny na jednotku objemu a rozměry tohoto objemu limitně stáhnout k nule. Toto však již přesahuje ambice v našem kurzu a jedná se o formalismus, kterému se vyhneme přímým představením hotového výsledku.


Výše uvedenými úvahami je motivována následující definice a věta. (Definice je maličko nepřesná, protože nemáme nástroje pro pečlivější formulaci.)

Divergence je lokální veličina. Udává informaci o daném bodě. Pro měření však je nutné mít konečný objem a pro stanovení toku konečně velkou hranici. Vzájemný vztah mezi lokální veličinou a konečným objemem je založený na předpokladu, že podmínky se nemění skokem a okolí každého bodu jsou nepříliš odlišné od podmínek v okolních bodech.

Přesnou divergenci získáme postupem uvedeným výše v poznámce o interpretaci divergence v měřitelných pojmech, pokud limitním přechodem stáhneme rozměry tělesa k nule. 

Ze střední školy z fyziky umíme modelovat vektorové pole
pomocí siločar. Siločáry nezřídlového pole nikde nezačínají ani
nekončí. Jsou to například uzavřené křivky nebo křivky odcházející do nekonečna. 
Například stacionární magnetické pole je
nezřídlové. Absence zdrojů magnetického pole se projevuje tak, že rozříznutím tyčového magnetu vzniknou dva menší plnohodnotné magnety. Nevznikne samostatný jižní pól a samostatný severní pól magnetu. To je rozdíl oproti poli elektrickému, kdy rozdělením tyče s opačně nabitými konci vznikne jedna kladně nabitá a jedna záporně nabitá tyč poloviční délky.

````

### Výpočet gradientu a divergence

https://youtu.be/UzT_PDj5ukY

**Příklad.** Teplota v desce je $T(x,y)=60-x^2-2y^2$ a materiál je izotropní s vodivostí $\lambda$. Pro jednoduchost počítáme bez jednotek. Určete tok tepla, jeho divergenci a rozhodněte, zda se deska ohřívá, nebo chladne. Zdroje tepla v ní nejsou.

**Řešení.** Postupujeme ve třech krocích.

1. Gradient sestavíme z parciálních derivací,
   $$\nabla T=\begin{pmatrix}\frac{\partial T}{\partial x}\\[2pt]\frac{\partial T}{\partial y}\end{pmatrix}=\begin{pmatrix}-2x\\-4y\end{pmatrix}.$$
1. Tok je záporný gradient vynásobený vodivostí,
   $$\vec q=-\lambda\nabla T=\begin{pmatrix}2\lambda x\\4\lambda y\end{pmatrix}.$$
   Například v bodě $(1,2)$ je $\vec q=\lambda\,(2,8)^T$. Teplo teče od středu ven, protože uprostřed je deska nejteplejší.
1. Divergence je
   $$\nabla\cdot\vec q=\frac{\partial}{\partial x}(2\lambda x)+\frac{\partial}{\partial y}(4\lambda y)=2\lambda+4\lambda=6\lambda.$$
   Je kladná. Z každého místa více tepla odtéká, než do něj přitéká, a deska proto chladne.

Všimněte si pořadí operací. Gradient dělá z čísla vektor, divergence z vektoru opět číslo.

## Rovnice kontinuity

https://youtu.be/_iHeE-9DJrA

Bilanci teď zapíšeme obecně. Veličinu, kterou sledujeme, nazveme *stavová veličina* a její množství v jednotce objemu označíme $u$. Může se přemisťovat tokem $\vec\jmath$ a může vznikat ve zdrojích s vydatností $\sigma$. Spotřebiče bereme jako záporné zdroje.

> Přírůstek množství veličiny je součtem přírůstku ze zdrojů a přírůstku způsobeného tokem.

Je to matematické vyjádření základní "selské úvahy", ale přitom neuvěřitelně silný nástroj, který umožní popsat řadu zcela odlišných dějů. Přírůstek způsobený tokem je zeslabení toku, tedy $-\nabla\cdot\vec\jmath$. Dostáváme **rovnici kontinuity**

$$\underbrace{\frac{\partial u}{\partial t}}_{\text{přírůstek}}=\underbrace{\ \sigma\ }_{\text{zdroje}}\ \underbrace{-\nabla\cdot\vec\jmath}_{\text{zeslabení toku}}.$$ (vp-kontinuita)

```{prf:remark} Fyzikální interpretace členů rovnice kontinuity
:nonumber:

* Člen $\frac{\partial u}{\partial t}$ udává, jak rychle roste hustota stavové veličiny $u$ v daném místě a čase.
* Člen $\sigma$ udává vydatnost zdrojů stavové veličiny, přičemž spotřebiče jsou uvažovány jako zdroje záporné vydatnosti. Tento člen tedy udává, kolik stavové veličiny v tomto místě vzniká v jednotkovém objemu za jednotku času.
* Člen $\nabla\cdot \vec \jmath$ udává v daném bodě změnu ve velikosti proudění přenášejícího stavovou veličinu. Přesněji, udává, o kolik více veličiny z daného místa vyteče ve srovnání s množstvím veličiny, které do tohoto místa vteče. Jinak řečeno, udává, o kolik zesílí v daném místě tok $\vec \jmath$. My potřebujeme mít zachyceno zeslabení (množství které chybí v toku se "použije" na akumulaci veličiny v daném místě) a proto uvažujeme záporně vzatou divergenci, tj. $-\nabla\cdot \vec \jmath$.
* Pokud zdroje stavové veličiny neexistují, jedná se o *bezzdrojovou rovnici* a klademe $\sigma=0$.
* Pokud studujeme systém v ustáleném stavu, kdy se stavová veličina nemění v čase, je člen $\frac{\partial u}{\partial t}$ na levé straně nulový. V tomto případě mluvíme o *stacionárním stavu* a *stacionární rovnici kontinuity*. Stacionární rovnice kontinuity typicky popisuje systémy, které byly dostatečně dlouhou dobu ve stabilních podmínkách a dosáhly rovnovážného stavu.
* Viděli jsme, že za určitých podmínek mohou některé členy v rovnici kontinuity chybět. Naopak člen $\nabla\cdot \vec \jmath$ charakterizující změny v toku je v rovnici kontinuity přítomen vždy. Bez něj by rovnice kontinuity ztratila smysl (resp. redukovala by se na triviální případ, kdy veličina v daném místě vzniká danou rychlostí a zůstává zde, tj. problém řešitelný čistě integrováním).
```

Rovnice nic neříká o materiálu. Je to čisté účetnictví a platí pro teplo, vlhkost i vzduch. Používáme ji všude tam, kde se nějaká veličina přemisťuje a přitom se zachovává nebo vzniká a zaniká známým způsobem.

```{admonition} Otázka
:class: tip
Tepelná fólie pod deskou stolu dodává stále stejné teplo a teplota desky se už ustálila. Je divergence toku v místě fólie kladná, záporná, nebo nulová?
```

```{admonition} Odpověď
:class: dropdown
Kladná. V ustáleném stavu je $\frac{\partial u}{\partial t}=0$, a proto $\nabla\cdot\vec\jmath=\sigma$. Zdroj je kladný a teplo z místa fólie odtéká. Kladná divergence tedy nemusí znamenat ochlazování. Ochlazování znamená jen tehdy, když v místě není zdroj.
```

````{prf:algorithm} Rovnice kontinuity podrobněji
:class: dropdown

\iffalse 

<div class='obtekat'>

```{figure} ucto.jpg
Rovnice kontinuity je vlastně bilance zisků a ztrát pro danou stavovou veličinu v libovolném bodě. Zdroj: pixabay.com
```

</div>

\fi

* Přírůstek stavové veličiny za jednotku času v jednotkovém objemu
  (nebo ploše, nebo délce, podle dimenzionality úlohy) je derivace
  hustoty $u$ podle času.
  $$\text{Přírůstek}=\frac{\partial u}{\partial t}$$
*  Přírůstek veličiny v jednotkovém objemu (nebo ploše, nebo délce) za
  jednotku času způsobený tokem $\vec \jmath$ je záporně vzatá divergence
  vektorového pole $\vec \jmath$. Tento přírůstek je způsobený snížením
  toku, proto má předřazeno záporné znaménko.
$$    \text{
        Přírůstek způsobený tokem
}=-\nabla\cdot \vec \jmath$$

Matematickou formulací celkové bilance  je **rovnice kontinuity**.
$$
      {\frac{\partial u}{\partial t}=\sigma -\nabla\cdot \vec \jmath}   $$

V matematice často rovnici kontinuity uvažujeme ve výše uvedeném tvaru.  Při
praktickém použití většinou preferujeme názornou interpretaci
jednotlivých veličin a proto se v rovnici mohou objevit další
konstanty úměrnosti, které umožní sladit jednotky a fyzikální
interpretaci členů. Někdy se naopak snažíme konstanty co nejvíce
redukovat metodami transformace popsanými v přednášce o diferenciálních rovnicích. Proto volíme vhodné násobky veličin
vystupujících v matematické formulaci tak, aby se co nejvíce konstant
eliminovalo, případně shluklo do jediné veličiny. Zkušenosti ukazují,
že je vhodné volit veličiny bezrozměrné. Například v publikaci
P. Horáček, Fyzikální a mechanické vlastnosti dřeva I je zavedena
[bezrozměrná vlhkost, bezrozměrný čas a bezrozměrná
vzdálenost](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9180;lang=cz)
na straně 61 pro rovnici popisující difuzi a [charakteristická délka,
Biotovo číslo (bezrozměrná tepelná vodivost) a bezrozměrná teplota,
bezrozměrný čas a bezrozměrná
vzdálenost](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9182;lang=cz)
pro rovnici popisující vedení tepla na stranách 88 a 89.

V této rovnici není zahrnut případ, kdy se veličina přenáší ještě i prouděním hmotného prostředí (konvekce).

````

(pr-vektorove-pole-rovnice-melke-vody)=
````{prf:algorithm} Rovnice mělké vody
:class: dropdown

<div class='obtekat'>

\iffalse 

```{figure} ricka.jpg
Rovnici kontinuity známe ze středoškolské fyziky pro ustálené proudění. Naše obecnější formulace umí zachytit i nestacionární stav. Zdroj: pixabay.
```

\fi

</div>

Rovnici kontinuity můžeme použít pro popis vody v korytě. Úloha je jednodimenzionální a tok $Q$ je skalární veličina. Divergence toku se díky jednodimenzionálnosti redukuje na derivaci podle prostorové proměnné $\frac{\partial Q}{\partial x}$. Zachovávající se veličinou je množství vody. Hustota zachovávající se veličiny je množství vody na metr délky toku, tj. _průtočný průřez_ $A$ (obsah průřezu říčního toku  v daném místě). Zdroje zpravidla neuvažujeme, tj. $\sigma=0$. Rovnice kontinuity má potom tvar 
$$
      {\frac{\partial A}{\partial t}= - {\frac{\partial Q}{\partial x}}}
$$
a je jednou ze Saint-Venantových rovnic, nazývaných též *rovnice mělké vody* (druhou z nich je pohybová rovnice vyjadřující zachování hybnosti). Tato rovnice se používá při popisu *proudění v korytě* nebo při modelování *vln tsunami*.

V rovnici jsou dvě funkce, tok $Q$ definující pohyb stavové veličiny a
průřez $A$ definující množství stavové veličiny. Někdy je vhodnější
pracovat se stavovou veličinou $h$ udávající výšku hladiny. Jak jsme
zmínili v úvodní přednášce o derivacích, je derivace $\frac{\mathrm
dA}{\mathrm d h}$ rovna šířce hladiny. Abychom mohli celou rovnici
převést na tvar pracující jenom se stavovou veličinou $h$, je nutné udělat
nějaké dodatečné předpoklady, jako například pracovat s konkrétním
tvarem koryta.

````

````{prf:algorithm} Proudění tekutiny v mechanice kontinua
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} med.jpg
Rovnice mechaniky kontinua dokáží popsat i děje, které se odehrávají v tekutinách tekoucích jinak, než voda nebo ideální tekutina. Běžným příkladem je med, technicky významným například beton. Kromě rovnice kontinuity je nutné dodat ještě další fyzikální vztahy. Zdroj: pixabay.com.
```

</div>

\fi

V mechanice kontinua podobně jako u vedení tepla neuvažujeme zdroje. Stavovou veličinou je hustota $\rho$, která popisuje množství látky v daném místě. Tato látka je přenášena tokem, který je roven součinu rychlosti $\vec u$ a hustoty $\rho$. Rovnice kontinuity popisující proudění dané rychlostí $\vec u$ má poté tvar
$$\frac{\partial \rho}{\partial t} + \nabla\cdot (\rho \vec {u}) = 0.$$

Tato rovnice napsána pro vzduch je jednou z rovnic používaných při [modelování vývoje počasí](http://www-history.mcs.st-and.ac.uk/HistTopics/Weather_forecasts.html)

Pro nestlačitelnou tekutinu je hustota konstantní, což eliminuje
nestacionární člen a redukuje rovnici na $$ \nabla\cdot\vec
u =0.$$ Důsledkem této rovnosti je zvýšení rychlosti molekul
pohybující se nestlačitelné tekutiny při proudění místem s menším
průřezem.

[Středoškolský makroskopický tvar](https://cs.wikipedia.org/wiki/Rovnice_kontinuity#Rovnice_kontinuity_ve_st%C5%99edo%C5%A1kolsk%C3%A9_fyzice) jednorozměrné rovnice kontinuity pro proudění nestlačitelné tekutiny je $$S u = \mathrm{konst}.$$

````

## Difuzní rovnice

https://youtu.be/MH8IzenZZCo

Difuzní rovnice je rovnice kontinuity doplněná o konstitutivní zákon. Ten je matematickým vyjádřením pozorování, že větší nerovnosti se vyhlazují intenzivnějším tokem. Do bilance dosadíme $\vec\jmath=-D\nabla u$. Dva zápory dají plus a vznikne **difuzní rovnice**

$$\frac{\partial u}{\partial t}=\sigma+\nabla\cdot\bigl(D\nabla u\bigr).$$ (vp-difuze)

```{prf:remark} Fyzikální interpretace difuzní rovnice
:nonumber:

* Člen $\frac{\partial u}{\partial t}$ udává, jak rychle se mění hustota stavové veličiny $u$. Je stejný jako v rovnici kontinuity.
* Člen $\sigma$ udává vydatnost zdrojů stavové veličiny. Je stejný jako v rovnici kontinuity.
* Člen $\nabla u$ udává nerovnoměrnost v prostorovém rozložení stavové veličiny. Pomocí difuzní matice $D$ a konstitutivního zákona tuto nerovnoměrnost přepočítáme na tok, který se snaží uvažovanou nerovnoměrnost vyrovnat. Tento tok je reprezentován výrazem $-D\nabla u$.
* Záporně vzatá divergence toku udává, jak tok v daném místě ztrácí na intenzitě. Vzhledem k zápornému znaménku v konstitutivním zákoně má záporně vzatá divergence tvar $$\nabla\cdot \bigl(D\nabla u\bigr).$$ Představuje přírůstek hustoty stavové veličiny v daném místě za jednotku času, způsobený zeslábnutím toku.
* Rovnice jako celek vyjadřuje, že navýšení hustoty stavové veličiny (tj. množství stavové veličiny v jednotkovém objemu) je součtem navýšení díky zdrojům a navýšení díky zeslabení toku v daném místě.
```

Pro naše materiály ji potřebujeme ve dvou podobách.

**Vedení tepla.** Stavovou veličinou, která se zachovává, je vnitřní energie ve formě tepla. Protože teplo neměříme přímo, je vhodnější model formulovat pro teplotu $T$. Vlevo proto přibude součin $\varrho c$,
$$\varrho c\frac{\partial T}{\partial t}=\nabla\cdot(\lambda\nabla T).$$

```{prf:remark} Fyzikální interpretace rovnice vedení tepla
:nonumber:

* Veličina $\frac{\partial T}{\partial t}$ udává rychlost růstu teploty tělesa a koeficient $\varrho c$ tuto hodnotu přepočítává na údaj, jak rychle roste vnitřní energie tělesa (kinetická energie molekul.)
* Výraz $\lambda\nabla T$ udává (až na znaménko), jak se nerovnoměrnost v rozložení teploty vyrovnává tokem tepla. Přesněji, tok tepla je $-\lambda\nabla T$.
* Člen $\nabla\cdot(\lambda\nabla T)$ udává, kolik tepla z celkového toku v daném místě zůstává a podílí se na zvýšení teploty. Vzhledem k absenci zdrojů je to také jediný mechanismus, jak v daném místě může vnitřní energie přibývat či ubývat.
* Rovnice jako celek vyjadřuje to, že pokud z daného místa více energie odtéká, než kolik do místa proudí, dojde v tomto místě k odpovídajícímu snížení teploty. V tomto bodě je totiž divergence toku $\nabla\cdot (-\lambda\nabla T)$ kladná a výraz z rovnice $\nabla\cdot (\lambda\nabla T)$ je proto záporný.
```

V některých případech nemusí být člen charakterizující zdroje
nulový. Teplo může vznikat například při tření nebo při průchodu
elektrického proudu transformací z jiného druhu energie. Dále teplo vzniká například při betonování po [přidání vody do cementu](http://www.ebeton.cz/pojmy/hydratacni-teplo), známý je problém jak [uchladit Hooverovu přehradu](http://www.ebeton.cz/encyklopedie/hooverova-prehrada) při stavbě.

**Vlhkost ve dřevě.** Stavovou veličinou je koncentrace vody $c$ a zdroje nejsou,
$$\frac{\partial c}{\partial t}=\nabla\cdot(D\nabla c).$$
V odborné literatuře o dřevě se jí říká *druhý Fickův zákon*. Popisuje sušení dřeva i to, jak hotový nábytek přijímá vlhkost ze vzduchu.

V praxi je dřevo často s jistou přesností homogenní, ale difuzní
koeficient dřeva závisí na vlhkosti, tedy vztah mezi gradientem
vlhkosti a difuzním tokem není lineární. Přesto i v tomto případě
používáme Fickův zákon, ovšem složky difuzního koeficientu
nepovažujeme za konstanty, jsou závislé na $c$ a jejím prostřednictvím
i na $x$.

Zvolíme-li osy ve směru vláken a napříč, je matice $D$ diagonální a ve dvou rozměrech platí
$$\frac{\partial c}{\partial t}=\frac{\partial}{\partial x}\left(D_x\frac{\partial c}{\partial x}\right)+\frac{\partial}{\partial y}\left(D_y\frac{\partial c}{\partial y}\right).$$

````{prf:algorithm} Difuzní rovnice podrobněji
:class: dropdown

Difuzní rovnice je rovnice kontinuity s dosazeným konstitutivním vztahem
pro tok.  Použijeme-li pro kvantifikaci souvislosti toku a gradientu
lineární aproximaci, je možné psát
$$      \vec \jmath=-D\nabla u,$$
kde $D$ konstanta
úměrnosti. Pokud tok $\vec \jmath$ a gradient $\nabla u$ leží v jedné přímce,
je $D$ reálné číslo, jinak je $D$ matice. 
Spojením rovnice kontinuity
$$
      {\frac{\partial u}{\partial t}=\sigma -\nabla\cdot \vec \jmath}   $$
a vztahu  pro tok stavové veličiny dostáváme rovnici
$$
      {\frac{\partial u}{\partial t}=\sigma - \nabla\cdot \bigl(-D\nabla u\bigr)}.$$
      Tuto rovnici je možno upravit na tvar
$$
      {\frac{\partial u}{\partial t}=\sigma + \nabla\cdot \bigl(D\nabla u\bigr)},$$
který se nazývá *difuzní rovnice*.

````

````{prf:algorithm} Vedení tepla podrobněji
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} teplo.jpg
Stromy umí ochlazovat své okolí. Ulice v Melbourne vyfocená termokamerou to dokazuje. A difuzní rovnice toto dokáže modelovat. Photograph: City of Melbourne. Zdroj: theguardian.com.
```

</div>

\fi

Důležitým speciálním případem difuzní rovnice je rovnice vedení tepla.
Stavovou veličinou, která se zachovává v úlohách s vedením tepla, je vnitřní energie ve
formě tepla. Zpravidla nemá smysl uvažovat členy vyjadřující
zdroje, tj. $\sigma =0$. Protože teplo neměříme přímo, je vhodnější
model formulovat pro teplotu $T$. Jsou-li $\varrho$ a $c$ po řadě hustota a měrná tepelná kapacita materiálu, má člen vyjadřující změnu hustoty
energie v daném místě tvar
$\varrho c\frac{\partial T}{\partial t}.$ Úměrnost mezi gradientem
teploty a tokem tepla zprostředkovává
*Fourierův zákon*. Difuzní rovnice má v tomto případě tvar
$${\varrho c\frac{\partial T}{\partial t}=  \nabla\cdot\bigl(D\nabla T\bigr)}$$


\iffalse

<div class='obtekat'>

```{figure} vrstvy.png
Na rozhraní vrstev ve vrstveném materiálu je spojité teplotní pole a tok tepla.  Zdroj: Cengel, Ghajar: Heat and Mass Transfer.
```

</div>

\fi


Tato rovnice je zobecnění rovnice vedení tepla v jedné dimenzi, kterou jsme
odvodili primitivními prostředky (jenom pomocí parciálních derivací, bez gradientu a divergence) ve tvaru
$$\rho c\frac{\partial T}{\partial t}=\frac{\partial}{\partial x}\left(D\frac{\partial T}{\partial x}\right)$$
v této přednášce výše.

Rovnice vedení tepla se používá například při *tepelné ochraně budov*, při modelování *tepelných ostrovů* v krajině, při *tepelné modifikaci dřeva*, nebo při studiu *permafrostu*. 

V literatuře věnované problematice dřeva se rovnice vedení tepla ve dřevě označuje jako Druhý Fourierův zákon (P. Horáček, Fyzikální a mechanické vlastnosti dřeva I, str. 88).


````

(pr-vektorove-pole-voda-v-poreznim-materialu)=
````{prf:algorithm} Voda v porézním materiálu
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} drevo.jpg
Difuzní rovnice se používá k modelování sušení dřeva. Zdroj: pixabay.com.
```

</div>

\fi

V porézním materiálu voda prostupuje materiálem a zachovává se její
množství, což bude stavová veličina. Hustotu tohoto množství, tj. obsah vody v jednotce
objemu, označíme $c$ a pro tuto veličinu formulujeme matematický
model. Zdroje neuvažujeme. Úměrnost mezi gradientem koncentrace vody a
jejím tokem zprostředkovává *Fickův
zákon*. Modelem je potom  difuzní rovnice bez zdrojů.
$$
      {\frac{\partial c}{\partial t}= \nabla\cdot \bigl(D\nabla c\bigr)}
	  $$
  Tato rovnice se používá například při modelování procesu
  *sušení dřeva* v sušárnách nebo při modelování *dřeva
    ve vlhkém prostředí*. Pro proudění vzduchu v atmosféře se naproti tomu používá rovnice kontinuity, ve které je tok dán rychlostí větru. Je jednou z rovnic pro *předpovídání počasí*.

V literatuře věnované problematice dřeva se rovnice difuze použitá na modelování vlhkosti ve dřevě označuje jako Druhý Fickův zákon (A. Požgaj a kol., Štruktúra a vlastnosti dreva, str. 202, P. Horáček, Fyzikální a mechanické vlastnosti dřeva I, str. 60).


````

(pr-vektorove-pole-rovnice-podzemni-vody)=
````{prf:algorithm} Rovnice podzemní vody
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} voda.jpg
Difuzní rovnice umí popsat proudění podzemní vody. Díky tomu dokážeme zabránit kontaminacím pitné vody z chemických provozů. Zdroj: pixabay.com.
```

</div>

\fi

Proudění podzemní vody je vlastně úloha s řekou se zasypaným
korytem. Taková voda teče ve srovnání s povrchovou vodou velmi pomalu,
protože prosakuje půdou. Prostor, kde se podzemní voda nachází, se
nazývá *zvodeň*. Stejně jako řeka v korytě na povrchu, i voda
v podzemní zvodni teče v jistém smyslu "z kopce". V tomto případě
však kromě nadmořské výšky může hrát roli i rozdíl tlaků nebo další
efekty. Vliv všech těchto efektů shrnujeme do jediného pojmu
*piezometrická výška*. Směr "z kopce" pro podzemní vodu je
poté směr poklesu piezometrické výšky. V daném místě se může voda
hromadit, to poznáme nárůstem hladiny spodní vody. Také může
z hlediska zvodně část vody zanikat, například pokud je zde čerpaná
studna nebo průsak do jiné zvodně. Voda může ve zvodni i vznikat,
například zasakovacím vrtem nebo průsakem dešťových srážek. Pokud do
celkové bilance započteme rozdíl mezi přítokem a odtokem a všechny
zdroje a spotřebiče, množství vody se zachovává.

Podzemní zvodeň je typickým porézním materiálem, přesto k modelování
vody v tomto prostředí přistupujeme speciálním způsobem. Úloha se většinou uvažuje ve dvou dimenzích, protože
horizontální rozměry zvodně jsou mnohem větší než její
hloubka. Zachovává se množství vody, ale stejně
jako u vedení tepla je výhodné formulovat model pro lépe
měřitelnou veličinu, *piezometrickou výšku*
$h$. Přírůstek množství podzemní vody za časovou jednotku na jednotkové ploše v daném
místě zvodně má tvar $S_S \frac{\partial h}{\partial t}$, kde $S_S$ je
*specifická zásobnost*.  Úměrnost mezi gradientem piezometrické výšky a
filtračním tokem  zprostředkovává *Darcyho
zákon*. Difuzní rovnice  má (s konstantou úměrnosti $T$, *transmisivitou*) tvar
$$ {S_S\frac{\partial h}{\partial t}=  \sigma + \nabla\cdot \bigl(T\nabla h\bigr).}$$ Tato rovnice se nazývá *rovnice podzemní vody*. Zdroje jsou nejčastěji zasakovací nebo odvodňovací vrty, dále studny, poldry, výkopy nebo zářezy. Informace získané z rovnice podzemní vody se využívají například
  k ochraně lomů, dolů a stavebních jam před *zaplavením*, k hospodaření s *pitnou vodou*,  k ochraně před šířením *kontaminace z chemických
  provozů*. Aplikace jsou dále v detekci zdroje kontaminace pitné vody a odhadu rychlosti  šíření kontaminace, včetně 
*kontaminace slanou mořskou vodou* v přímořských oblastech.

U proudění s napjatou hladinou (mezi dvěma nepropustnými vrstvami, angl. *confined aquifer*) transmisivita závisí pouze na fyzikálních vlastnostech zvodně. Například pro homogenní izotropní materiál je konstantní. U proudění s volnou hladinou (bez horní nepropustné vrstvy, angl. *unconfined aquifer*) je transmisivita úměrná tloušťce vrstvy obsahující vodu. Zpravidla nulovou hodnotu piezometrické hladiny volíme na dolní nepropustné vrstvě a potom platí $T=kh$, kde $k$ závisí pouze na fyzikálních vlastnostech půdy. Proto se často rovnice podzemní vody pro proudění s volnou hladinou zapisuje ve tvaru
$$ {S_S\frac{\partial h}{\partial t}=  \sigma + \nabla\cdot \bigl(kh\nabla h\bigr).}$$

````

(pr-vektorove-pole-proc-silny-dilec-schne-tak-dlouho)=
### Proč silný dílec schne tak dlouho

V přednášce o diferenciálních rovnicích jsme vlhkost dílce popsali jediným číslem. Difuzní rovnice sleduje vlhkost v každém místě a prozradí i vliv tloušťky. Stačí k tomu rozměrová analýza.

**Příklad.** Voda z dílce uniká dvěma protilehlými plochami. Cesta ze středu na povrch má délku $\ell$, tedy polovinu tloušťky. Jak závisí doba schnutí na $\ell$?

**Řešení.** Pro stálý difuzní koeficient platí $\frac{\partial c}{\partial t}=D\frac{\partial^2c}{\partial x^2}$. Difuzní koeficient má jednotku $\mathrm m^2/\mathrm s$. Z veličin $D$ a $\ell$ lze čas sestavit jen jedním způsobem,
$$t\sim\frac{\ell^2}{D}.$$
Dvakrát silnější dílec tedy schne čtyřikrát déle. Řádově pro $D=5\cdot10^{-10}\,\mathrm m^2/\mathrm s$ a dílec tloušťky $20\,\mathrm{mm}$, kde $\ell=0{,}01\,\mathrm m$, vychází
$$t\sim\frac{(0{,}01)^2}{5\cdot 10^{-10}}=2\cdot 10^5\,\mathrm s\approx 2{,}3\text{ dne}.$$
Není to přesná doba sušení, jen její měřítko. Skutečný difuzní koeficient závisí na dřevině, teplotě i vlhkosti.

Stejná úvaha platí pro prohřívání dílce v lisu. Dvakrát silnější vrstva se prohřívá čtyřikrát déle.

## Jak rovnici číst a zjednodušit

https://youtu.be/5hy6lB1O4KQ

Difuzní rovnici budete nejčastěji zadávat do programu nebo hledat v literatuře. Důležité je poznat, co která podoba předpokládá. To je snadné, jenom je potřeba vědět, na co se dívat.

Obecný tvar v kartézských souřadnicích je

$$\frac{\partial u}{\partial t} =\sigma +
\frac{\partial }{\partial x}\left(D_x\frac{\partial u}{\partial x}\right)+
\frac{\partial }{\partial y}\left(D_y\frac{\partial u}{\partial y}\right)+
\frac{\partial }{\partial z}\left(D_z\frac{\partial u}{\partial z}\right).
$$ (vp-obecna)

Ve dvou rozměrech chybí poslední člen. Pokud máte před sebou podobnou rovnici, ve které některý člen chybí, znamená to, že tato rovnice v sobě již obsahuje jisté předpoklady. Ty se pokusíme identifikovat. Některý člen může být lehce modifikovaný, například na levé straně mohou figurovat dodatečné multiplikativní konstanty (například v případě rovnice vedení tepla) nebo člen popisující zdroje může být nekonstantní (například při studiu vývoje populace se zahrnutím prostorového rozložení používáme logistický růst $\sigma = ru\left(1-\frac uK\right)$), zajímavé však pro nás jsou podstatné odlišnosti shrnuté v následujících odrážkách. Vždy je to "něco za něco". Jednodušší rovnice se lépe dále zpracovává, ale neumí zachytit plnou škálu efektů, které jsou v obecné rovnici.

Výrazu $\frac{\partial}{\partial x}\left(D_x\frac{\partial u}{\partial x}\right)$, ve kterém je mezi dvěma derivacemi ještě koeficient, se říká *kvaziderivace*. Je-li $D_x$ konstanta, smíme ji podle pravidla pro derivaci konstantního násobku vytknout před derivaci a zbude násobek druhé derivace,
$$\frac{\partial}{\partial x}\left(D_x\frac{\partial u}{\partial x}\right)=D_x\frac{\partial^2u}{\partial x^2}.$$

Jasná kuchařka, jak identifikovat předpoklady vedoucí ke konkrétní formě difuzní rovnice, může vypadat následovně.

* Je v rovnici člen $\frac{\partial u}{\partial t}$ s derivací podle času? Pokud ano, je rovnice _nestacionární_ a dokáže popsat časový vývoj děje. Pokud ne, jedná se o _stacionární_ rovnici popisující děj po dosažení ustáleného stavu. Stacionární rovnice je jednodušší, ale nedokáže zachytit časový vývoj.
* Je v rovnici člen bez časové a prostorové derivace? Tj. v našem označení $\sigma$? Pokud ano, popisuje tento člen vydatnost zdrojů nebo spotřebičů a rovnice je schopna zachytit situace, kdy stavová veličina vzniká nebo zaniká. Pokud ne, jedná se o _bezzdrojovou rovnici_. Takové rovnice popisují stav, kdy se stavová veličina může jenom přemisťovat nebo kumulovat. Bezzdrojová rovnice je jednodušší, ale nedokáže modelovat vznik či zánik stavové veličiny.
* Jsou přítomny všechny prostorové souřadnice, nebo jenom některé? Počet prostorových souřadnic definuje _dimenzi problému_, tj. určuje, zda se jedná o úlohu v prostoru, v rovině nebo na přímce.
* Jsou všechny difuzní koeficienty stejné (například $D$), nebo jsou odlišeny (například indexy $D_x$, $D_y$, $D_z$)? Pokud jsou stejné, jedná se o _izotropní_ materiál a rovnice dokáže popsat pouze materiál mající ve všech směrech stejné vlastnosti. Pokud jsou difuzní koeficienty odlišeny, jedná se o _anizotropní_ nebo _ortotropní_ materiál a dokážeme s ní popsat i materiály mající díky své struktuře jiné vlastnosti v jednotlivých směrech.
* Jsou difuzní koeficienty uvnitř derivací ve členech typu $$\frac{\partial }{\partial x}\left(D_x\frac{\partial u}{\partial x}\right)$$ nebo jsou difuzní členy zjednodušeny do tvaru $$D_x\frac{\partial ^2 u}{\partial x^2}$$ s druhými derivacemi? Pokud jsou zjednodušeny do druhého tvaru se součinem difuzního koeficientu a druhé derivace, znamená to, že rovnice je sice jednodušší, ale rovnice je schopna popsat pouze materiál, který je _homogenní_ a konstitutivní zákon v tomto materiálu je _lineární_. V opačném případě (nehomogenita materiálu, nelinearita materiálu, případně obojí) necháváme difuzní koeficienty uvnitř derivace, tak jak to je v obecném případě. Rovnice je komplikovanější, ale umožňuje práci s obecnějšími materiály.

Nehomogenita a nelinearita mají v rovnici stejný projev, ale jinou příčinu. U nehomogenního materiálu je koeficient v každém místě jiný, závisí tedy na poloze. U nelineárního materiálu závisí koeficient na samotné veličině $u$, a protože se $u$ mění s polohou, mění se s polohou i koeficient. V obou případech ho nesmíme vytknout. Vidíme-li tedy v rovnici kvaziderivace, víme, že aspoň jeden z předpokladů homogenity a linearity není splněn, ale ze samotného tvaru nepoznáme, který. Druhé derivace naopak znamenají, že platí oba.

**K čemu se která varianta hodí.** Někdy umíme vyřešit nestacionární rovnici a máme dynamiku jak rychle roste stavová veličina, například jak rychle roste teplota v materiálu. To je nejlepší scénář, někdy však může být nerealizovatelný. Někdy ale umíme vyřešit jenom stacionární rovnici a najdeme jenom rozložení stavové veličiny po dosažení rovnovážného stavu. To je také dobrá a užitečná informace sama o sobě. Navíc může sloužit jako odrazový můstek k řešení nestacionární rovnice tak, že nestacionární řešení hledáme jako součet stacionárního řešení a odchylky, která s časem mizí.

**Příklad.** Napište difuzní rovnici ve dvou rozměrech pro ustálený děj se zdroji v materiálu, který je homogenní, anizotropní a má nelineární materiálový zákon.

**Řešení.** Děj je ustálený, vlevo proto bude nula. Zdroje popisuje člen $\sigma$. Kvůli anizotropii rozlišíme $D_x$ a $D_y$. Materiál je sice homogenní, ale koeficienty závisejí na $u$, a proto zůstanou uvnitř derivací,
$$0=\sigma+\frac{\partial}{\partial x}\left(D_x\frac{\partial u}{\partial x}\right)+\frac{\partial}{\partial y}\left(D_y\frac{\partial u}{\partial y}\right).$$

**Příklad.** Co předpokládá rovnice $0=\lambda\frac{\partial^2T}{\partial x^2}$ a jaké má řešení?

**Řešení.** Děj je ustálený, bez zdrojů, jednorozměrný a vodivost je všude stejná. Druhá derivace je nulová, první je proto konstantní a teplota je lineární funkce $T=C_1x+C_2$. Přesně takový průběh jsme měli v každé vrstvě stěny. Dvě konstanty určíme ze dvou podmínek na okrajích.

**Příklad.** Můžeme takto zjednodušit rovnici pro celou stěnu ze dřeva a izolace?

**Řešení.** Ne. Vodivost se na rozhraní mění, a proto musí zůstat uvnitř derivace. Platí $\frac{\mathrm d}{\mathrm dx}\left(\lambda\frac{\mathrm dT}{\mathrm dx}\right)=0$, tedy tok $\lambda\frac{\mathrm dT}{\mathrm dx}$ je konstantní, ale spád teploty ne. Druhou derivaci smíme použít jen uvnitř jednotlivých vrstev.

````{prf:algorithm} Rovnice vedení tepla ve 2D v různých podmínkách
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} VCJR_modifikace_pravidelne.jpg
Teplotní modifikace dřeva ve VCJR v Útěchově. Díky jednoduché geometrii vzorků je možno provést i přesný analytický výpočet teplotního pole. Výřez ukazuje detail čtyř vzorků. Jeden z nich je nařezán šikmo. V takovém případě je výpočet mnohem obtížnější než u vzorků, jejichž tvar respektuje anatomické směry ve dřevě. Zdroj: J. Dömény.
```

```{figure} VCJR_sindel.jpg
Teplotní modifikace šindele ve VCJR v Útěchově. Řídí se stejnou rovnicí jako hranoly na obrázku výše. Vinou komplikovaného tvaru je však matematické modelování teplotního pole možné jenom numerickou cestou. Skutečně, v podobných úlohách hraje geometrie úlohy důležitou roli a netriviální geometrie zpravidla znemožní efektivní řešení analytickou cestou. Zdroj: J. Dömény.
```

```{figure} rtb.png
Nestacionární rovnice vedení tepla. Měření teplotních charakteristik pomocí sledování odezvy na teplotní impuls na ÚNOD LDF MENDELU. Zdroj: R. Slávik.
```

</div>

\fi

Uvažujme rovnici vedení tepla ve dvou rozměrech a v prostředí bez zdrojů.

$$\rho c\frac{\partial T}{\partial t}=\nabla\cdot (D\nabla T)$$ (VP3)

**Stacionární stav**

Stacionární stav znamená, že stavové veličiny nezávisí na čase. Derivace podle času je v takovém případě nulová. Rovnice {eq}`VP3` se redukuje na 
$$\nabla\cdot (D\nabla T)=0.$$

**Homogenní izotropní materiál a lineární materiálové vztahy**

Materiál má ve všech místech (homogenní) a ve všech směrech (izotropní) stejné vlastnosti.
Veličina $D$ je reálná skalární veličina (konstanta).

Podle pravidla derivace konstantního násobku se rovnice {eq}`VP3` redukuje na  
$$\rho c\frac{\partial T}{\partial t}=D\nabla\cdot (\nabla T)$$
a ve složkách
$$\rho c\frac{\partial T}{\partial t}=D\left(\frac{\partial^2 T}{\partial x^2}+\frac{\partial^2 T}{\partial y^2}\right).$$
Pro $\tau=\frac{Dt}{\rho c}$ (změna jednotky času) dostáváme
$$\frac{\partial T}{\partial \tau}=\frac{\partial^2 T}{\partial x^2}+\frac{\partial^2 T}{\partial y^2}.$$

**Ortotropní materiál, nehomogenní nebo nelineární**

Materiál má dva charakteristické směry související s rovinami
symetrie. Zvolíme soustavu souřadnic tak, aby osy byly orientovány ve
směru vlastních vektorů.

Veličina $D$ je diagonální matice. Pro $$D=\begin{pmatrix}D_x & 0\\ 0& D_y\end{pmatrix}$$ je tvar rovnice {eq}`VP3` ve složkách
$$\rho c\frac{\partial T}{\partial t}=\frac{\partial }{\partial x}\left(D_x\frac{\partial T}{\partial x}\right)
+\frac{\partial }{\partial y}\left(D_y\frac{\partial T}{\partial y}\right).$$

**Homogenní ortotropní materiál a lineární materiálové vztahy**

Materiál má dva charakteristické směry související s rovinami symetrie a materiálové charakteristiky jsou ve všech místech stejné a nezávislé na $T$.
Stejné jako předchozí případ, ale $D_x$ a $D_y$ jsou konstanty. Podle pravidla pro derivaci konstantního násobku se rovnice {eq}`VP3` redukuje na 
$$\rho c\frac{\partial T}{\partial t}=D_x\frac{\partial^2 T}{\partial x^2}+D_y\frac{\partial^2 T}{\partial y^2}.$$

````

(pr-vektorove-pole-sireni-epidemie)=
````{prf:algorithm} Difuzní rovnice a šíření epidemie
:class: dropdown

Jste frustrovaní, že k rovnici nemáme řešení? Bohužel ho není obecně možné najít. Rovnici dokážeme přesně vyřešit jenom ve velmi speciálních případech. I bez vyřešení však z rovnice získáváme užitečné informace. Navíc rovnice může být stavebním kamenem složitějšího modelu. Místo slibů konkrétní příklad zase na jiné (ale aktuální) téma. 

V článku  [A Local and Time Resolution of the COVID-19 Propagation—A
Two-Dimensional Approach for Germany Including Diffusion
Phenomena to Describe the Spatial Spread of the
COVID-19 Pandemic](https://arxiv.org/pdf/2101.12011)
je prostorové šíření epidemie COVID modelováno difuzní rovnicí (1) ve tvaru 
$$\frac{\partial c}{\partial t}=q+\nabla\cdot \left(D\nabla c\right),$$
což je přesně rovnice, se kterou jsme pracovali zde. Je to rovnice ve své  nejobecnější formě, aby bylo možno zachytit 

* časový vývoj (o ten nám jde), 
* nehomogenitu v šíření (například ve městech je jiná rychlost šíření než na venkově) a
* existenci zdrojů (vir se umí množit). 

Tato rovnice se řeší pro Německo, což znemožňuje kvůli složité geometrii nalezení analytického přesného řešení. To totiž umíme v prakticky použitelné formě najít jenom pro obdélník a několik málo dalších množin. Proto se tento model řeší numericky. V prvním odstavci podkapitoly 4 článku je numerický model pro jednotlivé spolkové země označen číslem (7) a redukce na soustavu lineárních rovnic (8). V následujícím odstavci je zmíněna Jacobiho metoda pro numerické řešení soustav lineárních rovnic. S touto metodou se setkáme v přednášce o soustavách rovnic. 

Model je dokonce možné doplnit dynamikou růstu zahrnující nárůst nejenom vlivem difuze, ale i vlivem množení viru v daném místě. Přesněji, v odstavci 6 odkazovaného článku se model doplňuje rovnicemi (9) až (11)  ve tvaru
$$\begin{aligned}
\frac{\mathrm dS_j}{\mathrm dt}&=-\kappa_j\frac {I_j}{N_j}{S_j},\\
\frac{\mathrm dI_j}{\mathrm dt}&=\kappa_j\frac {I_j}{N_j}{S_j}-\eta_j I_j,\\
\frac{\mathrm dR_j}{\mathrm dt}&=\eta_j I_j.
\end{aligned} $$
Toto jsou již naši staří známí ze světa derivací funkce jedné proměnné. Například první rovnice vyjadřuje, že počet $S_j$ lidí zdravých a náchylných k onemocnění COVID19 ve spolkové zemi s indexem $j$ se snižuje rychlostí přímo úměrnou současně množství náchylných lidí a množství $I_j$ infikovaných lidí a nepřímo úměrnou celkové velikosti populace v této zemi $N_j$. Konstanta úměrnosti je $\kappa_j$ a abychom se mohli spolehnout na to, že tato konstanta je kladná, je úbytek skupiny dosud zdravých lidí zachycen záporným znaménkem na pravé straně rovnice. Podobně je možné interpretovat další rovnice, je to vlastně klasický [SIR model epidemie](https://www.matfyz.cz/clanky/matematika-koronaviru-matematicke-modely-sireni-epidemie). Prolistujte si výše odkazovaný anglický článek o modelování epidemie v Německu a všimněte si, že se nic ručně nemusí počítat. Rovnice se nasimulují v počítači a člověk jenom plní ty úlohy, které počítače neumí a nikdy umět nemůžou: sestaví model na základě své představy o fungování procesu a poté interpretuje výstup ze simulace.

````

## Co se děje na povrchu: okrajové podmínky

Rovnice popisuje vnitřek materiálu. Program ji nevyřeší, dokud mu neřekneme, co se děje na povrchu a jaký byl stav na začátku. Nechť je stěna na intervalu $0\leq x\leq L$. Podmínky na pravém povrchu $x=L$ jsou nejčastěji tří druhů.

|Situace|Zápis|
|:---|:---|
|povrch má danou teplotu, například se dotýká vyhřáté desky lisu|$T(L)=T_1$|
|povrch je dokonale izolovaný, tok je nulový|$-\lambda\frac{\partial T}{\partial x}(L)=0$|
|povrch ochlazuje vzduch, tok je úměrný rozdílu teplot|$-\lambda\frac{\partial T}{\partial x}(L)=\alpha\bigl(T(L)-T_{\text{okolí}}\bigr)$|

Číslo $\alpha$ je součinitel přestupu tepla. Pro vlhkost jsou podmínky stejné. Čelo dílce natřené nepropustným nátěrem odpovídá nulovému toku. U nestacionárního děje přidáme ještě *počáteční podmínku*, tedy rozložení teploty nebo vlhkosti v čase $t=0$.

## Shrnutí, hlavní myšlenky

https://youtu.be/TjyB3kP2uXE

* Pomocí gradientu a aparátu lineární algebry můžeme vyjádřit vztah mezi pohybem fyzikální veličiny a mechanismem, který tento pohyb iniciuje. Většinou se jedná o vztah mezi vektorovým polem toku a gradientem jistého skalárního pole. 
* Pomocí parciálních derivací a divergence dokážeme určit, jestli se v nějakém místě veličina proudící tímto místem "ztrácí" nebo "přibývá".
* Dokážeme dokonce s rozumnou interpretací, čím případné ubývání přenášené veličiny může být způsobeno (zdroje a spotřebiče nebo akumulace v daném místě), zformulovat rovnici, která dané proudění plně popisuje. Výsledkem jsou rovnice vedení tepla, rovnice difuze, rovnice proudění podzemní vody a jiné.
* Obecná rovnice odvozená podle předchozích bodů je obecná a pro práci na konkrétní úloze se ji snažíme nějak blíže specifikovat. Například zjednodušit, pokud máme informaci o charakteru materiálových vztahů (lineární/nelineární) a materiálu (homogenní/nehomogenní). Jiným zjednodušením je, pokud se zajímáme o stacionární stav, který se nastolí po dosažení rovnováhy.
* Pro teplo je vztahem mezi tokem a gradientem Fourierův zákon, pro vlhkost Fickův. V ustáleném stavu teče všemi vrstvami stěny stejný tok a tepelné odpory $\frac d\lambda$ se sčítají.
* Doba schnutí i prohřívání roste s druhou mocninou tloušťky.

````{prf:algorithm} Shrnutí více matematickou formou
:class: dropdown

* Ukázali jsme si, že má smysl založit model na bilanci, která vyjadřuje, že rychlost růstu stavové veličiny je součtem příspěvku vygenerovaného zdroji a příspěvku přineseného tokem.
* Rychlost růstu je derivace podle času, $$\frac {\partial u}{\partial t}.$$
* Příspěvek přinesený tokem je roven zeslabení toku v daném místě. Zeslabení toku vypočteme jako záporně vzaté zesílení toku, tj. záporně vzatou divergenci toku, $$-\nabla\cdot \vec j.$$
* Celková bilance se poté nazývá rovnice kontinuity a má tvar $$
\frac {\partial u}{\partial t}=\sigma - \nabla\cdot \vec j. $$
* Tok $\vec j$ zpravidla vypočteme jako záporně vzatý gradient stavové veličiny vynásobený difuzní maticí, tj. $$\vec j=-D\nabla u.$$ 
* Spojením předchozích vztahů dostáváme difuzní rovnici 
$$
\frac {\partial u}{\partial t}=\sigma + \nabla\cdot \left(D\nabla u\right). $$ To je rovnice popisující obecně transport energie nebo hmoty prostředím. Například vedení tepla nebo difuzi vody při sušení dřeva.
* Pro konkrétní výpočet je často nutné rovnici zapsat v souřadnicích. Například pokud máme dvojrozměrný model a směr souřadných os zvolíme ve vlastních směrech matice $D$ (potom matice $D$ bude diagonální s diagonálními prvky například $D_x$ a $D_y$), má difuzní rovnice tvar 
$$ \frac {\partial u}{\partial t}=\sigma + \frac{\partial }{\partial x}\left(D_x \frac{\partial u}{\partial x}\right ) + \frac{\partial }{\partial y}\left(D_y \frac{\partial u}{\partial y}\right ). $$
* Pokud je materiál homogenní a má lineární materiálovou odezvu, je dokonce možné rovnici dále zjednodušit na 

$$ \frac {\partial u}{\partial t}=\sigma + D_x\frac{\partial^2 u }{\partial x^2 } + D_y\frac{\partial^2 u }{\partial y^2 } .
$$ (N)

Tato formulace je jednodušší než předešlá, protože obsahuje druhé derivace místo kvaziderivací.
* Pokud je rovnice například stacionární (stavová veličina nezávisí na čase, derivace podle času je nulová), bezzdrojová (neobsahuje zdroje ani spotřebiče, veličina $\sigma$ je nulová), z homogenního a lineárního materiálu (viz předchozí bod) redukuje se rovnice {eq}`N` na  

$$ 0= D_x\frac{\partial^2 u }{\partial x^2 } + D_y\frac{\partial^2 u }{\partial y^2 } . 
$$ (S)

Tato rovnice je jednodušší než "plná rovnice" {eq}`N` a proto ji dokážeme řešit i ve složitějších podmínkách.
* Pokud je materiál z předchozího bodu ještě navíc izotropní, tj.  pokud má stejné vlastnosti ve všech směrech, je $D_x=D_y$ a rovnici je možno vydělit do tvaru $$ 0= \frac{\partial^2 u }{\partial x^2 } + \frac{\partial^2 u }{\partial y^2 } .$$ V přednášce o soustavách rovnic uvidíme, že zapojením druhých diferencí pro numerickou aproximaci druhé derivace se model redukuje na soustavu lineárních rovnic.

````

**Ke zkoušce** si odneste hlavně difuzní rovnici. Z jejího tvaru se určuje, zda je děj stacionární, zda jsou přítomny zdroje a zda je materiál homogenní, lineární a izotropní. Jindy je naopak zadaný děj a materiál a rovnici je třeba napsat v kartézských souřadnicích. Dále se zkouší rovnice kontinuity a význam jejích členů, definice a význam divergence a to, kdy musí být součinitel v materiálovém zákonu matice. Široká škála příkladů má ukázat široký záběr obecné formulace. Na zkoušku se naučte obecnou rovnici a její speciální případy si přečtěte jenom informativně. Do paměti si uložte rovnice popisující modelování tepla a vlhkosti ve dřevě, budou se vám hodit ve studiu.

(pisemky-vektorove-pole)=
### Otázky z písemek

1. Model transportního děje má tvar $$0=\frac{\partial}{\partial x}\left(D\frac{\partial u}{\partial x}\right)+\frac{\partial}{\partial y}\left(D\frac{\partial u}{\partial y}\right)+\sigma.$$ Pro jaký materiál a děj je tato rovnice vhodná? Je děj stacionární nebo nestacionární? Je materiál homogenní nebo nehomogenní? Mají materiálové vlastnosti lineární nebo nelineární charakter? Jsou v materiálu přítomny zdroje nebo ne? Je materiál izotropní nebo anizotropní?
1. Odpovězte na stejné otázky pro model $$\frac{\partial u}{\partial t}=D_x\frac{\partial^2u}{\partial x^2}+D_y\frac{\partial^2u}{\partial y^2}+\sigma.$$
1. Model studovaný v literatuře má tvar $$\frac{\partial u}{\partial t}=\left(D_x\frac{\partial^2u}{\partial x^2}+D_y\frac{\partial^2u}{\partial y^2}\right)^2.$$ Je toto možné považovat za speciální tvar difuzní rovnice? Pokud ano, napište, pro jaký případ je tento model zapsán. Pokud ne, odpověď zdůvodněte (například napište, co v rovnici přebývá a nesmí tam být, nebo naopak co tam chybí a musí to tam být).
1. Napište difuzní rovnici v kartézských souřadnicích pro homogenní materiál, ale jinak co nejobecnější materiálové vlastnosti (anizotropní materiál s nelineární materiálovou charakteristikou). Uvažujte dvě dimenze, přítomnost zdrojů a stacionární děj. Napište i nestacionární variantu a vysvětlete, k čemu se hodí stacionární a k čemu nestacionární varianta.
1. Napište rovnici popisující stacionární vedení tepla nebo stacionární difuzi ve dvourozměrné desce a za přítomnosti pouze spotřebičů (žádné zdroje). Uvažujte co nejjednodušší materiálové vlastnosti (izotropní, homogenní, platí lineární materiálové vztahy). Pokud takový případ nemůže nastat, vysvětlete proč. Pokud může nastat, napište, jak se v rovnici projeví, že jsou přítomny pouze spotřebiče.
1. Napište rovnici kontinuity, vysvětlete fyzikální význam jejích jednotlivých členů a napište, kdy tuto rovnici používáme (buď obecně nebo jeden konkrétní případ).
1. V odvození difuzní rovnice se používá rovnice kontinuity a divergence toku. Jak je divergence toku definována (napište vzorec v kartézských souřadnicích) a jaký je její fyzikální význam?
1. Většina konstitučních zákonů má pro malé podněty tvar přímé úměrnosti. Ukažte, že tato skutečnost vyplývá z lineární aproximace. Vysvětlete jak.

```{admonition} Odpovědi
:class: dropdown
1. Děj je stacionární, protože rovnice neobsahuje derivaci podle času. Koeficient $D$ zůstal uvnitř derivací, materiál je tedy nehomogenní nebo má nelineární vlastnosti. Alespoň jedno z toho musí platit, jinak by se rovnice dala zjednodušit s použitím druhých derivací. Zdroje jsou přítomny, popisuje je člen $\sigma$. Materiál je izotropní, protože v obou směrech je stejný koeficient $D$.
1. Děj je nestacionární, rovnice obsahuje derivaci podle času. Materiál je homogenní a jeho vlastnosti jsou lineární, protože v rovnici jsou druhé derivace podle prostorových proměnných. Zdroje jsou přítomny (člen $\sigma$). Materiál je anizotropní, protože koeficienty $D_x$ a $D_y$ jsou různé.
1. Ne. Přebývá druhá mocnina na pravé straně. V difuzní rovnici je pravá strana součtem vydatnosti zdrojů a členů s prostorovými derivacemi, které vyjadřují zeslabení toku. Bez mocniny by šlo o nestacionární děj bez zdrojů v homogenním anizotropním materiálu s lineárními vlastnostmi.
1. Koeficienty $D_x$, $D_y$ závisejí na $u$, a proto musí zůstat uvnitř derivací. Stacionární varianta je $$0=\sigma+\frac{\partial}{\partial x}\left(D_x\frac{\partial u}{\partial x}\right)+\frac{\partial}{\partial y}\left(D_y\frac{\partial u}{\partial y}\right),$$ v nestacionární je na levé straně místo nuly $\frac{\partial u}{\partial t}$. Stacionární varianta popisuje rozložení veličiny po dosažení ustáleného stavu a snáz se řeší. Nestacionární popisuje časový vývoj, například jak rychle se dílec prohřívá nebo vysychá.
1. Nastat může, například když deskou teče teplo z okrajů dovnitř a uvnitř se odebírá. Rovnice je $$0=\sigma+D\left(\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}\right).$$ Spotřebiče jsou zdroje se zápornou vydatností, projeví se tedy tím, že $\sigma<0$ všude, kde působí.
1. $\frac{\partial u}{\partial t}=\sigma-\nabla\cdot\vec\jmath$. Člen $\frac{\partial u}{\partial t}$ udává, jak rychle v daném místě roste množství veličiny v jednotce objemu, $\sigma$ je vydatnost zdrojů (záporná u spotřebičů) a $-\nabla\cdot\vec\jmath$ je zeslabení toku, tedy to, co tok v místě zanechá. Používáme ji pro transportní děje, například pro vedení tepla nebo sušení dřeva.
1. Pro tok $\vec\jmath=(P,Q,R)$ je $\nabla\cdot\vec\jmath=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}$. Udává, o kolik více veličiny z jednotkového objemu v daném místě za jednotku času vytéká, než do něj vtéká.
1. Odezvu $f$ na podnět $x$ nahradíme pro malé podněty lineární aproximací v okolí nuly, $f(x)\approx f(0)+f'(0)x$. Nulový podnět nevyvolá odezvu, a proto $f(0)=0$ a zbude $f(x)\approx f'(0)x$. To je přímá úměrnost s konstantou $f'(0)$.
```

### Kontrolní otázky

1. Který člen difuzní rovnice zmizí v ustáleném stavu? Znamená ustálený stav, že teplo neteče?
1. Deska z masivu tloušťky $30\,\mathrm{mm}$ má $\lambda=0{,}15\,\mathrm W/(\mathrm m\,\mathrm K)$. Jaký tok jí prochází, je-li rozdíl povrchových teplot $10\,^\circ\mathrm C$?
1. Vypočtěte divergenci pole $\vec q=(3x,-y)$. Teče někde víc ven, nebo dovnitř?

```{admonition} Odpovědi
:class: dropdown
1. Zmizí $\frac{\partial u}{\partial t}$. Teplo teče dál, jen se rozložení teploty nemění. Do každého místa bez zdrojů přitéká stejně, jako z něj odtéká.
1. $q=0{,}15\cdot\frac{10}{0{,}03}=50\,\mathrm W/\mathrm m^2$.
1. $\nabla\cdot\vec q=3-1=2$. Divergence je všude kladná, z každého místa více vytéká, než do něj vtéká.
```
