# Střední hodnota a numerický integrál

> * Vypočítáme střední hodnotu ze vzorce i z naměřených dat.
> * Procvičíme si integrál funkce $f(ax+b)$.
> * Určíme práci síly, která se během pohybu mění.

(pr-cv05-integral-s-linearni-vnitrni-slozkou)=
## Integrál s lineární vnitřní složkou

Najděte následující integrály.

1. $\int (3x-2)^4\,\mathrm dx$
1. $\int e^{-t/4}\,\mathrm dt$
1. $\int \frac{1}{5-2x}\,\mathrm dx$
1. $\int \sqrt{4x+1}\,\mathrm dx$
1. $\int \frac{1}{u-10}\,\mathrm du$
1. $\int_0^2\frac{1}{(x+2)^2}\,\mathrm dx$

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\int (3x-2)^4\,\mathrm dx=\frac 13\cdot\frac{(3x-2)^5}5+C=\frac{(3x-2)^5}{15}+C$
1. $\int e^{-t/4}\,\mathrm dt=-4e^{-t/4}+C$
1. $\int \frac{1}{5-2x}\,\mathrm dx=-\frac 12\ln|5-2x|+C$
1. $\int \sqrt{4x+1}\,\mathrm dx=\frac 14\cdot\frac 23(4x+1)^{3/2}+C=\frac 16(4x+1)^{3/2}+C$
1. $\int \frac{1}{u-10}\,\mathrm du=\ln|u-10|+C$
1. $\int_0^2(x+2)^{-2}\,\mathrm dx=\left[-\frac 1{x+2}\right]_0^2=-\frac 14+\frac 12=\frac 14$

```

(pr-cv05-substitucni-metoda)=
````{prf:algorithm} Integrace substituční metodou
:class: dropdown

Najděte následující integrály integrováním substituční metodou.


1. $\int x e^{x^2}\mathrm dx$
1. $\int  e^{-ax}\mathrm dx$
1. $\int \frac x{x^2+1}\mathrm dx$
1. $\int \sin x\cos^5x\mathrm dx$
1. $\int \cos x\sqrt{\sin x}\mathrm dx$


```{prf:example} Řešení
:class: dropdown
:nonumber:

V integrované funkci se snažíme "rozšifrovat" součin složené funkce a
derivace vnitřní složky. Pokud se to podaří, dáváme substituci
takovou, že vnitřní složka složené funkce bude novou proměnnou. V
prvním případě je složenou funkcí exponenciální funkce, která má
vnitřní složku $x^2$. Derivace funkce $x^2$ je $2x$ a toto hledáme v
součinu se složenou funkcí. Část s proměnnou $x$ vidíme na začátku
integrované funkce. Dvojku ve funkci nemáme, ale to je naštěstí jenom
multiplikativní konstanta a s takovou konstantou si dokážeme
poradit. Viz níže.

1. Integrál vypočteme substitucí $$x^2=t,$$ odkud plyne $$2x\,\mathrm dx=\mathrm dt$$ a $$x\,\mathrm dx=\frac 12 \mathrm dt.$$ S touto substitucí dostáváme 
$$\int x e^{x^2}\mathrm dx = \frac 12 \int e^t\mathrm dt.$$
Nyní vypočítáme integrál v proměnné $t$ a odsud
$$\int x e^{x^2}\mathrm dx = \frac 12 e^t =\frac 12 e^{x^2}+C.$$
1. Integrál vypočteme substitucí $$-ax=t,$$ odkud plyne $$-a\,\mathrm dx=\mathrm dt$$ a $$\mathrm dx=-\frac 1a \mathrm dt.$$ S touto substitucí dostáváme 
$$\int  e^{-ax}\mathrm dx = -\frac 1a \int e^t\mathrm dt.$$
Nyní vypočítáme integrál v proměnné $t$ a odsud
$$\int e^{-ax}\mathrm dx = -\frac 1a e^t =-\frac 1a e^{-ax}+C.$$
1. Integrál vypočteme substitucí $$x^2+1=t,$$ odkud plyne $$2x\,\mathrm dx=\mathrm dt$$ a $$x\,\mathrm dx=\frac 12 \mathrm dt.$$ S touto substitucí dostáváme 
$$\int  \frac{x}{x^2+1}\mathrm dx = \frac 12 \int \frac 1t \mathrm dt.$$
Nyní vypočítáme integrál v proměnné $t$ a odsud
$$\int  \frac{x}{x^2+1}\mathrm dx = \frac 12 \ln|t| =\frac 12 \ln(x^2+1)+C.$$
1. Integrál vypočteme substitucí $$\cos x=t,$$ odkud plyne $$-\sin x\,\mathrm dx=\mathrm dt$$ a $$\sin x\,\mathrm dx=- \mathrm dt.$$ S touto substitucí dostáváme 
$$\int  \sin x\cos^5 x\,\mathrm dx = - \int t^5 \mathrm dt.$$
Nyní vypočítáme integrál v proměnné $t$ a odsud
$$\int  \sin x\cos^5 x\,\mathrm dx  =- \frac 16 t^6 =-\frac 16 \cos^6 x+C.$$
1. Integrál vypočteme substitucí $$\sin x=t,$$ odkud plyne $$\cos x\,\mathrm dx=\mathrm dt.$$ S touto substitucí dostáváme 
$$\int  \cos x\sqrt{\sin x}\,\mathrm dx = \int \sqrt t \,\mathrm dt.$$
Nyní vypočítáme integrál v proměnné $t$ a odsud
$$\int  \cos x\sqrt{\sin x}\,\mathrm dx  = \frac 23 t^{3/2} = \frac 23 \sin^{3/2} x+C.$$

Kontrola [zde](https://sagecell.sagemath.org/?z=eJwljMEKwjAQRO-F_sPcuolVUfAi9EvESiiJBiGpSdT9fDfmMvvYN8zHJBrMoPrOvcNzsdOFteWVeD6qEZW2RrMg7-tvcxDMPhArvcQsZz6NaKTzKxVqUl1lMCY4-IC2fO47wN18KJPbSdp7MsVKF6gmP-IX9PfqBxQILQY=&lang=sage&interacts=eJyLjgUAARUAuQ==).

```

````

(pr-cv05-stredni-hodnota-funkce)=
## Střední hodnota funkce

Určete střední hodnotu funkce na zadaném intervalu.

1. funkce $\sqrt x$ na intervalu $[1,4]$
1. funkce $\sin x$ na intervalu $[0,\pi]$
1. funkce $\sin x$ na intervalu $[0,2\pi]$
1. funkce $ax^2$ na intervalu $[0,1]$

V posledním příkladě určete hodnotu konstanty $a$ tak, aby střední hodnota byla rovna jedné.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\frac 13\int_1^4\sqrt x\,\mathrm dx=\frac 13\left[\frac 23x^{3/2}\right]_1^4=\frac 29(8-1)=\frac{14}9\approx 1{,}56$. Průměr krajních hodnot je $1{,}5$.
1. $\frac 1\pi\int_0^\pi\sin x\,\mathrm dx=\frac 1\pi\left[-\cos x\right]_0^\pi=\frac 2\pi\approx 0{,}64$
1. $\frac 1{2\pi}\int_0^{2\pi}\sin x\,\mathrm dx=\frac 1{2\pi}\left[-\cos x\right]_0^{2\pi}=0$. Kladná a záporná část se vyruší.
1. $\int_0^1ax^2\,\mathrm dx=\left[\frac{ax^3}3\right]_0^1=\frac a3$. Střední hodnota je rovna jedné pro $a=3$.

```

(pr-cv05-vedeni-tepla-stenou-s-konstantni-vodivosti)=
````{prf:algorithm} Vedení tepla stěnou s konstantní vodivostí
:class: dropdown

Tok tepla v jedné dimenzi je dán Fourierovým zákonem $$Q=-k\frac{\mathrm dT}{\mathrm dx}.$$ Pro ustálené proudění je $Q$ konstantní. Pro homogenní materiál s lineární odezvou je výše uvedený vztah přesně lineární, tj. $k$ je konstanta. Určete tok tepla stěnou šířky $d$ oddělující prostory o teplotě $T_1$ a $T_2$.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Vztah
$$Q=-k\frac{\mathrm dT}{\mathrm dx}$$
udává derivaci teploty podle polohy ve tvaru
$$\frac{\mathrm dT}{\mathrm dx}=-\frac Qk$$
a integrací na intervalu $x\in [0,d]$ dostáváme
$$T(d)-T(0)=\int _0^d -\frac Qk\,\mathrm dx=-\frac Qk\int _0^d \mathrm dx= -\frac Qk d.$$
Pro $T(0)=T_1$ a $T(d)=T_2$ dostáváme
$$T_2-T_1=-\frac Qk d$$
a odsud
$$Q=k\frac{T_1-T_2}d.$$
Toto je příklad, kdy se integrál redukuje na násobení díky tomu, že derivace je konstantní. V tomto případě pravá strana vztahu 
$$\frac{\mathrm dT}{\mathrm dx}=-\frac Qk$$
nezávisí na $x$.

```

````

(pr-cv05-stena-s-vodivosti-zavislou-na-teplote)=
````{prf:algorithm} Vedení tepla stěnou s vodivostí závislou na teplotě
:class: dropdown

Zopakujte předchozí výpočet pro materiál s nelineární materiálovou odezvou, kdy Fourierův zákon není lineární, tj. $k$ závisí na teplotě. Nejjednodušší zobecnění je případ, kdy $k(T)$ je lineární, tj. platí $$k(T)=a+bT.$$ Použijte substituční metodu převádějící integrál $\int k(T(x))\frac{\mathrm dT}{\mathrm dx}\,\mathrm dx$ na integrál $\int k(T)\,\mathrm dT.$ Použijte dále skutečnost, že střední hodnota lineární funkce je aritmetickým průměrem hodnot v krajních bodech intervalu.

Na tomto příkladě jsou zajímavé tři věci.

* Odvodíme vzorec používaný při posuzování tepelných
    ztrát. 
* Přirozeně vychází vzorec, který po
    zavedení střední hodnoty funkce $k(T)$ splývá se vzorcem z
    předchozího příkladu, odvozeného pro konstantní
    vodivost. 
* Nejzajímavější je fakt, že jsme substituční metodou
    vypočítali integrál funkce, kterou vlastně vůbec neznáme. Vskutku,
    neznáme teplotní profil $T(x)$ ve stěně a tím pádem neznáme ani
    závislost vodivosti $k(T(x))$ na poloze a ani gradient
    teploty. Přesto se podařilo integrál vypočítat. Teplotní profil se naučíme hledat jako řešení rovnice vedení tepla.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Stejně jako v předchozím příkladě, máme
$$k(T)\frac{\mathrm dT}{\mathrm dx}=-Q$$
a integrací na intervalu $[0,d]$ dostáváme
$$\int_0^d k(T)\frac{\mathrm dT}{\mathrm dx}\,\mathrm dx=-Qd$$
a po substituci a označení $T(0)=T_1$, $T(d)=T_2$
$$\int_{T_1}^{T_2} k(T)\,{\mathrm dT}=-Qd.$$
S využitím střední hodnoty dostáváme
$$(T_2-T_1)\frac{k (T_1)+k (T_2)}2=-Qd$$
a po výpočtu
$$Q=\frac{k (T_1)+k (T_2)}{2}\frac{T_1-T_2}{d}.$$

```

````

(pr-cv05-prumerna-vlhkost-dilce)=
## Průměrná vlhkost dílce

V dílci tloušťky $16\,\mathrm{mm}$ byly naměřeny tyto hodnoty vlhkosti. Jedna strana schla rychleji.

|Hloubka (mm)|0|4|8|12|16|
|:---|---:|---:|---:|---:|---:|
|Vlhkost (%)|7|10|13|12|8|

1. Vypočtěte střední hodnotu vlhkosti lichoběžníkovým pravidlem a porovnejte ji s prostým průměrem.
1. Vypočtěte střední hodnotu jen z hodnot v hloubkách 0, 8 a 16 mm. Co lze z porovnání obou výsledků usoudit?
1. Sušina dílce má hmotnost $4\,\mathrm{kg}$. Vlhkost je poměr hmotnosti vody a sušiny. Kolik vody dílec obsahuje?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Krok je $4\,\mathrm{mm}$.
$$\int_0^{16}u\,\mathrm dx\approx\frac 42\bigl(7+2\cdot 10+2\cdot 13+2\cdot 12+8\bigr)=170,\qquad \mu=\frac{170}{16}\approx 10{,}6\,\%$$
Prostý průměr je $\frac{50}5=10\,\%$.
1. S krokem $8\,\mathrm{mm}$ vychází $\frac 82(7+2\cdot 13+8)=164$ a $\mu=10{,}25\,\%$. Rozdíl proti jemnějšímu dělení je necelé $0{,}4$ procentního bodu. Dá se očekávat, že další zjemnění by výsledek změnilo ještě méně, asi o desetinu procentního bodu.
1. Rozhoduje střední hodnota, $0{,}106\cdot 4\approx 0{,}42\,\mathrm{kg}$ vody.

```

(pr-cv05-tepelna-vodivost-dana-tabulkou)=
````{prf:algorithm} Střední hodnota tepelné vodivosti dané tabulkou
:class: dropdown

\iffalse 

```{figure} medene_nadobi.jpg
pixabay.com
```

\fi 

Určete střední hodnotu koeficientu tepelné vodivosti $\lambda$ mědi na teplotním intervalu od 100 do 400 kelvinů. Porovnejte výsledek s aritmetickým průměrem.

Pro výpočet na intervalu od 100 do 800 kelvinů bychom museli integrovat na intervalu, na kterém nemáme rovnoměrně rozložené uzlové body. Navrhněte, jak v takovém případě postupovat a jak vypočítat $\int_{100}^{800}\lambda(T)\,\mathrm dT$.

|  $T/\mathrm{K}$ | $\lambda/ (\mathrm{W}/(\mathrm{m}\,\mathrm{K}))$ |
|-|-|
|  100 | 482 |
|  200 | 413 |
|  300 | 401 |
|  400 | 393 |
|  600 | 379 |
|  800 | 366 |

Table: Zdroj: Cengel, Mass and heat transfer.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Integrál vypočteme lichoběžníkovým pravidlem
$$\int_{100}^{400}\lambda(T)\,\mathrm dT\approx
\frac {100}2(482+2\times 413+2\times401+393)=125150$$

Střední hodnota na intervalu $[100,400]$ je
$$\frac{1}{300}\int_{100}^{400}\lambda(T)\,\mathrm dT \approx 417$$

Aritmetický průměr je
$$\frac{482+413+401+393}4=422.$$

Střední hodnota je vlastně (po dosazení lichoběžníkového pravidla)
$$\frac {482+2\times 413+2\times401+393}6$$
a jedná se tedy o vážený průměr, kdy vnitřní body jsou započteny dvojnásobnou vahou.

Integrál na intervalu $[100,800]$ vypočteme díky aditivitě vzhledem k
integračnímu oboru
$$\int_{100}^{800}\lambda(T)\,\mathrm dT=\int_{100}^{400}\lambda(T)\,\mathrm dT+\int_{400}^{800}\lambda(T)\,\mathrm dT$$
a pro každý integrál máme data v ekvidistantních krocích a můžeme
použít přímo lichoběžníkové pravidlo.

```

````

(pr-cv05-hmotnost-tramu-s-promennou-vlhkosti)=
## Hmotnost trámu s proměnnou vlhkostí

\iffalse

```{figure} molo.jpg
pixabay.com
```

\fi

Svislý trám mola má délku $H=3\,\mathrm m$ a konstantní průřez o obsahu $S=0{,}04\,\mathrm m^2$. Blízkost hladiny způsobila, že směrem dolů roste vlhkost, a tedy i hustota dřeva. V hloubce $h$ metrů pod horním koncem je hustota
$$\rho(h)=\rho_0(1+kh),$$
kde $\rho_0=500\,\mathrm{kg}/\mathrm m^3$ je hustota dřeva nahoře a $k=0{,}1\,\mathrm m^{-1}$. Trám nemůžeme zvážit, protože je součástí mola. Určete jeho hmotnost výpočtem. Lze použít průměr hustoty na horním a dolním konci?

```{prf:example} Řešení
:class: dropdown
:nonumber:

Kousek trámu délky $\Delta h$ má objem $S\,\Delta h$ a hmotnost $\rho(h)S\,\Delta h$. Příspěvky sečteme integrálem.
$$\begin{aligned}
m&=\int_0^HS\rho_0(1+kh)\,\mathrm dh=S\rho_0\left[h+\frac{kh^2}2\right]_0^H=S\rho_0H\left(1+\frac{kH}2\right)\\
&=0{,}04\cdot 500\cdot 3\cdot 1{,}15=69\,\mathrm{kg}
\end{aligned}$$
Hustota je lineární funkcí polohy. Její střední hodnota je proto průměrem krajních hodnot, $\frac{500+650}2=575\,\mathrm{kg}/\mathrm m^3$, a stačí ji vynásobit objemem $0{,}12\,\mathrm m^3$. Výsledek je stejný. Pro nelineární závislost by to neplatilo.

```

(pr-cv05-rust-populace-a-prezivani-jedincu)=
````{prf:algorithm} Růst populace a přežívání jedinců
:class: dropdown

_Trošku náročnější aplikace integrálu. Je zadána rychlost růstu populace a zajímá nás cílový stav. Tohoto cílového stavu se však dožije z každé kohorty jenom určité procento jedinců._

\iffalse 

```{figure} znecisteni.jpg
pixabay.com
```

\fi 

Populace živočišného druhu
činí 5600 jedinců a tato populace roste rychlostí
$$R(t)=720 e^{0.1t}$$ jedinců za rok. (V tomto čísle je zahrnuta
přirozená natalita, mortalita a povolený lov.) Vlivem znečištění
životního prostředí se však jedinci dožívají kratšího věku, než je
zahrnuto v popsaném modelu. Zlomek populace, který přežije časový interval délky $t$,
je $$S(t)=e^{-0.2t}.$$ Odhadněte počet živočichů za 10 let a
odhadněte, jaký by tento počet byl, kdyby k  žádnému znečištění
nedocházelo, tj. kdyby bylo $S(t)=1$.

Napište jenom příslušné integrály a okomentujte, jakými metodami
bychom je počítali. Vlastní výpočet provádět nemusíte.

_(Podle J. Stewart, T. Day: Biocalculus,  Calculus for Life Sciences.)_


```{prf:example} Řešení
:class: dropdown
:nonumber:

Nechť výchozí stav je rok $t=0$.

Bez znečištění:
Pokud je $N(t)$ počet jedinců po roce $t$, platí
$$N(10)=N(0)+\int_0^{10} R(t)\,\mathrm dt=5600+\int_0^{10} 720 e^{0.1 t}\,\mathrm dt= 5600+\left[7200 e^{0.1t}\right]_0^{10}\approx 18000,
$$
kde integrál se dá vypočítat přímou integrací pomocí vzorce.

Se znečištěním: Jedinci, kteří jsou v populaci na začátku, musí přežít 10 let, to znamená, že se jejich počet sníží na $S(10)$-násobek. Jedinci, kteří se narodí v roce $t$, musí přežít $10-t$ let a to znamená, že jejich počet se sníží na $S(10-t)$-násobek. Toto snížení musíme započítat do předchozího modelu bez znečištění a dostaneme
$$
\begin{aligned}
N(10)&=N(0)S(10)+\int_0^{10} R(t)S(10-t)\,\mathrm dt=\\&=5600 e^{-2}+\int_0^{10} 720 e^{0.1 t}e^{-0.2(10-t)}\,\mathrm dt\\&= 5600 e^{-2}+720 e^{-2} \int_0^{10}  e^{0.3 t}\,\mathrm dt= \cdots \approx 7000,
\end{aligned}
$$
kde i tento integrál se dá vypočítat přímou integrací pomocí vzorce.

```

````

(pr-cv05-rodicovske-stromy)=
````{prf:algorithm} Rodičovské stromy
:class: dropdown

_Další trošku náročnější aplikace integrálu. Jak je v úlohách na integrál obvyklé, potřebujeme posčítat příspěvky k aditivní veličině, jejíž hodnota nás zajímá. V tomto případě potřebujeme posčítat příspěvky z kruhové oblasti okolo stromu._

\iffalse 

```{figure} zaludy.jpg
publicdomainpictures.net
```

\fi 

Při obnově lesů je nutné velké množství
sadebního materiálu. Kromě školek hrají při obnově lesa důležitou roli
rodičovské stromy. Plošná hustota semen (například v počtu semen na
metr čtvereční) ve vzdálenosti $r$ od stromu je dána
funkcí $$D(r)=D_0 e^{-r^2/a^2}.$$ Pro vhodnou volbu jednotek dosáhneme
toho, že platí $a=1$. Pracujme proto s funkcí
$$D(r)=D_0 e^{-r^2}.$$ Určete množství semen uvnitř kruhu o poloměru $R$.

Napište jenom příslušný integrál a okomentujte, jakou metodou bychom
ho počítali. Vlastní výpočet provádět nemusíte.

_(Volně přeformulováno podle L. Edelstein-Keshet: Differential calculus
for the life sciences. Příklad je použitelný pro stromy s velkými semeny, například dub. Pro jiné stromy musí semena sbírat stromolezci.)_

```{prf:example} Řešení
:class: dropdown
:nonumber:

Množství semen na metr čtvereční závisí na vzdálenosti od
stromu, je to tedy podobná úloha jako úloha s prouděním tekutiny
potrubím v přednášce o integrálu. Postupujeme analogicky, jenom místo rychlosti tekutiny
máme hustotu semen.  Množství je součin hustoty a obsahu, $N=S\cdot D$. Protože $D$ není na celém obsahu konstantní, rozdělíme na části, kde konstantní je, a příspěvky sečteme, tj. $$N=\sum_{kruh} D\cdot\Delta S.$$ Protože $D$ je funkce $r$, potřebujeme sčítat (integrovat) přes $r$. Proto kruh dělíme na mezikruží a přes tato mezikruží sčítáme, tj. 
$$N=\sum_{kruh} D \frac{\Delta S}{\Delta r}\Delta r.$$ Limitním přechodem uděláme skok v součtu nekonečně malý a součet přejde na integrál, podíl změn přejde na derivaci, tj. dostaneme
$$N=\int_{kruh} D \frac{\mathrm dS}{\mathrm dr}\,\mathrm d r.$$
Obsah $S=\pi r^2$
roste s poloměrem, $\frac {\mathrm dS}{\mathrm dr}=2\pi r$. Po dosazení této derivace a po dosazení za $D$ a vyjádření toho, co znamená integrál přes kruh o poloměru $R$, získáme integrál
$$N=\int _0^R D_0e^{-r^2}2\pi r\,\mathrm dr,$$
který můžeme vypočítat pomocí substituce $-r^2=t$.

```

````

(pr-cv05-energie-z-tahove-zkousky-spoje)=
## Energie z tahové zkoušky spoje

Při zkoušce kolíkového spoje byla měřena síla v závislosti na posunutí.

|Posunutí (mm)|0|0,5|1,0|1,5|2,0|2,5|
|:---|---:|---:|---:|---:|---:|---:|
|Síla (kN)|0|1,2|2,2|2,9|3,3|3,4|

1. Odhadněte práci potřebnou k posunutí o $2{,}5\,\mathrm{mm}$.
1. Jak velká by byla práce, kdyby síla rostla až do $3{,}4\,\mathrm{kN}$ lineárně? Proč je skutečná práce větší?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Práce je integrál síly podle dráhy. Lichoběžníkové pravidlo s krokem $0{,}5\,\mathrm{mm}$ dává
$$W\approx\frac{0{,}5}2\bigl(0+2\cdot 1{,}2+2\cdot 2{,}2+2\cdot 2{,}9+2\cdot 3{,}3+3{,}4\bigr)=5{,}65\,\mathrm{kN}\,\mathrm{mm}=5{,}65\,\mathrm J.$$
1. Plocha pod přímkou je trojúhelník, $\frac 12\cdot 2{,}5\cdot 3{,}4=4{,}25\,\mathrm J$. Skutečný graf nejprve strmě roste a potom se zplošťuje, leží tedy nad přímkou. Spoj pohltí více energie, protože se v něm materiál trvale deformuje.

```

(pr-cv05-prace-na-pruzine-v-ruznych-jednotkach)=
## Práce na pružině v různých jednotkách

Síla působící na pružinu je úměrná
deformaci pružiny. Natáhneme-li pružinu z rovnovážného stavu o hodnotu
$x$, je nutno působit silou $kx$, kde $k$ je konstanta (tuhost
pružiny). Vypočtěte práci nutnou k natažení pružiny z nedeformovaného
stavu o jednotkovou délku a poté o délku $l$.

Po obecném výpočtu vypočtěte práci pro pružinu o zadané tuhosti $k$ a
deformaci $\Delta x$. Výpočet proveďte určitým integrálem třikrát,
postupně pro jednotku délky centimetr, decimetr a metr. Až po
dokončení výpočtu převeďte na joule (newton krát metr).

$$k=10 \,\mathrm{N}/\mathrm{cm}=100 \,\mathrm{N}/\mathrm{dm}=1000 \,\mathrm{N}/\mathrm{m}, \qquad \Delta x=10\,\mathrm{cm}=1\,\mathrm{dm}=0.1\,\mathrm{m}$$

_Všimněte si, že v každém případě se integruje jiná funkce a v jiných
mezích. Protože však všechny výpočty charakterizují stejnou situaci,
výsledky jsou po převedení na stejné jednotky stejné, což je
očekávané. 
Změna jednotek je speciální případ substituce, kdy proměnnou, podle
které integrujeme, nahradíme proměnnou jinou._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Jednotková délka:
$$W=\int_0^1 F\,\mathrm dx = \int_0^1 kx\,\mathrm dx = \left[k\frac 12 x^2\right]_0^1=\frac 12 k-0=\frac 12 k$$

Délka $l$:
$$W=\int_0^l F\,\mathrm dx = \int_0^l kx\,\mathrm dx = \left[k\frac 12 x^2\right]_0^l=\frac 12 kl^2-0=\frac 12 kl^2$$

Výpočet v centimetrech:
$$W=\int_0^{10}  10 x\,\mathrm dx = \left[5 x^2\right]_0^{10}=5\times 100=500\,\mathrm N \mathrm{cm}=5\,\mathrm N\mathrm m$$

Výpočet v decimetrech:
$$W=\int_0^{1}  100 x\,\mathrm dx = \left[50 x^2\right]_0^{1}=50\,\mathrm N \mathrm{dm}=5\,\mathrm N\mathrm m$$

Výpočet v metrech:
$$W=\int_0^{0.1}  1000 x\,\mathrm dx = \left[500 x^2\right]_0^{0.1}=500\times 0.01\,\mathrm N \mathrm{m}=5\,\mathrm N \mathrm{m}$$
```
