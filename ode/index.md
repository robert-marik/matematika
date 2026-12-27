# Diferenciální rovnice

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Dílec s vlhkostí $30\,\%$ schne v sušárně, kde se vlhkost dřeva ustálí na $10\,\%$. Po pěti dnech má $20\,\%$. Kdy bude mít $12\,\%$ a bude možné ho opracovat?

Po této přednášce budete umět

* zapsat slovní popis děje jako diferenciální rovnici,
* vyřešit jednoduchou rovnici separací proměnných,
* poznat bez řešení, kde se děj ustálí a zda je rovnováha stabilní,
* spočítat přibližné řešení Eulerovou metodou, na které stojí simulační programy.
```

https://youtu.be/gU6ClJwLFs0

## Od slovního popisu k rovnici

https://youtu.be/GSjgp7FGvVw

Nabízí se rychlá odpověď. Za pět dní ubylo $10\,\%$, zbývá $8\,\%$, budou to tedy ještě čtyři dny. Tato odpověď je špatně. Předpokládá totiž stálou rychlost schnutí, a dřevo ke konci schne pomaleji než na začátku.

Lepší předpoklad zní: *rychlost schnutí je úměrná tomu, o kolik je dílec vlhčí než rovnovážný stav*. Označíme

* $u(t)$ vlhkost dílce v procentech po $t$ dnech,
* $10\,\%$ rovnovážnou vlhkost, která odpovídá vzduchu v sušárně,
* $k$ kladnou konstantu úměrnosti s jednotkou $\text{den}^{-1}$.

Rychlost změny je derivace. Vlhkost klesá, a proto píšeme znaménko minus,

$$\frac{\mathrm du}{\mathrm dt}=-k(u-10),\qquad u(0)=30.$$ (ode-suseni)

Neznámou v této rovnici není číslo, ale celá funkce $u(t)$. Známe pravidlo, podle kterého se funkce mění, a hledáme její průběh.

```{prf:definition} Diferenciální rovnice
:nonumber:
 *Obyčejnou diferenciální rovnicí prvního řádu rozřešenou vzhledem
k derivaci* (stručněji též diferenciální rovnicí, DR) s neznámou $y$
rozumíme rovnici tvaru 

$$ \frac{\mathrm{d}y}{\mathrm{d}x}=\varphi(x,y)$$ (r1)

kde $\varphi$ je funkce dvou proměnných.
```

V rovnici {eq}`ode-suseni` je nezávislou proměnnou čas a hledanou funkcí vlhkost. Samotná rovnice k předpovědi nestačí. Stejným pravidlem se řídí dílec, který měl na začátku $30\,\%$, i dílec s $50\,\%$. Musíme znát také výchozí stav.

```{prf:definition} Počáteční podmínka, Cauchyova úloha
:nonumber:
 Nechť $x_0$, $y_0$ jsou reálná čísla. Úloha najít
řešení rovnice {eq}`r1` 
$$  \frac{\mathrm{d}y}{\mathrm{d}x}=\varphi(x,y), $$ které splňuje zadanou *počáteční podmínku*

$$  y(x_0)=y_0 $$ (r2)

se nazývá *počáteční* (též *Cauchyova*) *úloha*. 

Řešení Cauchyovy úlohy nazýváme též *partikulárním řešením
rovnice*. Graf libovolného partikulárního řešení se nazývá *integrální
křivka*.
```

Rovnice má nekonečně mnoho řešení. Zpravidla se dají zapsat jedním vzorcem s konstantou $C$, kterému říkáme *obecné řešení*. Počáteční podmínka určí hodnotu $C$ a vybere jediné, *partikulární* řešení.

### Stejná rovnice, jiný děj

https://youtu.be/UaSCLmV_g4o

|Děj|Slovní popis|Rovnice|
|:---|:---|:---|
|chladnutí výlisku na teplotu haly $T_0$|rychlost je úměrná rozdílu teplot|$\frac{\mathrm dT}{\mathrm dt}=-k(T-T_0)$|
|formaldehyd z nového nábytku v nevětrané místnosti|rychlost je úměrná tomu, co chybí do rovnovážné koncentrace $c_r$|$\frac{\mathrm dc}{\mathrm dt}=k(c_r-c)$|
|rozpad radioaktivní látky|rychlost je úměrná zbývajícímu množství|$\frac{\mathrm dy}{\mathrm dt}=-\lambda y$|

První rovnici známe z přednášky o rychlosti změny. Ve druhé veličina roste, protože $c<c_r$. Po vytknutí minus jedničky má ale stejný tvar jako rovnice schnutí. Kdo umí vyřešit jednu z nich, umí vyřešit všechny.

Zákon úměrnosti dodává fyzika, chemie nebo měření. Matematika z něj vyvodí důsledky, které porovnáme se skutečností.

## Směrové pole: řešení nakreslené bez výpočtu

https://youtu.be/OgzYhnGj34I

manimp:Slope_field|Směrové pole diferenciální rovnice dává představu o chování řešení této rovnice.

Rovnice přiřazuje každému bodu roviny číslo, a to směrnici řešení, které tímto bodem prochází. V každém bodě tedy můžeme nakreslit krátkou úsečku se správným sklonem. Vznikne *směrové pole*. Graf řešení je křivka, která se těchto úseček v každém bodě dotýká. Počáteční podmínka říká, ze kterého bodu vyjdeme.

```{figure} suseni_pole.png
Směrové pole rovnice schnutí a řešení pro různé počáteční vlhkosti. Tučná křivka vychází z hodnoty 30 %.
```

Z obrázku čteme bez počítání:

* Daleko od rovnováhy jsou úsečky strmé, blízko ní téměř vodorovné. Schnutí se proto ke konci zpomaluje.
* Vlhkost $10\,\%$ se nemění.
* Dílec sušší než $10\,\%$ vlhkost přijímá.
* Všechny křivky míří ke stejné hodnotě.
* Křivky se neprotínají. Z jednoho výchozího stavu vede jediný průběh.

## Řešení separací proměnných

https://youtu.be/NNQADiRyTEA

```{prf:definition} ODE se separovanými proměnnými
:nonumber:
 Diferenciální rovnice tvaru

$$    \frac{\mathrm dy}{\mathrm dx}=f(x)g(y) $$ (ODE-S)

kde $f$ a $g$ jsou funkce spojité na (nějakých) otevřených intervalech
se nazývá *obyčejná diferenciální rovnice se separovanými proměnnými.*
```

Pravá strana je tedy součinem dvou částí. V jedné je jen $x$, ve druhé jen $y$. Tak je tomu i u schnutí, kde je $f(t)=-k$ a $g(u)=u-10$.

**Příklad:** Rovnice $$y'+xy +xy^2=0$$ je rovnicí se separovanými
  proměnnými, protože je možno ji zapsat ve tvaru $$y'=-xy(y+1).$$
  Rovnice $$y'=x^2-y^2$$ není rovnice se separovatelnými proměnnými.

**Postup řešení**

1.  Má-li algebraická rovnice $g(y)=0$ řešení $k_1$, $k_2$, …, $k_n$,
    jsou konstantní funkce $y\equiv k_1$, $y\equiv k_2$, …,
    $y\equiv k_n$ řešeními rovnice.

2.  Pracujme na intervalech, kde $g(y)\neq 0$ a odseparujeme proměnné.
    $$          \frac{\mathrm{d}y}{g(y)}=f(x)\mathrm{d}x$$

3.  Získanou rovnost integrujeme. Tím získáme obecné řešení v implicitním tvaru.
    $$           \int \frac{\mathrm{d}y}{g(y)}=\int f(x)\mathrm{d}x+C$$

4.  Pokud je zadána počáteční podmínka, je možné ji na tomto místě
    dosadit do obecného řešení a určit hodnotu konstanty $C$. Tuto
    hodnotu poté dosadíme zpět do obecného řešení a obdržíme řešení
    *partikulární*.

5.  Pokud je to možné, převedeme řešení (obecné nebo partikulární) do
    explicitního tvaru (vyjádříme odsud $y$).

Při tomto postupu pracujeme s $\mathrm dy$ a $\mathrm dx$ jako se samostatnými činiteli. Každá proměnná skončí na své straně a obě strany integrujeme.

**Příklad.** Vyřešte počáteční úlohu $y'=2xy$, $y(0)=3$.

**Řešení.** Konstantní řešení $y=0$ nesplňuje počáteční podmínku. Pro $y\neq 0$ proměnné oddělíme a integrujeme,
$$\frac{\mathrm dy}{y}=2x\,\mathrm dx,\qquad \ln|y|=x^2+C.$$
Dosadíme $x=0$ a $y=3$. Vychází $C=\ln 3$. Řešení je v okolí počáteční podmínky kladné a absolutní hodnotu můžeme vynechat,
$$\ln y=x^2+\ln 3,\qquad y=e^{x^2+\ln 3}=3e^{x^2}.$$
Zkouška: $y'=3e^{x^2}\cdot 2x=2xy$ a $y(0)=3$. Obecné řešení je $y=Ce^{x^2}$.

### Jak dlouho schne dílec

**Příklad.** Vyřešte rovnici {eq}`ode-suseni`, z údaje $u(5)=20$ určete $k$ a zjistěte, kdy vlhkost klesne na $12\,\%$.

**Řešení.** Oddělíme proměnné a integrujeme,
$$\frac{\mathrm du}{u-10}=-k\,\mathrm dt,\qquad \ln|u-10|=-kt+C.$$
Pro $t=0$ je $u=30$, a proto $C=\ln 20$. Vlhkost je stále nad $10\,\%$ a absolutní hodnota není potřeba. Odlogaritmováním dostaneme
$$u-10=e^{-kt+\ln 20}=20e^{-kt},\qquad u(t)=10+20e^{-kt}.$$

Po pěti dnech je $20=10+20e^{-5k}$, tedy $e^{-5k}=\frac12$ a
$$k=\frac{\ln 2}{5}\approx 0{,}139\,\text{den}^{-1}.$$

Zbývá najít čas, pro který je $u=12$,
$$12=10+20e^{-kt},\qquad e^{-kt}=\frac1{10},\qquad t=\frac{\ln 10}{k}\approx 16{,}6\,\text{dne}.$$

Od pátého dne tedy budeme čekat ještě skoro dvanáct dní, ne čtyři.

Výsledek si můžeme zkontrolovat i zpaměti. Nad rovnováhou bylo na začátku $20\,\%$ a po pěti dnech $10\,\%$. Za každých dalších pět dní se tento rozdíl znovu zmenší na polovinu.

|Čas (dny)|0|5|10|15|20|
|:---|---:|---:|---:|---:|---:|
|Rozdíl od rovnováhy (%)|20|10|5|2,5|1,25|
|Vlhkost (%)|30|20|15|12,5|11,25|

Hodnoty $10\,\%$ model nikdy přesně nedosáhne. V praxi proto sušení končí, když je rozdíl dost malý.

```{admonition} Otázka
:class: tip
Kolikrát déle potrvá sušení, budeme-li chtít místo $12\,\%$ dosáhnout $11\,\%$?
```

```{admonition} Odpověď
:class: dropdown
Rozdíl od rovnováhy má klesnout z $2\,\%$ na $1\,\%$, tedy na polovinu. To trvá dalších pět dní, celkem asi $21{,}6$ dne. Doba se prodlouží přibližně $1{,}3$krát. Na poslední procento potřebujeme pět dní, zatímco na začátku jedno procento ubylo asi za devět hodin.
```

Model popisuje dílec jediným číslem, průměrnou vlhkostí. Ve skutečnosti povrch schne dřív než střed, a proto dílec při rychlém sušení praská. Rozložení vlhkosti uvnitř popíšeme později rovnicí, ve které je vedle času i poloha.

## Rovnovážný stav a stabilita

https://youtu.be/SVDLZMIfW8Y

manim:Stabilita|Siu5ZgEA59s|Stabilitu autonomní diferenciální rovnice můžeme posoudit ze znaménka pravé strany. S minimem informací dokážeme poznat, jak se bude řešení chovat z hlediska konvergence ke stacionárnímu stavu.

Často nepotřebujeme celý průběh, ale jen konečný stav. Ten poznáme přímo z rovnice, pokud pravá strana závisí jen na hledané funkci,
$$\frac{\mathrm dy}{\mathrm dx}=f(y).$$
Taková rovnice se nazývá *autonomní*. Pravidlo změny se v ní s časem nemění.

* Kde je $f(y)=0$, tam se nic nemění. Řešení rovnice $f(y)=0$ se nazývají *stacionární body* a odpovídají jim konstantní řešení, rovnovážné stavy.
* Kde je $f(y)>0$, tam řešení roste.
* Kde je $f(y)<0$, tam řešení klesá.

Rovnováha je *stabilní*, pokud se k ní systém po malém vychýlení vrací. Je *nestabilní*, pokud se po vychýlení vzdaluje. Rozdíl znáte z běžného života. Kulička na dně misky je ve stabilní rovnováze, kulička na vrcholu kopule v nestabilní. V praxi pozorujeme jen stabilní stavy, protože malé výchylky nastávají neustále.

```{prf:theorem} Stabilita konstantních řešení
:nonumber:
 Jestliže platí $f(y_0)=0$, je
  konstantní funkce $y(x)=y_0$ konstantním řešením rovnice
  $$\frac{\mathrm dy}{\mathrm dx}=f(y).$$ Toto řešení je stabilní
  pokud $\frac{\mathrm df}{\mathrm dy}(y_0)<0$ a nestabilní pokud $\frac{\mathrm df}{\mathrm dy}(y_0)>0$.
```

Je-li derivace záporná, pravá strana klesá. Pod rovnováhou je tedy kladná a tlačí řešení nahoru, nad rovnováhou je záporná a tlačí ho dolů.

**Příklad (sušení).** Pro $f(u)=-k(u-10)$ je jediný stacionární bod $u=10$ a platí $f'(u)=-k<0$. Rovnováha je stabilní. Ať má dílec na začátku jakoukoli vlhkost, skončí u $10\,\%$. Konstanta $k$ ovlivní, jak rychle, ale nezmění, kde.

**Příklad (dva rovnovážné stavy).** Rovnice $\frac{\mathrm dy}{\mathrm dt}=y(4-y)$ má stacionární body $y=0$ a $y=4$. Derivace pravé strany je $4-2y$. V bodě $0$ má hodnotu $4$ a tento stav je nestabilní. V bodě $4$ má hodnotu $-4$ a tento stav je stabilní. Každé řešení, které začne v kladné hodnotě, se blíží ke čtyřem.

```{admonition} Otázka
:class: tip
Hotový nábytek s vlhkostí dřeva $8\,\%$ přijde do místnosti, kde je rovnovážná vlhkost $12\,\%$. Co se bude dít a jak se změní rovnice?
```

```{admonition} Odpověď
:class: dropdown
Rovnice bude $\frac{\mathrm du}{\mathrm dt}=-k(u-12)$ s podmínkou $u(0)=8$. Pravá strana je na začátku kladná, dřevo vlhkost přijímá a bobtná. Vlhkost poroste, zpočátku nejrychleji, a ustálí se na $12\,\%$. Proto se dřevo suší na vlhkost odpovídající místu, kde bude výrobek sloužit.
```

## Eulerova metoda: rovnice v počítači

Mnoho rovnic vzorcem vyřešit nejde. Stačí, aby se vzduch v sušárně řídil složitějším programem. Počítač potom postupuje po malých krocích a v každém kroku použije lineární aproximaci,
$$u(t+\Delta t)\approx u(t)+u'(t)\,\Delta t.$$
Derivaci přitom nemusíme hledat, protože ji udává sama rovnice.

```{prf:remark} Eulerova metoda
:nonumber:
Přibližné řešení počáteční úlohy $\frac{\mathrm dy}{\mathrm dx}=\varphi(x,y)$, $y(x_0)=y_0$ s krokem $h$ počítáme opakováním vzorců
$$x_{n+1}=x_n+h,\qquad y_{n+1}=y_n+h\,\varphi(x_n,y_n).$$
```

Slovy: nová hodnota je stará hodnota plus rychlost krát krok. V obrázku směrového pole jdeme kousek po úsečce, na jejím konci se podíváme na nový směr a pokračujeme.

**Příklad.** Vypočtěte vlhkost dílce po pěti dnech Eulerovou metodou s krokem jeden den. Použijte $k=0{,}1386\,\text{den}^{-1}$.

**Řešení.** Krok výpočtu je $u_{n+1}=u_n-0{,}1386\,(u_n-10)$. Začínáme hodnotou $u_0=30$, takže
$$u_1=30-0{,}1386\cdot 20\approx 27{,}23,\qquad u_2=27{,}23-0{,}1386\cdot 17{,}23\approx 24{,}84.$$

|Den|0|1|2|3|4|5|
|:---|---:|---:|---:|---:|---:|---:|
|Eulerova metoda (%)|30|27,23|24,84|22,78|21,01|19,48|
|Přesné řešení (%)|30|27,41|25,16|23,20|21,49|20,00|

Po pěti dnech dostáváme přibližně $19{,}5\,\%$ místo správných $20\,\%$. Kdybychom celých pět dní přeskočili jediným krokem, vyjde
$$30-5\cdot 0{,}1386\cdot 20\approx 16{,}1\,\%.$$

```{figure} suseni_euler.png
Eulerova metoda pro sušení dílce. S menším krokem se lomená čára přibližuje přesnému řešení.
```

Metoda v každém kroku počítá s rychlostí z jeho začátku. Skutečné schnutí během kroku zpomalí, a proto vychází vlhkost příliš nízká. Kratší krok chybu zmenší, výpočet je ale delší. Příliš dlouhý krok dá nesmysl. S krokem $15$ dní by vyšla záporná vlhkost.

Simulační programy používají přesnější varianty, princip je však stejný. Kdo výsledkům simulace věří, měl by se ptát, zda se změní při zmenšení kroku.

## Pro zájemce a další obory

````{prf:algorithm} Kde všude diferenciální rovnice uspěly
:class: dropdown

**Motivace, přehled úspěchů**

Diferenciální rovnice jsou jakýmsi zlatým grálem modelování. V historii byly matematické modely založené na těchto rovnicích přímou motivací k rozvoji diferenciálního počtu (aby bylo možno tyto rovnice formulovat) a integrálního počtu (aby bylo možno tyto rovnice řešit). Od té doby dosáhla trojice derivace+integrál+diferenciální rovnice na obrovskou řadu úspěchů napříč mnoha obory.

\iffalse

<div class='obtekat'>

```{figure} planet-neptune.jpg
Planeta Neptun. Její existence byla matematicky předpovězena na základě jinak nevysvětlitelných poruch v dráze planety Uran. Ještě týž den byl Neptun nalezen na obloze a následující den bylo potvrzeno, že se jedná o planetu. www.publicdomainpictures.net
```

```{figure} vodyanoj-kompyuterfoto7.webp
Analogové počítače využívaly toho, že různé děje mohou být popisovány stejnými diferenciálními rovnicemi. V SSSR se používaly do 80-tých let vzhledem k nedostatku polovodičů a politické definici kybernetiky jako buržoazní pavědy. https://un-sci.com/ru/2020/01/10/vodyanoj-kompyuter-gidrointegrator-lukyanova/
```

</div>

\fi

* Odvození [Keplerových zákonů](https://en.wikipedia.org/wiki/Kepler%27s_laws_of_planetary_motion) pohybu planet matematickou cestou a tím potvrzení gravitačního zákona (Newton).
* Matematický aparát pro statické výpočty a výpočty [nosníků](https://cs.wikipedia.org/wiki/Bernoulliho%E2%80%93Navierova_hypot%C3%A9za) (Euler, Bernoulli, Timoshenko).
* Objev planety [Neptun](https://cs.wikipedia.org/wiki/Neptun_(planeta)) předpovězením existence této planety na základě jinak nevysvětlitelných poruch v dráze planety Uran (Le Verrier).
* Teorie rovnováhy populací na ostrovech (MacArthur, Wilson).
* Teorie epidemií (Kermack, McKendrick).
* [Chemické oscilátory](https://cs.wikipedia.org/wiki/Brusel%C3%A1tor) (Prigogine), Nobelova cena za nerovnovážnou termodynamiku.
* Modely konkurence živočišných druhů, [princip konkurenčního vyloučení](https://cs.wikipedia.org/wiki/Konkuren%C4%8Dn%C3%AD_vylou%C4%8Den%C3%AD) (Gause).
* Modely [predace](https://cs.wikipedia.org/wiki/Pred%C3%A1tor) živočišných druhů, oscilace v systému dravce a kořisti (Lotka, Volterra, Holling).
* Vysvětlení podstaty periodického přemnožování *[Choristoneura fumiferana](https://en.wikipedia.org/wiki/Choristoneura_fumiferana)* v kanadských lesích (Ludwig, Jones, Holling).
* Systémová biologie, výzkum složitých interakcí mezi enzymy, geny a proteiny v živých organismech (Alon).
* Výzkum meteoritů s rodokmenem ([Zdeněk Ceplecha](https://cs.wikipedia.org/wiki/Zden%C4%9Bk_Ceplecha), [Pavel Spurný](https://cs.wikipedia.org/wiki/Pavel_Spurn%C3%BD)), výpočet jejich místa dopadu a místa, odkud meteorit přiletěl. Nesmírně cenný zdroj studijního materiálu.
* Zaměřovače pro řízení protiletecké obrany ([Antonín Svoboda](https://historiepocitacu.cz/prukopnik-pocitacu-antonin-svoboda.html), český kybernetik). Svoboda  později konstruoval výkonnější zaměřovače, získal prestižní vyznamenání námořnictva USA, jeho práce pomohla rozhodnout válku v Tichomoří. 

Někdy je nutné znát řešení rovnice, někdy stačí znát rovnici řídící studovaný proces a i bez znalosti řešení je možné získat užitečné informace.

* Chování řešení při změně rozměrů systému. Využívá se například v aerodynamických tunelech, kdy se rozměrné objekty testují na zmenšeninách. Dále se využívá tam, kde rovnici nedokážeme vyřešit, například model sesuvu hory do přehrady a následná tsunami v údolí Vajont nebo akustika v Janáčkově hudební síni.
* Náhrada jednoho problému jiným, který se chová stejně, ale je možné jej modelovat. Zahrnuje sestavování mechanických počítačů (zaměřovače prof. Svobody) nebo vodních počítačů ([Moniac](https://en.wikipedia.org/wiki/MONIAC) sestavený v roce 1949 pro model ekonomiky Nového Zélandu, [vodní integrátor](https://en.wikipedia.org/wiki/Water_integrator) používaný Ruskem do 80-tých let)

````

````{prf:algorithm} Další formy zápisu, existence a jednoznačnost řešení
:class: dropdown

(anglicky ordinary differential equation, ODE)

**Další formy zápisu** rovnice {eq}`r1` jsou
  $$y'=\varphi(x,y),$$
  $${\mathrm{d}y}=\varphi(x,y)\mathrm{d}x,$$
  $${\mathrm{d}y}-\varphi(x,y)\mathrm{d}x=0.$$

**Příklad (praktická interpretace řešení počáteční úlohy).**

* Pokud diferenciální rovnice udává rychlost ochlazování horkého nápoje a počáteční podmínka teplotu na počátku, je řešením počáteční úlohy funkce, do které dosadíme čas a přímo dostáváme teplotu nápoje v daném čase.
* Pokud diferenciální rovnice udává rychlost růstu populace živočišného druhu v čase a počáteční podmínka velikost populace na počátku sledování, je řešením počáteční úlohy funkce, do které dosadíme čas a přímo dostáváme velikost populace v daném čase.
* Pokud diferenciální rovnice udává rychlost nárůstu hladiny podzemní vody ve směru od čerpané studny a počáteční podmínka udává výšku hladiny ve studni, je řešením počáteční úlohy funkce udávající výšku hladiny podzemní vody jako funkci vzdálenosti od studny.

```{prf:theorem} Existence a jednoznačnost řešení Cauchyovy úlohy
:nonumber:
 Je-li funkce $\varphi (x,y)$ spojitá a má-li ohraničenou parciální derivaci $\frac{\partial \varphi}{\partial y}$ v okolí počáteční podmínky, potom má počáteční úloha {eq}`r1`-{eq}`r2` právě jedno řešení definované v nějakém okolí počáteční podmínky.
```


**Příklad.** Rovnice 

$$y'=y$$ (rovnice3)

má řešení $y=e^x$, což nahlédneme
  snadno, protože exponenciální funkce se nemění derivováním. Dosazením je možné ukázat, že má dokonce řešení 
  
  $$y=Ce^x,$$ (rovnice4)
  
  kde $C$ je libovolné číslo.

**Příklad.** Řešení počáteční úlohy $$y'=y, \quad y(x_0)=y_0$$ najdeme tak, že využijeme řešení {eq}`rovnice4` a zařídíme, aby byla splněna počáteční podmínka. Tj. řešením počáteční úlohy je $$y=  (y_0 e^{-x_0}) e^x.$$ Vidíme, že toto řešení existuje pro každou počáteční podmínku a proto vzorec {eq}`rovnice4` popisuje dokonce **všechna** řešení rovnice {eq}`rovnice3`.

````

````{prf:algorithm} Softwarové řešiče
:class: dropdown

\iffalse

**Softwarové řešiče ODE (symbolicky):**

* [Wolfram Alpha](http://www.wolframalpha.com/input/?i=solve+y%27%2Bx*y%3Dx%2Fy)
* [Matlab](https://www.mathworks.com/help/symbolic/solve-a-single-differential-equation.html)
* [Sage](https://sagecell.sagemath.org/?z=eJyrtE0rzUsuyczP01CvVNfUqNDk4lJWKMovy8tMTlWoVLet1K_QNuSCCdgqpGSmpWlU6lRoKtjaKgAlFbQVDEFajs5IPbowNe_wWq6U1OL8nLJUDageHYVKTb3ijPxyDU1kZQplQFuq8g4vLM5PAvJX5iqUlCUWlWLVnVpRkJiXogEzBgCkOj_s&lang=sage&interacts=eJyLjgUAARUAuQ==)

\fi

````

````{prf:algorithm} Jednoznačnost u separovaných proměnných a růst vodní kapky
:class: dropdown

```{prf:remark} Zápis partikulárního řešení pomocí určitého integrálu
:nonumber:
 V případě počáteční podmínky $y(x_0) = y_0$ je možné spojit třetí a čtvrtý krok a použít určitý integrál
$$
\int_{y_0}^y \frac{\mathrm{d}t}{g(t)}=\int_{x_0}^x f(t)\mathrm{d}t.
$$
```


Počáteční úloha má jediné řešení, pokud má pravá strana ohraničenou parciální derivaci podle $y$, jak je zmíněno v úvodu přednášky. Nicméně pro diferenciální rovnici se separovanými proměnnými je možné vyslovit následující mnohem jednodušší postačující podmínku pro jednoznačnost řešení.

```{prf:theorem} Existence a jednoznačnost řešení Cauchyovy úlohy pro rovnici se separovanými proměnnými
:nonumber:
 Je-li $g(y_0)\neq 0$, má počáteční úloha $$\frac{\mathrm dy}{\mathrm dx}=f(x)g(y),\qquad y(x_0)=y_0$$ právě jedno řešení definované v nějakém okolí počáteční podmínky.
```

**Diferenciální rovnice růstu vodní kapky**

Příklad ukazuje, že i u modelů přírodních procesů může být více než jedno řešení. A že to není v rozporu s tím, jak chápeme fyziku a její kauzalitu.


<div class='obtekat'>

\iffalse

```{figure} london.jpg
Londýnská mlha. Dnes už to není jako za časů Sherlocka Holmese. Poslední velká mlha (Pea soup fog) byla v roce 1952. Zdroj: Wikipedia.
```

\fi

</div>


Modelujme růst kulové kapky. Ta roste tak, že na povrchu kondenzují
vodní páry. Kapka proto roste tak, že její objem se zvětšuje rychlostí
úměrnou povrchu. Povrch je zase úměrný druhé mocnině poloměru a
poloměr je úměrný třetí odmocnině objemu. Platí tedy (po sloučení všech konstant úměrnosti do jedné)
$$\frac{\mathrm dV}{\mathrm dt}=kV^{2/3}.$$  
Tato rovnice má konstantní řešení $V=0$. Nekonstantní řešení dostaneme
po úpravě
$$V^{-2/3}\mathrm dV=k\mathrm dt$$
a po integraci
$$\int V^{-2/3}\mathrm dV=k\int \mathrm dt,$$
což dává
$$3V^{1/3}=kt+C$$
a
$$V=\left(\frac 13 kt+ \frac 13 C\right)^3,$$
tj.
$$V=\left(k_0t+ c\right)^3,$$
kde $k_0=\frac 13 k$ a $c=\frac 13 C$ jsou konstanta spojená s rychlostí
kondenzace a integrační konstanta.

Všimněte si, že počáteční úloha s počáteční podmínkou $V(0)=0$ má
konstantní nulové řešení $$V(t)=0$$ a nenulové řešení
$$V(t)=(k_0t)^3.$$ Máme zde tedy nejednoznačnost v řešení počáteční
úlohy. Tato nejednoznačnost není v rozporu s větou o existenci a
jednoznačnosti řešení, protože pravá strana je nulová (podmínka pro
separovatelnou rovnici není splněna) a nemá ohraničenou derivaci podle
$V$ (podmínka pro obecnou rovnici také není splněna). A nejednoznačnost má v tomto případě dokonce fyzikální význam. Plynné
skupenství může existovat i pod bodem kondenzace. Takovému jevu se
říká přechlazená pára. Aby došlo ke kondenzaci, musí být k dispozici
kondenzační jádra, například nečistoty ve vzduchu. Proto ve
znečištěném ovzduší dochází častěji ke kondenzaci a tvorbě mlhy. Své
by o tom mohli vyprávět obyvatelé Londýna, kteří se proslulých mlh
zbavili poté, co se omezilo topení uhlím. My dnes spíše známe
přechlazenou tekutinu ve formě hřejících polštářků, kde se po lupnutí
plíškem spustí přeměna skupenství na pevné spojená s intenzivním
uvolněním tepla.

````

````{prf:algorithm} Tepelná výměna podrobněji
:class: dropdown

**Tepelná výměna**

\iffalse

<div class='obtekat'>

```{figure} hot.jpg
Tepelná výměna probíhá intenzivněji při velkém rozdílu teplot, https://pixabay.com
```

</div>

\fi

* Z fyziky víme, že *rychlost tepelné výměny mezi dvěma tělesy je úměrná rozdílu jejich
  teplot* (Newtonův zákon).
* Z přednášek o derivacích víme, že rychlost je matematicky
  derivace. Proces tepelné výměny probíhající podle Newtonova zákona
  je tedy možno modelovat diferenciální rovnicí $$ \frac{\mathrm
  dT}{\mathrm dt}=-k(T-T_0).  $$
* Rovnice udává, že teplota $T$ horkého tělesa se mění (rychlost změny
  je derivace) tak, že klesá (znaménko minus) rychlostí úměrnou
  (konstanta $k$) teplotnímu rozdílu mezi teplotou tělesa a teplotou
  okolí $T_0$ (člen $T-T_0$).
* K rovnici v ideálním případě dodáváme materiálovou charakteristiku
  (konstantu úměrnosti $k$) a počáteční teplotu. Řešením rovnice je
  funkce udávající závislost teploty na čase. Chceme-li znát teplotu
  za určitý čas, není nutné provádět pokus a čekat na uplynutí
  požadované doby. Můžeme teplotu přímo vypočítat.
* Jednotka konstanty úměrnosti $k$ je rovna převrácené hodnotě času. Tato konstanta číselně vyjadřuje rychlost ochlazování horkého tělesa v okamžiku, kdy je jednotkový rozdíl teplot. Podrobnější rozbor těchto tvrzení je uveden v úvodní přednášce o derivaci, kdy jsme se s danou rovnicí setkali poprvé. 
* Někdy může být vhodné nesledovat teplotu $T$, ale rozdíl oproti
  okolní teplotě, $\tau=T-T_0$. Rovnice se potom zjednoduší na $$
  \frac{\mathrm d\tau}{\mathrm dt}=-k\tau,$$
  tedy na rovnici, kdy rychlost změny je úměrná funkční hodnotě.

````

````{prf:algorithm} Datování pomocí uhlíku
:class: dropdown

**Datování pomocí uhlíku**

\iffalse

<div class='obtekat'>

```{figure} archeology.jpg
Rovnice konstantního růstu nebo úbytku je základem datování pomocí uhlíku, https://www.flickr.com/photos/capturetheuncapturable, licence CC BY 2.0
```

</div>

\fi

* Při datování archeologických nálezů pozůstatků živých organismů se
  využívá fyzikálního poznatku, že radioaktivní prvky se rozpadají
  rychlostí, která je úměrná množství dosud nerozpadnutého materiálu.
* Rychlost, s jakou se mění množství (a tedy i koncentrace $y$ v daném
  vzorku) nerozpadnutého radioaktivního materiálu je tedy matematicky popsána rovnicí
  $$\frac{\mathrm dy}{\mathrm dt}=-\lambda y,$$
  kde $\lambda$ je konstanta úměrnosti. Tato rovnice je přirozeným
  důsledkem toho, že pro daný nestabilní izotop mají všechny atomy
  stejnou pravděpodobnost, že u nich dojde k rozpadu a tato
  pravděpodobnost se s časem nemění.
* Konstanta $\lambda$ má jednotku rovnu převrácené hodnotě jednotky času a udává rychlost radioaktivního rozpadu pro jednotkové množství vzorku. 
* Měříme množství radioaktivního uhlíku
  $^{14}C$ vztažené k množství stabilního $^{12}C$. Počáteční podmínka
  je známa (předpokládáme stejný poměr zastoupení jako relativně
  nedávno, před průmyslovou revolucí) a díky tomu můžeme najít funkci
  udávající, jak s časem klesá zastoupení radioaktivního uhlíku. Obsah
  radioaktivního i stabilního uhlíku je možné změřit a tím získáme
  odhad, kolik procent radioaktivního
  uhlíku se rozpadlo. Řešení počáteční úlohy poté použijeme pro odhad
  doby, kdy organismus přestal spotřebovávat uhlík z atmosféry. Tím získáme odhad, před kolika lety došlo ke smrti studovaného objektu.
* Při pokusu o datování kostí dinosaurů klesne množství
  radioaktivního uhlíku pod měřitelnou úroveň. Proto se
  v tomto případě používají látky s delším poločasem rozpadu.

````

````{prf:algorithm} Vývoj populace a její ekologický lov
:class: dropdown

**Vývoj populace a její ekologický lov**

\iffalse

<div class='obtekat'>

```{figure} kralik.jpg
Při intenzivním lovu může dojít ke zničení populace https://pixabay.com
```

</div>

\fi

* Zkoumejme velikost $y$  určité populace, v prostředí s nosnou kapacitou $K$.
* Budeme pracovat s pojmem specifická míra růstu populace, což je rychlost růstu populace vztažená na jednotkové množství
  populace. Realistickým předpokladem dodaným biologickými vědami je, že v prostředí s omezenými úživnými
  vlastnostmi specifická míra růstu populace klesá s tím, jak se velikost populace přibližuje k nosné
  kapacitě, a specifická rychlost růstu populace je modelována funkcí $r\left(1-\frac yK\right)$.  Podle
  velikosti koeficientů v této rovnici dělíme živočichy na [r-stratégy
  a K-stratégy](http://cs.wikipedia.org/wiki/%C5%BDivotn%C3%AD_strategie) a
  toto dělení odráží, jak se snaží druh vyrovnávat se změnami prostředí.
* Za uvedených předpokladů je možno vývoj populace popsat rovnicí 
  $$\frac 1y \frac{\mathrm dy}{\mathrm dt}=r\left(1-\frac yK\right),$$ tj.
  $$\frac{\mathrm dy}{\mathrm dt}=ry\left(1-\frac yK\right).$$ Tato rovnice se nazývá *logistická rovnice.* Podle ní je rychlost růstu úměrná současně velikosti populace a volnému procentu životního prostředí.
* Pokud lovem snížíme přírůstky populace, můžeme tento proces modelovat rovnicí 
  $$\frac{\mathrm dy}{\mathrm dt}=ry\left(1-\frac yK\right)-h(y),$$
  kde $h(y)$ je intenzita lovu populace o velikosti $y$. Modelování
  tohoto procesu umožní nalezení ekonomicky výhodné ale přitom trvale
  udržitelné strategie lovu. Nejčastěji studované jsou případy konstantního lovu a lovu úměrného velikosti populace, tedy rovnice 
  $$\frac{\mathrm dy}{\mathrm dt}=ry\left(1-\frac yK\right)-h$$
  a 
  $$\frac{\mathrm dy}{\mathrm dt}=ry\left(1-\frac yK\right)-hy,$$
  kde $h$ je konstanta.

manim:Logistic|NyLkjOTYzVQ|U logistické rovnice s lovem dochází v závislosti na velikosti lovu buď ke snížení nebo k zániku stabilního stacionárního stavu.

**Příklad.** Logistická diferenciální rovnice s konstantním lovem
  $h$, tj. rovnice
  $$\frac{\mathrm dy}{\mathrm dt}=ry\left(1-\frac yK\right)-h,$$
  má pro malé $h$ dva stacionární body. Funkce $ry\left(1-\frac
  yK\right)$ je parabola otočená vrcholem
  nahoru a s nulovými body $y=0$ a $y=K$. V prvním stacionárním bodě
  je funkce rostoucí a tento stacionární bod je nestabilní. Ve druhém
  stacionárním bodě je funkce klesající a tento stacionární bod je
  stabilní. Jak se zvyšuje faktor $h$, graf paraboly se posouvá směrem
  dolů a oba stacionární body se posouvají směrem k sobě a k  vrcholu. Jejich stabilita zůstává neporušena. To znamená, že sice
  pořád existuje stabilní stav, ale se zvyšující se intenzitou lovu se
  tento stacionární stav dostává stále blíže ke stavu nestabilnímu a
  rovnováha je tedy poněkud křehká. 

````

````{prf:algorithm} Model ostrovní biogeografie
:class: dropdown

**Model ostrovní biogeografie**

\iffalse

<div class='obtekat'>

```{figure} Mangrove_plants_swamp_in_Florida.jpg

Závěry modelu ostrovní biogeografie byly verifikovány pomocí experimentů na mangrovových ostrůvcích u pobřeží Floridy. Experimenty zahrnovaly vliv vzdálenosti od pevniny, vliv velikosti (některé ostrůvky byly uměle zmenšeny) a sledování kolonizace (na některých ostrůvcích byl zničen život, aby mohly být opětovně kolonizovány). Obrázek z https://commons.wikimedia.org/wiki/File:Mangrove_plants_swamp_in_Florida.jpg
```

</div>

\fi

Matematické modely je možné použít i pro studium ekosystémů. Následující model katapultoval jeho autory, Roberta MacArthura a Edwarda Wilsona mezi nejvýznamnější ekology. Slouží pro vysvětlení dynamické rovnováhy počtu druhů na ostrově, kdy se druhová skladba na ostrově mění, ale bohatost (počet druhů) zůstává. Původně byl odvozen pro skutečné ostrovy v moři, platí však pro jakýkoliv biotop odlišující se od okolí, například les v moři polí, vrcholky hor v moři krajiny s nižší nadmořskou výškou a podobně. Množství druhů, žijících na ostrově, označíme $N$. 

* Na ostrov migrují nové druhy, které se mohou trvale usadit. Kromě toho, některé druhy, které kolonizovaly ostrov v minulosti, pod tlakem nových kolonizátorů vymírají. Rychlost změny počtu druhů na ostrově je dána jako rozdíl rychlosti kolonizace a vymírání druhů. $$\frac{\mathrm dN}{\mathrm dt}=\text{kolonizace}-\text{vymírání}.$$
* Rozmanitější ekosystémy jsou stabilnější. Je-li na ostrově hodně druhů, je pro nové kolonizátory těžké se usadit. Proto je rychlost kolonizace klesající funkcí počtu druhů. Pro jednoduchost můžeme předpokládat, že rychlost kolonizace je nepřímo úměrná počtu druhů a tedy pro nějakou konstantu $k_1$ platí $$\text{kolonizace}=\frac{k_1}{N}.$$
* Je-li na ostrově více druhů, je pravděpodobnější, že některý vymře. Proto je rychlost mizení druhů z ostrova rostoucí funkcí počtu druhů. Pro jednoduchost můžeme předpokládat, že závislost je přímou úměrností, tj. $$\text{vymírání}=k_2 N$$ pro nějakou konstantu $k_2$.
  
Model má potom tvar $$\frac{\mathrm dN}{\mathrm dt}=\frac{k_1}{N}-k_2 N.$$ Analýza tohoto modelu dokáže objasnit, jak probíhá kolonizace a jaká je druhová pestrost v izolovaných biotopech. Umožňuje posoudit, jak se tato druhová pestrost mění s velikostí ostrova, jeho izolovaností (vzdáleností od pevniny) a má vliv například na posuzování míry ochrany chráněných lokalit v závislosti na jejich velikosti.

````

````{prf:algorithm} Model aktivace kambia
:class: dropdown

**Model aktivace kambia**

Kambium je pletivo, které se nachází mezi dřevem a lýkem u dřevin. Jeho aktivace
vede k přírůstku tloušťky kmene. Aktivace kambia byla modelována pomocí
diferenciální rovnice v článku [Computational modeling of cambium activity
provides a regulatory framework for simulating radial plant
growth](https://elifesciences.org/articles/66627). V tomto modelu je vysvětlena
dynamika pomocí receptoru PXY a jeho aktivátoru CLE41. Tato aktivace probíhá podle
schematu $$ \text{CLE41} + \text{PXY} \to \text{PXY}_{\text{active}}.$$
Označíme-li koncentrace látek $\text{PXY}_{\text{active}}$, $\text{PXY}$ a $\text{CLE41}$ po řadě $x$, $y$ a $z$, je v odkazované
publikaci navržen model popsaný rovnicemi
$$ \begin{aligned}\frac{\mathrm dx}{\mathrm dt} &= yz-k_1x,\\
\frac{\mathrm dy}{\mathrm dt} &= \frac{k_2}{1+k_3x} - yz-k_4y,\\
\frac{\mathrm dz}{\mathrm dt} &= k_5 - yz-k_6z.\\
\end{aligned}
$$
V tomto modelu jsou patrné předpoklady, že každá z látek degraduje rychlostí
úměrnou své koncentraci (členy s koeficienty $k_1$, $k_4$ a $k_6$) a že produkce
$\text{CLE41}$ je konstantní (člen s koeficientem $k_5$). Rychlost
chemické reakce je úměrná součinu koncentrací reaktantů. Proto se člen $yz$
vyskytuje ve všech třech rovnicích. Pro produkty reakce je tento člen kladný,
pro reaktanty záporný. Přítomnost $\text{PXY}_{\text{active}}$ brzdí 
produkci $\text{PXY}$, což je modelováno členem $\frac{k_2}{1+k_3x}$ v druhé rovnici.

Na rozdíl od předchozích příkladů se zde setkáváme se systémem tří vzájemně
propojených diferenciálních rovnic. Takové systémy jsou běžné v modelování
biologických dějů, kde dochází k vzájemným interakcím mezi několika látkami nebo
druhy. Studují se podobnými metodami jako jedna diferenciální rovnice, ale jejich analýza je
složitější. Zejména posouzení stability rovnovážných stavů není tak přímočaré
jako u jedné rovnice.

````

````{prf:algorithm} Čištění jezer, odbourávání léků a krev při operaci
:class: dropdown

**Rovnice samočištění jezer**

<div class='obtekat'>

\iffalse

```{figure} voda.jpg
Jezero, ve kterém se přirozeně obměňuje znečištěná voda za čistou,  se dokáže samo zotavit ze znečištění.  Rychlost vyplavování nečistot je úměrná míře znečištění.  https://pixabay.com
```

\fi

\iffalse

```{figure} chirurg.jpg
Při operaci ztrácí pacient krvinky rychlostí úměrnou koncentraci krvinek. Pokud je tato koncentrace malá, pacient ztratí krvinek málo. Zdroj: https://pixabay.com
```

\fi

</div>


* Nechť veličina $y$ udává množství látky, která znečišťuje vodu v jezeře o objemu $V$.
* Předpokládejme, že do jezera přitéká čistá voda a stejnou rychlostí
  odtéká voda s nečistotami (hladina se nemění, je v ustáleném
  stavu). Nechť veličina $r$ udává, jaký objem vody se v jezeře takto
  vymění za jeden den.  Předpokládejme dále (poněkud nerealisticky),
  že rozdělení znečišťujících částic v jezeře je rovnoměrné.
* Úbytek hmotnosti nečistot za časovou jednotku je dán derivací
  $\frac{\mathrm dy}{\mathrm dt}$.
* Protože koncentrace nečistot v jezeře a v odtékající vodě je $\frac
  yV$, je úbytek znečištění možno vyjádřit též ve tvaru $\frac
  rVy$. Podíl $\frac rV$ je pro dané jezero kladná konstanta
  udávající, jak velká část z celkového množství vody se v jezeře
  vymění za časovou jednotku.  Označíme-li tuto konstantu symbolem
  $k$, je proces úbytku nečistot v jezeře popsán diferenciální
  rovnicí
  $$
  \frac{\mathrm dy}{\mathrm dt}  =-ky.
  $$
* Výše uvedená rovnice se nazývá *rovnice samočištění jezer*, ale
  tento název je čistě formální. Jedná se vlastně o stejnou rovnici,
  která popisuje radioaktivní rozpad nebo
  změnu rozdílu mezi teplotou horkého nápoje a místnosti při chladnutí
  nápoje.
* Stejnou rovnicí je možné popsat nejenom odbourávání nečistot z
  životního prostředí, ale i odbourávání léků nebo drog z
  těla. Považujme krevní oběh za jezero a lék nebo drogu za
  znečišťující látku. V případě, že rychlost odbourávání je úměrná
  koncentraci (platí pro farmakokinetiku prvního řádu, toto splňuje
  většina léčiv za běžných koncentrací), řídí se proces odbourávání
  stejnou diferenciální rovnicí.


**Akutní normovolemická hemodiluce**


* Při chirurgické operaci dochází ke krvácení. Pacient ztrácí krev a s
  ní i krvinky. Při konstantní intenzitě krvácení to znamená, že
  pacient ztrácí krvinky rychlostí úměrnou počtu krvinek. Formálně na
  krvinky v krvi můžeme pohlížet stejně jako na znečištění
  jezera. Jedná se o stejný proces vyplavování látek obsažených v
  tekutině, jenom měníme interpretaci veličin.
* Pokud očekáváme takový průběh operace, že i po uvedeném poklesu bude
  pořád množství krvinek nad minimální přípustnou hodnotou, je možné
  před operací toto množství snížit tím, že se část krve odebere a
  krev se poté doplní vhodnými roztoky.
* Protože pacient bude po výše uvedeném zákroku už od začátku operace
  mít menší počet krvinek, ztrácí tyto krvinky pomaleji a celkový úbytek
  během operace je menší. Na konci operace se pacientovi vrátí dříve
  odebraná krev. Výsledkem je, že po operaci v jeho těle koluje více
  krvinek, než pokud by byl operován s "původní krví".
* Aby metoda fungovala, je nutné odhadnout ztrátu krve během
  operace. Modelování pomocí diferenciálních rovnic dokáže
  předpovědět, kolik krve odebrat na začátku tak, aby i po plánované
  době operace zůstaly krevní hodnoty pacienta v bezpečných
  mezích. Pokud na začátku operace část krve dáme bokem a poté tekutiny
  doplňujeme fyziologickým roztokem (s tím, že vlastní krev vrátíme po
  skončení operace), jedná se o stejný proces a stejnou rovnici jako
  samočištění jezer. Pokud krev doplňujeme během operace z krve
  dopředu odebrané,
  dokážeme model samočištění jezer modifikovat pro daný proces.
* Metoda *akutní normovolemické hemodiluce* nachází v současné praxi
  široké využití v řadě operačních oborů. Poskytuje totiž možnost
  vyhnout se podání alogenní krevní transfuze a tím eliminovat rizika
  z ní vyplývající. Současně je tato metoda výrazně finančně levnější
  a její přínos je tak i ekonomický. (Podle https://zdravi.euro.cz/)

````

````{prf:algorithm} Elektrický obvod a měření vlhkosti dřeva
:class: dropdown

**RC obvod**

<div class='obtekat'>

\iffalse

```{figure} RC_circuit.png
RC obvod. Pro vysoké frekvence platí $V_c\approx \frac{1}{RC}\int_0^t V_{in}\,\mathrm dt.$  Zdroj: Wikipedia
```

\fi

\iffalse

```{figure} RC_circuit_drevostavba.jpg
Senzor pro sledování vlhkosti dřeva vyvinutý na ÚNOD LDF MENDELU a zabudovaný do dřevostavby.   Zdroj: R. Slávik et al., A Nondestructive Indirect Approach to Long-Term Wood Moisture Monitoring Based on Electrical Methods (2019)
```

\fi

</div>

Při nabíjení kondenzátoru o kapacitě $C$ přes odpor o velikosti $R$ roste napětí na kondenzátoru, tím se mění nabíjecí proud a proto se mění i rychlost nabíjení. Pomocí zákonů elektrotechniky je [možno ukázat](http://fyzikalniolympiada.cz/texty/matematika/difro.pdf), že nabíjecí proud $i$ kondenzátoru se řídí diferenciální rovnicí
$$R\frac{\mathrm di}{\mathrm dt}+\frac 1Ci=0.$$
Napětí na kondenzátoru je možno odvodit buď z proudu, napětí na rezistoru a napětí zdroje, nebo z celkového proudu, který prošel kondenzátorem.

Rovnice je tedy stejná jako rovnice radioaktivního rozpadu a rovnice samočištění jezer. Vhodnou manipulací s parametry součástek je možno měnit koeficient u této rovnice a vhodným spojováním těchto obvodů dokážeme podobně simulovat i složitější rovnice. To bylo základem analogových počítačů, které nepracovaly s čísly, ale s napětími. Tyto počítače sehrály svou roli v době, kdy číslicové počítače byly nedostupné, pomalé a nespolehlivé. Tím byla historická úloha analogových počítačů splněna a již se nepoužívají. 

RC obvod jako takový má však důležité místo i dnes. Dokáže například filtrovat signály podle frekvence. Výpočet jeho charakteristiky (tj. vyřešení rovnice) a sledování napětí na kondenzátoru umožní měření elektrického odporu tam, kde není vhodné odpor určovat z proudu a napětí pomocí Ohmova zákona. Typickým příkladem je odpor dřeva a jeho vodivost, tj. převrácená hodnota odporu. Tato veličina se používá k rychlému stanovení vlhkosti dřeva, nebo je možno ji dlouhodobě sledovat pomocí senzorů zabudovaných do dřevostavby. 

Ve skutečnosti žádná elektronická součástka nemá ideální vlastnosti a proto se v obvodu projevují i nežádoucí parazitní charakteristiky. Pokud by toto bylo limitující, je možné obvod nahradit podobně se chovajícím zapojením s [operačním zesilovačem](https://cs.wikipedia.org/wiki/Zapojen%C3%AD_s_opera%C4%8Dn%C3%ADm_zesilova%C4%8Dem#Integra%C4%8Dn%C3%AD_zesilova%C4%8D) (odkazovaná stránka pracuje s rovnicí v integrálním tvaru).

````

````{prf:algorithm} Dráhy meteoritů
:class: dropdown

**Lovci meteoritů z ČSSR a ČR**

<div class='obtekat'>

\iffalse

```{figure} benesov.jpeg
Tři dosud nalezené meteority Benešov. foto: Pavel Spurný, převzato z https://dvojka.rozhlas.cz/
```

\fi

</div>

Česká republika je na světové špičce v oblasti propočítávání dráhy meteoritů ze světelné stopy zachycené sítí bolidových kamer. Vědcům z Astronomického ústavu se podařilo 

* jako prvním na světě najít pozůstatky meteoritu propočítáním jeho dráhy ze snímků zachycených speciálními kamerami a zpětně propočítat, odkud meteorit přiletěl (meteorit Příbram, 1959, první "meteorit s rodokmenem", tj. s doloženým původem),
* jako prvním na světě najít pozůstatky meteoritu 20 let po dopadu použitím analýz, které v době dopadu meteoritu nebyly k dispozici (meteorit Benešov, dopad 1991, nalezen 2011),
* propočítat a najít (mimo jiné i na dně jezera!) zbytky meteoritu Čeljabinsk z roku 2013.

Meteority s vystopovaným původem jsou extrémně vzácné (do roku 2000 jenom 5 meteoritů, do roku 2016 pouze 31 meteoritů) a tým založený Zdeňkem Ceplechou a nyní vedený Pavlem Spurným se podílel na výpočtu drah většiny z nich.
Použité metody jsou popsány například v článku *Ceplecha, Revelle: Fragmentation model of meteoroid motion, mass loss, and radiation in the atmosphere, Meteoritics & Planetary Science 40, Nr 1, 35–54 (2005).* Například ztráta rychlosti třením v atmosféře je modelována rovnicí $$\frac{\mathrm dv}{\mathrm dt}=-K\rho m^{-1/3}v^{2}$$ a ztráta hmotnosti vypařováním 
$$\frac{\mathrm dm}{\mathrm dt}=-K\sigma \rho m^{2/3}v^3.$$
Jedná se o diferenciální rovnice, kde zrychlení (derivace rychlosti) a časová změna hmotnosti (derivace hmotnosti podle času, rychlost, s jakou ubývá hmotnost)  je úměrná vhodným mocninám těchto veličin.

````

````{prf:algorithm} Teplotní bilance Země: rozdíl dvou funkcí na pravé straně
:class: dropdown

```{prf:remark} Autonomní rovnice s rozdílem na pravé straně
:nonumber:
 Rovnice $$\frac{\mathrm dy}{\mathrm dx}=g(y)-h(y)$$ má stacionární bod $y_0$, jestliže $$g(y_0)=h(y_0).$$ Často jsou funkce $g$ a $h$ zadány graficky a stacionární bod je v průsečíku grafů funkcí $g$ a $h$. Ze vzájemné polohy těchto grafů také vidíme, zda je stacionární bod stabilní (funkce $g$ je napravo od bodu $y_0$ pod funkcí $h$ a nalevo nad ní) nebo nestabilní (naopak).
```


<div class='obtekat'>

\iffalse

```{figure} img_earth_balance_2.png
Funkce z pravé strany rovnice pro teplotní bilanci Země
```

\fi

</div>

**Příklad.** Teplotní bilanci Země je možno vyjádřit [rovnicí](http://user.mendelu.cz/marik/wiki/doku.php?id=ode)
$$\frac{\mathrm dT}{\mathrm dt}=R_{\text{in}}(T)-R_{\text{out}}(T),$$ kde $R_{\text{in}}$ a $R_{\text{out}}$ jsou funkce dané na obrázku. Vidíme tři průsečíky, tj. tři stacionární body. Uvažujme stacionární bod nejvíce napravo. Malá výchylka nahoru k větší teplotě nás posune do oblasti, kde převažuje vyzařování energie, $R_{\text{out}}$ je větší než $R_{\text{in}}$, pravá strana je záporná a teplota klesá zpět do stacionárního stavu. Podobně, malá výchylka směrem dolů způsobí nárůst a opět návrat do stacionárního stavu. Stacionární stav zcela vpravo je tedy stabilní. Podobně ukážeme, že stacionární stav odpovídající průsečíku zcela vlevo je také stabilní. Naopak, stacionární stav uprostřed je nestabilní, libovolná výchylka z tohoto stavu způsobí přechod systému do některého ze stabilních stavů.

````

````{prf:algorithm} Transformace rovnice a bezrozměrné veličiny
:class: dropdown

**Transformace diferenciální rovnice**

\iffalse

<div class='obtekat'>

```{figure} Vajont.jpg
Letecký snímek údolí Vajont krátce po katastrofě. [Video](https://youtu.be/BK5uwnVCeCw?t=2185) ukazuje, že při modelování procesu ve zmenšeném měřítku je nutné transformovat ostatní veličiny, například čas. Pro nás klíčová slova v čase 37:06 dokumentu jsou "tým techniků odhaduje nejvyšší možnou reálnou rychlost sesuvu půdy na jednu minutu, kterou pro simulaci přepočítají na čtyři sekundy". Čas ve zmenšeném modelu ubíhá jinou rychlostí než čas v reálném ději. Foto: Wikipedia.
```

```{figure} vajont_model.png
Model přehrady v údolí Vajont. Byl zdařilý, ale jeho použití s nesprávnými vstupními daty (podcenění odhadu rychlosti sesuvu hory) vedlo k tomu, že závěry nebyly relevantní. Vpravo tři postavy sledující pokus pomůžou s odhadem rozměrů. Zdroj: záběr z dokumentu Tsunami v horách a z filmu Vajont - šílenství mužů.
```

```{figure} janackova_sin.jpg
Model [Janáčkovy koncertní síně](https://www.irozhlas.cz/kultura/desetkrat-mensi-akusticky-dokonaly-model-janackovo-centrum_2107300010_btk) pro Brno. Desetkrát menší a proto s desetkrát většími frekvencemi. Zdroj: Tomáš Kemr, Český rozhlas.
```

</div>

\fi

Naučíme se vyjadřovat diferenciální rovnici v jiných proměnných tak,
aby bylo možné snížit počet parametrů v této rovnici. Pro jednoduchost
budeme uvažovat jenom případ, kdy nová proměnná je lineární funkcí
původní proměnné.

Uvažujme funkci $y$ proměnné $x$. Připomeneme si vzorce pro derivaci
součtu, derivaci konstantního násobku a derivaci složené funkce, ale
uvedeme si je v kontextu vhodném pro studium diferenciálních rovnic.

* Z derivace součtu a z derivace konstanty plyne pro funkci $y$ a konstantu $y_0$ vztah
 $$ \frac{\mathrm d (y\pm y_0)}{\mathrm dx} = \frac{\mathrm d y}{\mathrm dx} \pm \frac{\mathrm d y_0}{\mathrm dx} = \frac{\mathrm d y}{\mathrm dx} \pm 0= \frac{\mathrm d y}{\mathrm dx}.$$
* Z derivace konstantního násobku funkce plyne pro funkci $y$ a konstantu $k$ vztah
 $$ \frac{\mathrm d (ky)}{\mathrm dx} = k\frac{\mathrm d y}{\mathrm dx}.$$
* Z derivace složené funkce plyne pro konstantu $k$ a veličinu $X = kx$ vztah
  $$ \frac{\mathrm d y}{\mathrm d x} =    \frac{\mathrm d y}{\mathrm dX}   \frac{\mathrm d X}{\mathrm dx} =   \frac{\mathrm d y}{\mathrm d X} k   $$
  tj.
  $$ \frac{\mathrm d y}{\mathrm d (kx)} = \frac{\mathrm d y}{\mathrm d X} =      \frac 1k \frac{\mathrm d y}{\mathrm d x}.$$

Výše uvedené výpočty je možno shrnout do pravidla v následující poznámce.

```{prf:remark} Transformace diferenciální rovnice do jiných jednotek
:nonumber:
 Pro $Y=k_1(y-y_0)$ a $X=k_2 x$ platí   $$  \frac{\mathrm d Y}{\mathrm d X} =   \frac{\mathrm d \Bigl(k_1(y-y_0)\Bigr)}{\mathrm d (k_2 x)} = \frac{k_1}{k_2} \frac{\mathrm dy}{\mathrm dx}$$ a podobně (všimněte si druhé mocniny u $k_2$ díky druhé derivaci) $$  \frac{\mathrm d^2 Y}{\mathrm d X^2} = \frac{k_1}{k_2^2} \frac{\mathrm d^2y}{\mathrm dx^2}.$$   Výraz nalevo neobsahuje konstanty, které jsou ve výrazu   napravo. Tyto konstanty jsou v definici nových veličin $X$ a $Y$. 
```


Navíc vzorec z poznámky silně připomíná klasické počítání se   zlomky. Proto máme Leibnizův tvar zápisu derivací $\frac{\mathrm   dy}{\mathrm dx}$ při studiu diferenciálních rovnic více v oblibě, než zápis Lagrangeův, $y'$.

**Příklad.** Diferenciální rovnice tepelné výměny 

$$\frac{\mathrm dT}{\mathrm dt}=-k(T-T_\infty), \quad T(0)=T_0$$ (NZ-I)

obsahuje tři parametry: teplotu okolního prostředí $T_\infty$, počáteční teplotu $T_0$ a konstantu $k$ související s fyzikálními vlastnostmi prostředí. Postupně můžeme posunout  teplotní stupnici tak, aby teplota okolí byla nula a počáteční teplota jedna, tj. hodnotu $T$ snížíme o $T_\infty$ a upravíme dílek stupnice $(T_0-T_\infty)$-krát
$$\frac{\mathrm d\left(\frac{T-T_\infty}{T_0-T_\infty}\right)}{\mathrm dt}=-k\frac{T-T_\infty}{T_0-T_\infty}$$
vydělit konstantou $k$
$$\frac{\mathrm d\left(\frac{T-T_\infty}{T_0-T_\infty}\right)}{k\mathrm dt}=-\frac{T-T_\infty}{T_0-T_\infty}$$
a přeškálovat pomocí konstanty $k$ čas
$$\frac{\mathrm d\left(\frac{T-T_\infty}{T_0-T_\infty}\right)}{\mathrm d(kt)}=-\frac{T-T_\infty}{T_0-T_\infty}.$$
Po substituci $y=\frac{T-T_\infty}{T_0-T_\infty}$, $x=kt$ má úloha tvar

$$\frac{\mathrm d y}{\mathrm d x}=-y,\quad y(0)=1.$$ (NZ-II)

Nová rovnice {eq}`NZ-II` *neobsahuje žádné parametry* a proto je pro studium
jednodušší. Přesto je v ní obsažena veškerá informace obsažená v
rovnici {eq}`NZ-I`. Tuto informaci je však nutno interpretovat v kontextu
definice nových proměnných. Například to, že všechna řešení rovnice {eq}`NZ-II` konvergují k nule
znamená, že všechna řešení rovnice {eq}`NZ-I` konvergují k $T_\infty$. To, že řešení rovnice {eq}`NZ-II` klesne na poloviční hodnotu za čas $\ln 2$ znamená, že vzdálenost řešení rovnice {eq}`NZ-I` od rovnovážného stavu se na polovinu zmenší za čas $\frac 1k \ln 2$.

\iffalse

manimp:ODE_transformace|Vhodnou transformací je možno zredukovat počet parametrů v rovnici a tím usnadnit numerické simulace. Nematematická cesta k transformaci je vhodná volba jednotek pro sledované veličiny.

\fi

```{prf:remark} Nondimenzionalizace, rozměrová analýza
:nonumber:
Proces eliminace parametrů z modelu popsaného diferenciální rovnicí se nazývá nondimenzionalizace nebo rozměrová analýza modelu, protože eliminaci parametrů je vhodné provádět tak, aby výsledné nové veličiny vycházely bez fyzikálních jednotek. K tomu se provádí rozbor jednotek jednotlivých veličin. V jednoduchých případech však stačí primitivní postup popsaný v odstavcích výše a ukázaný na příkladu. veličina $x$ nemá fyzikální jednotku, protože je součinem konstanty $k$ (s jednotkou $\mathrm s^{-1}$) a času $t$ (s jednotkou $\mathrm s$). Je možné ji považovat za *bezrozměrný čas*. Veličina $y$ také nemá fyzikální jednotku, protože je podílem dvou teplot a je možné ji považovat za *bezrozměrnou teplotu*. 

V úloze s ochlazováním tělesa bylo zavedení nových veličin přirozené. I u méně zřejmých úloh zkušenosti ukazují, že je vhodné volit transformaci tak, aby vznikly veličiny bezrozměrné, které nemají fyzikální jednotku. Například v
*Horáček, Fyzikální a mechanické vlastnosti dřeva I* je zavedena [bezrozměrná vlhkost, bezrozměrný čas a bezrozměrná vzdálenost](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9180;lang=cz) na straně 61 pro rovnici popisující difuzi a [charakteristická délka, Biotovo číslo (bezrozměrná tepelná vodivost) a bezrozměrná teplota, bezrozměrný čas a bezrozměrná vzdálenost](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9182;lang=cz) pro rovnici popisující vedení tepla na stranách 88 a 89.

Obecné výhody transformace diferenciálních rovnic jsou následující.

* Po transformaci obsahuje rovnice v nových veličinách menší množství parametrů.
* Nové veličiny jsou bez fyzikální jednotky a tudíž vhodné pro numerické simulace, kdy se zpravidla o jednotky nestaráme.
* Nové veličiny zpravidla nabývají hodnot řádově srovnatelných s jedničkou. Nejedná se ani o tisíce ani o tisíciny. 

Všechny tři uvedené skutečnosti vedou k tomu, že s transformovanými rovnicemi se lépe pracuje v numerických modelech.
```


**Příklad.** Diferenciální rovnici logistického růstu s lovem konstantní intenzity $$\frac{\mathrm dx}{\mathrm dt}=rx\left(1-\frac xK\right)-h$$ je možno přepsat do tvaru 
$$\frac{\mathrm d\frac xK}{\mathrm d(rt)}=\frac xK\left(1-\frac xK\right)-\frac{h}{rK}$$
a po zavedení bezrozměrné velikosti populace $X=\frac xK$, bezrozměrného času $T=rt$ a bezrozměrné intenzity lovu $H=\frac{h}{rK}$ má model tvar
$$\frac{\mathrm dX}{\mathrm dT}=X\left(1-X\right)-H.$$ Jinými slovy, chování modelu například z hlediska konvergence řešení k nenulové hodnotě závisí na parametru $\frac{h}{rK}.$ Pokud se sníží nosná kapacita prostředí o dvacet procent, je nutné pro udržení stejného chování rovnice snížit lov nebo zvýšit koeficient $r$ tak, aby poměr $\frac{h}{rK}$ zůstal zachován. 

````

````{prf:algorithm} Rovnice vyšších řádů a metoda konečných diferencí
:class: dropdown

**Diferenciální rovnice vyšších řádů**

https://youtu.be/ahkeA6fopaQ


<div class='obtekat'>

\iffalse

```{figure} satelit.jpg
Téměř veškerá klasická mechanika a dynamika pohybů se redukuje na studium diferenciálních rovnic druhého řádu. Ve vesmíru i na Zemi. Zdroj: pixabay.com.
```

\fi

\iffalse

```{figure} nosnik.jpg
Příhradový nosník. Vzpěry jsou namáhány v ose. Teorii vybudoval v 18. století L. Euler, ale začala se dále rozvíjet a využívat až po sérii pádů příhradových železničních mostů v 19. století. Zdroj: www.ceskestavby.cz.
```

\fi

</div>


Je-li $x$ poloha tělesa, je derivace $\frac{\mathrm dx}{\mathrm dt}$
rychlost a druhá derivace $\frac{\mathrm d^2x}{\mathrm dt^2}$
zrychlení. Podle Newtonova pohybového zákona je součin hmotnosti a
zrychlení roven výsledné působící síle. Tato síla může mít složku
závislou na poloze (například síla, která vrací těleso do rovnovážné
polohy), složku závislou na rychlosti (odporová síla prostředí) a
složku nezávislou na poloze i rychlosti (například vnější síla). Proto
je přirozené v podstatě jakýkoliv pohyb v mechanice modelovat pomocí
diferenciální rovnice druhého řádu $$m \frac{\mathrm d^2x}{\mathrm
dt^2} = - kx - b \frac{\mathrm dx}{\mathrm dt} + F.$$ Přirozeně přitom
formulujeme počáteční podmínky pro počáteční polohu a počáteční
rychlost, tj. $x(t_0)=x_0$, $\frac{\mathrm dx}{\mathrm
dt}(t_0)=x_1$. Každá počáteční úloha má právě jedno řešení. Taková
úloha se zpravidla řeší podobně jako u diferenciálních rovnic prvního
řádu: najde se obecné řešení a poté se ze všech funkcí, které splňují
danou diferenciální rovnici, vybere ta jediná, která splňuje i
počáteční podmínky. Numerický výpočet se děje podobně jako u rovnice
prvního řádu: řešení se prodlužuje po malých krocích a v rámci každého
kroku aproximujeme pohyb rovnoměrným pohybem. ([Film Hidden figures a hlavní hrdinka propočítávající dráhu pro návrat prvního amerického astronauta.](https://www.youtube.com/watch?v=v-pbGAts_Fg))

Při studiu deformací nosníků nebo kmitů strun, ploch či těles se
setkáme s diferenciálními rovnicemi typů $$\frac{\mathrm d^2x}{\mathrm
dt^2} + kx = q $$ a $$\frac{\mathrm d^4x}{\mathrm dt^4} = q. $$ U
takových úloh definujeme podmínky ve dvou různých bodech. Například u
struny nebo u oboustranně vetknutého namáhaného nosníku je v bodech
uchycení nulová výchylka a proto je přirozené formulovat okrajové
podmínky $x(0)=0$ a $x(l)=0$. Řešení takové úlohy existuje jenom pro
některé kombinace parametrů. Fyzikální rozbor ukazuje, že okrajová
podmínka je to místo, kde se objeví efekt, že struna kmitá jenom na
některých frekvencích (na základní frekvenci na kterou je naladěna a
na vyšších harmonických frekvencích). Úlohy s okrajovými podmínkami se
v praxi vyskytují v poměrně komplikovaných situacích (posuzování ne
jednoho nosníku, ale celé konstrukce) a proto se zpravidla řeší
přibližně a převádí se na řešení soustav lineárních rovnic. 

**Poznámka** Při odvození rovnice udávající deformaci zatíženého nosníku se vychází z rovnice $$\frac 1R = \frac{M}{EI},$$ kde $R$ je poloměr oskulační kružnice (jeho převrácená hodnota je křivost), $M$ je ohybový moment a $E$ a $I$ jsou konstanty související s materiálem a tvarem nosníku. Je-li osa podél nosníku $x$ a osa $y$ kolmo, je křivost dána pomocí druhé a první derivace vztahem 
$$\frac 1R = \frac{\frac{\mathrm d^2y}{\mathrm dx^2}}{\sqrt{\left(1+\left(\frac{\mathrm dy}{\mathrm dx}\right)^2\right)^3}}.$$ Toto vede na velmi komplikovanou rovnici. Pro malé deformace je první derivace blízká k nule a pokud využijeme lineární aproximaci 
$$\frac{\alpha}{\sqrt{(1+x^2)^3}}= \alpha (1+x^2)^{-3/2}\approx \alpha ,$$
dostáváme $$\frac 1R \approx \frac{\mathrm d^2y}{\mathrm dx^2},$$ což veškeré výpočty značně zjednodušuje.


**Diferenciální rovnice metodou konečných diferencí**


Derivace aproximujeme vztahy, které odvodíme v kapitole o numerických postupech,
$$ \frac{\mathrm d f}{\mathrm dx}=f'(x)\approx  \frac{f(x+h)-f(x-h)}{2h}  $$
a 
$$ \frac{\mathrm d^2f}{\mathrm dx^2}=f''(x)\approx  \frac{f(x-h)-2f(x)+f(x+h)}{h^2}.  $$
Využijeme tuto informaci k ukázce použití na příkladu nosníku s kombinovaným namáháním.

**Příklad** (podle Autar Kaw et al.: [Finite Difference Method for
Ordinary Differential
Equations](http://nm.mathforcollege.com/topics/finite_difference_method.html).)
Deformace $y$ nosníku délky $L$ podepřeného na koncích, vystaveného
vertikálnímu zatížení $q$ a axiálnímu namáhání $T$ je dána rovnicí
$$\frac{d^2 y}{dx^2}-\frac {T}{EI} y=\frac{qx(L-x)}{2EI},$$ kde $E$ je
materiálová charakteristika a $I$ je veličina související s průřezem
nosníku (kvadratický moment průřezu, souvisí s velikostí i s tvarem). Okrajové podmínky jsou $y(0)=0$ a $y(L)=0$. 
Po dosazení za druhou derivaci dostáváme
$$\frac{y(x-h)-2y(x)+y(x+h)}{h^2}-\frac {T}{EI}
y(x)=\frac{qx(L-x)}{2EI}.$$ Pokud délku nosníku $L$ rozdělíme na $n$
částí délky $h$ a pokud označíme $x_i=hi$, $y_i=y(x_i)$, rovnice se
redukuje na rovnici $$\frac{y_{i-1}-2y_i+y_{i+1}}{h^2}-\frac {T}{EI}
y_i=\frac{qx_i(L-x_i)}{2EI}.$$ To je pro $i$ od $i=1$ po $i=n-1$
celkem $n-1$ lineárních rovnic. K tomu přidáváme rovnice na koncích
podepřeného nosníku, kdy platí $y_0=0$ a $y_n=0$. Celkem tedy máme
soustavu $n+1$ lineárních rovnic o $n+1$ neznámých. Soustava je
řešitelná. Protože pro jemné dělení je rovnic obrovské množství, není
vhodné se problém snažit zdolat metodami řešení rovnic známými ze
střední školy. Problematika spadá do oboru nazývaného lineární
algebra, kterému se začneme věnovat na příští přednášce.

Pro analogickou úlohu se vzpěrnou tlakovou pevností dřeva viz
též A. Požgaj, Štruktúra a vlastnosti dreva str. 359.

````

## Shrnutí, hlavní myšlenky

* Pokud rychlost změny veličiny souvisí s její velikostí, je modelem diferenciální rovnice. Řešením je funkce.
* K předpovědi potřebujeme také počáteční podmínku.
* Rovnice „rychlost je úměrná rozdílu od rovnováhy“ popisuje sušení, chladnutí i uvolňování látek. Rozdíl se vždy za stejnou dobu zmenší na polovinu.
* Rovnici se separovanými proměnnými řešíme oddělením proměnných a integrací.
* Rovnovážný stav najdeme tam, kde je pravá strana nulová. Stabilní je, pokud v něm pravá strana klesá.
* Eulerova metoda skládá řešení z malých lineárních kroků. Kratší krok znamená menší chybu.

**Ke zkoušce** si odneste sestavení rovnice ze slovního popisu, řešení jednoduché rovnice separací, nalezení rovnovážného stavu a jeho stability a jeden či dva kroky Eulerovy metody.

### Vzorové otázky

1. Teplota výlisku klesá rychlostí úměrnou rozdílu od teploty haly $20\,{}^\circ\mathrm C$. Zapište rovnici i počáteční podmínku pro výlisek o teplotě $100\,{}^\circ\mathrm C$.
1. Proč schnutí ke konci zpomaluje, přestože se podmínky v sušárně nemění?
1. Během sušení zvýšíme vlhkost vzduchu a rovnovážná vlhkost dřeva stoupne z $10$ na $14\,\%$. Co se stane s dílcem, který má právě $20\,\%$, a co s dílcem, který má $12\,\%$?
1. Vyřešte počáteční úlohu $y'=-2y$, $y(0)=5$.
1. Pro úlohu $y'=-2y$, $y(0)=5$ proveďte dva kroky Eulerovy metody s krokem $0{,}1$. Bude výsledek větší, nebo menší než přesná hodnota?

```{admonition} Odpovědi
:class: dropdown
1. $\frac{\mathrm dT}{\mathrm dt}=-k(T-20)$, $T(0)=100$, kde $k>0$.
1. Rychlost je úměrná rozdílu od rovnovážné vlhkosti a ten se během schnutí zmenšuje.
1. Oba se začnou blížit ke $14\,\%$. První bude dál schnout, ale pomaleji, protože rozdíl klesl z $10$ na $6\,\%$. Druhý začne vlhkost přijímat.
1. $\frac{\mathrm dy}{y}=-2\,\mathrm dx$, $\ln y=-2x+\ln 5$, tedy $y=5e^{-2x}$.
1. $y_1=5+0{,}1\cdot(-10)=4$ a $y_2=4+0{,}1\cdot(-8)=3{,}2$. Přesně je $y(0{,}2)=5e^{-0{,}4}\approx 3{,}35$. Výsledek je menší, protože pokles se během kroku zpomaluje a metoda s tím nepočítá.
```
