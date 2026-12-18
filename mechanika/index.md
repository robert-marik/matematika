# Mechanika kontinua

```{admonition} Motivace

* Dřevěný trám, sloup, kmen stromu nebo lepený spoj se pod zatížením deformují a uvnitř materiálu vznikají síly, které ho mohou porušit. Abychom mohli posoudit, zda konstrukce vydrží a kolik se prohne, potřebujeme tyto deformace a vnitřní síly popsat čísly a dát je do souvislosti s vnějším zatížením.
* Uvidíme, že deformace je derivace posunutí podle polohy, vztah mezi deformací a vnitřními silami je konstitutivní zákon (Hookův zákon) a rovnováha sil vede na rovnici se stejnou strukturou, jakou má rovnice kontinuity z přednášky o vektorových polích. Ve 2D a 3D se z čísel stanou matice, tedy tenzory deformace a napětí, a u anizotropního materiálu, jako je dřevo, zprostředkuje vztah mezi nimi matice tuhosti.
* Získané rovnice umíme řešit jen pro jednoduché tvary těles. Pro ostatní použijeme metodu konečných prvků a na jejím základě spočítáme deformaci dřevěného nosníku. Ukážeme si, že u dřeva záleží nejen na tom, jak je nosník dlouhý, ale i na tom, jak v něm vedou vlákna.
```

Mechanika kontinua popisuje těleso jako spojité prostředí. Neřešíme jednotlivá vlákna, buňky nebo molekuly, ale veličiny, které jsou funkcemi polohy, například posunutí, deformaci a napětí. To je stejný přístup, jaký jsme použili u transportních dějů, kde jsme vlhkost nebo teplotu také popisovali spojitou funkcí polohy a času. Všechny obrázky a čísla v této přednášce vytvořil skript {download}`simulace.py <simulace.py>`, který používá jen knihovny `numpy` a `matplotlib`.

## Tah a tlak prutu

### Deformace jako derivace posunutí

S deformací prutu jsme se již setkali v přednášce o derivaci, viz {ref}`derivace-strain`. Zopakujme si hlavní myšlenky. Uvažujme přímý prut, jehož osa leží na ose $x$. Prut namáháme ve směru jeho osy, tedy tahem nebo tlakem. Bod, který byl před zatížením v místě $x$, se po zatížení posune do místa $x+u(x)$. Funkci $u(x)$ nazýváme *posunutí*. Kladné posunutí znamená posun ve směru osy $x$.

Sledujme krátký úsek prutu mezi body $x$ a $x+\Delta x$. Před zatížením měl délku $\Delta x$, po zatížení má délku

$$\bigl(x+\Delta x+u(x+\Delta x)\bigr)-\bigl(x+u(x)\bigr)=\Delta x+u(x+\Delta x)-u(x).$$

Úsek se tedy prodloužil o $u(x+\Delta x)-u(x)$. Absolutní prodloužení nemá velkou vypovídací hodnotu, protože dvakrát delší úsek se za stejných podmínek prodlouží dvakrát více. Proto jej vztahujeme k původní délce a pracujeme s *relativním prodloužením*

$$\frac{u(x+\Delta x)-u(x)}{\Delta x}.$$

To je přesně podíl, který známe z definice derivace. Pro $\Delta x\to 0$ dostáváme relativní prodloužení v bodě $x$.

```{prf:definition} Deformace
:nonumber:
*Deformací* (poměrným prodloužením, anglicky *strain*) prutu v místě $x$ nazýváme derivaci posunutí podle polohy,

$$\varepsilon(x)=\frac{\mathrm du}{\mathrm dx}.$$ (mk1)

```

Deformace je bezrozměrná veličina, protože dělíme délku délkou. Kladná deformace znamená prodloužení (tah), záporná zkrácení (tlak). Hodnoty u stavebních materiálů jsou malé, řádově $10^{-4}$ až $10^{-3}$. Často se proto udávají v procentech nebo v promile.

Všimněte si, že posunutí samo o sobě o namáhání nic neříká. Posuneme-li celý prut o stejnou vzdálenost, je $u$ konstantní, deformace je nulová a materiál není namáhán. Namáhání způsobuje až *nerovnoměrnost* posunutí, a tu měří derivace. Je to stejná situace jako u vedení tepla, kde tok tepla nezpůsobuje teplota, ale její nerovnoměrnost, tedy gradient. Další důvody, proč je deformace pro popis namáhání vhodnější než posunutí, jsme uvedli v části {ref}`derivace-strain`. Tam jsou i výsledky výpočtu v programu ANSYS pro {ref}`prut v tahu <fig-posun-prut>` a pro {ref}`zkušební tyč se zúženou částí <fig-posun-kost>`. Ukazují, že posunutí se po délce prutu sčítá, kdežto deformace popisuje namáhání materiálu v daném místě.

### Napětí a Hookův zákon

Vnitřní síla, kterou na sebe působí části prutu na obou stranách myšleného řezu, se nazývá *normálová síla* $N$. Vztažením na plochu průřezu $A$ dostaneme *napětí*

$$\sigma=\frac NA.$$

Jednotkou napětí je pascal, stejně jako u tlaku. V technické praxi se používají megapascaly, $1\,\mathrm{MPa}=1\,\mathrm{N/mm^2}$. Kladné napětí je tah, záporné tlak. Napětí je pro posouzení únosnosti podstatnější než síla, protože materiál se poruší při překročení určitého napětí, nikoliv určité síly. Silnější trám unese větší sílu, ale stejné napětí.

V přednášce o lineární aproximaci jsme viděli, že závislost odezvy materiálu na podnětu je možné v okolí nuly aproximovat přímou úměrností. Pro namáhání v tahu a tlaku je to *Hookův zákon*

$$\sigma=E\,\varepsilon.$$ (mk2)

Konstanta $E$ se nazývá *modul pružnosti* (Youngův modul). Protože je deformace bezrozměrná, má $E$ jednotku napětí. Pro smrk ve směru vláken je $E\approx 10\,\mathrm{GPa}$, pro ocel $210\,\mathrm{GPa}$. Hookův zákon je typickým *konstitutivním zákonem*. Dává do souvislosti podnět (napětí) a odezvu materiálu (deformaci) a konstanta úměrnosti je materiálová charakteristika.

**Příklad.** Smrkový sloupek průřezu $10\times 10\,\mathrm{cm}$ a výšky $3\,\mathrm m$ je zatížen tlakovou silou $20\,\mathrm{kN}$. Napětí je $\sigma=-\frac{20\,000\,\mathrm N}{0{,}01\,\mathrm{m^2}}=-2\,\mathrm{MPa}$, deformace $\varepsilon=\frac\sigma E=-2\cdot10^{-4}$ a sloupek se zkrátí o $2\cdot 10^{-4}\cdot 3\,\mathrm m=0{,}6\,\mathrm{mm}$. Pevnost smrku v tlaku podél vláken je přibližně $40\,\mathrm{MPa}$, sloupek je tedy daleko od porušení.

### Rovnováha sil

Pokud se napětí podél prutu nemění, je deformace konstantní a posunutí je lineární funkcí. Zajímavější je situace, kdy na prut působí síly rozložené po délce, například vlastní tíha nebo tření. Označme $f(x)$ sílu působící na jednotku délky prutu (v $\mathrm{N/m}$, kladná ve směru osy $x$).

Úsek prutu mezi $x$ a $x+\Delta x$ je v klidu, a proto je součet sil, které na něj působí, nulový. Na pravém konci na něj působí zbytek prutu silou $N(x+\Delta x)$, na levém konci silou $-N(x)$ (opačný směr, protože tah na levém konci táhne doleva) a uvnitř úseku přibližně síla $f(x)\Delta x$. Tedy

$$N(x+\Delta x)-N(x)+f(x)\Delta x=0.$$

Po vydělení $\Delta x$ a limitním přechodu $\Delta x\to0$ dostáváme *rovnici rovnováhy*

$$\frac{\mathrm dN}{\mathrm dx}+f=0.$$ (mk3)

Dosadíme-li $N=A\sigma=EA\varepsilon=EAu'$, dostaneme rovnici pro posunutí

$$-\frac{\mathrm d}{\mathrm dx}\left(EA\frac{\mathrm du}{\mathrm dx}\right)=f.$$ (mk4)

Rovnice {eq}`mk4` je složena ze tří ingrediencí, které uvidíme i ve 2D a 3D.

1. **Geometrie (kinematika):** deformace je derivace posunutí, $\varepsilon=u'$.
2. **Konstitutivní zákon:** napětí je úměrné deformaci, $\sigma=E\varepsilon$.
3. **Rovnováha:** derivace vnitřní síly vyrovnává vnější zatížení, $N'+f=0$.

K rovnici je potřeba přidat *okrajové podmínky*. Na konci, který je pevně uchycen (vetknut), je předepsáno posunutí, typicky $u=0$. Na konci, na který působí síla $F$, je předepsána normálová síla $N=EAu'=F$. Na volném konci je $N=0$.

### Příklad: kmen stromu pod vlastní tíhou

Kmen stromu výšky $L=30\,\mathrm m$ budeme pro jednoduchost modelovat jako svislý válec s konstantním průřezem $A$ a hustotou čerstvého dřeva $\rho=800\,\mathrm{kg/m^3}$. Osu $x$ orientujeme svisle nahoru, u země je $x=0$. Tíha působí dolů, tedy $f=-\rho g A$. Kmen je u země uchycen, $u(0)=0$, a horní konec je volný, $N(L)=0$ (tíhu koruny zanedbáme).

Integrací rovnice {eq}`mk3` dostaneme $N(x)=\rho gA x+C$ a z podmínky $N(L)=0$ plyne $C=-\rho gAL$. Proto

$$N(x)=-\rho g A\,(L-x),\qquad \sigma(x)=-\rho g\,(L-x),\qquad \varepsilon(x)=-\frac{\rho g}{E}\,(L-x).$$

Normálová síla v místě $x$ je tedy rovna tíze části kmene nad tímto místem, jak bychom čekali. Další integrací a s podmínkou $u(0)=0$ vychází

$$u(x)=-\frac{\rho g}E\left(Lx-\frac{x^2}2\right).$$

Plocha průřezu $A$ se ve výsledku vykrátila. Napětí u země je $\rho g L\approx 0{,}24\,\mathrm{MPa}$, deformace $2{,}4\cdot 10^{-5}$ a vrchol kmene klesne o $\frac{\rho g L^2}{2E}\approx0{,}35\,\mathrm{mm}$. Stromy se tedy pod vlastní tíhou nelámou. Nebezpečný je pro ně ohyb způsobený silným větrem, který vyvolá napětí o dva řády vyšší.

```{figure} obr_prut.png
Posunutí, deformace a napětí kmene stromu pod vlastní tíhou. Deformace je směrnice tečny ke grafu posunutí. Nahoře je graf posunutí svislý a deformace nulová, u země je graf posunutí nejvíce skloněný a deformace největší.
```

### Analogie s vedením tepla

Rovnice {eq}`mk4` má stejný tvar jako rovnice stacionárního vedení tepla v tyči, $-\bigl(\lambda T'\bigr)'=\sigma_{\text{zdroje}}$, kterou jsme řešili v přednášce o numerických metodách a v případové studii o [metodě konečných prvků](../mkp/index.md). Obě úlohy se proto řeší stejnými postupy.

| Vedení tepla | Tah a tlak prutu |
|---|---|
| teplota $T$ | posunutí $u$ |
| gradient teploty $T'$ | deformace $\varepsilon=u'$ |
| tok tepla $q=-\lambda T'$ | napětí $\sigma=E u'$ |
| tepelná vodivost $\lambda$ | modul pružnosti $E$ |
| zdroje tepla | síly rozložené po délce $f$ |
| zadaná teplota na okraji | zadané posunutí (uchycení) |
| zadaný tok na okraji | zadaná síla |

Rozdíl ve znaménku konstitutivního zákona ($q=-\lambda T'$, ale $\sigma=+Eu'$) je jen konvence: teplo teče proti gradientu, zatímco tah je kladný, když se prut prodlužuje. V rovnici rovnováhy {eq}`mk3` proto vystupuje $-N$ v roli toku. Této analogie se budeme držet i ve více rozměrech. Napětí je v mechanice obdobou toku a rovnice rovnováhy obdobou rovnice kontinuity.

## Deformace ve 2D a 3D

### Posunutí a jeho derivace

V rovině se bod $(x,y)$ posune o vektor $\vec u=(u,v)$, kde $u(x,y)$ je posunutí ve směru osy $x$ a $v(x,y)$ ve směru osy $y$. Lineární aproximací, kterou jsme si v přednášce Derivace III připravili právě pro tento účel, dostáváme pro sousední bod $(x+\Delta x,y+\Delta y)$

$$\begin{pmatrix}u(x+\Delta x,y+\Delta y)\\v(x+\Delta x,y+\Delta y)\end{pmatrix}\approx\begin{pmatrix}u(x,y)\\v(x,y)\end{pmatrix}+\begin{pmatrix}\frac{\partial u}{\partial x}&\frac{\partial u}{\partial y}\\[2pt]\frac{\partial v}{\partial x}&\frac{\partial v}{\partial y}\end{pmatrix}\begin{pmatrix}\Delta x\\\Delta y\end{pmatrix}.$$

Matice parciálních derivací se nazývá *Jacobiho matice* a značí se $\nabla\vec u$. Podobně jako v 1D, posunutí o konstantní vektor těleso nenamáhá. Celou informaci o tom, jak se okolí bodu deformuje, nese matice $\nabla\vec u$. Rozeberme si význam jejích prvků.

* **Protažení ve směru os.** Úsečka délky $\Delta x$ rovnoběžná s osou $x$ se prodlouží přibližně o $\frac{\partial u}{\partial x}\Delta x$. Relativní prodloužení ve směru osy $x$ je tedy $\varepsilon_x=\frac{\partial u}{\partial x}$, stejně jako v 1D. Podobně $\varepsilon_y=\frac{\partial v}{\partial y}$.
* **Zkos.** Konec vodorovné úsečky se posune svisle o $\frac{\partial v}{\partial x}\Delta x$, úsečka se tedy pootočí proti směru hodinových ručiček o úhel přibližně $\frac{\partial v}{\partial x}$. Svislá úsečka se podobně pootočí po směru hodinových ručiček o úhel přibližně $\frac{\partial u}{\partial y}$. Pravý úhel mezi nimi se zmenší o
$$\gamma_{xy}=\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x}.$$
Tato veličina se nazývá *zkos* (úhlová deformace, anglicky *shear strain*). Čtverec se zkosením mění na kosočtverec.
* **Otočení.** Pokud je $\frac{\partial v}{\partial x}=-\frac{\partial u}{\partial y}$, otočí se obě úsečky o stejný úhel stejným směrem. Pravý úhel se nezmění, délky také ne. Okolí bodu se jen otočí jako tuhé těleso a materiál není namáhán.

```{figure} obr_deformace.png
Čtverec (šedě) a jeho obraz po deformaci s danou Jacobiho maticí $\nabla\vec u$ (matice zapsány po řádcích). Při otočení je Jacobiho matice nenulová, ale tenzor deformace $\varepsilon$ je nulový. Posunutí jsou pro názornost velká, ve skutečnosti jsou deformace o několik řádů menší.
```

### Tenzor malých deformací

Otočení, které materiál nenamáhá, je potřeba z Jacobiho matice odstranit. Využijeme toho, že každou čtvercovou matici lze zapsat jako součet symetrické a antisymetrické matice,

$$\nabla\vec u=\underbrace{\frac12\left(\nabla\vec u+(\nabla\vec u)^T\right)}_{\varepsilon}+\underbrace{\frac12\left(\nabla\vec u-(\nabla\vec u)^T\right)}_{\text{otočení}}.$$

Antisymetrická část má na diagonále nuly a mimo diagonálu $\pm\frac12\left(\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\right)$, což je úhel otočení. Symetrická část je *tenzor malých deformací*

$$\varepsilon=\begin{pmatrix}\varepsilon_x&\frac12\gamma_{xy}\\[2pt]\frac12\gamma_{xy}&\varepsilon_y\end{pmatrix}=\begin{pmatrix}\frac{\partial u}{\partial x}&\frac12\left(\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x}\right)\\[2pt]\frac12\left(\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x}\right)&\frac{\partial v}{\partial y}\end{pmatrix}.$$ (mk5)

Na diagonále jsou poměrná prodloužení, mimo diagonálu poloviny zkosů. Tento tvar jsme již viděli v přednášce o [inverzní matici](../inverzni_matice/index.md) a víme o něm dvě důležité věci. Při otočení souřadné soustavy se transformuje jako tenzor, tedy vzorcem $R\,\varepsilon\,R^T$. A protože je symetrický, existuje souřadná soustava, ve které je diagonální. Ve směrech vlastních vektorů (*hlavních směrech*) se materiál jen protahuje nebo zkracuje a nezkosí se. Na diagonále jsou pak *hlavní deformace*, tedy vlastní čísla.

Pozor na faktor $\frac12$. V technické literatuře a v programech se často pracuje se zkosem $\gamma_{xy}$, zatímco v tenzoru vystupuje $\varepsilon_{xy}=\frac12\gamma_{xy}$. Je potřeba vždy ověřit, o kterou veličinu jde.

Slovo *malých* v názvu připomíná, že jsme použili lineární aproximaci. Pro velká posunutí a velká otočení (ohnutý prut, kterým otáčíme o desítky stupňů) by tenzor {eq}`mk5` dával nesmyslné výsledky a používají se složitější míry deformace. Pro běžné stavební a nábytkové konstrukce je však lineární teorie zcela postačující.

### Deformace ve 3D

V prostoru má posunutí tři složky $\vec u=(u,v,w)$ a Jacobiho matice je typu $3\times 3$. Tenzor malých deformací je opět symetrická část Jacobiho matice,

$$\varepsilon=\frac12\left(\nabla\vec u+(\nabla\vec u)^T\right)=\begin{pmatrix}\varepsilon_x&\frac12\gamma_{xy}&\frac12\gamma_{xz}\\[2pt]\frac12\gamma_{xy}&\varepsilon_y&\frac12\gamma_{yz}\\[2pt]\frac12\gamma_{xz}&\frac12\gamma_{yz}&\varepsilon_z\end{pmatrix},$$

kde $\varepsilon_z=\frac{\partial w}{\partial z}$, $\gamma_{xz}=\frac{\partial u}{\partial z}+\frac{\partial w}{\partial x}$ a $\gamma_{yz}=\frac{\partial v}{\partial z}+\frac{\partial w}{\partial y}$. Tenzor má devět prvků, ale díky symetrii jen šest nezávislých složek: tři poměrná prodloužení a tři zkosy. V indexovém zápisu, kde souřadnice značíme $x_1,x_2,x_3$ a posunutí $u_1,u_2,u_3$, je

$$\varepsilon_{ij}=\frac12\left(\frac{\partial u_i}{\partial x_j}+\frac{\partial u_j}{\partial x_i}\right).$$

## Napětí

### Tenzor napětí

V 1D stačilo k popisu vnitřních sil jedno číslo. Ve 2D a 3D je situace složitější. Představme si, že tělesem vedeme myšlený řez, a uvažujme malou plošku $\Delta S$ tohoto řezu s jednotkovým normálovým vektorem $\vec n$. Materiál na jedné straně řezu působí na materiál na druhé straně silou $\Delta\vec F$. Podíl

$$\vec t=\lim_{\Delta S\to0}\frac{\Delta\vec F}{\Delta S}$$

je *vektor napětí*. Má jednotku pascal a obecně nemá směr normály. Jeho složka ve směru normály je *normálové napětí* (tah nebo tlak), složka v rovině řezu je *smykové napětí*. Vektor napětí závisí nejen na bodě, ale i na orientaci řezu. Představte si dřevěný hranol tažený ve směru osy. Na příčném řezu je velké normálové napětí, na podélném řezu žádné.

Ve 2D si zapamatujme vektory napětí na dvou řezech kolmých k osám:

* na řezu s normálou $\vec n=(1,0)$ je vektor napětí $(\sigma_x,\tau_{xy})$,
* na řezu s normálou $\vec n=(0,1)$ je vektor napětí $(\tau_{yx},\sigma_y)$.

Zde $\sigma_x$, $\sigma_y$ jsou normálová napětí a $\tau_{xy}$, $\tau_{yx}$ smyková napětí. Ukazuje se, že tyto čtyři hodnoty určují vektor napětí na libovolném řezu. Z rovnováhy sil na malém trojúhelníku, jehož dvě strany jsou rovnoběžné s osami a třetí strana má normálu $\vec n$, se odvodí *Cauchyho vztah*

$$\vec t=\sigma\,\vec n,\qquad \sigma=\begin{pmatrix}\sigma_x&\tau_{xy}\\\tau_{yx}&\sigma_y\end{pmatrix}.$$ (mk6)

Matice $\sigma$ se nazývá *tenzor napětí* (anglicky *stress tensor*). Vektor napětí na libovolném řezu dostaneme vynásobením tenzoru napětí normálovým vektorem. To je zcela analogické k toku vektorového pole. Tam jsme množství veličiny, které projde ploškou, počítali jako skalární součin toku s normálou. Zde potřebujeme vektor (sílu), a proto násobíme maticí.

```{figure} obr_element.png
Napětí působící na stěny malého obdélníkového elementu materiálu. Kladné normálové napětí je tah, tedy směřuje ven z elementu. Na protilehlých stěnách mají napětí opačný směr. Uvnitř elementu působí objemová síla, například tíha.
```

### Symetrie tenzoru napětí

Smyková napětí na obrázku elementu tvoří dvě dvojice sil. Napětí $\tau_{xy}$ na svislých stěnách (síla $\tau_{xy}\Delta y$ na rameni $\Delta x$) otáčí elementem proti směru hodinových ručiček, napětí $\tau_{yx}$ na vodorovných stěnách (síla $\tau_{yx}\Delta x$ na rameni $\Delta y$) po směru hodinových ručiček. Element se neotáčí, a proto je součet momentů nulový,

$$\tau_{xy}\,\Delta y\,\Delta x-\tau_{yx}\,\Delta x\,\Delta y=0,\qquad\text{tj.}\qquad \tau_{xy}=\tau_{yx}.$$

Tenzor napětí je tedy symetrický. Ve 2D má tři nezávislé složky, ve 3D

$$\sigma=\begin{pmatrix}\sigma_x&\tau_{xy}&\tau_{xz}\\\tau_{xy}&\sigma_y&\tau_{yz}\\\tau_{xz}&\tau_{yz}&\sigma_z\end{pmatrix}$$

šest nezávislých složek, stejně jako tenzor deformace.

### Hlavní napětí

Tenzor napětí se při otočení souřadnic transformuje stejně jako tenzor deformace. V přednášce o [inverzní matici](../inverzni_matice/index.md) jsme si tuto transformaci vyzkoušeli na úloze, kde jsme tah ve směru jedné osy přepočítali do anatomických směrů dřeva se skloněnými vlákny. Zjistili jsme, že v pootočené soustavě se objeví smykové napětí. To je u dřeva důležité, protože jeho pevnost ve smyku podél vláken je více než desetkrát menší než pevnost v tahu.

Protože je tenzor napětí symetrický, existují tři navzájem kolmé *hlavní směry*, ve kterých je diagonální. Na řezech kolmých k hlavním směrům nepůsobí žádné smykové napětí a normálová napětí na nich, *hlavní napětí*, jsou vlastní čísla tenzoru napětí. Největší hlavní napětí je největší tah, který v daném bodě působí na jakýkoliv řez. Proto se v programech pro výpočet konstrukcí často zobrazují právě hlavní napětí a hlavní směry.

## Rovnice statické rovnováhy

Odvodíme podmínku rovnováhy sil pro malý element materiálu z obrázku výše, stejně jako jsme v přednášce o [vektorových polích](../vektorove_pole/index.md) odvodili rovnici kontinuity bilancí toku přes stěny malého elementu. Element má rozměry $\Delta x$, $\Delta y$ a jednotkovou tloušťku. Na jednotku objemu působí *objemová síla* $\vec f=(f_x,f_y)$, nejčastěji tíha, $\vec f=(0,-\rho g)$.

Sečteme síly ve směru osy $x$. Na pravou stěnu působí síla $\sigma_x(x+\Delta x,y)\Delta y$, na levou $-\sigma_x(x,y)\Delta y$, na horní $\tau_{xy}(x,y+\Delta y)\Delta x$, na dolní $-\tau_{xy}(x,y)\Delta x$ a uvnitř objemová síla $f_x\Delta x\Delta y$. Součet musí být nulový,

$$\bigl[\sigma_x(x+\Delta x,y)-\sigma_x(x,y)\bigr]\Delta y+\bigl[\tau_{xy}(x,y+\Delta y)-\tau_{xy}(x,y)\bigr]\Delta x+f_x\Delta x\Delta y=0.$$

Vydělíme součinem $\Delta x\Delta y$ a provedeme limitní přechod. Rozdíly se změní v parciální derivace. Stejně postupujeme ve směru osy $y$.

```{prf:definition} Rovnice rovnováhy
:nonumber:
Těleso je v rovnováze, pokud složky tenzoru napětí splňují ve 2D rovnice

$$\begin{aligned} \frac{\partial\sigma_x}{\partial x}+\frac{\partial\tau_{xy}}{\partial y}+f_x&=0,\\ \frac{\partial\tau_{xy}}{\partial x}+\frac{\partial\sigma_y}{\partial y}+f_y&=0 \end{aligned}$$ (mk7)

a ve 3D rovnice
$$\begin{aligned} \frac{\partial\sigma_x}{\partial x}+\frac{\partial\tau_{xy}}{\partial y}+\frac{\partial\tau_{xz}}{\partial z}+f_x&=0,\\ \frac{\partial\tau_{xy}}{\partial x}+\frac{\partial\sigma_y}{\partial y}+\frac{\partial\tau_{yz}}{\partial z}+f_y&=0,\\ \frac{\partial\tau_{xz}}{\partial x}+\frac{\partial\tau_{yz}}{\partial y}+\frac{\partial\sigma_z}{\partial z}+f_z&=0. \end{aligned}$$
Zkráceně píšeme

$$\operatorname{div}\sigma+\vec f=\vec 0,$$ (mk8)

kde divergence tenzoru znamená divergenci každého jeho řádku.
```

Každá z rovnic {eq}`mk7` má tvar divergence vektorového pole: v první rovnici je to pole $(\sigma_x,\tau_{xy})$, tedy první řádek tenzoru napětí. Řádky tenzoru napětí se tak chovají jako toky, v tomto případě toky síly, a rovnice rovnováhy je obdobou stacionární rovnice kontinuity $\operatorname{div}\vec\jmath=\sigma_{\text{zdroje}}$ se zdroji $\vec f$. Pro jednorozměrný prut přejde {eq}`mk7` na rovnici {eq}`mk3`.

Pokud se těleso pohybuje (kmitání, rázy), je na pravé straně místo nuly součin hustoty a zrychlení, $\rho\frac{\partial^2\vec u}{\partial t^2}$. To je druhý Newtonův zákon pro element materiálu. V *statice* se zabýváme tělesy v klidu a pracujeme s rovnicemi {eq}`mk8`.

**Okrajové podmínky.** Stejně jako u transportních dějů rozlišujeme dva typy okrajových podmínek.

* Na části povrchu je předepsáno posunutí: vetknutí ($\vec u=\vec 0$), kluzná podpora (nulová jen jedna složka posunutí). To je obdoba předepsané teploty na okraji.
* Na zbytku povrchu je předepsán vektor napětí, tedy podle {eq}`mk6` podmínka $\sigma\vec n=\vec t$, kde $\vec t$ je zatížení povrchu. Na nezatíženém povrchu je $\sigma\vec n=\vec 0$. To je obdoba předepsaného toku na okraji.

### Bilance rovnic a neznámých

Shrňme, co máme k dispozici pro trojrozměrné těleso.

| Veličina | Počet neznámých funkcí | Rovnice | Počet rovnic |
|---|---|---|---|
| posunutí $\vec u$ | 3 | rovnice rovnováhy {eq}`mk8` | 3 |
| tenzor deformace $\varepsilon$ | 6 | geometrické vztahy {eq}`mk5` | 6 |
| tenzor napětí $\sigma$ | 6 | konstitutivní zákon | 6 |
| **celkem** | **15** | | **15** |

Rovnice rovnováhy a geometrické vztahy platí pro každý materiál. Abychom měli stejně rovnic jako neznámých, chybí šest rovnic, které vyjadřují vlastnosti konkrétního materiálu. To je Hookův zákon pro trojrozměrné těleso.

## Hookův zákon ve 2D a 3D

### Izotropní materiál

Táhneme-li gumičku, prodlužuje se a zároveň se zužuje. Toto příčné zúžení popisuje *Poissonovo číslo* $\nu$. Při tahu ve směru osy $x$ je

$$\varepsilon_x=\frac{\sigma_x}E,\qquad \varepsilon_y=\varepsilon_z=-\nu\,\frac{\sigma_x}E.$$

Pro běžné materiály je $\nu$ mezi $0{,}2$ a $0{,}5$, pro ocel $0{,}3$. Působí-li současně napětí ve všech třech směrech, příspěvky se sčítají (princip superpozice, který je důsledkem linearity). Smykové napětí způsobí jen zkos, úměrně *modulu pružnosti ve smyku* $G$. Celkem pro izotropní materiál, tj. materiál se stejnými vlastnostmi ve všech směrech, platí

$$
\begin{aligned}
\varepsilon_x&=\frac1E\bigl(\sigma_x-\nu(\sigma_y+\sigma_z)\bigr),& \gamma_{yz}&=\frac{\tau_{yz}}G,\\
\varepsilon_y&=\frac1E\bigl(\sigma_y-\nu(\sigma_x+\sigma_z)\bigr),& \gamma_{xz}&=\frac{\tau_{xz}}G,\\
\varepsilon_z&=\frac1E\bigl(\sigma_z-\nu(\sigma_x+\sigma_y)\bigr),& \gamma_{xy}&=\frac{\tau_{xy}}G.
\end{aligned}
$$

U izotropního materiálu nejsou konstanty nezávislé, platí $G=\frac{E}{2(1+\nu)}$. Izotropní materiál je tedy popsán dvěma konstantami. Poměr $\frac EG=2(1+\nu)$ je u něj mezi $2{,}4$ a $3$.

### Maticový zápis

Šest nezávislých složek deformace a šest složek napětí uspořádáme do vektorů

$$\vec\varepsilon=(\varepsilon_x,\varepsilon_y,\varepsilon_z,\gamma_{yz},\gamma_{xz},\gamma_{xy})^T,\qquad\vec\sigma=(\sigma_x,\sigma_y,\sigma_z,\tau_{yz},\tau_{xz},\tau_{xy})^T.$$

Tomuto zápisu se říká *Voigtova notace*. Hookův zákon má pak tvar násobení maticí,

$$\vec\varepsilon=S\,\vec\sigma,\qquad \vec\sigma=D\,\vec\varepsilon,\qquad D=S^{-1}.$$ (mk9)

Matice $S$ typu $6\times6$ se nazývá *matice poddajnosti*, inverzní matice $D$ (někdy značená $C$) *matice tuhosti*. Obě jsou symetrické a pozitivně definitní. Pozitivní definitnost má fyzikální význam: k deformaci materiálu je vždy potřeba vykonat kladnou práci. Proto také $D$ existuje.

Nejobecnější lineární vztah mezi šesti a šesti veličinami by měl $36$ konstant. Díky symetrii matice $S$ zbývá jen $21$ nezávislých konstant. Tolik je potřeba k popisu obecného *anizotropního* materiálu, jehož vlastnosti závisí na směru.

### Ortotropní materiál, dřevo

Dřevo má tři význačné, navzájem kolmé směry: podélný $L$ (podél vláken), radiální $R$ (kolmo na letokruhy) a tečný $T$ (tečně k letokruhům). Materiál s takovými třemi rovinami symetrie se nazývá *ortotropní*. Zvolíme-li osy souřadnic v těchto směrech, má matice poddajnosti tvar

$$S=\begin{pmatrix}
\frac1{E_L}&-\frac{\nu_{LR}}{E_L}&-\frac{\nu_{LT}}{E_L}&0&0&0\\[2pt]
-\frac{\nu_{LR}}{E_L}&\frac1{E_R}&-\frac{\nu_{RT}}{E_R}&0&0&0\\[2pt]
-\frac{\nu_{LT}}{E_L}&-\frac{\nu_{RT}}{E_R}&\frac1{E_T}&0&0&0\\[2pt]
0&0&0&\frac1{G_{RT}}&0&0\\[2pt]
0&0&0&0&\frac1{G_{LT}}&0\\[2pt]
0&0&0&0&0&\frac1{G_{LR}}
\end{pmatrix}$$ (mk10)

s devíti nezávislými konstantami: třemi moduly pružnosti, třemi moduly pružnosti ve smyku a třemi Poissonovými čísly. Číslo $\nu_{LR}$ udává, jak se materiál zúží v radiálním směru při tahu v podélném směru. Nuly v matici znamenají, že normálová napětí nezpůsobují zkosy a smyková napětí nezpůsobují prodloužení. Obecné odvození tohoto tvaru je v rozšiřujícím textu k přednášce o [inverzní matici](../inverzni_matice/index.md).

| Konstanta | $E_L$ | $E_R$ | $E_T$ | $G_{LR}$ | $G_{LT}$ | $G_{RT}$ | $\nu_{LR}$ | $\nu_{LT}$ | $\nu_{RT}$ |
|---|---|---|---|---|---|---|---|---|---|
| smrk | $10\,\mathrm{GPa}$ | $0{,}8\,\mathrm{GPa}$ | $0{,}45\,\mathrm{GPa}$ | $0{,}6\,\mathrm{GPa}$ | $0{,}6\,\mathrm{GPa}$ | $0{,}03\,\mathrm{GPa}$ | $0{,}4$ | $0{,}45$ | $0{,}45$ |

Tabulka udává orientační hodnoty pro smrk (podle Wood Handbook, USDA Forest Products Laboratory). Skutečné hodnoty se liší podle hustoty, vlhkosti a dalších faktorů. Z tabulky je vidět, jak silně je dřevo anizotropní. Podél vláken je přibližně dvanáctkrát tužší než radiálně a dvacetkrát tužší než tečně. Pro naše účely je důležitý poměr $\frac{E_L}{G_{LR}}\approx 16$. U izotropního materiálu je tento poměr menší než $3$. Dřevo je tedy ve smyku podél vláken velmi poddajné. Uvidíme, že se to projeví u krátkých nosníků.

### Rovinná napjatost

U tenkých stěn zatížených v jejich rovině je napětí kolmé ke stěně zanedbatelné, $\sigma_z=\tau_{xz}=\tau_{yz}=0$. Této situaci se říká *rovinná napjatost*. Z matice $S$ stačí ponechat řádky a sloupce příslušné ke složkám $\varepsilon_x,\varepsilon_y,\gamma_{xy}$ a $\sigma_x,\sigma_y,\tau_{xy}$. Pro dřevo s vlákny ve směru osy $x$ a radiálním směrem ve směru osy $y$ je

$$S=\begin{pmatrix}\frac1{E_L}&-\frac{\nu_{LR}}{E_L}&0\\[2pt]-\frac{\nu_{LR}}{E_L}&\frac1{E_R}&0\\[2pt]0&0&\frac1{G_{LR}}\end{pmatrix},\qquad D=S^{-1}=\begin{pmatrix}10{,}13&0{,}32&0\\0{,}32&0{,}81&0\\0&0&0{,}6\end{pmatrix}\,\mathrm{GPa}.$$

Pro izotropní materiál vyjde inverzí

$$D=\frac E{1-\nu^2}\begin{pmatrix}1&\nu&0\\\nu&1&0\\0&0&\frac{1-\nu}2\end{pmatrix}.$$

To je matice, kterou jsme použili ve výpočtu stěny v případové studii o [metodě konečných prvků](../mkp/index.md).

### Skloněná vlákna

V reálném řezivu vlákna nevedou přesně podél osy trámu. Mohou být skloněná kvůli točitosti kmene, kvůli způsobu pořezu nebo v okolí suku. Svírají-li vlákna s osou $x$ úhel $\alpha$, musíme Hookův zákon, který známe v osách $L$, $R$, přepočítat do os $x$, $y$. Vektor deformace v osách materiálu dostaneme z vektoru deformace v osách $x$, $y$ násobením maticí $T$, $\vec\varepsilon_{LR}=T\vec\varepsilon_{xy}$, a matice tuhosti v osách $x$, $y$ je

$$D_{xy}=T^T D_{LR}\,T.$$ (mk11)

````{prf:algorithm} Odvození transformace matice tuhosti
:class: dropdown

```{rubric} Odvození transformace matice tuhosti
:heading-level: 3
```

Složky tenzoru deformace v osách pootočených o úhel $\alpha$ dostaneme transformací $R\,\varepsilon\,R^T$ z přednášky o inverzní matici. Pro $c=\cos\alpha$, $s=\sin\alpha$ a se zkosem místo $\varepsilon_{xy}$ dostaneme

$$\begin{pmatrix}\varepsilon_L\\\varepsilon_R\\\gamma_{LR}\end{pmatrix}=\underbrace{\begin{pmatrix}c^2&s^2&cs\\s^2&c^2&-cs\\-2cs&2cs&c^2-s^2\end{pmatrix}}_{T}\begin{pmatrix}\varepsilon_x\\\varepsilon_y\\\gamma_{xy}\end{pmatrix}.$$

Práce vykonaná na jednotku objemu při deformaci, $\frac12\vec\sigma^T\vec\varepsilon$, nezávisí na volbě souřadnic. Z rovnosti $\vec\sigma_{xy}^T\vec\varepsilon_{xy}=\vec\sigma_{LR}^T\vec\varepsilon_{LR}=\vec\sigma_{LR}^T T\vec\varepsilon_{xy}$ pro všechna $\vec\varepsilon_{xy}$ plyne $\vec\sigma_{xy}=T^T\vec\sigma_{LR}$. Proto

$$\vec\sigma_{xy}=T^T\vec\sigma_{LR}=T^TD_{LR}\vec\varepsilon_{LR}=T^TD_{LR}T\,\vec\varepsilon_{xy}.$$

Modul pružnosti ve směru osy $x$ je převrácená hodnota prvku $S_{11}$ matice $D_{xy}^{-1}$. Vyjde
$$\frac1{E_x}=\frac{\cos^4\alpha}{E_L}+\frac{\sin^4\alpha}{E_R}+\cos^2\alpha\sin^2\alpha\left(\frac1{G_{LR}}-\frac{2\nu_{LR}}{E_L}\right).$$
````

Pro sklon vláken $30^\circ$ vychází

$$D_{xy}=\begin{pmatrix}6{,}32&1{,}80&2{,}87\\1{,}80&1{,}66&1{,}16\\2{,}87&1{,}16&2{,}08\end{pmatrix}\,\mathrm{GPa}.$$

Matice již nemá nuly. Protažení ve směru osy $x$ tedy vyvolá i smykové napětí, materiál se při tahu zároveň zkosí. Modul pružnosti ve směru osy $x$ (převrácená hodnota prvku $S_{11}$) klesne z $10\,\mathrm{GPa}$ na $2{,}3\,\mathrm{GPa}$. Prostřední člen ve vzorci pro $E_x$ obsahuje malý modul pružnosti ve smyku $G_{LR}$, a proto i malý sklon vláken tuhost znatelně sníží. Při sklonu vláken $1:10$ (úhel $5{,}7^\circ$) je $E_x=8{,}8\,\mathrm{GPa}$, tedy o $12\,\%$ méně. Proto normy pro třídění řeziva podle pevnosti omezují přípustnou odchylku vláken.

````{prf:algorithm} Rovnice pro posunutí (Navierovy rovnice)
:class: dropdown

```{rubric} Rovnice pro posunutí (Navierovy rovnice)
:heading-level: 3
```

Dosadíme-li geometrické vztahy do Hookova zákona a výsledek do rovnic rovnováhy, zbudou tři rovnice pro tři neznámé složky posunutí. Pro izotropní materiál mají tvar

$$G\,\Delta\vec u+(\lambda+G)\,\nabla(\operatorname{div}\vec u)+\vec f=\vec 0,\qquad \lambda=\frac{E\nu}{(1+\nu)(1-2\nu)},$$

kde $\Delta$ je Laplaceův operátor aplikovaný na každou složku posunutí. Jedná se o soustavu tří parciálních diferenciálních rovnic druhého řádu. Pro jednorozměrný prut přejdou na rovnici {eq}`mk4`. Analyticky je umíme řešit jen pro jednoduché tvary těles a jednoduchá zatížení. Pro anizotropní materiál jsou rovnice ještě složitější, protože obsahují všechny prvky matice $D$.
````

## Základy metody konečných prvků

V případové studii o [metodě konečných prvků](../mkp/index.md) jsme si ukázali, jak Galerkinova metoda převede diferenciální rovnici na soustavu lineárních rovnic. Nyní stejný postup použijeme pro rovnice pružnosti. Zopakujeme jen hlavní kroky, podrobnosti jsou v případové studii.

### Princip virtuálních prací

Začneme jednorozměrným prutem. Rovnici {eq}`mk4` vynásobíme *testovací funkcí* $w(x)$, která je nulová v místech s předepsaným posunutím, a integrujeme po délce prutu. Integrací per partes (pomocí vzorce pro derivaci součinu, jako v případové studii) se zbavíme druhé derivace a dostaneme

$$\int_0^L EA\,u'(x)\,w'(x)\,\mathrm dx=\int_0^L f(x)\,w(x)\,\mathrm dx+F\,w(L),$$

kde $F$ je síla působící na konci prutu. Pro trojrozměrné těleso je postup stejný, jen integrál po délce se změní v integrál přes objem tělesa a místo per partes se použije Gaussova věta o divergenci. Vyjde

$$\iiint_\Omega\vec\varepsilon(\vec w)^T D\,\vec\varepsilon(\vec u)\,\mathrm dV=\iiint_\Omega\vec f\cdot\vec w\,\mathrm dV+\iint_{\Gamma}\vec t\cdot\vec w\,\mathrm dS,$$ (mk12)

kde $\vec w$ je libovolné posunutí, které je nulové na podporách, a $\Gamma$ je zatížená část povrchu. Rovnost {eq}`mk12` má názornou fyzikální interpretaci. Představíme-li si $\vec w$ jako malé myšlené (virtuální) posunutí, je na pravé straně práce vnějších sil a na levé straně práce vnitřních sil (napětí $D\vec\varepsilon(\vec u)$ na deformaci $\vec\varepsilon(\vec w)$). Rovnost se proto nazývá *princip virtuálních prací*. Těleso je v rovnováze právě tehdy, když se při libovolném virtuálním posunutí obě práce rovnají.

Výhoda tohoto tvaru je stejná jako v případové studii. Vystupují v něm jen první derivace posunutí, a proto můžeme posunutí aproximovat po částech lineárními funkcemi.

### Diskretizace

Těleso (ve 2D stěnu) rozdělíme na trojúhelníky. Každá složka posunutí bude spojitá funkce, lineární na každém trojúhelníku, a zapíšeme ji jako součet stříšek vynásobených hodnotami v uzlech, $u_h=\sum_i u_i\varphi_i$, $v_h=\sum_i v_i\varphi_i$. Neznámými jsou posunutí $u_i$, $v_i$ ve všech uzlech, ve 2D jsou to dvě čísla na uzel, ve 3D tři.

Na jednom trojúhelníku s vrcholy $1,2,3$ je posunutí lineární a jeho parciální derivace jsou konstantní. Deformace je tedy na trojúhelníku konstantní a lze ji zapsat jako součin matice s vektorem posunutí vrcholů,

$$\vec\varepsilon=\begin{pmatrix}\varepsilon_x\\\varepsilon_y\\\gamma_{xy}\end{pmatrix}=\begin{pmatrix}b_1&0&b_2&0&b_3&0\\0&c_1&0&c_2&0&c_3\\c_1&b_1&c_2&b_2&c_3&b_3\end{pmatrix}\begin{pmatrix}u_1\\v_1\\u_2\\v_2\\u_3\\v_3\end{pmatrix}=B\,\vec u_e,$$

kde $b_i=\frac{\partial\varphi_i}{\partial x}$ a $c_i=\frac{\partial\varphi_i}{\partial y}$ jsou konstantní derivace stříšek. Matice $B$ je diskrétní podobou geometrických vztahů {eq}`mk5`. Dosazením do {eq}`mk12` dostane trojúhelník s obsahem $A_e$ a tloušťkou $t$ příspěvek k matici soustavy

$$K_e=t\,A_e\,B^TDB.$$ (mk13)

Je to matice typu $6\times6$. V 1D by stejný vzorec dal matici prvku $\frac{EA}h\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ z případové studie.

Další postup je přesně stejný jako u nosníku v případové studii.

1. **Sestavení.** Matice prvků se přičtou na řádky a sloupce odpovídající neznámým v jejich vrcholech. Vznikne řídká symetrická *matice tuhosti* $K$. Do vektoru $\vec f$ se zapíší síly působící v uzlech.
2. **Okrajové podmínky.** Z matice a vektoru pravých stran se vyškrtnou řádky a sloupce neznámých s předepsaným nulovým posunutím. Bez tohoto kroku by matice byla singulární, protože posunutí a otočení tělesa jako celku nevyvolá žádnou deformaci.
3. **Řešení soustavy** $K\vec u=\vec f$ dá posunutí všech uzlů.
4. **Dopočet napětí.** Pro každý trojúhelník spočítáme deformaci $\vec\varepsilon=B\vec u_e$ a napětí $\vec\sigma=DB\vec u_e$. Napětí jsou na trojúhelnících konstantní, a proto se zobrazují obarvením trojúhelníků.

Materiál vystupuje jen v matici $D$ ve vzorci {eq}`mk13`. Změnit izotropní materiál na ortotropní nebo pootočit vlákna znamená jen dosadit jinou matici $D$, postup se nezmění. To je jeden z důvodů, proč je metoda konečných prvků tak univerzální.

````{prf:algorithm} Jádro výpočtu v Pythonu
:class: dropdown

```{rubric} Jádro výpočtu v Pythonu
:heading-level: 3
```

```python
def B_matice(p):                  # p = souřadnice tří vrcholů trojúhelníku
    (x1, y1), (x2, y2), (x3, y3) = p
    A2 = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)   # dvojnásobek obsahu
    b = np.array([y2 - y3, y3 - y1, y1 - y2]) / A2       # derivace stříšek podle x
    c = np.array([x3 - x2, x1 - x3, x2 - x1]) / A2       # derivace stříšek podle y
    B = np.zeros((3, 6))
    B[0, 0::2], B[1, 1::2] = b, c
    B[2, 0::2], B[2, 1::2] = c, b
    return B, A2 / 2

K = np.zeros((2 * len(uzly), 2 * len(uzly)))
for t in trojuhelniky:                                   # sestavení
    B, A = B_matice(uzly[t])
    idx = np.ravel(np.column_stack([2 * t, 2 * t + 1]))  # neznámé u, v ve vrcholech
    K[np.ix_(idx, idx)] += tloustka * A * B.T @ D @ B
u[volne] = np.linalg.solve(K[np.ix_(volne, volne)], f[volne])
```
````

## Ukázka: deformace dřevěného nosníku

Spočítáme průhyb smrkového trámu průřezu $10\times20\,\mathrm{cm}$, který je prostě podepřen na obou koncích a uprostřed rozpětí zatížen silou $F=5\,\mathrm{kN}$. Trám budeme modelovat jako stěnu v rovině $xy$ s rovinnou napjatostí, osa $x$ vede podél trámu. Stěnu rozdělíme na čtverce o straně $1$ až $2\,\mathrm{cm}$ a každý čtverec na dva trojúhelníky. Úloha má podle rozpětí přibližně $4\,200$ až $4\,400$ neznámých. Porovnáme tři materiály:

1. izotropní materiál s $E=10\,\mathrm{GPa}$ a $\nu=0{,}3$, tedy $G=3{,}8\,\mathrm{GPa}$,
2. smrk s vlákny podél osy trámu (matice $D$ z odstavce o rovinné napjatosti),
3. smrk s vlákny skloněnými o $30^\circ$ (matice $D_{xy}$ z odstavce o skloněných vláknech).

Výsledky porovnáme s teorií nosníků. *Bernoulliho teorie* (rovnice z případové studie) předpokládá, že průřezy zůstávají kolmé na osu, a zanedbává tedy smykovou deformaci. Dává průhyb uprostřed $w=\frac{FL^3}{48EI}$. *Timošenkova teorie* přidává člen vyjadřující zkosení průřezů,

$$w=\frac{FL^3}{48EI}+\frac{FL}{4\kappa GA},\qquad \kappa=\frac56.$$

První člen roste se třetí mocninou rozpětí, druhý jen s první mocninou. U dlouhých nosníků proto smyk nehraje roli, u krátkých ano, a to tím více, čím menší je $G$.

```{figure} obr_nosnik.png
Krátký nosník (rozpětí $1\,\mathrm m$) pro tři materiály. Deformovaná síť je obarvena podle napětí $\sigma_x$ ve směru osy, šedě je nedeformovaný tvar. Pro všechny tři materiály je použito stejné zvětšení deformace. Pro přehlednost je zobrazena hrubší síť $50\times 10$ čtverců než ve výpočtech pro tabulku, průhyby se proto mírně liší.
```

| Rozpětí | Materiál | MKP | Bernoulli | Timošenko |
|---|---|---|---|---|
| $4\,\mathrm m$ | izotropní | 9,74 mm | 10,00 mm | 10,08 mm |
| $4\,\mathrm m$ | smrk, vlákna podél osy | 10,27 mm | 10,00 mm | 10,50 mm |
| $4\,\mathrm m$ | smrk, vlákna skloněná o $30^\circ$ | 42,45 mm | – | – |
| $1\,\mathrm m$ | izotropní | 0,173 mm | 0,156 mm | 0,176 mm |
| $1\,\mathrm m$ | smrk, vlákna podél osy | 0,277 mm | 0,156 mm | 0,281 mm |
| $1\,\mathrm m$ | smrk, vlákna skloněná o $30^\circ$ | 0,745 mm | – | – |

Co z výpočtu vyčteme:

* **Napětí.** Ve všech případech jsou horní vlákna tlačena a dolní tažena, uprostřed výšky je napětí $\sigma_x$ nulové (neutrální osa). Největší napětí je uprostřed rozpětí pod silou. Největší napětí je asi $2\,\mathrm{MPa}$ u krátkého a $7{,}5\,\mathrm{MPa}$ u dlouhého nosníku, tedy hluboko pod pevností smrku v ohybu (řádově $70\,\mathrm{MPa}$). Podle teorie nosníků je největší napětí $\frac{FL}4\big/\frac{bh^2}6$. U krátkého nosníku vychází MKP o něco vyšší, protože v blízkosti síly se namáhání nedá popsat jednoduchou teorií nosníků.
* **Dlouhý nosník.** Výsledky MKP souhlasí s teorií nosníků. Smyk přidává k průhybu izotropního nosníku jen $1\,\%$ a u smrku $5\,\%$. Pro dlouhé nosníky tedy stačí jednoduchá Bernoulliho teorie s modulem pružnosti $E_L$ a ostatní materiálové konstanty dřeva nehrají roli.
* **Krátký nosník.** U izotropního materiálu zvětší smyk průhyb o $12\,\%$, u smrku o $80\,\%$. Bernoulliho teorie by průhyb krátkého dřevěného nosníku výrazně podcenila. To je přímý důsledek malého modulu pružnosti ve smyku $G_{LR}$. Výsledky MKP jsou o $1{,}5$ až $3{,}5\,\%$ menší než podle Timošenkovy teorie. To je zčásti chyba sítě (lineární trojúhelníky jsou v ohybu tužší než skutečnost, jak jsme viděli v případové studii) a zčásti zjednodušení samotné Timošenkovy teorie.
* **Skloněná vlákna.** Při sklonu vláken $30^\circ$ je nosník více než čtyřikrát poddajnější. To odpovídá poklesu modulu pružnosti $E_x$ z $10$ na $2{,}3\,\mathrm{GPa}$. Na obrázku je také vidět, že deformace už není symetrická. Kvůli nenulovým prvkům mimo diagonálu matice $D_{xy}$ se nosník při ohybu zároveň zkosí. Na tento případ už jednoduchá teorie nosníků nestačí, metoda konečných prvků jej však zvládne bez jakékoliv změny postupu.

```{figure} obr_pruhyby.png
Vlevo průhyb uprostřed rozpětí vztažený k průhybu podle Bernoulliho teorie. Vpravo průhyb krátkého nosníku v závislosti na sklonu vláken (výpočet na hrubší síti $50\times10$ čtverců). Pro vlákna kolmá na osu nosníku je průhyb sedmkrát větší než pro vlákna podél osy.
```

Ve skutečném trámu jsou vlákna skloněná jen místy, například v okolí suku, a sklon se mění od místa k místu. V metodě konečných prvků to není problém. Každý trojúhelník může mít vlastní matici $D$ podle místního sklonu vláken. Podobně je možné modelovat lepené lamelové nosníky, ve kterých se střídají lamely s různými vlastnostmi, nebo překližku, kde jsou vlákna sousedních vrstev na sebe kolmá.

Ve 3D se těleso rozdělí na čtyřstěny, v každém uzlu jsou tři neznámé posuny, matice $B$ je typu $6\times12$ a matice $D$ je ortotropní matice $6\times 6$ s devíti konstantami. Jinak se postup nemění. Výsledek takového výpočtu ukazuje následující obrázek. Pro dřevo se navíc často uvažuje nelineární chování materiálu při velkém zatížení. Výpočet se pak provádí postupně po malých přírůstcích zatížení a v každém kroku se řeší soustava lineárních rovnic, jak bylo zmíněno v přednášce Derivace III.

```{figure} ../derivace_III/nosnik_3bodovy.png
Trojrozměrný model tříbodového ohybu nosníku. Barevně je napětí ve směru osy nosníku.
```

## Shrnutí, hlavní myšlenky

\iffalse

<div class='obtekat'>

```{figure} ../message.jpg
A jaká je hlavní message? Zdroj: pixabay.com
```

</div>

\fi

* Deformace je derivace posunutí podle polohy, $\varepsilon=u'$. Namáhání materiálu nezpůsobuje posunutí samotné, ale jeho nerovnoměrnost.
* Napětí je vnitřní síla vztažená na plochu. Hookův zákon $\sigma=E\varepsilon$ je konstitutivní zákon, který dává do souvislosti napětí a deformaci.
* Rovnováha sil na malém úseku prutu vede na rovnici $-(EAu')'=f$, která má stejný tvar jako rovnice stacionárního vedení tepla. Napětí hraje roli toku.
* Ve 2D a 3D je deformace popsána tenzorem malých deformací, symetrickou částí Jacobiho matice posunutí. Antisymetrická část popisuje otočení, které materiál nenamáhá.
* Napětí je popsáno symetrickým tenzorem napětí. Vektor napětí na řezu s normálou $\vec n$ je $\sigma\vec n$. Hlavní napětí jsou vlastní čísla tenzoru napětí.
* Rovnice statické rovnováhy $\operatorname{div}\sigma+\vec f=\vec 0$ jsou obdobou rovnice kontinuity. Spolu s geometrickými vztahy a Hookovým zákonem tvoří 15 rovnic pro 15 neznámých funkcí.
* Hookův zákon pro anizotropní materiál je násobení symetrickou maticí $6\times 6$ s 21 konstantami. Dřevo je ortotropní a stačí mu 9 konstant v osách $L$, $R$, $T$. Je velmi poddajné ve smyku podél vláken a jeho tuhost výrazně klesá při sklonu vláken.
* Metoda konečných prvků vychází z principu virtuálních prací. Matice prvku je $tA\,B^TDB$, materiál vstupuje jen v matici $D$, a proto lze stejným programem počítat izotropní i anizotropní materiál.
* U krátkých dřevěných nosníků je smyková deformace významná a jednoduchá teorie nosníků průhyb podceňuje.

## Přehled symbolů

| Symbol | Význam | Poznámka |
|---|---|---|
| $u$, $\vec u=(u,v,w)$ | posunutí | v 1D jen $u$ |
| $\varepsilon$, $\varepsilon_x$ | deformace, poměrné prodloužení | bezrozměrná |
| $\gamma_{xy}$ | zkos | $\varepsilon_{xy}=\frac12\gamma_{xy}$ |
| $\nabla\vec u$ | Jacobiho matice posunutí | |
| $N$ | normálová síla v prutu | |
| $A$ | plocha průřezu | u trojúhelníku $A_e$ jeho obsah |
| $\sigma$, $\sigma_x$ | napětí, normálové napětí | v Pa, tah kladný |
| $\tau_{xy}$ | smykové napětí | |
| $\vec t$ | vektor napětí na řezu, zatížení povrchu | $\vec t=\sigma\vec n$ |
| $\vec f$, $f$ | objemová síla, v 1D síla na jednotku délky | |
| $E$, $G$, $\nu$ | modul pružnosti, modul pružnosti ve smyku, Poissonovo číslo | |
| $L$, $R$, $T$ | podélný, radiální a tečný směr ve dřevě | |
| $S$, $D$ | matice poddajnosti a tuhosti materiálu | $D=S^{-1}$ |
| $T$ | matice transformace deformací při pootočení os | |
| $B$ | matice derivací stříšek na trojúhelníku | $\vec\varepsilon=B\vec u_e$ |
| $K$, $\vec f$ | matice tuhosti konstrukce a vektor zatížení | soustava $K\vec u=\vec f$ |
| $I$ | moment setrvačnosti průřezu | $I=\frac{bh^3}{12}$ |
| $\kappa$ | smykový korekční součinitel | pro obdélník $\frac56$ |

**Upozornění** Velká část dokumentu byla vygenerována pomocí LLM Claude Opus 5.5. Za správnost odpovídá autor.
