# Tok tepla a vlhkosti, difuzní rovnice

> * Procvičíme parciální derivace, gradient a divergenci.
> * Spočítáme tok tepla vrstvenou stěnou.
> * Naučíme se přečíst difuzní rovnici, zjednodušit ji podle situace a doplnit podmínky na okraji.

(pr-cv11-parcialni-derivace)=
## Výpočet parciálních derivací

Jedná se o výpočet jednoduchých derivací, ale tentokrát funkce dvou proměnných.  Není to nic nového: proměnnou, přes kterou se nederivuje, považujte za parametr (konstantu). A rovnice s parametrem derivovat umíme.

1. $\frac{\partial }{\partial x}(x^2y+2xy^3+x+1)$
1. $\frac{\partial }{\partial y}(x^2y+2xy^3+x+1)$
1. $\frac{\partial }{\partial x}(5x^4y^3-3xy^5+x^2)$
1. $\frac{\partial }{\partial y}(5x^4y^3-3xy^5+x^2)$

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\frac{\partial }{\partial x}(x^2y+2xy^3+x+1)=2x\cdot y+2y^3+1+0=2xy+2y^3+1$
1. $\frac{\partial }{\partial y}(x^2y+2xy^3+x+1)=x^2+2x\cdot 3y^2+0+0=x^2+6xy^2$
1. $\frac{\partial }{\partial x}(5x^4y^3-3xy^5+x^2)=20x^3y^3-3y^5+2x$
1. $\frac{\partial }{\partial y}(5x^4y^3-3xy^5+x^2)=15x^4y^2-15xy^4+0=15x^4y^2-15xy^4$

```

(pr-cv11-dvere-mraziciho-boxu)=
## Dveře mrazicího boxu

Dveře mají z obou stran krycí desku tloušťky $3\,\mathrm{mm}$ s vodivostí $0{,}15\,\mathrm W/(\mathrm m\,\mathrm K)$ a mezi nimi $50\,\mathrm{mm}$ izolace s vodivostí $0{,}025\,\mathrm W/(\mathrm m\,\mathrm K)$. Vnější povrch má $20\,^\circ\mathrm C$, vnitřní $-18\,^\circ\mathrm C$. Děj je ustálený.

1. Určete tepelné odpory vrstev a celkový odpor.
1. Vypočtěte hustotu toku tepla a výkon, který projde dveřmi o ploše $0{,}8\,\mathrm m^2$.
1. Jaké teploty jsou na obou rozhraních?
1. O kolik procent klesne tok, zvětšíme-li izolaci na $60\,\mathrm{mm}$?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Deska má odpor $\frac{0{,}003}{0{,}15}=0{,}02\,\mathrm m^2\mathrm K/\mathrm W$, izolace $\frac{0{,}05}{0{,}025}=2$. Celkem $R=0{,}02+2+0{,}02=2{,}04\,\mathrm m^2\mathrm K/\mathrm W$.
1. Rozdíl teplot je $38\,^\circ\mathrm C$, proto $q=\frac{38}{2{,}04}\approx 18{,}6\,\mathrm W/\mathrm m^2$. Dveřmi projde $18{,}6\cdot 0{,}8\approx 14{,}9\,\mathrm W$.
1. Na každé desce klesne teplota o $18{,}6\cdot 0{,}02\approx 0{,}4\,^\circ\mathrm C$. Na vnějším rozhraní je $19{,}6\,^\circ\mathrm C$, na vnitřním $-17{,}6\,^\circ\mathrm C$. Téměř celý rozdíl teplot nese izolace.
1. Nový odpor je $2{,}44$ a tok $\frac{38}{2{,}44}\approx15{,}6\,\mathrm W/\mathrm m^2$. Klesne o $1-\frac{2{,}04}{2{,}44}\approx16\,\%$.

```

(pr-cv11-tok-vody-rourou-s-piskem)=
````{prf:algorithm} Tok vody rourou s pískem
:class: dropdown

Roura je dlouhá $L=5\,\mathrm m$, má průměr $d=0{,}8\,\mathrm m$ a je zanesená pískem. Koeficient filtrace z Darcyho zákona
$$q=-K\frac{\mathrm dh}{\mathrm ds}$$
má hodnotu $K=3\,\mathrm m/\mathrm{den}$, kde $q$ je tok na metr čtvereční a $\frac{\mathrm dh}{\mathrm ds}$ hydraulický gradient (rozdíl výšek při atmosférickém tlaku, nebo odpovídající rozdíl tlaků, vztažený na jednotku vodorovné délky). Jedna strana roury je o $h=1{,}6\,\mathrm m$ výše než druhá a roura je na obou koncích zaplavená vodou po horní okraj. Vypočtěte tok vody rourou. Zkrácení vodorovné vzdálenosti konců při šikmém položení roury neuvažujte. (*Podle Charles Fitts, Groundwater Science.*)

*V tomto příkladě přepočítáváme na základě materiálových vlastností rozdíl výšek na tok vody. Snadnost příkladu tkví v tom, že podél celé roury předpokládáme konstantní fyzikální charakteristiky, a proto například hydraulický gradient počítáme z celé délky roury. V obecném případě musíme mít informaci ne o průměrných změnách hydraulické výšky, ale o změnách okamžitých. Proto je podíl nutno nahradit derivací (v jednorozměrném případě) nebo gradientem (ve vícerozměrném případě). Stejně se pracuje s Fickovým zákonem pro pohyb vody ve dřevě, roli písku hraje dřevo a roli rozdílu výšek hraje rozdíl koncentrací. Analogický je i Fourierův zákon, ale místo vody teče teplo a namísto rozdílu výšek pracujeme s rozdílem teplot.*

```{prf:example} Řešení
:class: dropdown
:nonumber:

Tok ($Q$) určíme vynásobením toku jednotkovou plochou ($q$) s obsahem průřezu roury ($S=\pi\left(\frac d2\right)^2$). Hydraulický gradient určíme z rozdílu výšek a vodorovné vzdálenosti, tj. $\frac{\mathrm dh}{\mathrm ds}=\frac hL$. Odsud pro velikost toku dostáváme
$$|Q|=\pi\left(\frac d2\right)^2K\frac hL=0{,}48\,\mathrm m^3/\mathrm{den}.$$
```
````

(pr-cv11-vlhkost-uvnitr-schnouci-desky)=
## Vlhkost uvnitř schnoucí desky

V desce tloušťky $20\,\mathrm{mm}$ je v určitém okamžiku koncentrace vody $$c(x)=80-0{,}4(x-10)^2,$$ kde $x$ je vzdálenost od levého povrchu v milimetrech a $c$ je v kilogramech na metr krychlový. Difuzní koeficient $D$ je konstantní.

1. Kde je koncentrace největší? Jaká je na površích?
1. Určete tok vlhkosti $J=-D\frac{\partial c}{\partial x}$. Kterým směrem teče voda v levé a kterým v pravé polovině desky?
1. Vypočtěte $-\frac{\partial J}{\partial x}$ a určete, zda deska vysychá.
1. Kde by se musela změnit úvaha, kdyby difuzní koeficient závisel na vlhkosti?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Největší je uprostřed, $c(10)=80$. Na površích je $c(0)=c(20)=80-0{,}4\cdot 100=40$ kilogramů na metr krychlový.
1. $\frac{\partial c}{\partial x}=-0{,}8(x-10)$, a proto $J=0{,}8D(x-10)$. Pro $x<10$ je tok záporný a voda teče doleva, pro $x>10$ je kladný a teče doprava. V obou případech teče k bližšímu povrchu.
1. $-\frac{\partial J}{\partial x}=-0{,}8D$. Podle bilance je to rovno $\frac{\partial c}{\partial t}$. Hodnota je záporná a ve všech místech stejná, deska tedy v tomto okamžiku vysychá všude stejně rychle.
1. V toku by $D$ záviselo na $c$, a tedy i na $x$. Při derivování toku bychom ho nesměli vytknout a místo $D\frac{\partial^2 c}{\partial x^2}$ by musela zůstat kvaziderivace $\frac{\partial}{\partial x}\left(D\frac{\partial c}{\partial x}\right)$.

```

(pr-cv11-veliciny-z-rovnice-vedeni-tepla)=
````{prf:algorithm} Veličiny z rovnice vedení tepla
:class: dropdown

V případech, kdy je nutno uvažovat vedení tepla (vysoké Biotovo číslo), postupujeme podle rovnice vedení tepla, kterou jsme na přednášce odvodili pro jednorozměrný případ ve tvaru
$$\varrho c \frac{\partial T}{\partial t}=\frac{\partial}{\partial x}\Bigl(\lambda\frac{\partial T}{\partial x}\Bigr).$$  Typickým případem vedení tepla v jedné dimenzi je vedení tepla ve stěně. 

Uvažujme jednorozměrnou úlohu s vedením tepla. Osa $x$ směřuje doprava, teplota v bodě $x$ a čase $t$ je $T(x,t)$ ve stupních Celsia. Tok tepla v čase $t$ a v bodě $x$ je $q(x,t)$ v joulech za sekundu. Kladný tok je ve směru osy $x$.
Podle Fourierova zákona je $$q=-\lambda \frac{\partial T}{\partial x}.$$

Budeme uvažovat jednorozměrný objekt, tyč nebo stěnu. Počáteční teplota je $0\,^{\circ}\mathrm{C}$, pravý konec udržujeme na této teplotě, levý konec ohříváme na $20\,^{\circ}\mathrm{C}$ a udržujeme na této teplotě. Ve zbytku tyče (stěny) se postupně nastolí rovnováha vlivem vedení tepla.

Vyjádřete následující veličiny a určete jejich znaménko.

1.  Rychlost, s jakou v daném místě a čase roste teplota jako funkce času.
1.  Rychlost, s jakou v daném místě a čase roste teplota jako funkce polohy, tj. jak rychle  roste teplota směrem doprava.
1.  Rychlost, s jakou klesá teplota jako funkce polohy, tj. směrem doprava.
1.  Rychlost, se kterou roste (směrem doprava) tok tepla jako funkce polohy.
1.  Rychlost, se kterou klesá (směrem doprava) tok tepla jako funkce polohy.

_Tato úloha je jednoduchá a vlastně není na počítání, ale jenom na ujasnění si toho, co derivace vyjadřují a kdy jsou kladné a kdy záporné. To je nutné znát při zadávání modelů do numerických simulací._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Shrneme si, co je možné očekávat během průběhu děje. U studené tyče ohřejeme levý konec a teplotu udržujeme, pravý konec udržujeme na nízké teplotě. Tyč se postupně ohřeje a pořád, během dosahování rovnováhy i po nastolení rovnováhy, bude blíž k teplému konci teplota vyšší. Směrem doprava tedy teplota bude klesat a tím směrem také poteče teplo. Po dosažení rovnováhy bude toto teplo stejné, jako energie, kterou musíme na ohřívaném konci dodávat a na ochlazovaném konci odebírat. Než však nastane rovnováha, musí se všechny části tyče prohřát na cílovou teplotu. To znamená, že při předávání tepla směrem k chladnějšímu konci musí část tepla zůstat v daném místě jako vnitřní energie a projeví se zvýšením teploty. Do dosažení rovnovážného stavu tyč vede teplo, ale každá část tyče předává dál jenom část tepla, protože další část použije na zvýšení své teploty. Proto platí, že čím více jsme napravo, tím méně tam teče tepla. 

1. Rychlost, s jakou v daném místě a čase roste teplota jako funkce času, je $\frac {\partial T}{\partial t}$ a tato derivace je v každém bodě kladná, protože tyč se ohřívá. Po čase se asi ustálí rovnováha a derivace bude nulová, teplota se přestane měnit. Měříme ve stupních Celsia za sekundu.
  $\left[\frac {\partial T}{\partial t}\right]={}^\circ\mathrm{C}\,\mathrm{s}^{-1}$
1. Rychlost, s jakou v daném místě a čase roste teplota jako funkce polohy, tj. jak rychle roste teplota směrem doprava, je $\frac {\partial T}{\partial x}$ a tato derivace je záporná, protože vlevo je horký konec a teplota směrem doprava klesá. Měříme ve stupních Celsia na metr.
    $\left[\frac {\partial T}{\partial x}\right]={}^\circ\mathrm{C}\,\mathrm{m}^{-1}$
1. Rychlost, s jakou klesá teplota jako funkce polohy, tj. směrem doprava, je $-\frac {\partial T}{\partial x}$ a tato veličina je kladná, protože vlevo je horký konec a teplota směrem doprava opravdu klesá. Měříme ve stupních Celsia na metr.
        $\left[-\frac {\partial T}{\partial x}\right]={}^\circ\mathrm{C}\,\mathrm{m}^{-1}$
1. Rychlost, se kterou roste (směrem doprava) tok tepla jako funkce polohy, je $\frac {\partial q}{\partial x}$. Teplo teče doprava a přitom se spotřebovává, protože se ohřívá tyč. Proto tok klesá a parciální derivace je záporná.
  Měříme v joulech za sekundu na metr.
          $\left[\frac {\partial q}{\partial x}\right]=\mathrm{J}\,\mathrm{s}^{-1}\,\mathrm{m}^{-1}$
1. Rychlost, se kterou klesá (směrem doprava) tok tepla jako funkce polohy, je $-\frac {\partial q}{\partial x}$ a tato veličina je kladná, což plyne z předchozího bodu a z toho, že jsme změnili znaménko. Tato veličina udává, kolik tepla za jednotku času ubude v toku na metrovém úseku tyče. Ze zákona zachování energie se toto teplo nemůže "ztratit", ale použije se na zvýšení teploty, což je právě obsahem rovnice vedení tepla. Měříme v joulech za sekundu na metr.
            $\left[-\frac {\partial q}{\partial x}\right]=\mathrm{J}\,\mathrm{s}^{-1}\,\mathrm{m}^{-1}$ 

```

````

(pr-cv11-odvozeni-rovnice-vedeni-tepla)=
````{prf:algorithm} Odvození rovnice vedení tepla v 1D
:class: dropdown

Zapište kvantitativně následující zákony.

1. Tok tepla (směrem doprava) je úměrný rychlosti, s jakou klesá teplota (směrem doprava).
1. Rychlost, s jakou v daném bodě ubývá tok tepla jako funkce polohy, je úměrná rychlosti, s jakou roste teplota v daném bodě jako funkce času. Teplo, které „ztratíme“ na toku, se projeví odpovídajícím zvýšením teploty.

Poté oba zákony spojte do jednoho vztahu a odvodíte rovnici vedení tepla v 1D. Ukažte, že pokud bude tyč homogenní, po nastolení rovnováhy bude teplota lineární funkcí polohy.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $q=-k_1\frac{\partial T}{\partial x}$, kde $k_1$ je konstanta úměrnosti a $-\frac{\partial T}{\partial x}$ udává, jak klesá teplota směrem doprava.
1. $-\frac{\partial q}{\partial x}=k_2\frac{\partial T}{\partial t}$, kde $k_2$ je konstanta úměrnosti a $\frac{\partial T}{\partial t}$ udává, jak roste teplota jako funkce času.

Spojením dostaneme
$$-\frac{\partial}{\partial x}\left(-k_1\frac{\partial T}{\partial x}\right)=k_2\frac{\partial T}{\partial t}$$
a po úpravě
$$k_2\frac{\partial T}{\partial t}=\frac{\partial}{\partial x}\left(k_1\frac{\partial T}{\partial x}\right).$$
Častěji se tato rovnice píše ve tvaru
$$\rho c\frac{\partial T}{\partial t}=\frac{\partial}{\partial x}\left(k_1\frac{\partial T}{\partial x}\right),$$
protože konstantu $k_2$ můžeme vyjádřit pomocí hustoty $\rho$ a měrné tepelné kapacity $c$.

V rovnovážném stavu je derivace podle času nulová. Pro homogenní tyč je $k_1$ konstanta, a proto $k_1\frac{\partial^2T}{\partial x^2}=0$. Druhá derivace podle $x$ je tedy nulová, což znamená, že $T$ je vzhledem k $x$ lineární.
```
````

(pr-cv11-kapkova-zavlaha)=
````{prf:algorithm} Divergence v 1D a snížení průtoku při kapkové závlaze
:class: dropdown

Při kapkové závlaze uvažujme trubici, která má podél své délky otvory a těmito otvory uniká voda k rostlinám. Víme, že na úseku 15 metrů se sníží průtok z $20$ litrů za minutu na $19$ litrů za minutu. Předpokládejme, že otvory pro zavlažování jsou rovnoměrně rozloženy podél celé délky. Jaká je lineární hustota zdrojů podél trubice?

*Tento příklad ukazuje, že změna v toku souvisí se zdroji. Pokles toku signalizuje, že voda někam mizí, což je v tomto případě žádoucí jev. Ztráta na průtoku je vlastně záporně vzatá divergence. V odvození rovnice kontinuity postupujeme stejně jako v tomto případě, jenom uvažujeme proměnné parametry (derivace místo podílu), trojrozměrný prostor (tři směry místo jednoho) a možnost, že změna toku může kromě zdrojů a spotřebičů být způsobena i akumulací.*

```{prf:example} Řešení
:class: dropdown
:nonumber:

Na úseku $15\,\mathrm m$ se „ztratí“ litr vody za minutu a tento litr se spotřebuje ve spotřebiči, tj. ve zdroji se zápornou vydatností. Vydatnost zdrojů je
$$\sigma=-\frac{1\,\mathrm l/\mathrm{min}}{15\,\mathrm m}=-0{,}067\,\mathrm l\,\mathrm m^{-1}\,\mathrm{min}^{-1}.$$
```
````

(pr-cv11-rovnice-vedeni-tepla-v-rovine)=
## Rovnice vedení tepla ve dvourozměrném materiálu

Teplota ve dvourozměrné desce pro $0\leq x\leq 10$ a $0\leq y\leq 10$ zachycené v určitém okamžiku termokamerou je popsána rovnicí
$$T(x,y)=2y^2+x^3.$$
Rozměry jsou v centimetrech, teplota ve stupních Celsia. (Formálně to nevychází, ale ke každému členu můžeme dodat konstantu, která rozměr opraví tak, aby výsledek opravdu vycházel ve stupních Celsia. Pro jednoduchost tuto komplikaci vynecháme.)

1. Vypočtěte gradient $\nabla T$  a tok tepla $-\lambda \cdot \nabla T.$
Součinitel tepelné vodivosti (pro jednoduchost s celými čísly a bez jednotky) je $\lambda=   \begin{pmatrix}
    5 & 1\\1&2
  \end{pmatrix}.$ 
1. Určete, zda na levém okraji desky ($x=0$) teče teplo dovnitř desky nebo z desky ven.
1. Vypočtěte divergenci toku tepla, tj. $\nabla\cdot(-\lambda \cdot \nabla T).$
1. V desce nejsou zdroje tepla. Ochlazuje se deska uprostřed, nebo otepluje?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Parciální derivace jsou
$$
\begin{aligned}
  \frac{\partial T}{\partial x}&=3x^2,\\
  \frac{\partial T}{\partial y}&=4y.\\
\end{aligned}
$$
Odsud dostáváme gradient $$\nabla T= \begin{pmatrix}
  3x^2 \\ 4y
\end{pmatrix}
$$
a tok tepla
$$ \vec q=-\lambda \nabla T=-(3x^2) \begin{pmatrix}   5 \\ 1 \end{pmatrix} -4y \begin{pmatrix} 1\\2   \end{pmatrix} =  \begin{pmatrix}   -15 x^2 -4y\\-3x^2-8y \end{pmatrix} . $$
1. Pro $x=0$  a $y>0$ je první komponenta toku záporná a teplo teče doleva, tj. ven z desky.
1. Divergence je
$$\nabla \cdot\vec q=\frac{ \partial}{\partial x} (-15x^2-4y)+\frac{\partial }{\partial y}(-3x^2-8y) = -30x-8.$$
1. Pro $x>0$ je tato divergence záporná a tok tepla slábne. To znamená, že se deska ohřívá. V každém místě a tedy i uprostřed. 
```

Příklad je co do matematického aparátu triviální (derivace polynomu a násobení matice $2\times2$ se sloupcovým vektorem), ale spojuje spoustu dovedností do řetězce, který už má reálné využití. Ve výpočtech je hlavně nutné  neztratit hlavní linii. Nesoustředit se na detaily, ale na to, co se vlastně počítá a jak na to.

* Výpočtem derivací teploty podle prostorových souřadnic vypočítáme, jak se mění teplota podél osy $x$ a podél osy $y$. Z toho poté určíme vektor (gradient), ukazující, kterým směrem teplota roste a jak intenzivní tento růst je. 
* Vynásobením gradientu záporným znaménkem a maticí se součinitelem tepelné vodivosti určíme, jakým směrem teče teplo a jak intenzivně. Tuto informaci budeme mít pro všechny body uvažované množiny a dosazením se můžeme podívat, jestli v jednom konkrétním bodě je tok do studované množiny nebo ven.
* Když máme tok, můžeme vypočítat divergenci a v každém bodě budeme mít informaci, zda tok v daném bodě slábne či zesiluje a jak intenzivně. 
* Pokud máme dodatečnou informaci, můžeme říci, na úkor čeho je zeslabování nebo zesilování toku realizováno. Pokud například nejsou zdroje a tok slábne, znamená to, že z toku se teplo "odpojuje a zůstává v materiálu" a to znamená, že v daném místě roste teplota.

(pr-cv11-difuzni-rovnice-v-rovine)=
## Difuzní rovnice ve 2D

\iffalse 

```{figure} tigr.jpg
Difuzní rovnice dokáže například objasnit i modelování chemických reakcí s přihlédnutím k prostorovému rozložení reagujících látek a jejich koncentrací. Jednou z aplikací je vysvětlení toho, proč jednotný mechanismus tvorby vzorů na srsti savců vede jednou k pruhům a jednou ke skvrnám na srsti. Dokážeme tak například lépe pochopit proces, jakým se geny přepisují do viditelných znaků. Podrobněji Murray: Mathematical biology nebo How the leopard gets its spots. Obrázek: pixabay.com
```

\fi 

V následujícím příkladě se trénuje rozepsání rovnice do souřadnic a posouzení, jestli je stacionární, se zdroji atd. To není vlastně žádná matematika ani počítání a dá se to odhalit na první pohled. Toto je také většinou jediné, co člověk s rovnicí dělá. Kromě toho ji už jenom "nacpe" do výpočetního prostředí.

Rozepište difuzní rovnici
$$\frac{\partial u}{\partial t}=\sigma+\nabla\cdot (D\nabla u)$$
ve dvourozměrném případě do kartézských souřadnic za předpokladu, že souřadné osy jsou ve vlastních směrech difuzní matice.

Okomentujte, jak předpoklady o vlastnostech materiálu a o modelovaném procesu (stacionárnost, existence či neexistence zdrojů, homogenita materiálu, stejné chování v různých směrech apod.) ovlivní výslednou rovnici.


```{prf:example} Řešení
:class: dropdown
:nonumber:

Difuzní rovnice ve 2D v kartézských souřadnicích má tvar
$$\frac{\partial u}{\partial t} = \sigma +
\frac{\partial }{\partial x}\left(D_x \frac{\partial u}{\partial x}\right)
+
\frac{\partial }{\partial y}\left(D_y \frac{\partial u}{\partial y}\right)
$$
Toto je nejobecnější tvar a bohužel také nejsložitější. Kdykoliv to jde, zjednodušujeme, co se dá. To se dá ovšem udělat pouze v případě některých speciálních vlastností studovaného systému.

* Obecný tvar má schopnosti zachytit i nestacionární děj, děj probíhající v různé časové okamžiky jinou intenzitou. Pokud nás zajímá jenom stacionární stav, kdy je hodnota stavové veličiny konstantní, můžeme rovnici zjednodušit předpokladem $$\frac{\partial u}{\partial t}=0$$
do tvaru 
$$0=\sigma +\frac{\partial }{\partial x}\left(D_x \frac{\partial u}{\partial x}\right) + \frac{\partial }{\partial y}\left(D_y \frac{\partial u}{\partial y}\right).$$
* Obecný tvar má díky přítomnosti zdrojů schopnosti zachytit i proces vzniku či zániku stavové veličiny. Pokud k tomuto nedochází, je rovnice bezzdrojová a můžeme ji zjednodušit předpokladem $$\sigma=0$$ do tvaru 
$$\frac{\partial u}{\partial t} =\frac{\partial }{\partial x}\left(D_x \frac{\partial u}{\partial x}\right) + \frac{\partial }{\partial y}\left(D_y \frac{\partial u}{\partial y}\right).$$
* Obecný tvar má díky přítomnosti dvou různých difuzních koeficientů $D_x$ a $D_y$ schopnosti zachytit chování materiálu, který má odlišné vlastnosti v odlišných směrech, anizotropii či ortotropii. Vždy však toto není potřeba. Někdy je materiál izotropní, tj. má ve všech směrech stejné vlastnosti. V tomto případě stačí uvažovat jediný difuzní koeficient $$D=D_x=D_y,$$ což rovnici zjednodušuje do tvaru
$$\frac{\partial u}{\partial t} =\sigma + \frac{\partial }{\partial x}\left(D \frac{\partial u}{\partial x}\right) + \frac{\partial }{\partial y}\left(D \frac{\partial u}{\partial y}\right).$$
* Pro konstantní difuzní koeficient je možno difuzní členy zjednodušit pomocí pravidla pro derivaci konstantního násobku, tj.
$$ \frac{\partial }{\partial x}\left(D_x \frac{\partial u}{\partial x}\right) = D_x \frac{\partial^2 u}{\partial x^2} $$
a analogicky pro další proměnné. Výraz na levé straně se nazývá kvaziderivace, výraz napravo je násobkem druhé derivace. Tento matematický předpoklad prakticky odpovídá homogennímu materiálu, ve kterém je lineární konstitutivní zákon. Rovnice poté má tvar
$$\frac{\partial u}{\partial t} =\sigma + D_x \frac{\partial^2 u}{\partial x^2} + D_y \frac{\partial^2 u}{\partial y^2}.$$

Jednotlivé varianty je pochopitelně možné kombinovat. Například stacionární rovnice v homogenním izotropním prostředí má derivaci podle času nulovou, stejné difuzní koeficienty v obou směrech a díky homogenitě a linearitě je možné kvaziderivace napsat jako druhé derivace, tj. rovnice má tvar
$$0 =\sigma + D \frac{\partial^2 u}{\partial x^2} + D \frac{\partial^2 u}{\partial y^2}.$$

```

(pr-cv11-stacionarni-vedeni-tepla-linearni-material)=
````{prf:algorithm} Stacionární vedení tepla, lineární materiál
:class: dropdown

Tento a následující příklad jsou jenom reformulace příkladů, kterým jsme se věnovali ve cvičení s integrálem. Nyní to stejné jenom s jiným názvoslovím a aparátem difuzní rovnice. Abychom viděli, že to stejné "vypadne" i z obecného modelu.

Najděte rozložení teploty v homogenní stěně při stacionárním vedení tepla a v materiálu s lineární materiálovou odezvou (koeficient tepelné vodivosti je konstantní).
Jinými slovy, najděte všechny funkce splňující
$$\frac{\partial}{\partial x} \left(k \frac{\partial T}{\partial x}\right)=0$$
pro $T=T(x)$ a $k\in \mathbb R^+$.

_Poznámka: Výsledek se dá použít i pro stěnu složenou z různých vrstev. Postupuje se tak, že se jednotlivé vrstvy nahradí ekvivalentními vrstvami z jednoho materiálu. Například vrstva z materiálu s polovičním koeficientem tepelné vodivosti se nahradí vrstvou, která je dvojnásobně silná._

_Poznámka: Na stejnou úlohu se stejnou rovnicí a stejným řešením vede například proudění podzemní vody ve zvodni s napjatou hladinou (představou může být podzemní voda protékající půdou a shora i zdola ohraničená nepropustnou vrstvou)._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Rovnici můžeme vydělit konstantou $k$.

Po výpočtu integrálu dostáváme $$ \frac{\partial T}{\partial x}=C_1$$
a dále $$T=C_1x+C_2.$$ Teplota se mění lineárně. Dvě konstanty se určí pomocí dvou teplot na hranicích stěny.

```

````

(pr-cv11-stacionarni-vedeni-tepla-nelinearni-material)=
````{prf:algorithm} Stacionární vedení tepla, nelineární materiál
:class: dropdown

Najděte rozložení teploty v homogenní stěně při stacionárním vedení
tepla a v materiálu s nelineární materiálovou odezvou (koeficient
tepelné vodivosti není konstantní).  Použijte lineární závislost
koeficientu tepelné vodivosti na teplotě.  Jinými slovy, najděte
všechny funkce splňující
$$\frac{\partial}{\partial x} \left(k \frac{\partial T}{\partial x}\right)=0$$
pro $T=T(x)$ a $k=a+bT$, $a,b\in \mathbb R$.

_Poznámka: Výpočet necháme kvalitativní, abychom viděli, že teplotní profil ve stěně není lineární. Pro užitečnost v inženýrských aplikacích je vhodné přidat okrajové podmínky a vyjádřit řešení pomocí parametrů v těchto okrajových podmínkách. To jsou typicky teploty na jednotlivých stranách stěny._

_Poznámka: Na stejnou úlohu se stejnou rovnicí a stejným řešením, pouze pro $a=0$, vede například proudění podzemní vody ve zvodni s volnou hladinou. Na rozdíl od předchozího příkladu chybí horní nepropustná vrstva._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Po výpočtu integrálu dostáváme
$$(a+bT)\frac{\partial T}{\partial x}=C_1$$
a rovnici řešíme jako diferenciální rovnici se separovanými proměnnými.
Odseparováním získáme
$$(a+bT)\mathrm dT=C_1\mathrm dx$$
a integrací obdržíme
$$aT+\frac 12bT^2 = C_1x+C_2.$$
Řešením je
parabola otočená naležato. Dvě konstanty se určí pomocí teplot na hranicích stěny. Pro správný profil je nutné si vybrat
správnou část paraboly tak, aby teplota zůstala mezi teplotami na
krajích stěny.
```

````

(pr-cv11-zebro-chladice)=
````{prf:algorithm} Stacionární vedení tepla v žebru chladiče
:class: dropdown

Příklad je ukázka, že i když je náš svět trojrozměrný, někdy je možné dimenzi úloh redukovat. Třeba i tak, že se nějaká věc započítá méně přirozeným způsobem. Modelový příklad je žebro chladiče. Dvojrozměrné nebo trojrozměrné (podle toho, bereme-li ho jako placku nebo jako těleso). Teplo se předává plochou žebra do okolí. Kdybychom chtěli studovat žebro jednodimenzionálně ve směru od součástky ven, můžeme předávání tepla do okolí modelovat tak, že podél žebra jsou spotřebiče, které teplo ze žebra odstraňují. Výkon těchto spotřebičů souvisí s teplotou. Vede to na jednoduchou jednodimenzionální rovnici, se kterou se v numerických výpočtech manipuluje lépe, než s rovnicí dvoudimenzionální.

\iffalse 

```{figure} chladic.jpg
pixabay.com
```

\fi 

Výjimečně jsme nuceni do rovnice vedení tepla zahrnout i zdroje. 
Modelujte vedení tepla v žebru chladiče. Úlohu uvažujte jako
jednorozměrnou, materiál homogenní izotropní s konstantní tepelnou
vodivostí. Kolem chladiče proudí vzduch o teplotě $T_0$ a chladič
ztrácí teplo rychlostí úměrnou rozdílu teploty žebra v daném místě a
teploty okolního vzduchu. (Koeficient úměrnosti je dán koeficientem přestupu tepla a šířkou žebra.) Uvažujte stacionární děj.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Pokud použijeme předpoklad stacionárnosti a to, že zdroje jsou záporné a jejich výkon je úměrný rozdílu teplot, má rovnice následující tvar.

$$0=-h(T-T_0)+\frac{\mathrm d}{\mathrm dx}\left(\lambda \frac{\mathrm dT}{\mathrm dx}\right)$$

Homogenita a nezávislost $\lambda$ na teplotě umožňují použít druhou derivaci namísto kvaziderivace.

$$0=-h(T-T_0)+\lambda \frac{\mathrm d^2 T}{\mathrm dx^2}$$

Ke stejnému závěru je možné dojít i přesnou analýzou ve 3D, viz Cengel, Heat transfer, kapitola 3–6 Heat transfer from finned surfaces.

```

````

(pr-cv11-pokles-hladiny-podzemni-vody)=
````{prf:algorithm} Pokles hladiny podzemní vody při ustáleném rovinném proudění
:class: dropdown

Stavovou veličinou pro popis podzemní vody je *piezometrická hladina* $h$ měřená v metrech (hrubá představa může být hladina spodní vody, nebo v případě, že je shora ohraničení nepropustnou vrstvou, hladina, kam by vystoupila voda ve vrtu). Prostor, kde voda teče, se nazývá *zvodeň* (aquifer). Proudění řídí *Darcyho zákon*, který vyjadřuje, že *filtrační rychlost* $v_f$ podzemní vody je úměrná sklonu piezometrické hladiny, tj. rychlosti, s jakou klesá piezometrická hladina jako funkce $x$.

1. Zapište Darcyho zákon kvantitativně pomocí derivace piezometrické hladiny.
1. Tok je dán součinem filtrační rychlosti a obsahu plochy kolmo na rychlost. Uvažujte obdélníkovou plochu $h\times 1$, která je na výšku přes celou zvodnělou vrstvu $h$ a na šířku má jednotkovou délku. Vynásobte její obsah filtrační rychlostí a dostanete *průtok na jednotku šířky*, označovaný $q$. Pro ustálené proudění je $q$ konstantní.
1. Výsledný vztah chápejte jako diferenciální rovnici s neznámou funkcí $h(x)$. Jejím řešením najdete křivku snížení hladiny podzemní vody v podélném profilu.

(*Podle Dana Říhová a Jana Marková, Poznámky k přednáškám z Hydrauliky, přednáška č. 9.*)

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $v_f=-k\frac{\mathrm dh}{\mathrm dx}$
1. $q=-kh\frac{\mathrm dh}{\mathrm dx}$
1. Separujeme proměnné, $q\,\mathrm dx=-kh\,\mathrm dh$, a integrujeme, $qx=-\frac k2h^2+C$. V souřadnicích, kdy osa $x$ směřuje doprava a $h$ nahoru, se jedná o parabolu „otočenou vrcholem směrem doprava“.
```
````

(pr-cv11-studna-s-volnou-hladinou)=
````{prf:algorithm} Studna s volnou hladinou
:class: dropdown

\iffalse

```{figure} well.png
Studna s volnou hladinou. Zdroj: http://ecoursesonline.iasri.res.in
```

\fi

Uvažujme diferenciální rovnici $q=-kh\frac{\mathrm dh}{\mathrm dx}$ z předchozí úlohy. Tentokrát budeme studovat studnu s volnou hladinou. (Zjednodušeně, voda ve studni je na úrovni hladiny podzemní vody. Studna nevznikla navrtáním nepropustné vrstvy, kdy by byla voda natlakovaná a vystoupila do výšky odpovídající tomuto tlaku.) Je-li studna čerpána konstantní rychlostí $Q$, je tok na jednotku délky na kružnici o poloměru $x$ roven $q=-\frac{Q}{2\pi x}$ (voda teče dovnitř, tj. ve směru, ve kterém klesá $x$). Dosaďte tento vztah do rovnice a rovnici vyřešte s počáteční podmínkou $h(R)=H$, kde $H$ odpovídá hladině vody ve studni a $R$ je poloměr studny (na obrázku $h_w$ a $r_w$). Dostanete rovnici *snížení hladiny v okolí studny* čerpané rychlostí $Q$ (depresní křivka).

(*Volně podle Dana Říhová a Jana Marková, Poznámky k přednáškám z Hydrauliky, přednáška č. 9. Analogickým způsobem se počítají [tepelné ztráty při prostupu tepla válcovou stěnou](https://youtu.be/rvyogmaUmUQ).*)

```{prf:example} Řešení
:class: dropdown
:nonumber:

$$
\begin{aligned}
  -\frac{Q}{2\pi x}&=-kh\frac{\mathrm dh}{\mathrm dx}\\
  \frac{Q}{2\pi}\int\frac{\mathrm dx}{x}&=k\int h\,\mathrm dh\\
  \text{obecné řešení: }\frac{Q}{\pi}\ln x&=kh^2+C\\
  \text{z počáteční podmínky: }C&=\frac{Q}{\pi}\ln R-kH^2\\
  \text{po dosazení a úpravě: }\frac{Q}{k\pi}\ln\frac xR&=h^2-H^2
\end{aligned}
$$
Tento vztah umožňuje například navrhnout průměr studny, odhadnout vydatnost studny, nebo pomocí odčerpávaného vrtu a menších pomocných vrtů sledujících pokles hladiny v okolí odčerpávaného vrtu stanovit filtrační součinitel $k$. Jeho využití je však mnohem rozmanitější, umožňuje vypočítat poměry ve stavebních jámách a v jejich okolí. To je užitečné například při odhadu, kolik vody se hromadí ve výkopu. Dále dokážeme odhadnout vliv stavební jámy na hydrologické poměry v okolí a tyto poměry přizpůsobovat našim potřebám. Častou aplikací je například hydraulická clona (soustava prvků rozmístěných a provozovaných tak, aby nedocházelo k šíření kontaminace z chemické výroby do vodárensky využívaných vod).
```
````

(pr-cv11-rovnice-podzemni-vody-v-ruznych-podminkach)=
````{prf:algorithm} Rovnice podzemní vody
:class: dropdown

Stavovou veličinou je opět *piezometrická hladina* $h$. Tok podzemní vody ve dvoudimenzionální horizontální zvodni, kdy zanedbáváme vertikální tok, popisuje *průtok na jednotku šířky* $\vec q$, který má směr toku a velikost vyjadřuje v metrech krychlových na metr za den, kolik vody proteče za jednotku času jednotkovou délkou kolmo na směr toku.

\iffalse

```{figure} conaq.jpg
Řez zvodní s napjatou hladinou (výška zavodněné části je dána vzdáleností mezi nepropustnými vrstvami). Zdroj: Jacob Bear, https://www.interpore.org/
```

```{figure} phraq.jpg
Řez zvodní s volnou hladinou (výška zavodněné části je rovna rozdílu mezi piezometrickou výškou a dolní nepropustnou vrstvou). Zdroj: Jacob Bear, https://www.interpore.org/
```

\fi

Zapište pomocí vhodných veličin, operátorů a rovnic následující vztahy, zákony nebo pozorování, odpovězte na otázky a splňte úkoly.

1. *Darcyho zákon vyjádřený pro celou zvodeň (od povrchu k nepropustnému podloží)*: Průtok na jednotku šířky, $\vec q$, má v izotropním prostředí směr maximálního poklesu piezometrické hladiny a co do velikosti je úměrný tomuto poklesu. Koeficient úměrnosti se nazývá koeficient průtočnosti nebo transmisivita a označuje se $T$.
1. Jak zpravidla modifikujeme předchozí odpověď, pokud zvodeň není izotropní a má v různých směrech různé vlastnosti?
1. Často pracujeme s veličinou *filtrační rychlost* $\vec v_f$, která udává, jaký objem proteče jednotkovou plochou kolmo na směr proudění za jednotku času. Jaký bude vztah mezi $\vec v_f$ a $\vec q$? Uvažujte pouze speciální případ, kdy je $\vec v_f$ konstantní v celé tloušťce zvodnělé vrstvy $b$. (Tloušťka zvodnělé vrstvy $b$ je u proudění s volnou hladinou rovna vzdálenosti piezometrické hladiny od dolní nepropustné vrstvy a u proudění mezi nepropustnými vrstvami rovna vzdálenosti těchto vrstev.)
1. *Zákon zachování pro vodu*: Množství vody v daném místě (v metrech krychlových vody na metr čtvereční povrchu zvodně) označte $v$. Rychlost, s jakou se kumuluje voda v daném místě v kubických metrech (vody) na čtvereční metr (povrchu zvodně) za den, tj. derivace $v$ podle času, je součtem vydatnosti zdrojů v tomto místě ($\sigma$, ve stejných jednotkách, může se jednat například o zasakování srážek) a rychlosti, s jakou v daném místě klesá tok $\vec q$. Vyjádřete tento zákon kvantitativně pomocí vhodné rovnice.
1. Objem vody v podzemí souvisí s hladinou podzemní vody. *Zásobnost* $S_s$ udává, jaký objem vody se uvolní na metru čtverečním povrchu zvodně, pokud se piezometrická hladina v tomto místě sníží o jednotku. U zvodně s volnou hladinou je tato veličina dána zejména pórovitostí půdy nebo horniny, u zvodně s napjatou hladinou souvisí se stlačitelností, a proto je v tomto případě zásobnost velmi malá. Jaká je jednotka takto definované zásobnosti a jak souvisí rychlost, s jakou roste objem vody v daném místě zvodně, s rychlostí, s jakou roste piezometrická hladina v tomto místě?
1. Předchozí odpovědi spojte do rovnice podzemní vody v anizotropním prostředí.

*Podle Jacob Bear, Modeling Groundwater Flow and Pollution a Charles Fitts, Groundwater Science.*

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\vec q=-T\nabla h$, kde $T$ je koeficient průtočnosti a $-\nabla h$ je vektor mířící ve směru nejrychlejšího poklesu piezometrické hladiny $h$ a vyjadřující rychlost tohoto poklesu.
1. $T$ je matice $2\times 2$.
1. $\vec q=b\vec v_f$
1. $\frac{\partial v}{\partial t}=\sigma-\mathop{\mathrm{div}}\vec q$
1. Zásobnost je vlastně změna objemu (vody) na jednotkovou plochu (zvodně) vyvolaná jednotkovou změnou délky (změna piezometrické hladiny), tj. derivace $\frac{\mathrm dv}{\mathrm dh}=S_s$, a jednotkově vychází bez rozměru. Po vynásobení rychlostí, s jakou se mění piezometrická výška, a po využití derivace složené funkce dostáváme $\frac{\mathrm dv}{\mathrm dt}=S_s\frac{\mathrm dh}{\mathrm dt}$. Protože $v$ a $h$ jsou i funkcemi proměnných $x$ a $y$, které jsou nezávislé na čase, stačí pro korektní zápis použít parciální derivace, $\frac{\partial v}{\partial t}=S_s\frac{\partial h}{\partial t}$.
1. $S_s\frac{\partial h}{\partial t}=\sigma-\mathop{\mathrm{div}}\left(-T\nabla h\right)$, tj. $S_s\frac{\partial h}{\partial t}=\sigma+\mathop{\mathrm{div}}\left(T\nabla h\right)$.
```
````

(pr-cv11-rovinne-proudeni-podzemni-vody)=
````{prf:algorithm} Rovinné proudění podzemní vody podruhé
:class: dropdown

Prozkoumáme podruhé rovinné proudění, kterému jsme se věnovali v úloze o poklesu hladiny podzemní vody.

1. Rovnici podzemní vody ve 2D rozepište do složek. Uvažujte pro jednoduchost izotropní prostředí (transmisivita je skalární veličina, tj. ne matice, a voda teče ve směru spádu piezometrické hladiny).
1. Napište rovnici z předchozího bodu pro *stacionární* případ *bez zdrojů* a pro případ, že funkce $h$ nezávisí na $y$. Uvažujte homogenní prostředí a zvodeň s volnou hladinou a vodorovnou dolní nepropustnou vrstvou, kde volíme nulovou hladinu $h$ (tj. transmisivita je tvaru $T=kh$, kde $k$ je reálné číslo, ne funkce proměnných $x$ a $y$).
1. Ukážeme, že rovnice se dá vyřešit i bez znalosti řešení diferenciálních rovnic. Upravte vztah z předchozího bodu použitím zřejmé identity $(h^2)'=2hh'$ pro $h$ jako funkci proměnné $x$, kde čárka značí derivaci podle $x$. Výsledkem bude podmínka, kterou musí splňovat funkce $h^2$, a odsud již najdete hledanou křivku snížení piezometrické hladiny. (Pokud je $h$ závislé jenom na $x$, plocha ohraničující zvodnělou vrstvu se z bočního pohledu promítne do křivky.)

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $S_s\frac{\partial h}{\partial t}=\sigma+\frac{\partial}{\partial x}\left(T\frac{\partial h}{\partial x}\right)+\frac{\partial}{\partial y}\left(T\frac{\partial h}{\partial y}\right)$
1. Protože máme uvažovat stacionární případ, funkce $h$ nezávisí na $t$. Podle předpokladu nezávisí ani na $y$. Proto platí $h=h(x)$, tj. derivace $h$ podle $t$ a podle $y$ jsou nulové. Protože nemáme uvažovat zdroje, je $\sigma$ také nulové. Protože máme uvažovat homogenní případ a $T=kh$, můžeme konstantu $k$ dát před derivaci. Rovnice má tvar $0=k\frac{\partial}{\partial x}\left(h\frac{\partial h}{\partial x}\right)$ anebo stručněji $0=k(hh')'$.
1. Platí $hh'=\frac12(h^2)'$ a po dosazení $0=k\left(\frac12(h^2)'\right)'$. Po vydělení rovnice konstantou $k$ a vynásobení faktorem $2$ dostaneme $0=(h^2)''$. Druhá derivace funkce $h^2$ tedy musí být nula. Proto je $h^2$ nutně lineární funkcí proměnné $x$, tj. existují konstanty $C_1$ a $C_2$ tak, že platí $h^2=C_1x+C_2$. Křivka odpovídá výsledku úlohy o poklesu hladiny, kde je $h^2=\frac{-2q}kx+\text{const}$.
```
````

(pr-cv11-okrajove-podminky-pro-vedeni-tepla)=
## Okrajové podmínky pro rovnici vedení tepla

  K modelu stěny pomocí rovnice vedení tepla je ještě nutné přidat podmínky související s počátečním stavem (počáteční podmínky) a s chováním na okrajích (okrajové podmínky).

  Nechť stěna je na intervalu $x\in[0,L]$, $x=0$ je vnitřní okraj a $x=L$ je vnější okraj. Výraz $-k\frac{\partial T}{\partial x}$ udává tok tepla ve směru osy $x$. Tok ve směru osy $x$ má kladné znaménko. Naformulujte okrajové podmínky v následujících scénářích.

1.  Zvenku dokonale izolovaná stěna. Na hranici $x=L$ nedochází k toku tepla.
1.  Vnitřní část stěny je udržovaná na konstantní teplotě $T=23^\circ \mathrm C$.
1.  Stěna je zvenku osvětlená a zahřívaná Sluncem. Na vnější hranici je konstantní tok tepla směrem do stěny.
1.  Stěna je zvenku ochlazována prouděním vzduchu. Tok tepla mezi stěnou a okolím je úměrný rozdílu teplot stěny a okolí.
1.  Stěna je zevnitř ohřívána prouděním vzduchu od radiátorů. Tok tepla mezi stěnou a okolím je úměrný rozdílu teplot stěny a okolí.

_Zpracováno podle Cengel: Mass and heat transfer._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li podmínka na teplotu, figuruje v matematické formulaci $T$ vypočtená v bodě $x=0$ nebo $x=L$ podle toho, jedná-li se o vnitřní nebo vnější část stěny. 
$T$ je funkce polohy, tj. $T=T(x).$ Je-li podmínka na tok, figuruje v matematické formulaci tok ve tvaru $-k\frac{\partial T}{\partial x}$, opět vypočtená v jednom z krajních bodů.

1.  Nulový tok pro $x=L$ znamená $-k\frac{\partial T}{\partial x}(L)=0$, což je ekvivalentní $\frac{\partial T}{\partial x}(L)=0.$
1.  Teplota 23 stupňů pro $x=0$ znamená $T(0)=23$
1.  $-k\frac{\partial T}{\partial x}(L)=-Q$, kde $Q$ je teplo za jednotku času dodané ze Slunce. Jedná se o výkon Slunce dopadající na stěnu vynásobený koeficientem absorpce, protože část tepelného výkonu se odráží. Záporné znaménko je proto, že teplo teče do stěny, tj. proti směru osy $x$.
1.  $-k\frac{\partial T}{\partial x}(L)=h(T(L)-T_{\text{okolí}})$, kde $h$ je koeficient přestupu tepla.
1.  $-k\frac{\partial T}{\partial x}(0)=h(T_{\text{místnost}}-T(0))$, kde $h$ je koeficient přestupu tepla.

Všimněte si, že poslední dvě podmínky se liší znaménkem u $T$. To proto, že v jednom případě je kladný směr toku tepla do materiálu a jednou z materiálu. Pokud chceme mít popis jednotný, nebo nezávislý na zvolené souřadné soustavě, formulujeme podmínky pro tok tepla ven z materiálu. Tento tok získáme tak, že tok tepla vynásobíme skalárně s jednotkovým vektorem směřujícím ven z materiálu kolmo na jeho povrch. V tomto případě by pro tok ze stěny do místnosti bylo $k\frac{\partial T}{\partial x}(0)=h(T(0)-T_{\text{místnost}})$. Tento tok by byl záporný, protože ve skutečnosti teplo uniká z místnosti stěnou ven.

```

Výpočet za člověka udělají počítače, ale slovní interpretaci ani kontrolu, že je model relevantní a nemá popletená znaménka, za člověka nikdo neudělá. Používáme postup všeobecně přijímaný ve fyzikálních modelech. To však někdy nekoresponduje s výpočetními nástroji. Například ANSYS, nejpoužívanější program na výpočet modelů typu rovnice vedení tepla, používá pro zadání okrajových podmínek nikoliv tok ven z tělesa, ale tok dovnitř tělesa. Tedy pro fyzika a výpočtáře mají tyto podmínky opačné znaménko. Proto je potřeba vědět, co se počítá, jak se systém chová, jak se to projeví na jeho vlastnostech a potom zkontrolovat, jestli to tak vychází i ve výpočetním modelu, jestli nepočítáme něco nesmyslného.
