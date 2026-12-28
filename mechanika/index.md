# Napětí a deformace

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Simulace vykreslila barevnou mapu napětí ve výrobku. Co ty barvy znamenají a jak z nich poznáme, kde se výrobek poruší?

Po této přednášce budete umět

* spočítat napětí a prodloužení taženého prutu,
* z posunutí určit poměrná prodloužení a zkos,
* najít hlavní deformace a hlavní napětí jako vlastní čísla matice,
* vysvětlit, proč dřevo praská podél vláken,
* spočítat největší napětí v ohýbané polici a posoudit, zda vydrží.
```

Dřevěná police, noha stolu nebo lepený spoj se pod zatížením deformují a uvnitř materiálu vznikají síly, které ho mohou porušit. Abychom mohli posoudit, zda konstrukce vydrží a kolik se prohne, potřebujeme tyto deformace a vnitřní síly popsat čísly a dát je do souvislosti s vnějším zatížením.

Uvidíme, že deformace je derivace posunutí podle polohy, vztah mezi deformací a vnitřními silami je konstitutivní zákon (Hookův zákon) a rovnováha sil vede na rovnici se stejnou strukturou, jakou má rovnice kontinuity z přednášky o vektorových polích. V rovině a v prostoru se z čísel stanou matice, tedy tenzory deformace a napětí, a u anizotropního materiálu, jako je dřevo, zprostředkuje vztah mezi nimi matice tuhosti. Získané rovnice umíme řešit jen pro jednoduché tvary těles. Pro ostatní se používá metoda konečných prvků, ke které se dostaneme v poslední přednášce. U dřeva přitom záleží nejen na rozměrech dílce, ale i na tom, jak v něm vedou vlákna.

Mechanika kontinua popisuje těleso jako spojité prostředí. Neřešíme jednotlivá vlákna, buňky nebo molekuly, ale veličiny, které jsou funkcemi polohy, například posunutí, deformaci a napětí. To je stejný přístup, jaký jsme použili u transportních dějů, kde jsme vlhkost nebo teplotu také popisovali spojitou funkcí polohy a času. Řadu obrázků a čísel v této přednášce vytvořil skript {download}`simulace.py <simulace.py>`, který používá jen knihovny `numpy` a `matplotlib`.

## Tah a tlak prutu

### Deformace

Prut leží na ose $x$ a namáháme ho ve směru této osy. Bod, který byl před zatížením v místě $x$, se posune do místa $x+u(x)$. Funkci $u(x)$ nazýváme *posunutí*.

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

Deformace je bezrozměrná veličina, protože dělíme délku délkou. Kladná deformace znamená prodloužení (tah), záporná zkrácení (tlak). Hodnoty u dřeva a kovů jsou malé, řádově $10^{-4}$ až $10^{-3}$. Často se proto udávají v procentech nebo v promile. S touto veličinou jsme se setkali už v první přednášce, viz {ref}`derivace-strain`.

Všimněte si, že posunutí samo o sobě o namáhání nic neříká. Posuneme-li celý prut o stejnou vzdálenost, je $u$ konstantní, deformace je nulová a materiál není namáhán. Namáhání způsobuje až *nerovnoměrnost* posunutí, a tu měří derivace. Je to stejná situace jako u vedení tepla, kde tok tepla nezpůsobuje teplota, ale její nerovnoměrnost, tedy gradient. Další důvody, proč je deformace pro popis namáhání vhodnější než posunutí, jsme uvedli v části {ref}`derivace-strain`. Tam jsou i výsledky výpočtu v programu ANSYS pro {ref}`prut v tahu <fig-posun-prut>` a pro {ref}`zkušební tyč se zúženou částí <fig-posun-kost>`. Ukazují, že posunutí se po délce prutu sčítá, kdežto deformace popisuje namáhání materiálu v daném místě.

### Napětí a Hookův zákon

Vnitřní síla, kterou na sebe působí části prutu na obou stranách myšleného řezu, se nazývá *normálová síla* $N$. Vztažením na plochu průřezu $A$ dostaneme *napětí*

$$\sigma=\frac NA.$$

Jednotkou napětí je pascal, stejně jako u tlaku. V technické praxi se používají megapascaly, $1\,\mathrm{MPa}=1\,\mathrm{N/mm^2}$. Kladné napětí je tah, záporné tlak. Napětí je pro posouzení únosnosti podstatnější než síla, protože materiál se poruší při překročení určitého napětí, nikoliv určité síly. Silnější trám unese větší sílu, ale stejné napětí.

V přednášce o lineární aproximaci jsme viděli, že závislost odezvy materiálu na podnětu je možné v okolí nuly aproximovat přímou úměrností. Pro namáhání v tahu a tlaku je to *Hookův zákon*

$$\sigma=E\,\varepsilon.$$ (mk2)

Konstanta $E$ se nazývá *modul pružnosti* (Youngův modul). Protože je deformace bezrozměrná, má $E$ jednotku napětí. Pro smrk ve směru vláken je $E\approx 10\,\mathrm{GPa}$, pro ocel $210\,\mathrm{GPa}$. Hookův zákon je typickým *konstitutivním zákonem*. Dává do souvislosti podnět (napětí) a odezvu materiálu (deformaci) a konstanta úměrnosti je materiálová charakteristika.

(pr-mechanika-tazeny-prut)=
**Příklad (tažený prut).** Dřevěný prut průřezu $20\times20\,\mathrm{mm}$ a délky $400\,\mathrm{mm}$ má modul pružnosti $E=12\,000\,\mathrm{MPa}$. Táhneme ho silou $1\,\mathrm{kN}$. Jaké je v něm napětí a o kolik se prodlouží?

**Řešení.** Napětí je síla dělená plochou,
$$\sigma=\frac NA=\frac{1000}{20\cdot 20}=2{,}5\,\mathrm{MPa}.$$
Z Hookova zákona určíme deformaci a z ní prodloužení,
$$\varepsilon=\frac\sigma E=\frac{2{,}5}{12\,000}\approx 2{,}1\cdot10^{-4},\qquad \Delta L=\varepsilon L\approx 2{,}1\cdot 10^{-4}\cdot 400\approx 0{,}08\,\mathrm{mm}.$$
Prodloužení není okem patrné a napětí je daleko pod pevností dřeva v tahu podél vláken, která je řádově desítky megapascalů.

```{admonition} Otázka
:class: tip
Prut nahradíme dvakrát delším ze stejného materiálu a se stejným průřezem. Jak se změní napětí, deformace a prodloužení?
```

```{admonition} Odpověď
:class: dropdown
Napětí a deformace zůstanou stejné, protože nezávisí na délce. Prodloužení bude dvojnásobné. Proto se pevnost posuzuje podle napětí, ne podle posunutí.
```

(pr-mechanika-smrkovy-sloupek)=
````{prf:algorithm} Příklad: smrkový sloupek
:class: dropdown

**Příklad.** Smrkový sloupek průřezu $10\times 10\,\mathrm{cm}$ a výšky $3\,\mathrm m$ je zatížen tlakovou silou $20\,\mathrm{kN}$. Napětí je $\sigma=-\frac{20\,000\,\mathrm N}{0{,}01\,\mathrm{m^2}}=-2\,\mathrm{MPa}$, deformace $\varepsilon=\frac\sigma E=-2\cdot10^{-4}$ a sloupek se zkrátí o $2\cdot 10^{-4}\cdot 3\,\mathrm m=0{,}6\,\mathrm{mm}$. Pevnost smrku v tlaku podél vláken je přibližně $40\,\mathrm{MPa}$, sloupek je tedy daleko od porušení.

````

````{prf:algorithm} Rovnováha sil v prutu
:class: dropdown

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

````

(pr-mechanika-kmen-stromu-pod-vlastni-tihou)=
````{prf:algorithm} Příklad: kmen stromu pod vlastní tíhou
:class: dropdown

Kmen stromu výšky $L=30\,\mathrm m$ budeme pro jednoduchost modelovat jako svislý válec s konstantním průřezem $A$ a hustotou čerstvého dřeva $\rho=800\,\mathrm{kg/m^3}$. Osu $x$ orientujeme svisle nahoru, u země je $x=0$. Tíha působí dolů, tedy $f=-\rho g A$. Kmen je u země uchycen, $u(0)=0$, a horní konec je volný, $N(L)=0$ (tíhu koruny zanedbáme).

Integrací rovnice {eq}`mk3` dostaneme $N(x)=\rho gA x+C$ a z podmínky $N(L)=0$ plyne $C=-\rho gAL$. Proto

$$N(x)=-\rho g A\,(L-x),\qquad \sigma(x)=-\rho g\,(L-x),\qquad \varepsilon(x)=-\frac{\rho g}{E}\,(L-x).$$

Normálová síla v místě $x$ je tedy rovna tíze části kmene nad tímto místem, jak bychom čekali. Další integrací a s podmínkou $u(0)=0$ vychází

$$u(x)=-\frac{\rho g}E\left(Lx-\frac{x^2}2\right).$$

Plocha průřezu $A$ se ve výsledku vykrátila. Napětí u země je $\rho g L\approx 0{,}24\,\mathrm{MPa}$, deformace $2{,}4\cdot 10^{-5}$ a vrchol kmene klesne o $\frac{\rho g L^2}{2E}\approx0{,}35\,\mathrm{mm}$. Stromy se tedy pod vlastní tíhou nelámou. Nebezpečný je pro ně ohyb způsobený silným větrem, který vyvolá napětí o dva řády vyšší.

\iffalse

```{figure} obr_prut.png
Posunutí, deformace a napětí kmene stromu pod vlastní tíhou. Deformace je směrnice tečny ke grafu posunutí. Nahoře je graf posunutí svislý a deformace nulová, u země je graf posunutí nejvíce skloněný a deformace největší.
```

\fi

````

````{prf:algorithm} Analogie tahu prutu s vedením tepla
:class: dropdown

Rovnice {eq}`mk4` má stejný tvar jako rovnice stacionárního vedení tepla v tyči, $-\bigl(\lambda T'\bigr)'=\sigma_{\text{zdroje}}$, kterou se zabývá kapitola o numerických metodách a případová studie o [metodě konečných prvků](../mkp/index.md). Obě úlohy se proto řeší stejnými postupy.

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

````

## Deformace v rovině

### Protažení, zkos a otočení

https://youtu.be/5AMXMQyx3jw

V rovině se bod $(x,y)$ posune o vektor $\vec u=(u,v)$, kde $u(x,y)$ je posunutí ve směru osy $x$ a $v(x,y)$ ve směru osy $y$. Použijeme-li na každou složku lineární aproximaci pro dvě proměnné, dostáváme pro sousední bod $(x+\Delta x,y+\Delta y)$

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

Otočení materiál nenamáhá, a proto ho chceme z Jacobiho matice odstranit. Každou čtvercovou matici je možné zapsat jako součet symetrické a antisymetrické matice. Pro Jacobiho matici to znamená

$$\nabla\vec u=\underbrace{\frac12\left(\nabla\vec u+(\nabla\vec u)^T\right)}_{\varepsilon}+\underbrace{\frac12\left(\nabla\vec u-(\nabla\vec u)^T\right)}_{\text{otočení}}.$$

Antisymetrická část má na diagonále nuly a mimo diagonálu $\pm\frac12\left(\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\right)$, což je úhel otočení. Symetrická část je *tenzor malých deformací*

$$\varepsilon=\begin{pmatrix}\varepsilon_x&\frac12\gamma_{xy}\\[2pt]\frac12\gamma_{xy}&\varepsilon_y\end{pmatrix}=\begin{pmatrix}\frac{\partial u}{\partial x}&\frac12\left(\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x}\right)\\[2pt]\frac12\left(\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x}\right)&\frac{\partial v}{\partial y}\end{pmatrix}.$$ (mk5)

Na diagonále jsou poměrná prodloužení, mimo diagonálu poloviny zkosů. Z přednášek o vlastních směrech a o [anizotropii](../anizotropie/index.md) o takové matici víme dvě důležité věci. Při otočení souřadné soustavy se transformuje jako tenzor, tedy vzorcem $R^T\varepsilon\,R$. A protože je symetrický, existuje souřadná soustava, ve které je diagonální. Ve směrech vlastních vektorů (*hlavních směrech*) se materiál jen protahuje nebo zkracuje a nezkosí se. Na diagonále jsou pak *hlavní deformace*, tedy vlastní čísla.

Pozor na faktor $\frac12$. V technické literatuře a v programech se často pracuje se zkosem $\gamma_{xy}$, zatímco v tenzoru vystupuje $\varepsilon_{xy}=\frac12\gamma_{xy}$. Je potřeba vždy ověřit, o kterou veličinu jde.

Slovo *malých* v názvu připomíná, že jsme použili lineární aproximaci. Pro velká posunutí a velká otočení (ohnutý prut, kterým otáčíme o desítky stupňů) by tenzor {eq}`mk5` dával nesmyslné výsledky a používají se složitější míry deformace. Pro běžné stavební a nábytkové konstrukce je však lineární teorie zcela postačující.

**Příklad.** Posunutí bodů tenké desky je $u=0{,}002x+0{,}003y$, $v=0{,}001x-0{,}001y$. Určete tenzor deformace, zkos a hlavní deformace.

**Řešení.** Jacobiho matice je sestavená z parciálních derivací,
$$\nabla\vec u=\begin{pmatrix}0{,}002&0{,}003\\0{,}001&-0{,}001\end{pmatrix}.$$
Prvky na diagonále zůstanou, prvky mimo diagonálu nahradíme jejich průměrem,
$$\varepsilon=\begin{pmatrix}0{,}002&0{,}002\\0{,}002&-0{,}001\end{pmatrix}.$$
Ve směru osy $x$ se tedy materiál prodlužuje o $0{,}2\,\%$, ve směru $y$ se o $0{,}1\,\%$ zkracuje a zkos je $\gamma_{xy}=0{,}003+0{,}001=0{,}004$.

Hlavní deformace jsou vlastní čísla. Pro přehlednost počítáme v tisícinách, tedy s maticí $\begin{pmatrix}2&2\\2&-1\end{pmatrix}$,
$$(2-\lambda)(-1-\lambda)-4=\lambda^2-\lambda-6=(\lambda-3)(\lambda+2)=0.$$
Hlavní deformace jsou $0{,}003$ a $-0{,}002$. Největší prodloužení, $0{,}3\,\%$, tedy není ve směru osy $x$, ale ve směru vlastního vektoru $(2,1)$. Kolmo na něj, ve směru $(-1,2)$, se materiál nejvíc zkracuje. V těchto dvou směrech nedochází ke zkosu.

````{prf:algorithm} Lineární aproximace rovinné transformace
:class: dropdown

Následující pasáže ukazují, jak s lineární aproximací souvisí popis deformace.

<div class='obtekat'>

\iffalse

```{figure} ../derivace_III/deformace.png
Působením síly se element materiálu může posunout, rotovat, deformovat. Tuto změnu potřebujeme zachytit. Zdroj: https://physics.stackexchange.com/questions/311716/geometric-derivation-of-the-infinitesimal-strain-tensor/311744
```

\fi

</div>

Rozšiřují lineární aproximaci na případ, kdy chceme
popsat transformaci roviny. Protože v tomto případě pracujeme se dvěma
souřadnicemi, je nutno uvažovat dvě funkce (pro každou souřadnici
jednu funkci) a každá funkce závisí na dvou proměnných (na obou
souřadnicích). Popis, který si představíme, využijeme při popisu
mechanického namáhání při odvození veličin, na nichž je založen obecný
Hookův zákon dávající do souvislosti deformaci materiálu a působení
vnější síly.

Lineární aproximaci funkce jedné proměnné můžeme zapsat ve tvaru
$$f(x+\Delta x)\approx f+\frac{\mathrm df}{\mathrm dx}\Delta x,$$
kde na pravé straně pro stručnost nevypisujeme závislost na
$x$. Podobně můžeme zapsat lineární aproximaci pro funkci dvou
proměnných $x_{1}$ a $x_{2}$ ve tvaru
$$
f(x_{1}+\Delta x_{1}, x_{2})\approx f +\frac{\partial f}{\partial x_{1}}\Delta x_{1},\qquad
f(x_{1}, x_{2}+\Delta x_{2})\approx f +\frac{\partial f}{\partial x_{2}}\Delta x_{2}.
$$

Uvažujme nyní mechanické namáhání, kdy se těleso posunuje, rotuje a
deformuje vlivem působení vnější síly a bod $(x_{1}, x_{2})$ se
posune o $(u_{1}(x_{1},x_{2}),u_{2}(x_{1},x_{2})).$
Pomocí lineárních
aproximací
$$
\begin{aligned}
  u_{1}(x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2})&\approx u_{1}+\frac{\partial u_{1}}{\partial x_{1}}\Delta x_{1}+\frac{\partial u_{1}}{\partial x_{2}}\Delta x_{2}\\
  u_{2}(x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2})&\approx u_{2}+\frac{\partial u_{2}}{\partial x_{1}}\Delta x_{1}+\frac{\partial u_{2}}{\partial x_{2}}\Delta x_{2}
  \end{aligned}
$$
dostáváme aproximace této transformace. Při
transformaci ve $3D$ je situace podobná, jenom jsou zde další členy
od třetích souřadnic. Aby se situace nestala nepřehlednou, je klasický
způsob zápisu neudržitelný. Nástrojem pro přehlednou formulaci lineární aproximace je maticový počet a maticové násobení. Díky lineární aproximaci pak dokážeme zformulovat souvislost mezi deformací a působením vnější síly.

Za výše uvedenou lineární aproximaci však platíme jistou daň. Lineární
zobrazení mimo jiné transformuje přímky na přímky, rovnoběžky na
rovnoběžky, střed úsečky na střed úsečky. Deformaci, která tyto
podmínky nesplňuje, tím pádem nemůžeme podchytit. Lineární aproximace
je přesná jenom pro relativně malé deformace. Proto se také výsledný
produkt, ke kterému se v průběhu semestru dopracujeme, nazývá tenzor
malých deformací.

````

````{prf:algorithm} Tenzor malých deformací: podrobné odvození
:class: dropdown

\iffalse 

<div class='obtekat'>

```{figure} ../matice/deformace.jpg
Metodami lineární algebry kombinovanými s diferenciálním počtem dokážeme ve zobrazení identifikovat tenzor malých deformací, složku související jenom se změnou tvaru. Odfiltrujeme tak posun či rotaci, které se změnou tvaru nesouvisí. Zdroj: pixabay.com
```

</div>

\fi

Zobrazení roviny do sebe, které může odpovídat deformaci tělesa působením síly, je možné popsat dvojicí funkcí $u_1(x_1,x_2)$, $u_2(x_1,x_2)$. Lineární aproximace těchto funkcí v okolí bodu $(x_1,x_2)$ dávají (viz předchozí volitelný obsah, kdy ještě vpravo pro stručnost vynecháváme argument $(x_1,x_2)$)
$$\begin{aligned}
  u_{1}(x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2})&\approx u_{1}+\frac{\partial u_{1}}{\partial x_{1}}\Delta x_{1}+\frac{\partial u_{1}}{\partial x_{2}}\Delta x_{2},\\
  u_{2}(x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2})&\approx u_{2}+\frac{\partial u_{2}}{\partial x_{1}}\Delta x_{1}+\frac{\partial u_{2}}{\partial x_{2}}\Delta x_{2},
  \end{aligned}
  $$ což je možné zapsat maticově jako
  $$ \begin{pmatrix}
    u_1 (x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2}) \\
        u_2 (x_{1}+\Delta x_{1}, x_{2}+\Delta x_{2}) 
      \end{pmatrix}
      \approx
      \begin{pmatrix}
        u_1\\u_2
      \end{pmatrix}+
      \begin{pmatrix}
        \frac{\partial u_{1}}{\partial x_{1}} & \frac{\partial u_{1}}{\partial x_{2}}\\
        \frac{\partial u_{2}}{\partial x_{1}} & \frac{\partial u_{2}}{\partial x_{2}}
      \end{pmatrix}
      \begin{pmatrix}
      \Delta x_1 \\ \Delta x_2   
      \end{pmatrix}.
      $$
      Člen $\begin{pmatrix} u_1\\u_2 \end{pmatrix}$ je posunutí, proto nás zajímá až druhý člen, obsahující deformaci. Pokud 
      matici $$D=      \begin{pmatrix}
        \frac{\partial u_{1}}{\partial x_{1}} & \frac{\partial u_{1}}{\partial x_{2}}\\
        \frac{\partial u_{2}}{\partial x_{1}} & \frac{\partial u_{2}}{\partial x_{2}}
      \end{pmatrix}
      $$
       rozdělíme stejným obratem jako v přednášce o vlastních směrech na součet symetrické a
antisymetrické matice, dostaneme
\dm$$D=  \overbrace{\begin{pmatrix}         \frac{\partial u_{1}}{\partial x_{1}} &  \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}+\frac{\partial u_{2}}{\partial x_{1}}\right)\\         \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}+\frac{\partial u_{2}}{\partial x_{1}}\right)& \frac{\partial u_{2}}{\partial x_{2}}       \end{pmatrix}     }^{D_{\text{sym}}}  +  \underbrace{ \begin{pmatrix}         0 &  \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}-\frac{\partial u_{2}}{\partial x_{1}}\right)\\        - \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}-\frac{\partial u_{2}}{\partial x_{1}}\right)&  0       \end{pmatrix}}_{D_{\text{asym}}}.$$
      Druhá část reprezentuje pootočení, což snadno nahlédneme, pokud
tuto informaci sečteme s identitou reprezentovanou jednotkovou maticí
na
$$ D_{\text{asym}}+I=\begin{pmatrix}
        1 & \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}-\frac{\partial u_{2}}{\partial x_{1}}\right)\\
       - \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}-\frac{\partial u_{2}}{\partial x_{1}}\right)& 1
      \end{pmatrix}
      $$
      abychom měli celou část zobrazení (ne jenom deformaci). Porovnáním s maticí malých rotací $$R_{\theta,0}=\begin{pmatrix}  1 & - \theta\\  \theta & 1\end{pmatrix}$$
odvozenou v přednášce o maticích získáme přímo pootočení. V teorii deformace nás zajímá spíše symetrická část, tj. matice
$$ D_{\text{sym}}=\begin{pmatrix}
        \frac{\partial u_{1}}{\partial x_{1}} & \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}+\frac{\partial u_{2}}{\partial x_{1}}\right)\\
        \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}+\frac{\partial u_{2}}{\partial x_{1}}\right)& \frac{\partial u_{2}}{\partial x_{2}}
      \end{pmatrix}
      $$
      popisující změnu tvaru a nazývaná [*tenzor malých deformací*](https://cs.wikipedia.org/wiki/Deformace#Tenzor_mal%C3%BDch_deformac%C3%AD). Ten se ještě někdy rozděluje na součet vhodného konstantního násobku jednotkové matice (souvisí se zvětšením nebo zmenšením, tj. se změnou objemu) a deviátor (souvisí se změnou tvaru bez započtení zvětšení či zmenšení).

Pro využití v dřevařských úlohách viz též A. Požgaj, Štruktúra a
vlastnosti dreva str 318 nebo P. Horáček, Fyzikální a mechanické
vlastnosti dřeva I, str. 40. Analogicky, ale pro rychlosti, je
definován tenzor rychlosti přetvoření (deformační rychlost) používaný
v hydrodynamice. Můžeme ji dostat jako derivaci tenzoru malých
deformací (při studiu deformací), nebo jako [symetrickou
část](https://en.wikipedia.org/wiki/Strain-rate_tensor#Symmetric_and_antisymmetric_parts)
matice vytvořené gradienty jednotlivých komponent rychlosti
proudění. Pro proudění vody viz J. Říha, Matematické modelování
hydrodynamických a disperzních jevů, kap. 3.3.

[Obrázky a online výpočty, Sage.](https://sagecell.sagemath.org/?z=eJxtkk-OmzAUxveRcgeLWcQMDgHadFGNK9FWqmaRTZsdQpEDnsQasJFx0sId5gSzygHmFORgffwRk1GCBMLm977ve8_cId9Fv1X9nLEUqS1PJEdGM1k-KZ2zhCPJkDIq4VIghsoq50aL5FkdLikxndyh4F1nxK61RK2MVgWoJaw0IJnyo2BGaXgZxaaTY610RXHkES8mkT88fXh67pL47pf2rV_DN3s6CWnOwPIfjiIXcDdYdqy3JHM3iDtiTUO3i1OokmPY-b6BoBSHTri2F0G7Zv3GfNhotyAw7cC2NoG6RXAvUi6NMNVm8Aw6MeikJ-ddVVsOHaEVEhJFUUisHzxrTmOf3IKEvSWxQtAbpwbQ-aU5lYagQsHwzy9cNm-Ao6jTJ9afG2idn19hwObI9GFgIQWxHoeJN28D2pPVBxKyE-snHEVzujyL1jX-Op0guNRWs7qiEV5FXuxcj8C-P_IEirGwUdu3aPvuzjHuBR5Xv2ihhDS4lyIoUZnSdKZ5OiOoFDWnnz3bKVRW7ZS8TbGs2DMKP4HtZELyW5D9bge301t2QUaTkd9mBw6qOy3SVq6ks1xIpa81-kiDypPIMrrWB36R56PkUF_u1V-8N3mGrYd98M1yVpEfO9bDol3YFxDCspsrQanYCVPST5dfMWQAq7KAAW80M0JR_5aDbkX_A0uKQGY=&lang=sage&interacts=eJyLjgUAARUAuQ==)

````

````{prf:algorithm} Deformace ve 3D
:class: dropdown

V prostoru má posunutí tři složky $\vec u=(u,v,w)$ a Jacobiho matice je typu $3\times 3$. Tenzor malých deformací je opět symetrická část Jacobiho matice,

$$\varepsilon=\frac12\left(\nabla\vec u+(\nabla\vec u)^T\right)=\begin{pmatrix}\varepsilon_x&\frac12\gamma_{xy}&\frac12\gamma_{xz}\\[2pt]\frac12\gamma_{xy}&\varepsilon_y&\frac12\gamma_{yz}\\[2pt]\frac12\gamma_{xz}&\frac12\gamma_{yz}&\varepsilon_z\end{pmatrix},$$

kde $\varepsilon_z=\frac{\partial w}{\partial z}$, $\gamma_{xz}=\frac{\partial u}{\partial z}+\frac{\partial w}{\partial x}$ a $\gamma_{yz}=\frac{\partial v}{\partial z}+\frac{\partial w}{\partial y}$. Tenzor má devět prvků, ale díky symetrii jen šest nezávislých složek: tři poměrná prodloužení a tři zkosy. V indexovém zápisu, kde souřadnice značíme $x_1,x_2,x_3$ a posunutí $u_1,u_2,u_3$, je

$$\varepsilon_{ij}=\frac12\left(\frac{\partial u_i}{\partial x_j}+\frac{\partial u_j}{\partial x_i}\right).$$

````

## Napětí v rovině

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

Element se neotáčí, a proto musí být smyková napětí na sousedních stěnách stejná, $\tau_{xy}=\tau_{yx}$. Tenzor napětí je tedy symetrický.

````{prf:algorithm} Symetrie tenzoru napětí
:class: dropdown

Smyková napětí na obrázku elementu tvoří dvě dvojice sil. Napětí $\tau_{xy}$ na svislých stěnách (síla $\tau_{xy}\Delta y$ na rameni $\Delta x$) otáčí elementem proti směru hodinových ručiček, napětí $\tau_{yx}$ na vodorovných stěnách (síla $\tau_{yx}\Delta x$ na rameni $\Delta y$) po směru hodinových ručiček. Element se neotáčí, a proto je součet momentů nulový,

$$\tau_{xy}\,\Delta y\,\Delta x-\tau_{yx}\,\Delta x\,\Delta y=0,\qquad\text{tj.}\qquad \tau_{xy}=\tau_{yx}.$$

Tenzor napětí je tedy symetrický. Ve 2D má tři nezávislé složky, ve 3D

$$\sigma=\begin{pmatrix}\sigma_x&\tau_{xy}&\tau_{xz}\\\tau_{xy}&\sigma_y&\tau_{yz}\\\tau_{xz}&\tau_{yz}&\sigma_z\end{pmatrix}$$

šest nezávislých složek, stejně jako tenzor deformace.

````

### Hlavní napětí

Tenzor napětí se při otočení souřadnic transformuje stejně jako tenzor deformace. Transformaci tenzoru známe z přednášky o [anizotropii](../anizotropie/index.md). Můžeme s ní například tah ve směru jedné osy přepočítat do anatomických směrů dřeva se skloněnými vlákny. V pootočené soustavě se objeví smykové napětí. To je u dřeva důležité, protože jeho pevnost ve smyku podél vláken je více než desetkrát menší než pevnost v tahu podél vláken.

Protože je tenzor napětí symetrický, existují ve 3D tři navzájem kolmé *hlavní směry*, ve kterých je diagonální. Na řezech kolmých k hlavním směrům nepůsobí žádné smykové napětí a normálová napětí na nich, *hlavní napětí*, jsou vlastní čísla tenzoru napětí. Největší hlavní napětí je největší tah, který v daném bodě působí na jakýkoliv řez. Proto se v programech pro výpočet konstrukcí často zobrazují právě hlavní napětí a hlavní směry.

(pr-mechanika-krouceny-kolik)=
**Příklad (kroucený kolík).** Na povrchu krouceného kolíku působí čistý smyk $\tau=6\,\mathrm{MPa}$. Jaká jsou hlavní napětí?

**Řešení.** Tenzor napětí je $\sigma=\begin{pmatrix}0&6\\6&0\end{pmatrix}$. Vlastní čísla splňují $\lambda^2-36=0$, tedy $\lambda=\pm 6\,\mathrm{MPa}$, a vlastní směry jsou $(1,1)$ a $(1,-1)$. Smyk v osách kolíku je tedy totéž co tah pod úhlem $45^\circ$ a stejně velký tlak kolmo na něj. Zkuste zkroutit křídu. Je křehká a slabá v tahu, a proto se zlomí po šroubovici skloněné o $45^\circ$.

(pr-mechanika-proc-trubky-praskaji-podelne)=
````{prf:algorithm} Příklad: proč trubky praskají podélně
:class: dropdown

<div class='obtekat'>

\iffalse

```{figure} ../integraly2/hoop_stress.png
Schema válcové nádoby pod tlakem a řezy, v nichž počítáme namáhání.
```

\fi

\iffalse 

```{figure} ../integraly2/impregnacni_komora.jpg
Znalost napětí, které tlak způsobí na obalu nádoby, je důležitá pro práci s tlakovými a podtlakovými nádobami. Ty jsou nejčastěji cylindrické nebo kulové. Na obrázku unikátní zařízení pro tlakovou impregnaci ve VCJR v Útěchově se soustavou trubek a tlakových  nádob. Zdroj: J. Dömény.
```

```{figure} ../integraly2/popraskane_trubky.jpg
Natlakovaná válcová nádoba modeluje i trubku pod tlakem. Takové trubky praskají podélně, protože v tom směru je dvojnásobné tahové napětí. Na obrázku jsou vodovodní trubky roztrhané mrazem. Zdroj: http://datagenetics.com/blog/december22013, Ian Mercer.
```

\fi

</div>

Uvažujme natlakovanou válcovou nádobu s tlakem $p$, výškou $L$, poloměrem podstavy $r$ a stěnou o tloušťce $t$. 

Vypočteme namáhání silou v ose, tj. namáhání řezu A. Obsah řezu (vyšrafováno červeně) je $2\pi r t$. Na dno a víko působí síla $F=p\pi r^2$ a v řezu A kolmém na osu válce je tahové napětí $$\sigma_{p} = \frac FS=\frac {p\pi r^2}{2\pi rt}=\frac {pr}{2t}.$$ 

Směrem radiálně od osy se tlaková síla rozkládá na celou plochu pláště válce a v tomto směru je tahové napětí minimální. 

Vypočteme poslední složku přispívající k namáhání pláště válce, obvodové napětí. K tomu musíme vypočítat sílu, která působí po obvodě válce, tj. která se snaží válec roztrhnout v řezu B. Tento řez má obsah (červeně vyznačeno) $2Lt$. Nejtěžší bude najít celkovou sílu, která od sebe oddaluje dvě poloviny pláště. To je místo, kde zapojíme integrál. 

Kousek pláště válce odpovídající úhlu $\Delta \alpha$ má obsah $rL\Delta \alpha$ a tlaková síla na tento kousek je součin tlaku a obsahu, tj. $$\Delta F=pS=p Lr\Delta \alpha .$$ Směr je kolmý k plášti válce a s vodorovnou osou svírá úhel $\alpha$.  Průmět této síly do vodorovného směru je $$\Delta F_x=pLr\Delta \alpha \cos \alpha$$ a tyto příspěvky musíme posčítat na intervalu $\alpha \in \left[-\frac\pi 2,\frac \pi 2\right]$. Celková síla, která se snaží nádobu roztrhnout podélně je 
\dm$$F_x=\int_{-\frac \pi2}^{\frac \pi 2} prL \cos \alpha \,\mathrm d \alpha  =prL [\sin \alpha]_{-\frac \pi 2}^{\frac \pi 2}=prL \left[\sin\frac \pi 2 -\sin\left(-\frac \pi2 \right)\right]=2p rL.$$ Povrch na který tato síla působí odpovídá dvěma podélným hranám (červeně na řezu B), tj. má obsah $2Lt$ a napětí je tedy 
$$\sigma_{h}=\frac{2pLr}{2Lt}=\frac{pr}t=2\sigma_p.$$ Vidíme, že toto napětí je dvojnásobkem napětí v podélné ose. 

Ještě je vhodné ověřit, že svislý průmět, tj. $$\Delta F_y=pLr\Delta \alpha \sin \alpha$$ k namáhání nepřispívá, protože 
\dm$$F_y=\int_{-\frac \pi2}^{\frac \pi 2} prL \sin \alpha \,\mathrm d \alpha  =0.$$ To však je možné očekávat i ze symetrie.

Pokud se chcete dozvědět více, zkuste Google a heslo "hoop stress".

````

## Hookův zákon v rovině

### Izotropní materiál

Táhneme-li gumičku, prodlužuje se a zároveň se zužuje. Toto příčné zúžení popisuje *Poissonovo číslo* $\nu$. Při tahu ve směru osy $x$ je

$$\varepsilon_x=\frac{\sigma_x}E,\qquad \varepsilon_y=\varepsilon_z=-\nu\,\frac{\sigma_x}E.$$

Pro běžné materiály je $\nu$ mezi $0{,}2$ a $0{,}5$. Působí-li současně napětí ve více směrech, příspěvky se sčítají. Tomu se říká *princip superpozice* a je důsledkem linearity. Smykové napětí způsobí jen zkos, úměrně *modulu pružnosti ve smyku* $G$. V rovině tedy platí

$$\varepsilon_x=\frac{1}{E}(\sigma_x-\nu\sigma_y),\qquad \varepsilon_y=\frac{1}{E}(\sigma_y-\nu\sigma_x),\qquad \gamma_{xy}=\frac{\tau_{xy}}{G}.$$ (mk-rovina)

Dvě čísla, $E$ a $\nu$, popisují izotropní materiál úplně, protože $G=\frac{E}{2(1+\nu)}$.

````{prf:algorithm} Hookův zákon ve 3D: izotropní materiál, matice poddajnosti a tuhosti
:class: dropdown

Pro běžné materiály je $\nu$ mezi $0{,}2$ a $0{,}5$, pro ocel $0{,}3$. Působí-li současně napětí ve všech třech směrech, příspěvky se sčítají (princip superpozice, který je důsledkem linearity). Smykové napětí způsobí jen zkos, úměrně *modulu pružnosti ve smyku* $G$. Celkem pro izotropní materiál, tj. materiál se stejnými vlastnostmi ve všech směrech, platí

$$
\begin{aligned}
\varepsilon_x&=\frac1E\bigl(\sigma_x-\nu(\sigma_y+\sigma_z)\bigr),& \gamma_{yz}&=\frac{\tau_{yz}}G,\\
\varepsilon_y&=\frac1E\bigl(\sigma_y-\nu(\sigma_x+\sigma_z)\bigr),& \gamma_{xz}&=\frac{\tau_{xz}}G,\\
\varepsilon_z&=\frac1E\bigl(\sigma_z-\nu(\sigma_x+\sigma_y)\bigr),& \gamma_{xy}&=\frac{\tau_{xy}}G.
\end{aligned}
$$

U izotropního materiálu nejsou konstanty nezávislé, platí $G=\frac{E}{2(1+\nu)}$. Izotropní materiál je tedy popsán dvěma konstantami. Poměr $\frac EG=2(1+\nu)$ je u něj mezi $2{,}4$ a $3$.

**Maticový zápis**

Šest nezávislých složek deformace a šest složek napětí uspořádáme do vektorů

$$\vec\varepsilon=(\varepsilon_x,\varepsilon_y,\varepsilon_z,\gamma_{yz},\gamma_{xz},\gamma_{xy})^T,\qquad\vec\sigma=(\sigma_x,\sigma_y,\sigma_z,\tau_{yz},\tau_{xz},\tau_{xy})^T.$$

Tomuto zápisu se říká *Voigtova notace*. Hookův zákon má pak tvar násobení maticí,

$$\vec\varepsilon=S\,\vec\sigma,\qquad \vec\sigma=D\,\vec\varepsilon,\qquad D=S^{-1}.$$ (mk9)

Matice $S$ typu $6\times6$ se nazývá *matice poddajnosti*, inverzní matice $D$ (někdy značená $C$) *matice tuhosti*. Obě jsou symetrické a pozitivně definitní. Pozitivní definitnost má fyzikální význam: k deformaci materiálu je vždy potřeba vykonat kladnou práci. Proto také $D$ existuje.

Nejobecnější lineární vztah mezi šesti a šesti veličinami by měl $36$ konstant. Díky symetrii matice $S$ zbývá jen $21$ nezávislých konstant. Tolik je potřeba k popisu obecného *anizotropního* materiálu, jehož vlastnosti závisí na směru.

````

### Dřevo

Dřevo má ve směru vláken $L$ a napříč nimi $R$ různé moduly. Pro osy ve směru $L$ a $R$ zapíšeme zákon maticí,

$$\begin{pmatrix}\varepsilon_L\\\varepsilon_R\\\gamma_{LR}\end{pmatrix}=\begin{pmatrix}\frac1{E_L}&-\frac{\nu_{LR}}{E_L}&0\\[2pt]-\frac{\nu_{LR}}{E_L}&\frac1{E_R}&0\\[2pt]0&0&\frac1{G_{LR}}\end{pmatrix}\begin{pmatrix}\sigma_L\\\sigma_R\\\tau_{LR}\end{pmatrix}.$$ (mk-drevo)

Místo dvou konstant potřebujeme čtyři. Pro smrk jsou přibližně $E_L=10\,\mathrm{GPa}$, $E_R=0{,}8\,\mathrm{GPa}$, $G_{LR}=0{,}6\,\mathrm{GPa}$ a $\nu_{LR}=0{,}4$. Podél vláken je tedy smrk asi dvanáctkrát tužší než napříč. Důležitý je i poměr $\frac{E_L}{G_{LR}}\approx 16$. U izotropního materiálu je tento poměr nejvýše $3$. Dřevo je tedy ve smyku podél vláken velmi poddajné.

Nuly v matici znamenají, že normálová napětí nezpůsobují zkosy a smyková napětí nezpůsobují prodloužení. To platí jen v osách $L$ a $R$. V reálném řezivu vlákna nevedou přesně podél osy dílce. Mohou být skloněná kvůli točitosti kmene, kvůli způsobu pořezu nebo v okolí suku. Matici potom pootočíme podobně jako tenzor vodivosti v přednášce o anizotropii a nuly z ní zmizí. Protažení tedy vyvolá i smykové napětí, materiál se při tahu zároveň zkosí. Kvůli malému modulu pružnosti ve smyku sníží i malý sklon vláken tuhost znatelně. Při sklonu vláken $1:10$ (úhel $5{,}7^\circ$) je modul pružnosti smrku podél dílce o $12\,\%$ menší. Proto normy pro třídění řeziva podle pevnosti omezují přípustnou odchylku vláken.

````{prf:algorithm} Hookův zákon ve 3D: ortotropní materiál, dřevo
:class: dropdown

Dřevo má tři význačné, navzájem kolmé směry: podélný $L$ (podél vláken), radiální $R$ (kolmo na letokruhy) a tečný $T$ (tečně k letokruhům). Materiál s takovými třemi rovinami symetrie se nazývá *ortotropní*. Zvolíme-li osy souřadnic v těchto směrech, má matice poddajnosti tvar

$$S=\begin{pmatrix}
\frac1{E_L}&-\frac{\nu_{LR}}{E_L}&-\frac{\nu_{LT}}{E_L}&0&0&0\\[2pt]
-\frac{\nu_{LR}}{E_L}&\frac1{E_R}&-\frac{\nu_{RT}}{E_R}&0&0&0\\[2pt]
-\frac{\nu_{LT}}{E_L}&-\frac{\nu_{RT}}{E_R}&\frac1{E_T}&0&0&0\\[2pt]
0&0&0&\frac1{G_{RT}}&0&0\\[2pt]
0&0&0&0&\frac1{G_{LT}}&0\\[2pt]
0&0&0&0&0&\frac1{G_{LR}}
\end{pmatrix}$$ (mk10)

s devíti nezávislými konstantami: třemi moduly pružnosti, třemi moduly pružnosti ve smyku a třemi Poissonovými čísly. Číslo $\nu_{LR}$ udává, jak se materiál zúží v radiálním směru při tahu v podélném směru. Nuly v matici znamenají, že normálová napětí nezpůsobují zkosy a smyková napětí nezpůsobují prodloužení. Jiný pohled na tento tvar je v následujícím rozšiřujícím textu.

| Konstanta | $E_L$ | $E_R$ | $E_T$ | $G_{LR}$ | $G_{LT}$ | $G_{RT}$ | $\nu_{LR}$ | $\nu_{LT}$ | $\nu_{RT}$ |
|---|---|---|---|---|---|---|---|---|---|
| smrk | $10\,\mathrm{GPa}$ | $0{,}8\,\mathrm{GPa}$ | $0{,}45\,\mathrm{GPa}$ | $0{,}6\,\mathrm{GPa}$ | $0{,}6\,\mathrm{GPa}$ | $0{,}03\,\mathrm{GPa}$ | $0{,}4$ | $0{,}45$ | $0{,}45$ |

Tabulka udává orientační hodnoty pro smrk (podle Wood Handbook, USDA Forest Products Laboratory). Skutečné hodnoty se liší podle hustoty, vlhkosti a dalších faktorů. Z tabulky je vidět, jak silně je dřevo anizotropní. Podél vláken je přibližně dvanáctkrát tužší než radiálně a dvacetkrát tužší než tečně. Pro naše účely je důležitý poměr $\frac{E_L}{G_{LR}}\approx 16$. U izotropního materiálu je tento poměr menší než $3$. Dřevo je tedy ve smyku podél vláken velmi poddajné. Uvidíme, že se to projeví u krátkých nosníků.

````

````{prf:algorithm} Matice tuhosti a poddajnosti: jiný pohled
:class: dropdown

Výše jsme odvodili tvar tenzoru malých deformací pro popis deformace tělesa ve tvaru
$$\begin{pmatrix}
        \frac{\partial u_{1}}{\partial x_{1}} & \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}+\frac{\partial u_{2}}{\partial x_{1}}\right)\\
        \frac 12\left(\frac{\partial u_{1}}{\partial x_{2}}+\frac{\partial u_{2}}{\partial x_{1}}\right)& \frac{\partial u_{2}}{\partial x_{2}}
      \end{pmatrix}$$


<div class='obtekat'>

\iffalse

```{figure} ../inverzni_matice/napeti.png
Složky tenzoru napětí charakterizují sílu způsobující deformaci. Zdroj: Wikipedie.
```

\fi

\iffalse

```{figure} ../inverzni_matice/wood.jpg
Ortotropie dřeva. Zdroj: researchgate.net, Mathew Legg.
```

\fi

</div>

Toto můžeme zapsat symbolicky 

$$\varepsilon_{ij}=\frac 12\left(\frac{\partial u_{i}}{\partial x_{j}}+\frac{\partial u_{j}}{\partial x_{i}}\right).$$ (im*)

Pro deformaci v prostoru máme nikoliv dvě, ale tři souřadnice a tenzor deformací je tedy $3\times 3$ symetrická matice, tj. matice, která má šest nezávislých komponent. (Zbylé tři komponenty dostaneme ze symetrie.) Tyto komponenty dostaneme postupnou volbou indexů ve vzorci {eq}`im*` a můžeme je sestavit do sloupcového vektoru $$(\varepsilon_{11},\varepsilon_{22},\varepsilon_{33},2\varepsilon_{23},2\varepsilon_{13},2\varepsilon_{12})^T.$$ Smykové složky zapisujeme s dvojkou, tj. pracujeme se zkosy $\gamma_{ij}=2\varepsilon_{ij}$. Bez dvojky by matice $S$ zavedená níže nebyla pro obecný anizotropní materiál symetrická. Podobně, působící sílu můžeme rozdělit podle působení v jednotlivých směrech a tím dostaneme tenzor napětí, šest veličin charakterizujících napětí. (Zbylé tři jsou dány podmínkou, že se deformované těleso neotáčí.)
Pro další úvahy složky tenzoru napětí uspořádáme do sloupcového vektoru
$$(\sigma_{11},\sigma_{22},\sigma_{33},\sigma_{23},\sigma_{13},\sigma_{12})^T.$$

Následující poučka je fyzikálně ověřený fakt, že vztah mezi složkami
tenzoru napětí a tenzoru deformace je lineární. To nás nepřekvapí,
protože z přednášek o derivacích na začátku semestru víme, že
**jakákoliv** funkční závislost se dá linearizovat. Podstatné zde však
je, že interval, na kterém má linearizace smysl, není příliš malý,
tj. že tato linearizace platí pro prakticky významné případy.

> **Hookův zákon deformace (volná slovní formulace).** Do určité hranice zatížení je libovolná složka tenzoru deformace úměrná libovolné složce tenzoru napětí.

K tomu si přidejme, že příspěvky k deformaci, způsobené různými složkami tenzoru napětí, se přirozeně sčítají. Matematicky vyjádřeno proto platí
$$ \begin{pmatrix}\varepsilon_{11}\\\varepsilon_{22}\\\varepsilon_{33}\\2\varepsilon_{23}\\2\varepsilon_{13}\\2\varepsilon_{12}\end{pmatrix}    =    S\begin{pmatrix}\sigma_{11}\\\sigma_{22}\\\sigma_{33}\\\sigma_{23}\\\sigma_{13}\\\sigma_{12}\end{pmatrix},$$ kde $S$ je čtvercová $6\times 6$ matice.


Fyzikální úvahy ukazují, že matice $S$ je určitě symetrická a obsahuje celkem ne 36, ale jenom 21 nezávislých
veličin. Nazývá se *matice poddajnosti*. V obecném případě tedy musíme
pro popis deformace mít celkem 21 materiálových konstant. Tento počet
se však výrazně redukuje, pokud je materiál například izotropní nebo
ortotropní. Například ortotropní materiál jakým je dřevo, můžeme
umístit do soustavy souřadnic tak, aby byl invariantní vůči symetrii
podle jednotlivých průměten. Poté je [možné
odvodit](https://en.wikipedia.org/wiki/Orthotropic_material#Stiffness_and_compliance_matrices_in_orthotropic_elasticity),
že nejobecnější možný tvar matice $S$ je
$$ S=    \begin{pmatrix}
  S_{11} & S_{12} & S_{13} & 0 & 0 & 0 \\
S_{12} & S_{22} & S_{23} & 0 & 0 & 0  \\
S_{13} & S_{23} & S_{33} & 0 & 0 & 0 \\
0 & 0 & 0  & S_{44} & 0 & 0 \\
0 & 0 & 0  & 0 & S_{55} & 0\\
0 & 0 & 0  & 0 & 0 & S_{66} \end{pmatrix},$$
tj. tvar, obsahující jenom devět materiálových konstant. Odsud vidíme,
že v takovém materiálu se smykové napětí projeví jenom na jedné
komponentě tenzoru deformace, protože poslední tři sloupce, které
udávají složky jednotlivých deformací způsobených napětími
$\sigma_{23}$, $\sigma_{13}$ a $\sigma_{12}$ mají jenom jednu
nenulovou složku.

Pokud bychom použili k popisu obecnou soustavu souřadnic, nebylo by
možné se na symetrii odvolávat. Matice $S$ by obsahovala všechny prvky
a bylo by nutné hledat bázi, v níž je její vyjádření nejjednodušší. U
dřeva je však snadné rozpoznat význačné směry. Když soustavu souřadnic
zvolíme tak, aby byla v souladu s těmito význačnými směry, docílíme
toho, že obdržíme matici $S$ již přímo ve tvaru s co nejvíce nulami.

Někdy je vhodné umět určit napětí pomocí deformací. K tomu stačí
Hookův zákon vynásobit maticí $S^{-1}$ a obdržíme
$$ \begin{pmatrix}\sigma_{11}\\\sigma_{22}\\\sigma_{33}\\\sigma_{23}\\\sigma_{13}\\\sigma_{12}\end{pmatrix}= S^{-1} \begin{pmatrix}\varepsilon_{11}\\\varepsilon_{22}\\\varepsilon_{33}\\2\varepsilon_{23}\\2\varepsilon_{13}\\2\varepsilon_{12}\end{pmatrix}. $$
Matice $S^{-1}$ se nazývá *matice tuhosti* a označuje $C$. 

Souvislostí vlastních vektorů matice tuhosti a matice poddajnosti
(nebo obecněji souvislostí vlastních vektorů matice a matice inverzní)
se zabývá přednáška o vlastních směrech.

````

````{prf:algorithm} Rovinná napjatost
:class: dropdown

U tenkých stěn zatížených v jejich rovině je napětí kolmé ke stěně zanedbatelné, $\sigma_z=\tau_{xz}=\tau_{yz}=0$. Této situaci se říká *rovinná napjatost*. Z matice $S$ stačí ponechat řádky a sloupce příslušné ke složkám $\varepsilon_x,\varepsilon_y,\gamma_{xy}$ a $\sigma_x,\sigma_y,\tau_{xy}$. Pro dřevo s vlákny ve směru osy $x$ a radiálním směrem ve směru osy $y$ je

$$S=\begin{pmatrix}\frac1{E_L}&-\frac{\nu_{LR}}{E_L}&0\\[2pt]-\frac{\nu_{LR}}{E_L}&\frac1{E_R}&0\\[2pt]0&0&\frac1{G_{LR}}\end{pmatrix},\qquad D=S^{-1}=\begin{pmatrix}10{,}13&0{,}32&0\\0{,}32&0{,}81&0\\0&0&0{,}6\end{pmatrix}\,\mathrm{GPa}.$$

Pro izotropní materiál vyjde inverzí

$$D=\frac E{1-\nu^2}\begin{pmatrix}1&\nu&0\\\nu&1&0\\0&0&\frac{1-\nu}2\end{pmatrix}.$$

To je matice, kterou jsme použili ve výpočtu stěny v případové studii o [metodě konečných prvků](../mkp/index.md).

````

````{prf:algorithm} Skloněná vlákna: transformace matice tuhosti
:class: dropdown

V reálném řezivu vlákna nevedou přesně podél osy trámu. Mohou být skloněná kvůli točitosti kmene, kvůli způsobu pořezu nebo v okolí suku. Svírají-li vlákna s osou $x$ úhel $\alpha$, musíme Hookův zákon, který známe v osách $L$, $R$, přepočítat do os $x$, $y$. Vektor deformace v osách materiálu dostaneme z vektoru deformace v osách $x$, $y$ násobením maticí $T$, $\vec\varepsilon_{LR}=T\vec\varepsilon_{xy}$, a matice tuhosti v osách $x$, $y$ je

$$D_{xy}=T^T D_{LR}\,T.$$ (mk11)

**Odvození transformace matice tuhosti**

Složky tenzoru deformace v osách pootočených o úhel $\alpha$ dostaneme transformací $R^T\varepsilon\,R$ z přednášky o anizotropii. Pro $c=\cos\alpha$, $s=\sin\alpha$ a se zkosem místo $\varepsilon_{xy}$ dostaneme

$$\begin{pmatrix}\varepsilon_L\\\varepsilon_R\\\gamma_{LR}\end{pmatrix}=\underbrace{\begin{pmatrix}c^2&s^2&cs\\s^2&c^2&-cs\\-2cs&2cs&c^2-s^2\end{pmatrix}}_{T}\begin{pmatrix}\varepsilon_x\\\varepsilon_y\\\gamma_{xy}\end{pmatrix}.$$

Práce vykonaná na jednotku objemu při deformaci, $\frac12\vec\sigma^T\vec\varepsilon$, nezávisí na volbě souřadnic. Z rovnosti $\vec\sigma_{xy}^T\vec\varepsilon_{xy}=\vec\sigma_{LR}^T\vec\varepsilon_{LR}=\vec\sigma_{LR}^T T\vec\varepsilon_{xy}$ pro všechna $\vec\varepsilon_{xy}$ plyne $\vec\sigma_{xy}=T^T\vec\sigma_{LR}$. Proto

$$\vec\sigma_{xy}=T^T\vec\sigma_{LR}=T^TD_{LR}\vec\varepsilon_{LR}=T^TD_{LR}T\,\vec\varepsilon_{xy}.$$

Modul pružnosti ve směru osy $x$ je převrácená hodnota prvku $S_{11}$ matice $D_{xy}^{-1}$. Vyjde
$$\frac1{E_x}=\frac{\cos^4\alpha}{E_L}+\frac{\sin^4\alpha}{E_R}+\cos^2\alpha\sin^2\alpha\left(\frac1{G_{LR}}-\frac{2\nu_{LR}}{E_L}\right).$$
Pro sklon vláken $30^\circ$ vychází

$$D_{xy}=\begin{pmatrix}6{,}32&1{,}80&2{,}87\\1{,}80&1{,}66&1{,}16\\2{,}87&1{,}16&2{,}08\end{pmatrix}\,\mathrm{GPa}.$$

Matice již nemá nuly. Protažení ve směru osy $x$ tedy vyvolá i smykové napětí, materiál se při tahu zároveň zkosí. Modul pružnosti ve směru osy $x$ (převrácená hodnota prvku $S_{11}$) klesne z $10\,\mathrm{GPa}$ na $2{,}3\,\mathrm{GPa}$. Poslední člen ve vzorci pro $E_x$ obsahuje malý modul pružnosti ve smyku $G_{LR}$, a proto i malý sklon vláken tuhost znatelně sníží. Při sklonu vláken $1:10$ (úhel $5{,}7^\circ$) je $E_x=8{,}8\,\mathrm{GPa}$, tedy o $12\,\%$ méně. Proto normy pro třídění řeziva podle pevnosti omezují přípustnou odchylku vláken.

````

(pr-mechanika-proc-drevo-praska-podel-vlaken)=
### Proč dřevo praská podél vláken

Rozhoduje porovnání napětí s pevností a ta je u dřeva v různých směrech velmi rozdílná. Podél vláken snese řádově desítky megapascalů, v tahu napříč vlákny a ve smyku podél vláken jen jednotky megapascalů.

**Příklad.** Lať je tažena napětím $20\,\mathrm{MPa}$ ve směru své délky, ale vlákna jsou od ní odkloněná o $10^\circ$. Jaké napětí působí napříč vlákny a jaký je smyk podél vláken?

**Řešení.** V osách latě je jediné nenulové napětí $\sigma_x=20\,\mathrm{MPa}$. Po otočení os o úhel $\alpha$ vyjde
$$\sigma_L=\sigma_x\cos^2\alpha,\qquad\sigma_R=\sigma_x\sin^2\alpha,\qquad|\tau_{LR}|=\sigma_x\sin\alpha\cos\alpha.$$
Číselně $\sigma_L\approx19{,}4\,\mathrm{MPa}$, $\sigma_R\approx 0{,}6\,\mathrm{MPa}$ a $|\tau_{LR}|\approx 3{,}4\,\mathrm{MPa}$. Podél vláken má dřevo velkou rezervu, ale smyk už tvoří podstatnou část jeho pevnosti. Při dalším zvyšování zátěže proto trhlina poběží podél vláken, i když lať táhneme skoro ve směru vláken. Z toho plyne i praktické pravidlo pro návrh: tenké dílce orientujeme vlákny podél namáhání a v obloucích raději lepíme lamely, než abychom tvar vyřízli z jednoho prkna.

## Napětí v ohybu

Vraťme se k polici. V přednášce o lineární aproximaci jsme viděli, že při ohybu se jedna strana desky prodlužuje, druhá zkracuje a střední vrstva svou délku nemění. Deformace ve vzdálenosti $z$ od střední vrstvy je úměrná $z$ a zakřivení $\frac1R$,
$$\varepsilon=\frac zR.$$
Hookův zákon dá napětí $\sigma=E\frac zR$ a z přednášky o integrálu víme, že zakřivení určuje ohybový moment, $\frac 1R=\frac{M}{EI}$. Modul pružnosti se zkrátí,

$$\sigma=\frac{M}{I}\,z.$$ (mk-ohyb)

Napětí roste lineárně od střední vrstvy a největší je na povrchu, pro $z=\frac h2$.

(pr-mechanika-vydrzi-police)=
**Příklad (vydrží police?).** Police s rozpětím $L=800\,\mathrm{mm}$, šířkou $b=250\,\mathrm{mm}$ a tloušťkou $h=18\,\mathrm{mm}$ nese zatížení $q=0{,}3\,\mathrm N/\mathrm{mm}$. Určete největší napětí.

**Řešení.** Ohybový moment je největší uprostřed,
$$M=\frac{qL^2}8=\frac{0{,}3\cdot 800^2}{8}=24\,000\,\mathrm{N\,mm}.$$
Kvadratický moment známe, $I=\frac{bh^3}{12}=121\,500\,\mathrm{mm}^4$. Na povrchu je
$$\sigma_{\max}=\frac{M}{I}\cdot\frac h2=\frac{24\,000}{121\,500}\cdot 9\approx 1{,}8\,\mathrm{MPa}.$$

```{figure} napeti_ohyb.png
Napětí v polici uprostřed rozpětí. Horní povrch je tlačený, dolní tažený a střední vrstva je bez napětí.
```

Pevnost dřevotřísky v ohybu je řádově $10\,\mathrm{MPa}$. Police má tedy několikanásobnou rezervu a nezlomí se. Přesto se prohne o $5{,}3\,\mathrm{mm}$, což je vidět. U nábytkových desek obvykle rozhoduje *tuhost*, ne pevnost.

```{admonition} Otázka
:class: tip
Největší napětí v obdélníkovém průřezu lze psát $\sigma_{\max}=\frac{6M}{bh^2}$. Jak se změní napětí a jak průhyb, zdvojnásobíme-li tloušťku a zatížení zůstane?
```

```{admonition} Odpověď
:class: dropdown
Napětí je nepřímo úměrné $h^2$, klesne tedy na čtvrtinu. Průhyb je nepřímo úměrný $h^3$ a klesne na osminu. Vlastní tíhu přitom zanedbáváme.
```

## Jak číst mapu ze simulace

Program spočítá v každém místě všechny složky napětí. Obrázek ukazuje jen jednu z nich, a proto vždy zjistěte, kterou.

* **Napětí ve směru osy** ($\sigma_x$) se hodí pro ohýbané a tažené dílce. Kladné je tah, záporné tlak.
* **Největší hlavní napětí** ukazuje nejsilnější tah bez ohledu na směr. Hodí se pro křehké materiály, například sklo a keramiku.
* **Redukované napětí** (von Mises) shrnuje všechny složky do jednoho čísla pro srovnání s mezí kluzu. Je určené hlavně pro kovy. Pro dřevo se nehodí, protože nerozlišuje směr vláken.
* **U dřeva** sledujte zvlášť napětí podél vláken, napříč vlákny a smyk. Každé porovnejte s jinou pevností.

Nejvyšší hodnoty bývají u otvorů, vrubů, ostrých vnitřních rohů a spojů. Zaoblený roh napětí snižuje.

### Rovnováha

Napětí v sousedních místech spolu souvisejí. Na každý kousek materiálu působí síly od okolí a tíha a součet těchto sil musí být nulový. Zápis této podmínky má stejnou stavbu jako ustálená rovnice kontinuity z minulé přednášky,
$$\operatorname{div}\sigma+\vec f=\vec 0,$$
kde $\vec f$ je objemová síla, například tíha. Místo tepla tu tělesem „teče“ síla od zatížení k podporám. Spolu s Hookovým zákonem a podmínkami na okraji (kde je výrobek podepřený a kde zatížený) je to úplná úloha, kterou řeší simulační program. Skládá se ze tří ingrediencí.

1. **Geometrie:** deformace je sestavená z derivací posunutí.
2. **Konstitutivní zákon:** napětí je úměrné deformaci.
3. **Rovnováha:** změny napětí od místa k místu vyrovnávají vnější zatížení.

Geometrie a rovnováha platí pro každý materiál. Vlastnosti konkrétního materiálu vstupují jen konstitutivním zákonem. Jak program úlohu řeší, uvidíme v poslední přednášce.

````{prf:algorithm} Rovnice statické rovnováhy
:class: dropdown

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

````

````{prf:algorithm} Bilance rovnic a neznámých
:class: dropdown

Shrňme, co máme k dispozici pro trojrozměrné těleso.

| Veličina | Počet neznámých funkcí | Rovnice | Počet rovnic |
|---|---|---|---|
| posunutí $\vec u$ | 3 | rovnice rovnováhy {eq}`mk8` | 3 |
| tenzor deformace $\varepsilon$ | 6 | geometrické vztahy {eq}`mk5` | 6 |
| tenzor napětí $\sigma$ | 6 | konstitutivní zákon | 6 |
| **celkem** | **15** | | **15** |

Rovnice rovnováhy a geometrické vztahy platí pro každý materiál. Abychom měli stejně rovnic jako neznámých, chybí šest rovnic, které vyjadřují vlastnosti konkrétního materiálu. To je Hookův zákon pro trojrozměrné těleso.

````

````{prf:algorithm} Rovnice pro posunutí (Navierovy rovnice)
:class: dropdown

Dosadíme-li geometrické vztahy do Hookova zákona a výsledek do rovnic rovnováhy, zbudou tři rovnice pro tři neznámé složky posunutí. Pro izotropní materiál mají tvar

$$G\,\Delta\vec u+(\lambda+G)\,\nabla(\operatorname{div}\vec u)+\vec f=\vec 0,\qquad \lambda=\frac{E\nu}{(1+\nu)(1-2\nu)},$$

kde $\Delta$ je Laplaceův operátor aplikovaný na každou složku posunutí. Jedná se o soustavu tří parciálních diferenciálních rovnic druhého řádu. Pro jednorozměrný prut přejdou na rovnici {eq}`mk4`. Analyticky je umíme řešit jen pro jednoduché tvary těles a jednoduchá zatížení. Pro anizotropní materiál jsou rovnice ještě složitější, protože obsahují všechny prvky matice $D$.

````

## Shrnutí, hlavní myšlenky

* Posunutí říká, kam se bod přesunul. Deformace je derivace posunutí a říká, jak je materiál natažený nebo zkosený.
* Napětí je vnitřní síla na jednotku plochy. S deformací je svazuje Hookův zákon.
* V rovině jsou deformace i napětí symetrické matice. Jejich vlastní čísla jsou hlavní hodnoty, vlastní vektory hlavní směry. V nich není smyk.
* Pevnost dřeva silně závisí na směru. Slabá místa jsou tah napříč vlákny a smyk podél vláken.
* Při ohybu je napětí $\sigma=\frac MIz$, největší na povrchu. V polici je jen asi $1{,}8\,\mathrm{MPa}$, rozhoduje tedy průhyb.

````{prf:algorithm} Shrnutí mechaniky kontinua a přehled symbolů
:class: dropdown

* Deformace je derivace posunutí podle polohy, $\varepsilon=u'$. Namáhání materiálu nezpůsobuje posunutí samotné, ale jeho nerovnoměrnost.
* Napětí je vnitřní síla vztažená na plochu. Hookův zákon $\sigma=E\varepsilon$ je konstitutivní zákon, který dává do souvislosti napětí a deformaci.
* Rovnováha sil na malém úseku prutu vede na rovnici $-(EAu')'=f$, která má stejný tvar jako rovnice stacionárního vedení tepla. Napětí hraje roli toku.
* Ve 2D a 3D je deformace popsána tenzorem malých deformací, symetrickou částí Jacobiho matice posunutí. Antisymetrická část popisuje otočení, které materiál nenamáhá.
* Napětí je popsáno symetrickým tenzorem napětí. Vektor napětí na řezu s normálou $\vec n$ je $\sigma\vec n$. Hlavní napětí jsou vlastní čísla tenzoru napětí.
* Rovnice statické rovnováhy $\operatorname{div}\sigma+\vec f=\vec 0$ jsou obdobou rovnice kontinuity. Spolu s geometrickými vztahy a Hookovým zákonem tvoří 15 rovnic pro 15 neznámých funkcí.
* Hookův zákon pro anizotropní materiál je násobení symetrickou maticí $6\times 6$ s 21 konstantami. Dřevo je ortotropní a stačí mu 9 konstant v osách $L$, $R$, $T$. Je velmi poddajné ve smyku podél vláken a jeho tuhost výrazně klesá při sklonu vláken.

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

````

**Ke zkoušce.** V písemce samostatná úloha z této kapitoly nebývá. Zkouší se však vlastní čísla a vlastní směry matic a tenzory deformace a napětí jsou jejich nejdůležitějším použitím. Odneste si proto hlavně význam hlavních směrů, dále výpočet napětí a prodloužení prutu, určení tenzoru deformace z posunutí a výpočet napětí v ohybu ze zadaného momentu. Hookův zákon pro dřevo stačí umět vysvětlit.

### Kontrolní otázky

1. Jaký je rozdíl mezi posunutím a deformací? Uveďte příklad, kdy je posunutí velké a deformace nulová.
1. Proč dřevo praská podél vláken?
1. Co jsou hlavní směry napětí a jak je najdeme?
1. Posunutí je $u=0{,}001y$, $v=0{,}001x$. Určete tenzor deformace. Prodlužuje se materiál ve směru os?
1. Nosník má $M=60\,000\,\mathrm{N\,mm}$, $I=200\,000\,\mathrm{mm}^4$ a výšku $40\,\mathrm{mm}$. Jaké je největší napětí?

```{admonition} Odpovědi
:class: dropdown
1. Posunutí je změna polohy, deformace je její derivace podle polohy. Přesuneme-li skříň o metr, je posunutí všech bodů jeden metr, ale materiál není namáhán.
1. Pevnost v tahu napříč vlákny a ve smyku podél vláken je mnohem menší než pevnost podél vláken. Trhlina proto sleduje vlákna i tehdy, když je většina napětí podél vláken.
1. Směry, ve kterých působí jen tah nebo tlak a žádný smyk. Jsou to vlastní vektory tenzoru napětí a hlavní napětí jsou jeho vlastní čísla.
1. $\varepsilon=\begin{pmatrix}0&0{,}001\\0{,}001&0\end{pmatrix}$. Ve směru os se neprodlužuje, jen se zkosí. Prodlužuje se ve směru $(1,1)$.
1. $\sigma=\frac{60\,000}{200\,000}\cdot 20=6\,\mathrm{MPa}$.
```

**Upozornění** Velká část dokumentu byla vygenerována pomocí LLM Claude Opus 5.5. Za správnost odpovídá autor.
