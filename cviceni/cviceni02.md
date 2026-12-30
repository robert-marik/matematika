# Využití derivací v matematických modelech

>   * Procvičíme si interpretaci derivace jako rychlosti změny.
>   * Naučíme se sestavovat matematické modely situací, ve kterých se veličina mění nekonstantní rychlostí.
>   * Prerekvizitou je schopnost chápat derivaci jako rychlost změny a umět
>     matematicky vyjádřit úměrnost mezi veličinami.

## Tepelná výměna podle Newtonova zákona

\iffalse

```{figure} room.jpg
pixabay.com
```

\fi

Newtonův zákon ochlazování je možné použít pro tělesa, u nichž teplota je ve všech místech stejná a efekty spojené s vedením tepla jsou zanedbatelné. Takové objekty charakterizujeme nízkým Biotovým číslem (naučíte se v navazujících předmětech jako Fyzikální vlastnosti dřeva). Předpokládejme, že nevytápěná místnost tyto podmínky splňuje.

Teplota v místnosti, kde se přestalo topit při teplotě
$T=23^\circ\mathrm{C}$, se mění tepelnou výměnou s okolím. Rychlost,
s jakou teplota místnosti v zimě klesá, je úměrná rozdílu teplot
v místnosti a venku. Vyjádřete toto pozorování kvantitativně pomocí
derivací. Sestavíte tím matematický model popisující pokles teploty
v této místnosti.

_V tomto příkladu se učíme, že tam, kde se pracuje s rychlostmi změn, hraje při kvantitativním popisu roli derivace. Ze střední školy známe tvary fyzikálních zákonů a vztahů v omezené platnosti, kdy se rychlost nemění (jako například  rovnoměrný pohyb) nebo mění jenom velmi speciálním způsobem (jako například  rovnoměrně zrychlený pohyb). Pomocí derivací tato omezení středoškolské fyziky padají._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $T$ teplota a $t$ čas, je veličina $\frac{\mathrm dT}{\mathrm dt}$ rychlost, s jakou roste teplota a veličina $-\frac{\mathrm dT}{\mathrm dt}$ rychlost, s jakou teplota klesá. Podle předpokladů platí
$$
  -\frac{\mathrm dT}{\mathrm dt}=k(T-T_{\text{venku}})
$$
a model má tvar
$$
  \frac{\mathrm dT}{\mathrm dt}=-k(T-T_{\text{venku}}),\quad T(0)=23^\circ\mathrm{C}
$$
kde $k$ je konstanta úměrnosti a $T_{\text{venku}}$ teplota venku.

*Poznámka:* K dispozici je [počítačová simulace](https://gist.github.com/robert-marik/b7a8a893ffbdd248081314e30b73a2b7) pro vizualizaci řešení. 

```

## Model růstu úměrného vzdálenosti od cílové hodnoty
\iffalse

```{figure} pstruh.jpg
Model popsaný v této úloze se často používá například při studiu růstu ryb. Obrázek: pixabay.com, PublicDomainImages
```

\fi

Mnoho
živočichů roste tak, že mohou dorůstat jisté maximální délky a
rychlost jejich růstu je úměrná délce, která jim do této maximální
délky chybí (tj. kolik ještě musí do této maximální délky
dorůst). Sestavte matematický model popisující takovýto růst
(von Bertalanffy growth model).

_Jakmile vidíme, že v zadání figuruje rychlost změny veličiny,
  která nás zajímá, je jasné, že kvantitativní model bude obsahovat
  derivaci. Zatím se učíme model zapsat, později ho budeme umět i vyřešit._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $L$ délka a $L_{\max}$ maximální délka, potom do maximální délky chybí  $L_{\max}-L$ a model má tvar $$\frac{\mathrm dL}{\mathrm dt}=k (L_{\max}-L).$$


```

## Kontaminace a čištění

\iffalse

```{figure} kontaminace.jpg
pixabay.com
```

\fi

Znečišťující látky se v kontaminované oblasti rozkládají tak, že za den se samovolně rozloží 
$8\%$ aktuálního znečištění. Kromě toho pracovníci odstraňují látky rychlostí $30$
galonů denně. Vyjádřete tento proces kvantitativně pomocí vhodného
modelu.

_Tento příklad opět zmiňuje rychlost změny, tj. derivaci. Tentokrát se na změně podílejí dva procesy a jejich účinek se sčítá. Příklad navíc připomíná, jak se pracuje se změnou vyjádřenou procenty. Toto je používané například při úročení spojitým úrokem. Pokud pokles změníme na růst, tj. pokud změníme
  znaménka u derivace, máme okamžitě model růstu financí na účtu, na kterém se pravidelně připisuje úrok a k tomu se přidává fixní úložka._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $y$ znečištění v galonech a $t$ čas ve dnech, má model tvar
$$\frac{\mathrm dy}{\mathrm dt}=-0.08y-30.$$

```

## Logistická rovnice: model využívání přírodních zdrojů

\iffalse

```{figure} lov.jpg
pixabay.com
```

\fi 

Při modelování růstu populace o velikosti $x(t)$ často pracujeme s populací žijící v prostředí s omezenou úživností (nosnou kapacitou). Často používáme model $$\frac{\mathrm d x}{\mathrm dt}=rx\left(1-\frac xK\right),$$
kde $r$ a $K$ jsou parametry modelu (reálné konstanty).  Nakreslete
graf funkce $f(x)=rx\left(1-\frac xK\right)$ a ověřte, že pro velká
$x$ je $f(x)$ záporné a velikost populace proto klesá. Pokud populaci
lovíme konstantní rychlostí, sníží se pravá strana o konstantu, kterou
označíme $h$. Ukažte, že pro intenzivní lov bude pravá strana rovnice
pořád záporná a intenzivní lov tak způsobí vyhubení populace. Dá se
najít kritická hodnota lovu oddělující vyhynutí populace a její
trvalé přežívání?

_Toto je asi nejdůležitější rovnice pro modelování biologických jevů. Používá se při modelování vývoje obnovitelných zdrojů a bývá modifikována pro konkrétní případy podle toho, jak populace interaguje s okolím._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Funkce $f(x)=rx\left(1-\frac xK\right)$ je kvadratická funkce s nulovými body $x=0$ a $x=K$, vrcholem uprostřed mezi nulovými body (tj. pro $x=\frac K2$) a parabola je otočená vrcholem nahoru. Proto je napravo od $x=K$ záporná. To odpovídá tomu, že populace s velikostí přesahující nosnou kapacitu v dlouhodobém horizontu vymírá.

Funkce $f_h(x)=rx\left(1-\frac xK\right)-h$ vznikne posunutím funkce $f(x)=rx\left(1-\frac xK\right)$ o $h$ dolů. Pokud posuneme hodně, dostane se celá parabola pod osu $x$ a funkce bude pořád záporná. Kritická hodnota je v situaci, kdy mizí možnost, že $f_h(x)$ má body, kde je kladná a populace se může rozvíjet. To nastane,  pokud se vrchol paraboly dostane na osu $x$, tj. $h$ je rovno funkční hodnotě funkce $f(x)$ v bodě $x=\frac K2.$

```

## Populace jelenů

\iffalse

```{figure} deer.jpg
pixabay.com, autor Free-Photos
```

\fi

Populace jelenů v národním parku přibývá rychlostí 10\% za
rok. Správa parku každý rok odebere 50 jedinců. Napište
matematický model pro velikost populace jelenů v tomto parku.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $x$ velikost populace jelenů, platí
$$
  \frac{\mathrm dx}{\mathrm dt}=0.10 x-50, 
$$
kde $t$ je čas v letech.

```

## Hrubý model chřipkové epidemie

Rychlost, s jakou roste počet nemocných chřipkou, je úměrná současně
počtu nemocných a počtu zdravých jedinců. Sestavte model takového
šíření chřipky.

_Toto je současně model popisující šíření informace v populaci, stačí si místo chřipky představit nějakou informaci předávanou mezi lidmi (sociální difuze)._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $M$ velikost populace a $y$ počet nemocných, je v populaci $M-y$ zdravých a model má tvar
$$\frac{\mathrm dy}{\mathrm dt}=ky(M-y).$$

```

## Ropná skvrna

\iffalse

```{figure} olej.jpg
pixabay.com
```

\fi

Kruhová ropná skvrna na hladině se rozšiřuje
tak, že její poloměr jako funkce času roste rychlostí, která je
nepřímo úměrná druhé mocnině poloměru. Vyjádřete proces kvantitativně
pomocí derivací.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $r$ poloměr, je $r^2$ druhá mocnina a protože se jedná o nepřímou úměrnost, platí
$$\frac{\mathrm dr}{\mathrm dt}=\frac{k}{r^2}.$$

Konstanta úměrnosti $k$ vyjadřuje číselně rychlost růstu skvrny o jednotkovém poloměru. 

```

## Model učení

Rychlost učení (tj. časová změna objemu
osvojené látky nebo procento z maximální manuální zručnosti) je úměrná
objemu dosud nenaučené látky. Vyjádřete proces kvantitativně pomocí
derivací.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je-li $L$ objem naučené látky a $L_{\max}$ maximální objem látky, kterou je možné se naučit, je objem dosud nenaučené látky $L_{\max}-L$ a model má tvar
$$\frac{\mathrm dL}{\mathrm dt}=k (L_{\max}-L).$$

```

## Výpočet derivace (volitelný obsah)

<div class="shorten" data-text="Volitelně další derivace.">

Určete derivace následujících funkcí jedné proměnné. Ostatní veličiny jsou parametry. Pokud v zadaném vzorci odhalíte vztah mezi veličinami známý ze středoškolské geometrie, pokuste se najít odpovídající interpretaci derivace.

1.  $V(r)=\frac 43\pi r^3$ 
1.  $S(r)=4\pi r^2$ 
1.  $A(r)=\pi r^2$
1.  $V(h)=\frac 13 \pi r^2h$
1.  $S(a)=6a^2$
1.  $U(v)=\frac 12 mv^2$
1.  $V(r)=\frac {a}{r^2}$  
1.  $f(y)=ae^{by}$
1.  $S(r)= 2\pi r^2 + 2\pi r h$
1.  $S(h)= 2\pi r^2 + 2\pi r h$
1.  $S(a)= \frac 12(a+c)v$
1.  $L(r)= 2\pi r$

_V tomto příkladě se učíme mimo jiné derivovat i podle jiné proměnné než podle $x$. To je nezbytné pro aplikace. Abychom nebyli fixováni na proměnnou $x$, je vhodné se učit vzorce pro derivování vyjadřovat slovně a bez jména konkrétní proměnné._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1.  $\frac{\mathrm dV}{\mathrm dr}=4\pi r^2$, rychlost změny objemu koule při změnách poloměru, tj. změna objemu koule vztažená k jednotkové změně poloměru
1.  $\frac{\mathrm dS}{\mathrm dr}=8\pi r$, rychlost změny povrchu koule při změnách poloměru, tj. změna povrchu koule vztažená k jednotkové změně poloměru
1.  $\frac{\mathrm dA}{\mathrm dr}=2\pi r$, rychlost změny obsahu kruhu při změnách poloměru, tj. změna obsahu kruhu vztažená k jednotkové změně poloměru
1.  $\frac{\mathrm dV}{\mathrm dh}=\frac 13\pi r^2$, rychlost změny objemu kužele při změnách výšky, tj. změna objemu kužele vztažená k jednotkové změně výšky při zachovaném poloměru podstavy
1.  $\frac{\mathrm dS}{\mathrm da}=12a$, změna povrchu krychle vyvolaná jednotkovou změnou délky hrany krychle
1.  $\frac{\mathrm dU}{\mathrm dv}=mv$ 
1.  $\frac{\mathrm dV}{\mathrm dr}=-2\frac{a}{r^3}$
1.  $\frac{\mathrm df}{\mathrm dy}=abe^{by}$
1.  $\frac{\mathrm dS}{\mathrm dr}=4\pi r+2\pi h$, 
1.  $\frac{\mathrm dS}{\mathrm dh}=2\pi r$, 
1.  $\frac{\mathrm dS}{\mathrm da}=\frac 12v$,
1.  $\frac{\mathrm dL}{\mathrm dr}=2\pi$, 

```

</div>


