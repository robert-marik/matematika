# Optimalizace a rozměrová analýza

https://youtu.be/va5-0hR4tdQ

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Z daného archu chceme složit co největší krabici a na box daného objemu chceme spotřebovat co nejméně desky. Jak najít nejlepší rozměry? A co prozradí zmenšený model o skutečném výrobku?

Po této přednášce budete umět

* převést slovní zadání na funkci jedné proměnné a najít její maximum nebo minimum,
* posoudit, jestli je nalezené řešení opravdu optimem,
* odhadnout, jak se vlastnosti výrobku změní při zvětšení nebo zmenšení.
```

## Lokální extrémy

https://youtu.be/E1XxOQDtto0

Úloha *najdi nejlepší návrh* znamená najít místo, kde je sledovaná veličina největší nebo nejmenší. Zaměříme se na minima a maxima, která jsou lokální (s funkcí pracujeme
pouze na určitém intervalu, třeba i krátkém).

````{prf:algorithm} Motivace: minimum potenciální energie
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} taylor.png
Znalost minima potenciální energie je často zásadní pro nalezení stabilní konfigurace systému. Od molekul po soustavy těles. Musíme mít univerzální postup, jak tato minima hledat.
```

</div>

\fi

V příkladě s aproximací potenciálu pomocí Taylorova polynomu se nám
povedlo potenciál aproximovat pomocí kvadratické funkce v okolí
vrcholu paraboly. To je častá úloha, protože systémy s potenciální
energií se často nacházejí ve stavu blízkém minimu této
energie. Otázka je, jak toto minimum najít. Budeme řešit poněkud
obecnější úlohu, jak hledat nejenom minimální hodnotu, ale i maximální
hodnotu.

````

Následující definice si všímají bodů které mají tu vlastnost, že v okolí není možné najít body buď s vyšší funkční hodnotou (potom se jedná o lokální maximum, nikde v okolí mi funkce neukáže více) nebo s nižší funkční hodnotou (analogicky, lokální minimum).

```{prf:definition} Lokální extrémy
:nonumber:
* Řekneme, že funkce $f$ má v bodě $x_0$ *lokální maximum*, pokud platí $$f(x)\leq f(x_0)$$ pro všechna $x$ z nějakého okolí bodu $x_0$.
* Řekneme, že funkce $f$ má v bodě $x_0$ *lokální minimum*, pokud platí $$f(x)\geq f(x_0)$$ pro všechna $x$ z nějakého okolí bodu $x_0$.
* Lokální maximum a lokální minimum společně nazýváme *lokální extrémy*.
```

Kde je derivace kladná, tam funkce roste a posunutím doprava hodnotu ještě zvětšíme. Kde je záporná, tam ji zvětšíme posunutím doleva. V takových bodech maximum být nemůže a ze stejného důvodu ani minimum. Funkce tedy nemůže mít lokální extrém v bodě, kde je rostoucí nebo kde je klesající. Tuto skutečnost vyjadřuje pomocí derivací následující věta.

```{prf:theorem} Fermatova věta, nutná podmínka pro lokální extrém
:nonumber:
Má-li funkce $f$ v bodě $x_0$ lokální extrém, potom je derivace funkce $f$ v bodě $x_0$ nulová, nebo neexistuje.
```

Předchozí věta představuje *nutnou podmínku* pro lokální extrém. V bodě kde není splněna (tj. pokud je derivace v tomto bodě kladná nebo záporná) extrém nemůže nastat. Tím je eliminováno obrovské množství bodů z definičního oboru funkce. V prakticky využitelných případech nám po této eliminaci často zůstane jenom jediný bod.

Věta neříká, že v bodě s nulovou derivací extrém je. Funkce $x^3$ má v nule nulovou derivaci, a přesto všude roste. O druhu extrému rozhodne změna znaménka derivace.

https://youtu.be/W7Kf-waoHQE

Pokud řešíme úlohu s praktickým zadáním, je z povahy úlohy často
zřejmé, že lokální extrém požadovaného typu existuje a často to bývá
jediný bod, kde je derivace nulová. V takovém případě pro identifikaci
lokálního extrému stačí nutná podmínka. Pokud bodů vyhovujících nutné
podmínce máme více, nebo pokud je situace méně zřetelná, můžeme
existenci lokálního extrému posoudit pomocí následující věty. Ta
představuje *dostatečnou (postačující) podmínku* pro lokální
extrém. Stačí aby tato podmínka byla splněna a můžeme s jistotou
usoudit, že v bodě je extrém a jaký.

```{prf:theorem} Postačující podmínka pro lokální extrém
:nonumber:
Buď $f$ funkce spojitá v bodě $x_0$.

* Mění-li se v bodě $x_0$ znaménko derivace z kladného na záporné, má funkce v bodě $x_0$ lokální maximum.
* Mění-li se znaménko derivace ze záporného na kladné, má funkce v bodě $x_0$ lokální minimum.
```

Podle této věty jsou intervaly monotonie zásadní informací pro
nalezení lokálních extrémů. Vzhledem k souvislosti monotonie s
derivací je tedy nutné se věnovat nalezení intervalů, kde má funkce
kladnou derivaci a intervalů, kde má funkce zápornou derivaci.

**Poznámka.** Lokální extrém nastává tam, kde je funkce spojitá a kde
se mění monotonie. Nenastává tam, kde se monotonie spojité funkce
nemění. Přirozeně nenastává ani tam, kde funkce není definována.

Na intervalu, kde je derivace spojitá a není nikde nulová, se její znaménko nemění. Stačí proto dosadit jeden libovolný bod nalevo a jeden napravo od kandidáta.

**Příklad.** Najděte lokální extrémy funkce $f(x)=x^3-12x$.

**Řešení.** Derivace $f'(x)=3x^2-12=3(x-2)(x+2)$ je nulová pro $x=-2$ a $x=2$.

|Interval|Zvolený bod|Derivace|Funkce|
|:---|---:|:---|:---|
|$(-\infty,-2)$|$-3$|$f'(-3)=15>0$|roste|
|$(-2,2)$|$0$|$f'(0)=-12<0$|klesá|
|$(2,\infty)$|$3$|$f'(3)=15>0$|roste|

V bodě $-2$ je lokální maximum, v bodě $2$ lokální minimum.

````{prf:algorithm} Bolzanova věta a znaménko funkce
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} bolzano.png
Bolzanova věta je jedna z těch, které člověka nepřekvapí. Pokud se má funkce spojitě přehoupnout z jedné strany osy na druhou, musí tuto osu někde protnout.
```

</div>

\fi

Pro nalezení intervalů, kde je výraz závislý na jedné proměnné kladný
a kde záporný je vynikajícím nástrojem Bolzanova věta představená v
následujících odstavcích. Hodí se například pro nalezení intervalů,
kde má funkce kladnou a kde zápornou derivaci, což využijeme při
nalezení intervalů, kde je funkce rostoucí a kde klesající.

Bolzanova věta je poměrně názorné tvrzení. Hlavním přínosem pražského
matematika Bernarda Bolzana bylo, že si uvědomil, že toto tvrzení není
snadným důsledkem definice spojitosti a že přes názornost tohoto
tvrzení je nutno podat jeho přesný důkaz, který rozhodně není
jednoduchý. Jiná, zdánlivě nevinná tvrzení, však pravdivá být
nemusí. Zde se nabízí souvislost se spojitostí funkce a nakreslitelností jedním tahem. Bolzano například našel funkci, která je spojitá, ale její
graf je tak komplikovaný, že se nedá nakreslit.

Podmínka $f(a)f(b)<0$ v následující větě znamená, že funkční hodnoty
funkce $f$ v bodech $a$ a $b$ se liší znaménkem.

```{prf:theorem} Bolzanova věta
:nonumber:
 Nechť $f$ je spojitá funkce na intervalu $[a,b]$ a $f(a)f(b)<0$. Potom existuje $c$ na intervalu $(a,b)$ takové, že platí $f(c)=0.$
```


**Důsledek.**

* Na intervalu, kde je funkce spojitá a různá od nuly, se zachovává
znaménko funkce, tj. funkce je zde buď pořád kladná nebo pořád
záporná. Mezi oběma variantami se můžeme rozhodnout testováním
znaménka funkce v jednom libovolném bodě intervalu.
* Na intervalu, kde má funkce spojitou a od nuly různou derivaci, se
zachovává monotonie funkce, tj. funkce je zde buď pořád rostoucí nebo
pořád klesající. Mezi oběma variantami se můžeme rozhodnout testováním
monotonie (tj. znaménka derivace) v jednom libovolném bodě intervalu.

**Příklad.** Najděte lokální extrém funkce $y=\frac x{x^2+1}$. Derivace je $y'=\frac{(1+x)(1-x)}{(x^2+1)^2}$. 

**Příklad.** Najděte lokální extrém funkce $y=\frac{x^3}{x+2}$. Derivace je $y'=\frac{2(x+3)x^2}{(x+2)^2}$.

````

## Od zadání k optimu

Většinu práce nedá derivování, ale překlad slovního zadání. Osvědčil se tento postup.

1. **Co optimalizujeme?** Pojmenujeme veličinu, která má být největší nebo nejmenší, a zapíšeme ji vzorcem.
1. **Co můžeme měnit?** Určíme proměnné návrhu.
1. **Co je dáno?** Omezení, například objem nebo rozměr archu, použijeme k vyloučení proměnných, dokud nezbude jediná.
1. **Jaké hodnoty mají smysl?** Určíme interval, na kterém proměnnou uvažujeme.
1. **Derivujeme** a najdeme body s nulovou derivací.
1. **Posoudíme výsledek.** Zkontrolujeme změnu znaménka, krajní body a to, jestli výsledek odpovídá zdravému rozumu.

(pr-derivace-iii-krabice-z-archu)=
### Krabice z archu

**Příklad.** Ze čtvercového archu lepenky o straně $60\,\mathrm{cm}$ vystřihneme v rozích stejné čtverce a okraje ohneme nahoru. Jak velké čtverce máme vystřihnout, aby měla otevřená krabice co největší objem?

**Řešení.** Optimalizujeme objem a měníme stranu $x$ vystřiženého čtverce v centimetrech. Dno má stranu $60-2x$ a výška krabice je $x$, takže
$$V(x)=x(60-2x)^2.$$
Smysl mají hodnoty mezi $0$ a $30$. Derivujeme jako součin, druhý činitel je složená funkce.
$$\frac{\mathrm dV}{\mathrm dx}=(60-2x)^2+x\cdot 2(60-2x)\cdot(-2)=(60-2x)(60-6x)$$
Derivace je nulová pro $x=30$ a $x=10$. Pro $x=30$ nezbude žádné dno a objem je nulový. Zůstává $x=10$. Vlevo od něj je například $V'(5)=50\cdot 30>0$, vpravo $V'(20)=20\cdot(-60)<0$, jde tedy o maximum.

Nejlepší krabice má dno $40\times 40\,\mathrm{cm}$, výšku $10\,\mathrm{cm}$ a objem $16\,000\,\mathrm{cm}^3$, tedy $16$ litrů.

```{figure} krabice.png
Objem krabice v závislosti na velikosti výřezu. V maximu je tečna vodorovná.
```

(pr-derivace-iii-box-s-nejmensi-spotrebou-materialu)=
### Nejmenší spotřeba materiálu

**Příklad.** Otevřený box se čtvercovým dnem má mít objem $32$ litrů. Jaké rozměry zvolit, aby se na dno a čtyři stěny spotřebovalo co nejméně desky? Tloušťku desky zanedbejte.

**Řešení.** Počítáme v decimetrech, protože litr je krychlový decimetr. Stranu dna označíme $a$ a výšku $v$. Spotřeba je
$$S=a^2+4av.$$
Proměnné jsou dvě, ale máme omezení $a^2v=32$, tedy $v=\frac{32}{a^2}$. Po dosazení zůstane jediná proměnná.
$$S(a)=a^2+\frac{128}{a},\qquad \frac{\mathrm dS}{\mathrm da}=2a-\frac{128}{a^2}$$
Derivace je nulová pro $a^3=64$, tedy $a=4$. Pro menší $a$ je záporná a pro větší kladná, jde tedy o minimum. Box má dno $40\times 40\,\mathrm{cm}$, výšku $20\,\mathrm{cm}$ a spotřebu $48\,\mathrm{dm}^2$.

**Jak moc na optimu záleží?** Zvolíme-li dno o $10\,\%$ větší, $a=4{,}4$, vyjde spotřeba $48{,}5\,\mathrm{dm}^2$, jen o necelé procento víc. V okolí optima je derivace blízká nule, a funkce se proto skoro nemění. Pro návrháře je to dobrá zpráva. Od optima se může mírně odchýlit kvůli vzhledu, ergonomii nebo formátu desky a téměř nic ho to nestojí.

(pr-derivace-iii-nosnik-maximalni-tuhosti-z-kulatiny)=
### Nosník maximální tuhosti

<div class='obtekat'>

```{figure} nosnik.png
K problému vyřezání co nejtužšího nosníku. Budeme předpokládat krásný kmen, dokonalý válec bez vad, které by nás limitovaly při plánování, jak má výsledný trám vypadat.
```

</div>

**Příklad.** Z kulatiny o průměru $d$ chceme vyříznout nosník obdélníkového průřezu, který se při zatížení co nejméně prohýbá. Jaký má mít poměr stran?

**Řešení.** Z minulé přednášky víme, že tuhost je úměrná součinu $bh^3$, kde $b$ je šířka a $h$ výška průřezu. Úlohu zjednodušíme dvěma triky.

*Trik 1: vhodná jednotka.* Délky budeme měřit v násobcích průměru. Proto je
$d=1$. Můžeme tedy bez újmy na obecnosti předpokládat, že kulatina má
jednotkový průměr. Z Pythagorovy věty (nakreslete si průřez, tj. obdélník vepsaný do
kružnice) plyne $b^2+h^2=1$, tedy $b=\sqrt{1-h^2}$. Úloha má fyzikální smysl na intervalu $(0,1)$.

*Trik 2: druhá mocnina.* Protože uvažujeme jenom kladné délky, je funkce kladná a bude maximální tam, kde bude maximální její druhá mocnina. Místo výrazu $h^3\sqrt{1-h^2}$ proto budeme maximalizovat
$$f(h)=(bh^3)^2=(1-h^2)h^6=h^6-h^8.$$
Výhoda je zřejmá: místo součinu dvou
funkcí, z nichž jedna je navíc složená, studujeme dvoučlenný
polynom.

Derivace
$$\frac{\mathrm df}{\mathrm dh}=6h^5-8h^7=2h^5(3-4h^2)$$
je pro kladné $h$ nulová, je-li $h^2=\frac 34$. Znaménko se zde mění z kladného na záporné, jde tedy o maximum. Vychází
$$h=\frac{\sqrt 3}2,\qquad b=\sqrt{1-\frac 34}=\frac 12.$$
Nejtužší nosník má poměr výšky a šířky $\sqrt 3:1$, přibližně $1{,}73:1$, a jeho šířka je rovna polovině průměru.

**Pozor na to, co optimalizujeme.** Nejvíc dřeva využije průřez čtvercový. Pevnost v ohybu je úměrná $bh^2$ a nejpevnější nosník má poměr stran $\sqrt 2:1$. Pro každé kritérium vychází jiný tvar. Výpočet neodpoví na otázku, které kritérium je správné. To musí rozhodnout návrhář.

(pr-derivace-iii-kriticka-tloustka-izolace-trubky)=
````{prf:algorithm} Příklad: kritická tloušťka izolace trubky
:class: dropdown

**Příklad: kritická tloušťka izolace trubky**

\iffalse

<div class='obtekat'>

```{figure} kotelna_trubky.jpg
Na rozdíl od tepelné izolace rovné stěny, u trubek neplatí za každé situace že více izolace vede k menším ztrátám. Zdroj: pixabay.com
```

```{figure} izolovane_draty.jpg
Elektrikáři vidí problém tepla poněkud jinak, než topenáři. Potřebují se tepla naopak zbavovat. Zdroj: pixabay.com
```

</div>

\fi

Následující příklad je poněkud překvapivý. Představme si, že
potřebujeme obalit horkou trubku izolací, abychom snížili tepelné
ztráty. Izolace se zahřeje od trubky a vyzařuje teplo do
okolí. Vyzářené teplo je úměrné rozdílu teploty povrchu izolace a
teploty vnějšího okolí a také plošnému obsahu povrchu izolace (větší
plocha více vyzáří). Roli hraje i kvalita povrchu, to je skryto v
příslušné konstantě úměrnosti. S daným materiálem potřebujeme tedy u
izolace dosáhnout toho, aby její teplota a povrch byly co
nejmenší. Teplotu snížíme, pokud uděláme izolaci silnější, to ovšem
zvýší její povrch. A z většího povrchu se vyzáří více tepla. Přidávání
izolace by tedy mohlo být kontraproduktivní. Zdá se to být proti
logice, ale logika nás někdy může zavést na scestí a stojí za to jev
prozkoumat.

Nejprve ukážeme, že přidávání izolace opravdu může zvýšit tepelné
ztráty, ale potom se uklidníme tím, že v praktickém životě, například
při izolování topenářských trubek, tento problém nemáme. Potřebujeme
dva vzorce, které dodá fyzika, poté již budeme pracovat čistě
matematicky.

Teplo $Q$, které projde za jednotku času při ustáleném vedení tepla povrchem trubky délky $L$ o vnitřním poloměru $r$, vnějším poloměru $R$ je dáno vztahem 

$$\frac Q{2\pi Lk} \ln \frac{R}{r}=T_1-T_2,$$(3.1) 

kde $T_1$ je teplota uvnitř, $T_2$ teplota na vnějším okraji a $k$ je tepelná vodivost materiálu. Tento vzorec odvodíme později v přednášce o integrálu. 

Teplo $Q$, které za jednotku času předá plocha trubky o poloměru $R$ a teplotě $T_2$ do okolí o teplotě $T_\infty$ (přestup tepla prouděním), vztažené na jednotku povrchu trubky, je přímo úměrné rozdílu teplot, tj. platí $$\frac{Q}{2\pi  R L}=h (T_2-T_\infty).$$ Odsud

$$\frac Q{h 2\pi RL}= T_2-T_\infty.$$ (3.2)

Sečtením {eq}`3.1` a {eq}`3.2` dostaneme 
$$ \frac{Q}{2\pi L}\left(\frac 1k \ln \frac{R}{r}+\frac 1{h R}\right) = T_1-T_\infty.$$
Tento vzorec popisuje tepelné ztráty při izolaci trubky o vnitřním poloměru $r$ a teplotě $T_1$ izolací o vnějším poloměru $R$ ve vnější teplotě $T_\infty$. Parametry izolace jsou tepelná vodivost $k$ a součinitel přestupu tepla $h$. Budeme sledovat, jak se chová veličina $Q$ (tepelné ztráty) jako funkce proměnné $R$. 
$$Q(R)=2\pi L\frac {T_1-T_\infty}{\frac 1k \ln \frac{R}{r}+\frac 1{h R}}$$
Pokud chceme minimalizovat tepelné ztráty $Q$, musíme maximalizovat jmenovatel
$$f(R)=\frac 1k \ln \frac{R}{r}+\frac 1{h R}=\frac 1k \ln R -\frac 1k \ln r+\frac 1{h} R^{-1}.$$
Ostatní veličiny jsou totiž konstantní. 
Platí 
$$\frac {\mathrm d f}{\mathrm dR}=\frac 1k \frac 1R+\frac 1h (-1)R^{-2} =\frac {Rh-k}{khR^2}.$$
Derivace je nulová pro $$R=\frac kh$$ a v okolí tohoto bodu mění
znaménko ze záporného na kladné. Proto má funkce $f(R)$ v tomto bodě
minimum. To odpovídá maximu funkce $Q$. Hodnota $R=\frac kh$ tedy
odpovídá maximu funkce tepelných ztrát $Q$. Pro menší poloměr izolace
přidávání další izolace paradoxně zvyšuje tepelné ztráty. Nazývá se *kritický poloměr izolace*.

[Online graf funkce](https://sagecell.sagemath.org/?z=eJw1jkuOgzAQRPdI3KGlLGIzngDZc4JkM4h91CGOaOzYlmMswemnmc-upH6vqg8w6KCt07CliGmFEAlo89ZndAQpLnezwozGw3NxZtSQnZ7fNHkIDL10XH5wHPWpLA5wyWgpYaLMdmBbTwoccqux-ICkg_UJYdbAqnYIma9vfx9pnCD67UF2gb3ol1z_P0DwxlvijbIYbq0abuSeae1a1ZRFVFcObVkYNXXnPWSM4tgfZVl8iV525ypQda0Em59_pqxFW5vKOtHXUX60tZiqXrKwz4rdUqJXzYnrGqnWF7mukd96J18r&lang=sage&interacts=eJyLjgUAARUAuQ==)


Při použití běžných materiálů pro izolaci vodovodních a topenářských
trubek je kritický poloměr tak malý, že při praktické realizaci s
ním nemusíme pracovat a materiál se chová dle očekávání, tj. více
izolace znamená menší ztráty.

Inženýr, který má navrhnout izolaci elektrického vodiče ovšem vidí
problém trochu jinak. Potřebuje naopak tepelné ztráty maximalizovat
aby se vodič zbavoval tepla vytvořeného průchodem elektrického
proudu. Proto by izolace neměla překročit kritický poloměr.

````

````{prf:algorithm} Triky pro práci s funkcemi
:class: dropdown

1. Vhodnou volbou jednotek dokážeme eliminovat některé
parametry. Přesněji, vhodnou volbou jednotek dokážeme některým
parametrům dát konkrétní numerickou hodnotu. Vyšetřovaná funkce je
potom často jednodušší. Viděli jsme v příkladě s vytesáním nosníku maximální tuhosti z kulatiny. 
1. Je-li $g$ rostoucí, potom z definice rostoucí funkce plynou ekvivalence
$$
\begin{gathered}
  f(x)\leq f(x_0) \iff   g(f(x))\leq g(f(x_0)),\\
    f(x)\geq f(x_0) \iff   g(f(x))\geq g(f(x_0))
\end{gathered}
$$
a proto funkce $f(x)$ a $g(f(x))$ mají lokální extrémy ve stejných
bodech. Toho je možné využít, pokud vidíme, že při vhodné volbě funkce
$g$ by byla funkce $g(f(x))$ vhodnější pro hledání lokálních
extrémů. Viděli jsme v příkladě s vytesáním nosníku maximální tuhosti z kulatiny. 
1. Podobně jako v předchozím bodě je možné uvažovat i klesající funkce
$g$. Ale protože klesající funkce obrací směr nerovností, mění se
lokální maximum na lokální minimum a naopak. 
$$
\begin{gathered}
  f(x)\leq f(x_0) \iff   g(f(x))\geq g(f(x_0)),\\
    f(x)\geq f(x_0) \iff   g(f(x))\leq g(f(x_0))
\end{gathered}
$$
Viděli jsme v příkladě s
tepelnými ztrátami tepelně izolovaných trubek. Zde jsme využili toho,
že zúžení funkce $\frac 1x$ na kladná čísla je klesající.

````

````{prf:algorithm} Symetrie a parita funkce
:class: dropdown

https://youtu.be/5vRoVfXUbvE

V následující definici se budeme zajímat o to, jestli existuje nějaký
vztah mezi funkční hodnotou v bodě $x$ z definičního oboru a v bodě
opačném.

```{prf:definition} Parita funkce
:nonumber:
   Nechť je pro funkci $f$ a libovolný bod $x$ definičního oboru definována kromě $f(x)$ i hodnota $f(-x)$.

* Řekneme, že funkce $f$ je *sudá*
pokud platí $f(-x)=f(x)$.
* Řekneme, že funkce $f$ je *lichá*
pokud platí $f(-x)=-f(x)$.
* Řekneme, že funkce $f$ má *paritu*, je-li
sudá nebo lichá.
```


\iffalse

<div class='obtekat'>

```{figure} teplotni_modifikace.jpg
Tepelná modifikace dřeva ve VCJR Útěchov. Úloha je symetrická, teplo prostupuje do dřeva stejným způsobem shora jako zespoda. Díky tomu je složitost úlohy poloviční. Zdroj: J. Dömény.
```

</div>

\fi

Graf sudé funkce je osově souměrný podle osy $y$.  Graf liché funkce
je středově souměrný podle bodu $[0,0]$.

U sudé funkce stačí mít algoritmus nebo tabulky pro kladné argumenty. Například kosinus je sudá funkce a platí $$\cos(-x)=\cos(x).$$ Analogicky pro funkci sinus jako pro lichou funkci platí $$\sin(-x)=-\sin (x).$$

```{prf:remark} Využití sudosti v materiálovém inženýrství
:nonumber:
 Funkční hodnoty sudé funkce jsou rozloženy symetricky podle osy $y$. Pokud víme, že úloha bude mít osově symetrické řešení, můžeme tuto znalost použít a hledat řešení mezi sudými funkcemi. Například při řešení prostupu tepla deskou, kdy stejný fyzikální proces probíhá na obou stranách desky, je přirozené modelovat jenom polovinu desky a uprostřed nastavit podmínku, která umožní sudé prodloužení do druhé poloviny. Většinou to bývá nulovost derivace. Proto se například při nestacionární difuzi používá v definici bezrozměrného času, který charakterizuje fyzikální proces, polovina tloušťky materiálu. Viz P. Horáček, Fyzikální a mechanické vlastnosti dřeva I nebo odpovídající [e-opora](https://is.mendelu.cz/eknihovna/opory/zobraz_cast.pl?cast=9180).
```


Sudé a liché funkce jsou, díky svým vlastnostem, v jistém smyslu
pěkné. V matematice se často snažíme zapsat nějaký objekt pomocí
podobných pěkných objektů. Uvidíme to později například při popisu
deformace. Jako ukázku přístupu si můžeme už teď ukázat následující
snadnou větu. Věta je teď asi málo užitečná, ale naučíme se na ní
trik, kterým později rozdělíme složitější objekt (matici) na součet
dvou jiných a šikovnějších objektů (součet symetrické a antisymetrické
matice).

```{prf:theorem} O rozkladu funkce na součet sudé a liché funkce
:nonumber:
 Platí $$f(x)=\frac{f(x)+f(-x)}2 + \frac{f(x)-f(-x)}2.$$
Každou funkci definovanou na $(-\infty,\infty)$ je možné takto rozložit na součet sudé a liché funkce.
```


**Příklad.** Pro funkci $f(x)=e^x$ dostáváme
$$e^x=\frac{e^x+e^{-x}}2+\frac{e^x-e^{-x}}2.$$ Dvě funkce na pravé
straně mají význam v aplikacích a nazývají se hyperbolický kosinus,
$\cosh x$, a hyperbolický sinus, $\sinh x$.

**Příklad.** Je-li funkce $f(x)$ polynom, potom rozkladem na sudou a lichou část dostaneme polynomy, které jsou tvořeny členy původního polynomu tak, že sudá část obsahuje právě členy se sudým exponentem a lichá část právě členy s lichým exponentem.

**Využití parity při technických výpočtech**

<div class='obtekat'>

\iffalse

```{figure} nosnik_3bodovy.png
Tříbodový ohyb nosníku. Sleduje se veličina symetricky rozložená vzhledem ke středu (napětí ve směru nosníku).
```

\fi

\iffalse

```{figure} nosnik_ctvrtina.png
Tříbodový ohyb nosníku s využitím symetrie. Počítá se jenom čtvrtina tělesa.
```

\fi

\iffalse

```{figure} beam_smyk.png
Tříbodový ohyb nosníku. Sledovaná veličina (smykové napětí v rovině boční stěny) je symetrická, ale vlevo i vpravo se liší znaménkem.
```

\fi

</div>

Model tříbodového namáhání nosníku vykazuje dvě roviny symetrie: uprostřed (levá půlka je zrcadlem pravé) a uprostřed podélně podle svislé osy. Stačí tedy modelovat jenom čtvrtinu nosníku. To je výhoda. Protože dřevo je anizotropní materiál s nelineárními materiálovými vlastnostmi, trvá řešení modelu i na nejrychlejších počítačích dlouho a využití symetrie dokáže značně zkrátit čas výpočtu. Na obrázku nahoře je tříbodové namáhání nosníku modelované i s podporami použitými pro deformaci. Dole je zjednodušená situace, kdy nás zajímá jenom část mezi levou dolní a prostřední horní čelistí zkušebního stroje. Protože se jedná jenom o výřez, končí pravá strana poněkud nepřirozeně. Po zrcadlovém doplnění chybějící části nosníku se však obě poloviny spojí a výsledek bude odpovídat modelování celého nosníku. 

Na dvou obrázcích je barevně napětí ve vodorovném směru. Pokud bychom na přední stranu nakreslili vodorovné čárečky, souvisí toto napětí se silou, která se snaží tyto čárečky natáhnout (kladná hodnota, červená barva) nebo stlačit (záporná hodnota, modrá barva). Z popisu je jasné, že situace je symetrická. Z obrázku například vyčteme, která část je podél nosníku namáhána tahem a která tlakem a jak velká jsou tato tahová a tlaková napětí. Co je však důležité, pravá polovina je zrcadlovou kopií levé poloviny a proto není nutné zde výpočty opakovat. Výsledná funkce bude sudou funkcí proměnné $x$, pokud počátek soustavy umístíme do středu nosníku a osu $x$ orientujeme ve směru nosníku. 

Třetí obrázek znázorňuje smykové napětí v rovině $xz$, tj. v rovině boční stěny. Pokud bychom si na boční stěně nakreslili čtverečky, sledujeme tímto sílu, snažící se tyto čtverečky deformovat. Situace je opět symetrická, jako v zrcadle. Ale v tomto případě platí, že co se zkosí doprava se v zrcadle zkosí doleva a naopak. Proto se sledovaná veličina liší v levé a pravé půlce znaménkem. Bude popsána funkcí, která je lichou funkcí proměnné $x$. Stačí vypočítat levou půlku a podle ní doplnit půlku pravou.

Pro zajímavost: u dřeva jako nelineárního anizotropního materiálu je nutné před výpočtem rozhodnout, na kolik elementů se během výpočtu těleso rozdělí a při výpočtu postupně zvyšovat zatížení, sledovat poměry v každém kousku tělesa a rozhodovat, kdy se dostaneme mimo platnost Hookova zákona pro deformaci a přepneme v daném místě na nelineární chování. Proto výpočet trvá cca 20 minut nebo 40 minut (podle velikosti elementů, na které se těleso rozdělí). Oproti tomu výpočet například s ocelí trvá řádově vteřiny, protože úloha je lineární, izotropní, dá se vypočítat hned konečný stav a je možné během výpočtu zmenšovat velikost elementů jenom v místech, kde to je nutné. U dřeva výpočet jedné čtvrtiny modelu výrazně pomůže, závislost doby výpočtu na složitosti dokonce není lineární. Výpočet čtvrtinového modelu trvá výrazně kratší dobu než je čtvrtina doby pro výpočet celého modelu.

````

### Když je optimum na kraji

Nulová derivace není jediná možnost. Chceme-li co nejlehčí polici, hmotnost s tloušťkou stále roste a nikde nemá nulovou derivaci. Nejlehčí je tedy nejtenčí deska, která ještě splní podmínku na průhyb. V praxi se to stává často. Optimum leží na hranici dané normou, pevností nebo tím, co se vyrábí. Proto vždy kontrolujeme i krajní hodnoty intervalu.

```{admonition} Otázka
:class: tip
Výrobce chce minimalizovat cenu boxu. Dno je z dvakrát dražšího materiálu než stěny. Bude optimální box vyšší, nebo nižší než v našem příkladu?
```

```{admonition} Odpověď
:class: dropdown
Vyšší a užší, protože se vyplatí šetřit na dně. Cena je úměrná výrazu $2a^2+\frac{128}{a}$. Derivace $4a-\frac{128}{a^2}$ je nulová pro $a^3=32$, tedy $a\approx 3{,}17\,\mathrm{dm}$ a $v\approx 3{,}17\,\mathrm{dm}$. Box vyjde krychlový.
```

## Rozměrová analýza a zmenšené modely

https://youtu.be/C4_3IbbLpiI

Naučíme se, že některé vztahy mezi veličinami se dají určit z
fyzikálních jednotek těchto veličin. Některé vlastnosti výrobku tak lze odhadnout bez podrobného výpočtu.

(pr-derivace-iii-zmensene-modely-zidle-v-meritku)=
### Podobnost

Zvětšíme-li všechny rozměry tělesa $k$-krát, zvětší se všechny jeho plochy $k^2$-krát a objemy $k^3$-krát. Platí to pro krychli i pro křeslo. To je princip
známý z elementární matematiky jako podobnost. Proto objem koule o
poloměru $r$ je objem koule o jednotkovém poloměru vynásobený faktorem
$r^3$ a analogické tvrzení platí i pro krychli. Podobnost nacházíme i
v živé přírodě. Výrazná je například u ryb, kdy velká ryba je často
tvarově blízká zvětšené malé rybě (viz S. Vogel, Comparative
biomechanics, kap. 3). V technických aplikacích najdeme stejný princip
u skladování sypkého materiálu (písek nasypaný na hromadu zaujme tvar
kužele, úhel u vrcholu je daný vlastnostmi písku) nebo vyprazdňování
nádrže ve tvaru trychtýře (tekutina má tvar kužele s úhlem u vrcholu
daným trychtýřem).

**Příklad.** Model židle v měřítku $1:5$ ze stejného materiálu váží $40\,\mathrm g$. Skutečná židle bude vážit $5^3\cdot 40\,\mathrm g=5\,\mathrm{kg}$. Na její povrch bude potřeba $5^2=25$krát víc laku.

Odtud plyne důležité varování. Hmotnost roste s třetí mocninou rozměru, ale průřez nohou, které ji nesou, jen s druhou. Napětí od vlastní tíhy je proto u skutečného výrobku pětkrát větší než u modelu. Co drží jako model, nemusí držet ve skutečnosti.

### Bezrozměrné veličiny

Rozšíření myšlenky podobnosti je rozměrová analýza. Fyzikální zákon nemůže záviset na tom, jestli měříme v milimetrech, nebo v palcích. Musí proto jít zapsat pomocí veličin, které žádnou jednotku nemají.

```{prf:theorem} Buckinghamova věta, Pi-teorém
:nonumber:
Vztah mezi $n$ veličinami, jejichž jednotky lze sestavit z $m$ nezávislých jednotek, je možno zapsat jako vztah mezi $n-m$ bezrozměrnými veličinami.
```

(pr-derivace-iii-rozmerova-analyza-pruhybu-police)=
**Příklad (průhyb police).** Průhyb $w$ (m) závisí na rozpětí $L$ (m), tloušťce $h$ (m), zatížení na jednotku plochy $p$ (Pa) a modulu pružnosti $E$ (Pa). Šířka roli nehraje, protože dvě stejné police vedle sebe se prohnou stejně jako jedna. Máme $n=5$ veličin a $m=2$ nezávislé jednotky, metr a pascal. Stačí tedy tři bezrozměrné veličiny, například
$$\frac wL,\qquad \frac hL,\qquad \frac pE,$$
a mezi nimi musí platit vztah $$\frac wL=F\left(\frac hL,\frac pE\right).$$
Místo závislosti na čtyřech veličinách stačí zkoumat závislost na dvou. To výrazně sníží počet potřebných pokusů. Vztah mezi veličinami jsme přitom odhalili jenom z fyzikálních jednotek, bez hlubší znalosti
fyzikálního pozadí. Stačí identifikovat relevantní parametry.

Vzorec pro průhyb police, který známe z minulé přednášky, tomu opravdu odpovídá. Pro $q=pb$ vyjde
$$\frac wL=\frac{5}{32}\cdot\frac pE\left(\frac Lh\right)^3.$$

**Co z toho plyne pro model.** Zmenšíme-li polici ve všech rozměrech pětkrát a použijeme stejný materiál i stejné zatížení na jednotku plochy, zůstanou $\frac hL$ i $\frac pE$ stejné. Stejný je tedy i poměr $\frac wL$. Průhyb naměřený na modelu stačí vynásobit pěti.

Je-li však zatížením vlastní tíha desky, je $p=\rho gh$ a při zvětšení roste. Dvakrát větší police se vlastní tíhou prohne v poměru k rozpětí dvakrát víc, v milimetrech čtyřikrát víc.

(pr-derivace-iii-rozmerova-analyza-dalsi-priklady)=
````{prf:algorithm} Rozměrová analýza: další příklady
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} trinity.jpg
Nejslavnější aplikace rozměrové analýzy a Buckinghamova $\Pi$-teorému je odhad energie atomové bomby Trinity. Energie (20kt TNT) byla přísně tajná, ale pomocí rozměrové analýzy a veřejně publikované fotky v časopise Life ji G. I. Taylor odhadl na 22kt TNT bez složitých výpočtů. Zdroj: http://chalkdustmagazine.com/features/the-buckingham-pi-theorem-and-the-atomic-bomb/
```

</div>

\fi

Rozměrová analýza je založená na poznatku,
že fyzikální zákony je možno vyjadřovat v různých jednotkách. Formální
postup umožňuje například následující věta.

```{prf:theorem} Buckinghamův Pi-teorém
:nonumber:
 Rovnici $$F_0(x_1,x_2,\dots,x_n)=0,$$ resp. $$x_1=F(x_2,\dots,x_n),$$ která vyjadřuje fyzikální zákon a obsahuje
$n$ veličin (včetně fyzikálních a materiálových konstant) vyjádřených pomocí $m$ základních
jednotek je možno zapsat jako rovnici vyjádřenou pomocí $(n-m)$
bezrozměrných parametrů, tj. $$f_0(\pi_1,\pi_2,\dots,\pi_{n-m})=0,$$
nebo
$$\pi_1=f(\pi_2,\dots,\pi_{n-m}).$$
```


Formální tvar a metoda výběru bezrozměrných parametrů jsou v tuto
chvíli pro nás poměrně komplikované a proto bude nejjednodušší si
problematiku ukázat na příkladech. Vztah mezi veličinami
odhalíme až na detaily typu multiplikativní konstanta.

**Příklad (vztah mezi rychlostí, dráhou a dobou u pohybu konstantní rychlostí).** U pohybu konstantní rychlostí jsou relevantní parametry rychlost $v$ v kilometrech za hodinu, doba $t$ v hodinách a dráha $s$ v kilometrech. To jsou tři veličiny vyjádřené pomocí dvou základních jednotek. Existuje tedy jediná bezrozměrná veličina, pomocí které je možno zapsat souvislost mezi parametry pohybu. Tu je možno sestavit jediným možným způsobem (až na případné mocniny) a to ve tvaru $$\pi_1=\frac{vt}{s}.$$ Podle Buckinghamova teorému tato veličina musí být konstantní, tj. musí platit $\frac{vt}{s}=k$ pro nějakou konstantu $k$. Prozkoumáním modelového případu, kdy rychlost, dráha i čas jsou jednotkové, vidíme, že konstanta musí být rovna jedné a proto platí $$\frac{vt}{s}=1.$$ Odsud již snadno nalezneme $v=\frac{s}{t}$ a další variace vzorce pro rovnoměrný pohyb tak jak je známe ze základní školy.

**Příklad (vztah mezi objemem a povrchem koule).** Pro nalezení
přepočtu mezi objemem koule $V$ (v metrech krychlových) a povrchem
koule $S$ (v metrech čtverečních) máme $n=2$ (veličiny $S$ a $V$) a
$m=1$ (jediná základní jednotka metr). Tedy platí $n-m=1$ a vztah se
dá zapsat pomocí jedné bezrozměrné veličiny. Pro tuto veličinu
existuje jenom jediná možná varianta: $\pi_1=V^2 S^{-3}$. Potom je
funkce $f$ konstantní a pro nějakou hodnotu $k$ platí $$V^2 S^{-3}=k$$
a odsud $$V^2=k S^{3}.$$ Tedy vhodné mocniny objemu a obsahu jsou si
úměrné. Tento výsledek je možné získat i kombinací vzorců $V=\frac 43
\pi r^3$ a $S=4\pi r^2$, ovšem je nutná znalost těchto vzorců a
provedení netriviálního množství matematických výpočtů. Jako výsledek
takové detailnější analýzy bychom navíc věděli, jaká je hodnota
konstanty úměrnosti $k$. My jsme si však chtěli ukázat dosažení
výsledku s minimální námahou a s minimálními vstupními znalostmi,
abychom podobný postup mohli používat i v jiných případech, kdy
alternativní postup nemáme k dispozici.

\iffalse

<div class='obtekat'>

```{figure} strom_praha_2019.jpg
Vánoční strom pro Prahu v prosinci 2019. Ořezání průměru kmene na polovinu sníží tuhost kmene cca 16-krát (za předpokladu homogenity, ve skutečnosti je to ještě výraznější). Vánoční strom v Praze proto musí držet ocelová lana. Zdroj: Pražský deník
```

```{figure} nosniky_unod.jpg
Nosníky obdélníkového průřezu. Trojnásobný nosník má devětkrát větší tuhost než nosníky tři. Slepením tří nosníků k sobě zvýšíme tuhost devětkrát ve srovnání s případem, kdy bychom je na sebe volně položili.
```

</div>

\fi

**Příklad (tuhost nosníků čtvercového a kruhového průřezu).** Veličinou ovlivňující tuhost nosníku při
daném materiálovém složení je kvadratický moment průřezu $I$ v
jednotkách metr na čtvrtou. Pokud je průřez nosníku daný jenom jedním
délkovým parametrem $a$ (například čtvercový nebo kruhový průřez),
máme stejný případ jako výše, kdy počet parametrů o jedničku převyšuje počet základních jednotek: $n=2$ a $m=1$. Vztah mezi
kvadratickým momentem průřezu $I$ a rozměrem $a$ se dá vyjádřit pomocí jedné bezrozměrné veličiny a  máme vlastně jenom jedinou možnost jak tuto veličinu sestavit: $$\pi_1=\frac {I}{a^4}.$$ Stejně jako v předchozím
příkladě existuje konstanta $k$ taková, že $\frac I{a^4}=k,$ tj. $$I=ka^4.$$ Po seznámení se
s dvojným integrálem uvidíme, že pro čtvercový průřez o straně čtverce
$a$ je $k=\frac 1{12}.$

**Příklad (tuhost nosníků obdélníkového průřezu).** Budeme pokračovat
v předchozím příkladě. Pro obdélníkový průřez o rozměrech $w$ krát $h$
je $n=3$ (tři veličiny $w$, $h$, $I$) a $m=1$ (jediná základní
jednotka metr). Pokud však víme, že dva nosníky vedle sebe se
prohýbají stejně, jako by byly spojeny, víme, že mezi $I$ a $w$ musí
být přímá úměrnost. Proto můžeme místo kvadratického momentu průřezu
pracovat s kvadratickým momentem na jednotku šířky $\frac Iw$ v
jednotkách metr na třetí a potom stejně jako v minulém případě
existuje konstanta $k$ taková, že $\frac Iw=kh^3,$ tj. $$I=kwh^3.$$ To
je přesně v souladu s tvrzením, které jsme použili v příkladu s
maximalizací tuhosti nosníku obdélníkového průřezu, kdy jsme tvrdili,
že mírou tuhosti je součin $wh^3$.

Pokud více nosníků pokládáme na sebe nebo vedle sebe, tuhost se
sčítá. Pokud nosníky vedle sebe slepíme bočními hranami, nic se
nezmění, protože na spoji není žádné tahové napětí. Tuhost tedy roste
lineárně s šířkou. Pokud tři nosníky položíme na sebe, vzroste tuhost
na trojnásobek jednoho nosníku.  Tuhost nosníku však také roste se
třetí mocninou výšky.  Nosníky položené na sebe a slepené se chovají
jako jediný nosník. Pokud tři nosníky slepíme nebo spojíme hřebíky,
vzroste tuhost $3^3$-krát, tj. 27-krát v porovnání s jediným
nosníkem. Tři spojené nosníky mají tedy devítinásobnou tuhost v
porovnání se třemi na sobě volně položenými.

````


## Shrnutí, hlavní myšlenky

* Derivace dokáže detekovat růst a klesání funkce a díky tomu dokážeme také detekovat body, kde se růst zastaví a změní na klesání nebo naopak. Tyto body nás přirozeně zajímají, protože v těchto bodech je studovaná veličina maximální nebo minimální a to má dopad při minimalizaci nákladů, maximalizaci pevnosti či zisku a jiných úlohách z praktického života.
* Extrém může nastat jen tam, kde je derivace nulová nebo neexistuje, případně na kraji intervalu. O druhu extrému rozhoduje změna znaménka derivace.
* Klíčem k úloze je určit, co optimalizujeme, co můžeme měnit a co je dáno. Omezení slouží k vyloučení proměnných.
* V okolí optima se výsledek mění jen málo. Malá odchylka od optima je levná.
* Silným nástrojem dokáží být i jednodušší postupy, jako například rozměrová analýza. Při zvětšení $k$-krát rostou plochy $k^2$-krát a objemy $k^3$-krát. Bezrozměrné veličiny umožňují přenést výsledek z modelu na skutečný výrobek.

**Ke zkoušce** si odneste souvislost derivace s růstem a klesáním funkce a to, jakou hodnotu má derivace v místě, kde je veličina největší nebo nejmenší. Právě na to se písemky ptají. Celá optimalizační úloha ani rozměrová analýza se v písemkách z posledních let neobjevily. Jejich zvládnutí si ověříte na kontrolních otázkách a na cvičení.

(pisemky-derivace-iii)=
### Otázky z písemek

1. Funkce $\rho(T)$ udává hustotu vody v závislosti na teplotě $T$. Při teplotě $4\,{}^\circ\mathrm{C}$ má voda největší hustotu. Jakou hodnotu má v tomto bodě derivace $\frac{\mathrm d\rho}{\mathrm dT}$ a proč? Co je možné říci o znaménku této derivace pro teploty mezi $0\,{}^\circ\mathrm{C}$ a $4\,{}^\circ\mathrm{C}$ a co pro teploty nad $4\,{}^\circ\mathrm{C}$?
1. Derivace souvisí s monotonií funkce (růstem a klesáním). Jak? Zformulujte příslušná tvrzení.
1. Napište, jak by bylo slovně možno interpretovat skutečnost, že derivace průměrné denní teploty v určitém týdnu je nulová. (Pokud takový případ nemůže nastat, vysvětlete proč.)
1. Na rozdíl od řady jiných živočichů jsou malé ryby přibližně zmenšeniny velkých ryb a proto je u nich hmotnost přibližně úměrná třetí mocnině délky. Najděte souvislost mezi rychlostí, s jakou roste hmotnost kapra, a rychlostí, s jakou roste délka kapra.

```{admonition} Odpovědi
:class: dropdown
1. V bodě maxima je derivace nulová, tečna ke grafu je vodorovná. Kdyby byla derivace kladná nebo záporná, funkce by v tomto bodě rostla nebo klesala a maximum by zde být nemohlo. Mezi $0\,{}^\circ\mathrm{C}$ a $4\,{}^\circ\mathrm{C}$ hustota s teplotou roste, derivace je kladná. Nad $4\,{}^\circ\mathrm{C}$ hustota klesá, derivace je záporná.
1. Má-li funkce na intervalu kladnou derivaci, je na tomto intervalu rostoucí. Má-li na intervalu zápornou derivaci, je na něm klesající.
1. Průměrná denní teplota se během týdne neměnila, neoteplovalo se ani neochlazovalo. Je-li derivace nulová jenom v jednom okamžiku, teplota se v něm přestala měnit, například dosáhla maxima nebo minima.
1. Je-li $m$ hmotnost a $\ell$ délka, platí $m=k\ell^3$. Derivováním podle času dostaneme $\displaystyle\frac{\mathrm dm}{\mathrm dt}=3k\ell^2\,\frac{\mathrm d\ell}{\mathrm dt}$. Při stejné rychlosti růstu délky tedy hmotnost velkého kapra roste rychleji než hmotnost malého.
```

### Kontrolní otázky

1. Najděte lokální extrém funkce $f(x)=x^2-6x+1$ a určete jeho druh.
1. Obdélníkový panel má mít obvod $4\,\mathrm m$ a co největší obsah. Co je proměnná, co omezení a co se optimalizuje? Jaké rozměry vyjdou?
1. Může mít funkce maximum v bodě, kde derivace není nulová? Uveďte příklad.
1. Model skříňky v měřítku $1:10$ váží $30\,\mathrm g$. Kolik bude vážit skutečná skříňka ze stejného materiálu?
1. Optimální výška výrobku vyšla $71{,}3\,\mathrm{cm}$. Z ergonomických důvodů chcete $73\,\mathrm{cm}$. Proč to pravděpodobně příliš nezvýší spotřebu materiálu?

```{admonition} Odpovědi
:class: dropdown
1. $f'(x)=2x-6$ je nulová pro $x=3$. Znaménko se mění ze záporného na kladné, jde o minimum s hodnotou $f(3)=-8$.
1. Proměnná je jedna strana $a$, omezení je $2a+2b=4$, tedy $b=2-a$. Optimalizuje se obsah $S=a(2-a)$. Derivace $2-2a$ je nulová pro $a=1$, panel je čtverec $1\times 1\,\mathrm m$.
1. Ano, na kraji intervalu. Funkce $f(x)=x$ na intervalu $[0,1]$ má maximum v bodě $1$, i když má všude derivaci jedna.
1. $10^3\cdot 30\,\mathrm g=30\,\mathrm{kg}$.
1. V okolí optima je derivace blízká nule, a spotřeba se proto při malé odchylce mění jen nepatrně.
```
