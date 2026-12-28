# Výpočet derivací a rychlost změny

> * Naučíme se derivovat jednoduché funkce pomocí vzorců. Potřebujeme jen tabulku a cvik.
> * Budeme derivaci číst jako rychlost změny a určovat její jednotku.
> * Ze vztahu mezi veličinami odvodíme vztah mezi rychlostmi jejich změn.
> * [Zde jsou numerické výpočty](https://gist.github.com/robert-marik/9807f45acd8e4c522472749d73bb5b46) k některým příkladům v jazyce Python.

## Základní vzorce.

1. $( c)'=\frac{\mathrm d}{\mathrm dx}( c)=0$
1. $( x^n)'=\frac{\mathrm d}{\mathrm dx}( x^n)=n x^{n-1}$
1. $( e^x)'=\frac{\mathrm d}{\mathrm dx}( e^x)=e^x$
1. $( \ln x)'=\frac{\mathrm d}{\mathrm dx}( \ln x)=\frac 1x$
1. $( \sin x)'=\frac{\mathrm d}{\mathrm dx}( \sin x)=\cos x$
1. $( \cos x)'=\frac{\mathrm d}{\mathrm dx}( \cos x)=-\sin x$
1. $( \mathop{\mathrm{arctg}} x)'=\frac{\mathrm d}{\mathrm dx}( \mathop{\mathrm{arctg}} x)=\frac 1{1+x^2}$

Zde $c\in\mathbb R$ je konstanta a zbytek jsou vzorce,
které platí vždy, když je výraz napravo definovaný.

## Triky, které se často hodí.

1. $\sqrt x=x^{\frac 12}$
1. $\sqrt[k] x=x^{\frac 1k}$
1. $\frac {1}{x^k}=x^{-k}$
1. $\frac {f(x)}c=\frac 1c f(x)$
1. $\frac {c}{f(x)}=c f^{-1}(x)$
1. $a^x=e^{x\ln a}$
1. $\log_ax=\frac{\ln x}{\ln a}$
1. $\sqrt x(x+1)=x^{\frac 32}+x^{\frac 12}$
1. $\frac  {x^3+4}{x^2}=x+4x^{-2}$

## Derivace matematických operací mezi funkcemi

Nechť $f$, $g$ jsou funkce a $c\in\mathbb R$ konstanta. Platí

1. ${\left[cf\right]}'=cf'$
1. ${\left[f\pm g\right]}'=f'\pm g'$
1. ${\left[fg\right]}'=f'g+fg'$
1. ${\left[\frac{f}{g}\right]}'=\frac{f'g-g'f}{g^2}$
1. $\left[f(g(x))\right]'=\frac{\mathrm df}{\mathrm dg}\frac{\mathrm dg}{\mathrm dx}=f'(g(x))g'(x)$

(pr-cv01-vypocet-derivace)=
## Výpočet derivace

Určete derivace následujících funkcí, kde $a,b,\mu\in\mathbb{R}$.

1. $f(x)=x^6+\frac 1{x^6}.$
1. $f(x)=x^2+2x+6.$
1. $f(r)=r^3+2r^2-1$
1. $f(x)=3x\sqrt x+9x^5.$
1. $f(x)=1-e^{bx}.$
1. $f(x)=(x^2-1)^4.$
1. $f(x)=\frac{1}{\sqrt \pi}e^{ax^2}.$
1. $f(x)=\frac 1{(x+6)^2}.$
1.  $f(x)=\frac{a}{(\mu x+b)^2}.$

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $f'(x)=6x^5-\frac{6}{x^7}$
1. $f'(x)=2x+2$
1. $f'(r)=3r^2+4r$
1. $f'(x)=(3x^{3/2}+9x^5)'=\frac 92\sqrt x+45x^4$
1. $f'(x)=-be^{bx}$
1. $f'(x)=4(x^2-1)^3\cdot 2x=8x(x^2-1)^3$
1. $f'(x)=\frac 1{\sqrt \pi} e^{ax^2}2ax$
1. $f'(x)=\frac{-2}{(x+6)^3}$
1. $f'(x)=\frac{-2a\mu}{(\mu x+b)^3}$

```

(pr-cv01-derivace-podle-ruznych-promennych)=
````{prf:algorithm} Derivace podle různých proměnných
:class: dropdown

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

````

(pr-cv01-chladnuti-vylisku)=
## Chladnutí výlisku

Výlisek po vyjmutí z lisu chladne podle funkce $$T=20+100e^{-0{,}05t},$$ kde $T$ je teplota ve stupních Celsia a $t$ čas v minutách.

1. Vypočtěte derivaci a určete její jednotku.
1. Jak rychle výlisek chladne na začátku a jak rychle po dvaceti minutách?
1. Ověřte, že rychlost chladnutí je úměrná rozdílu teploty výlisku a teploty okolí.

_V tomto příkladě se setkáváme s klasickou interpretací derivace jako rychlosti změny, tj. hodnoty, o kterou se změní závislá veličina, když se nezávislá veličina změní o jednotku._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\frac{\mathrm dT}{\mathrm dt}=100\cdot(-0{,}05)e^{-0{,}05t}=-5e^{-0{,}05t}$ ve stupních Celsia za minutu.
1. Pro $t=0$ je derivace $-5$, výlisek chladne rychlostí $5\,^\circ\mathrm C$ za minutu, tj. během první minuty jeho teplota klesne přibližně o pět stupňů. (Slovo přibližně je použito proto, že derivace je okamžitá rychlost a není zaručeno, že tato rychlost se udrží po celou jednotku času, tj. po celou minutu.) Pro $t=20$ je derivace $-5e^{-1}\approx -1{,}84$, výlisek chladne rychlostí asi $1{,}8\,^\circ\mathrm C$ za minutu.
1. Ze zadání je $T-20=100e^{-0{,}05t}$. Proto $\frac{\mathrm dT}{\mathrm dt}=-0{,}05\cdot 100e^{-0{,}05t}=-0{,}05(T-20)$.

```

(pr-cv01-rust-ryby)=
````{prf:algorithm} Růst ryby
:class: dropdown

\iffalse 

```{figure} ryba.png
wikimedia.org
```

\fi

Biologové navrhli funkci
$$
    l=0.03937 t^3 - 0.945 t^2 + 10.033 t + 3.073
  $$
  jako model délky jistého druhu ryby, kde $l$ je délka ryby v centimetrech a $t$ je věk v letech.  Vypočtěte derivaci
  $\frac{\mathrm{d}l}{\mathrm {d}t}$. Určete jednotku této derivace a
  slovní interpretaci hodnoty derivace v bodě $t=12$.

_Upraveno podle Stewart, Day: Biocalculus. Calculus for the life sciences._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Jednotka derivace délky podle věku je stejná, jako bychom délku dělili věkem. Tedy $\left[\frac{\mathrm dl}{\mathrm dt}\right]=\mathrm{cm}/\mathrm{rok}$, tj. centimetr za rok. 

Derivace je rychlost změny. Pokud derivujeme délku ryby podle času, je derivace rychlost, s jakou se mění délka ryby v čase. Převedeno do srozumitelnějšího jazyka to je možné elegantněji vyjádřit tak, že derivace udává (v centimetrech za rok) okamžitou rychlost růstu ryby, přičemž velikost ryby vyjadřujeme její délkou (a ne například hmotností).

Zadaná funkce vyjadřující závislost délky na čase je polynom. Použitím pravidel pro derivování je snadné ukázat, že pro derivaci délky podle času platí $$\frac{\mathrm dl}{\mathrm dt} =3\cdot 0.03937 t^2 - 2\cdot 0.945 t + 10.033 =  0.11811 t^2 -1.89 t + 10.033$$   a pro $t=12\,\mathrm{let}$ dostáváme  $$    \frac{\mathrm dl}{\mathrm dt}\Bigr\vert_{t=12} =4.4\, \mathrm{cm}/\mathrm{rok}.   $$   Dvanáctiletá ryba roste rychlostí přibližně $4.4$ centimetrů za rok, tj. mezi dvanáctým a třináctým rokem vyroste přibližně o $4.4$ centimetru. (Slovo přibližně je použito proto, že derivace je okamžitá rychlost růstu a není zaručeno, že tato rychlost se udrží po celou jednotku času, tj. po celý rok.) 

* <a href="https://sagecell.sagemath.org/?z=eJx1jM0KgkAUhfeC73ChhX81jE0hLtz1AC1aB5MzojjNjZnRsKdPUyGCzupw-M7nip6bMHBBBGs2cDZ4l1pzcFsoufU9FbqooISynGWxu7IdJfnhOLZ9kk4zi13CCM3YeD5J1XIww23wPVvjM5zO3_ZLY1t4GIQWtTOoOt8T0jQ9L2WhiGiqKozgI5rHRbMys23RiD9Muh-hHwYsCLT8JTV2UKPQ6LB7AzQ9S-8=&lang=sage&interacts=eJyLjgUAARUAuQ==">Sage výpočet</a>
* <a href="https://sagecell.sagemath.org/?z=eJyFUs1uozAQviPxDhN6MQmhJuyqalVuvfXQS29VN3LAERY_RsZpS96pT9EXq8fghG2r3TnYZr4fz4zRNEs2vlcTHWY0pul1erXUf9I1ja9__TanzSrBdLrUqzSmVylcwB2vKwZq2A2-15fylaA4hP_EBTyKvoJOSahkq5WsD75XKVkNkMFTQqMkonESgbltXN122mfxQ2rMP_ueGvKylr0W6Gu-89JUOp1LWbQy563DCq7EC8u5-azjQuz3JCQ60zQE2-cI-t5eKsBSQbR2H25mbd0jgG0xs7yJhuUCZMWao9AczsV0spEGmSXUoeGqNfboU-BQt53cHhve2nqIpiu8LPyLoHhhKfIwcdYzDgLM5L-Yrb-LR74rxkhG6SWQzXJmeKo2Zl3H24K4xITjbPFCtuvJaZZr-IE1OAcrmQCxnxxu7bPfjFmM00M5WfBwH0wqXvf8n9TFYuG4GL6n2e6A_6yZmOg1OYoOiH3H6NxhNJYZnf3C0CprTia9wTgzbW6VfM2eAnQIokAWJSvAdR9EENie8OCsPt6D5_ATIrP-Bw==&lang=sage&interacts=eJyLjgUAARUAuQ==">Sage numerický odhad</a> s ilustrací toho, že výsledek se dá odhadnout i použitím základních aritmetických operací, ale že délka kroku nemůže být ani moc krátká ani moc dlouhá.

```

````

(pr-cv01-deformace-sloupku-regalu)=
## Deformace sloupku regálu

Body svislého sloupku délky $3\,\mathrm m$ se po zatížení posunou o $$u(x)=0{,}3x-0{,}05x^2,$$ kde $x$ je vzdálenost od uchyceného konce v metrech a $u$ je posunutí v milimetrech.

1. Najděte deformaci $\varepsilon=\frac{\mathrm du}{\mathrm dx}$ jako bezrozměrné číslo.
1. Kde je deformace největší a kde nulová? Kde je největší posunutí?
1. Jaké je napětí v místě největší deformace, je-li $E=10\,000\,\mathrm{MPa}$?

_Rychlost změny ale nemusí být jenom klasické chápání rychlosti jako závislosti na čase. Derivace vyjadřuje, jak závislá veličina reaguje na změny nezávislé veličiny. Pro pochopení, co derivace vyjadřuje, hraje velkou roli i jednotka této derivace._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\varepsilon=0{,}3-0{,}1x$ v milimetrech na metr, protože pro srozumitelnější interpretaci je někdy vhodné jednotky nevykrátit. Bezrozměrně $\varepsilon=(0{,}3-0{,}1x)\cdot 10^{-3}$.
1. Deformace klesá, největší je u uchycení, $\varepsilon(0)=0{,}3\cdot 10^{-3}$. Na volném konci je $\varepsilon(3)=0$. Posunutí je největší na volném konci, $u(3)=0{,}9-0{,}45=0{,}45\,\mathrm{mm}$.
1. $\sigma=E\varepsilon=10\,000\cdot 0{,}0003=3\,\mathrm{MPa}$.

```

(pr-cv01-bazalni-metabolismus)=
````{prf:algorithm} Bazální metabolismus
:class: dropdown

\iffalse

```{figure} kolibrik.jpg
pixabay.com
```

\fi

Bazální metabolismus $M$ (ve wattech) souvisí s hmotností $W$ vztahem
$$M=AW^n,$$ kde $n$ je pro mnoho živočišných druhů blízké číslu $0.75$ a
$A$ je konstanta, která je specifická pro daný druh a v rámci daného
druhu klesá s věkem. Určete derivaci $$\frac{\mathrm d M}{\mathrm dW}$$
a určete i fyzikální jednotku a slovní interpretaci této derivace.

_Zpracováno podle Monteith, Unsworth: Principles of Environmental Physics. Tady je opět klasická interpretace derivace jako rychlosti změny. Označení je ponecháno z původní literatury, mimo jiné $M$ není hmotnost a $W$ není watt. Vztah je v literatuře znám jako Kleiberův zákon. Vysvětluje se pomocí něj rozdílná délka života různých živočišných druhů._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Pro výpočet si stačí uvědomit, že funkce je konstantním násobkem mocninné funkce a umíme ji tedy zderivovat podle pravidla pro derivaci konstantního násobku a pravidla pro derivaci mocninné funkce. Derivace je $$\frac {\mathrm dM}{\mathrm dW}=\frac {\mathrm d}{\mathrm dW}(AW^n)=nAW^{n-1}$$ podle pravidla pro derivaci konstantního násobku a pro derivaci mocniny. Jednotka derivace je stejná, jako bychom místo derivování dělili, tj. watt na kilogram, $$\left[\frac {\mathrm dM}{\mathrm dW}\right]=\frac{\mathrm W}{\mathrm {kg}}.$$ Derivace udává rychlost, s jakou se projeví změna hmotnosti na bazálním metabolismu. Je to nárůst bazálního metabolismu způsobený nárůstem hmotnosti a přepočtený na jednotkovou změnu hmotnosti. Přibližně také změna bazálního metabolismu ve wattech při změně hmotnosti o kilogram u velkých živočichů nebo v miliwattech při změně hmotnosti o gram u drobných živočichů. Například u malých ptáčků nemá smysl uvažovat nárůst hmotnosti o kilogram a pro interpretaci raději přejdeme k jednotkám tisíckrát menším.
```

````

(pr-cv01-vzdalenost-k-horizontu)=
````{prf:algorithm} Vzdálenost k horizontu
:class: dropdown

\iffalse 

```{figure} horizont.jpg
pixabay.com
```

\fi 

Vzdálenost k horizontu pro pozorovatele ve výšce $h$ nad Zemí je dána funkcí $H=\sqrt {2Rh},$ kde $R=6.371\times 10^6\,\mathrm m$ je poloměr Země ([viz zde](https://aty.sdsu.edu/explain/atmos_refr/horizon.html)). Po dosazení a vydělení faktorem 1000, aby $H$ vycházelo v kilometrech, dostáváme vzorec $$H=3.57\sqrt{h},$$ kde $h$ je v metrech a $H$ v kilometrech. Určete hodnotu této derivace $\frac{\mathrm d H}{\mathrm dh}$ pro $h=5\,\mathrm{m}$ (včetně jednotky) a slovní interpretaci této derivace.

_Tento příklad opět udává derivaci jako rychlost změny, ale nezávislá proměnná není čas. Sledujeme vzájemnou relaci dvou délek - vzdálenosti k horizontu a výšky pozorovatele. V případech jako je tento je rozměr veličiny derivované stejný, jako rozměr veličiny, podle které se derivuje. Potom je derivace vlastně bez rozměru. Někdy je však vhodné pro srozumitelnější interpretaci jednotky nevykrátit, obzvlášť v případě jako zde, kdy se obě délky udávají v řádově jiných jednotkách (metry versus kilometry)._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Pro $H=3.57\sqrt h$ platí $$\frac{\mathrm dH}{\mathrm dh}=\frac 12 \times 3.57 \times \frac {1}{\sqrt h}$$ a numericky
$$\frac{\mathrm dH}{\mathrm dh}(5)=\frac{3.57}{2\sqrt 5}\approx 0.7983 \frac {\mathrm{km}}{\mathrm m}\approx 0.8 \frac {\mathrm{km}}{\mathrm m}.$$ Vzdálenost k horizontu pro pozorovatele ve výšce $5$ metrů roste rychlostí 0.8 kilometru na každý metr výšky navíc. Toto je interpretace pro praktické využití. Kromě toho se jednotky dají upravit a ve skutečnosti derivace žádný fyzikální rozměr nemá
$$\frac{\mathrm dH}{\mathrm dh}(5)=0.7983 \times \frac {1000\, \mathrm{m}}{\mathrm m}=798$$ a každá změna výšky pozorovatele se na vzdálenosti k horizontu projeví svým $800$-násobkem.

<a href="https://sagecell.sagemath.org/?z=eJwtzEEKwjAQheG94B0GXDSRko0UV9256DViMmGGtBNNmkA9vUFcPv6PR3OzWQ00aLjAA-Nqs3UIr5w2FMHzaVGk55uZ7tfyznsf8IOBhbsLVaLrynMIahlJm1KfRdE8aSPqbzO3_jmCT8V-UBgoeUn7ARakbj27iNAOx2Xt9Qvbki8M&lang=sage&interacts=eJyLjgUAARUAuQ==">Sage výpočet</a>

```

````

(pr-cv01-mezni-naklady-na-zidli)=
## Mezní náklady na židli

Náklady na výrobu $x$ židlí v korunách jsou $$C(x)=20\,000+800x-0{,}5x^2,\qquad 0\leq x\leq 300.$$

1. Určete derivaci pro $x=100$, její jednotku a význam.
1. Porovnejte ji s přesnou cenou sto první židle.
1. Jaké jsou průměrné náklady na jednu židli při výrobě sta kusů? Proč se liší od mezních?

_Toto je jedna z nejrozšířenějších aplikací derivací mimo přírodní vědy. Zajímáme se o to, jak rychle rostou ekonomické veličiny, protože ekonomika je za vším. Veličiny, které v ekonomii získáváme derivováním, obsahují zpravidla slovo "mezní", nebo též "marginální". Podle Wikipedie nastupující technická revoluce nazývaná Průmysl 4.0 přinese výrobu s velmi malými mezními náklady. Tedy derivace nákladů na výrobu podle množství vyrobeného zboží bude malá. To odpovídá představě výroby v robotizovaných halách, kde hlavním nákladem je vybudování výrobního zařízení._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $C'(x)=800-x$, takže $C'(100)=700$ korun na židli. Při stokusové výrobě zvýší další židle náklady přibližně o $700$ korun.
1. $C(101)-C(100)=95\,699{,}5-95\,000=699{,}5$ koruny. Obě cesty dávají téměř stejný výsledek, viz poznámku 1.
1. $\frac{C(100)}{100}=\frac{95\,000}{100}=950$ korun. Průměr zahrnuje i pevné náklady $20\,000$ korun, které se s další židlí nemění.

*Poznámka 1:* Jinou cestou, jak určit cenu další židle, je použít rozdíl $C(x+1)-C(x)$. Toto je cesta, která se zdá výhodnější, protože není nutné derivovat. Ale tato cesta zpravidla vede ke složitějším postupům, jakmile tento výpočet vstupuje jako jedna z komponent do složitějšího modelu. U složitějších nákladů, například s odmocninou, vede derivace k jednodušší funkci a tato jednoduchost může být kriticky důležitá, pokud námi odvozená cena dalšího výrobku vstupuje do dalšího výpočtu.

*Poznámka 2:* Možná jste si vzpomněli na příklady z nižších škol týkající se přímé úměrnosti. Jsou to příklady typu "Za výrobu sta židlí zaplatíme částku $C$. Kolik zaplatíme za sto jednu židli?" Takové příklady jsou založeny na předpokladu, že výroba každé židle stojí stejně a cena je nezávislá na počtu. V takovém případě je možné řešit úlohu trojčlenkou, pomocí přímé úměrnosti. V takové situaci by závislost ceny na množství byla lineární. V praxi tomu tak ale často není, závislost je nelineární. Proto není možné použít úměrnost a proto mají v ekonomii místo i veličiny jako [mezní náklady](https://cs.wikipedia.org/wiki/Mezn%C3%AD_n%C3%A1klady), které jsme vypočítali v tomto příkladě pomocí derivace. Slovo "mezní" je odvozeno od skutečnosti, že tato veličina pomáhá určit mez množství výroby, kdy se zvýší cena za jednotku.

```

(pr-cv01-mezni-naklady-na-vyrobu-letadel)=
````{prf:algorithm} Mezní náklady na výrobu letadel
:class: dropdown

\iffalse 


```{figure} airbus.jpg
wikimedia.org
```

\fi

Náklady na produkci $x$ letadel za rok jsou (v milionech
Euro) dány funkcí
$$C(x) = 6 + \sqrt{4x + 4},\qquad  0 \leq x \leq 30.$$
Platí $C'(15)=0.25$. Určete, jakou tato derivace má slovní
interpretaci a určete i jednotku této derivace.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Jednotka derivace $C'(x)$ je $\mathrm{milion\ Euro}/\mathrm{kus}$, resp. 
$\mathrm{milion\ Euro}/\mathrm{letadlo}$, resp. milion Euro, podle toho, jak nazveme jednotky, v nichž měříme počet letadel.

Derivace $C'(15)$ vyjadřuje rychlost, s jakou rostou náklady při produkci $15$ letadel. Je to cena vztažená na jednotkový přírůstek, tj. jedná se vlastně o cenu výroby šestnáctého letadla. Šestnácté letadlo má výrobní náklady 0.25 milionů euro.

*Poznámka:* Jinou cestou, jak určit cenu šestnáctého letadla je použít rozdíl $$C(16)-C(15)\approx 0.246.$$ Odhad ceny dalšího letadla při produkci $x$ letadel je bez derivace roven
$$C(x+1)-C(x)=\sqrt{4(x+1)+4}-\sqrt{4x+4}$$ a s derivací
$$C'(x)=\frac{2}{\sqrt{4x+4}}.$$ Ve druhém případě máme zlomek s konstantním čitatelem (vlastně se jedná o mocninnou funkci s exponentem $-\frac 12$), v prvním případě máme rozdíl dvou odmocnin. Druhá metoda tedy vede k jednodušší funkci. 

```

````

(pr-cv01-skvrna-od-moridla)=
## Skvrna od mořidla

Rozlité mořidlo vytváří kruhovou skvrnu. V okamžiku, kdy je poloměr $5\,\mathrm{cm}$, roste poloměr rychlostí $0{,}2\,\mathrm{cm}$ za minutu. Jak rychle roste plocha skvrny?

_V tomto příkladě se učíme, že ze znalosti vztahů mezi veličinami můžeme odvodit vztah mezi rychlostmi změn, tj. do statických vzorců můžeme dodat dynamiku vývoje. V praxi někdy jde příklad tohoto typu obejít úvahou: teď je poloměr pět centimetrů, tomu odpovídá jakási plocha, za minutu  bude poloměr 5,2 centimetru, tomu odpovídá opět jakási plocha a porovnáním s plochou původní snadno zjistím přírůstek. To pro nás může být kontrola, že aparát funguje. Pro nás je teď důležité naučit se tento aparát na malých věcech, abyste mohli později dělat věci velké._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je zadán vztah mezi dvěma veličinami a pro jednu z těchto veličin známe její hodnotu a derivaci podle času. Máme za úkol určit derivaci podle času druhé z veličin.

Plocha je $S=\pi r^2$ a poloměr se mění s časem. Podle řetězového pravidla
$$\frac{\mathrm dS}{\mathrm dt}=\frac{\mathrm dS}{\mathrm dr}\frac{\mathrm dr}{\mathrm dt}=2\pi r\frac{\mathrm dr}{\mathrm dt}=2\pi\cdot 5\cdot 0{,}2\approx 6{,}3\,\mathrm{cm}^2/\mathrm{min}.$$
Pro kontrolu, za minutu by plocha vzrostla o $\pi\cdot 5{,}2^2-\pi\cdot 5^2\approx 6{,}4\,\mathrm{cm}^2$.

```

(pr-cv01-pozar)=
````{prf:algorithm} Požár: rychlost, s jakou roste obsah kruhu
:class: dropdown

\iffalse 

```{figure} vate_pisky.jpg
J. Kameníček, brnensky.denik.cz
```

\fi

Váté písky je bezlesý
pruh podél železniční trati nedaleko Bzence, kde je extrémní sucho
(Moravská Sahara). V dřívějších dobách byly v pruhu podél železnice velmi časté
požáry kvůli provozu parních vlaků. Předpokládejme, že požár se v této
vysušené oblasti šíří ve tvaru kruhu. V určitém okamžiku je poloměr $50$
metrů a roste rychlostí $1.5$ metrů za minutu. Zapište zadání pomocí
derivací a určete, jak rychle roste plocha zasažená ohněm.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je zadán vztah mezi dvěma veličinami a pro jednu z těchto veličin známe její hodnotu a derivaci podle času. Máme za úkol určit derivaci podle času druhé z veličin.

Ze zadání známe poloměr $r=50\,\mathrm{m}$ a rychlost růstu poloměru $\frac {\mathrm dr}{\mathrm dt}=1.5\,\text{m}\,\text{min}^{-1}$. Zajímá nás rychlost růstu obsahu $\frac{\mathrm dS}{\mathrm dt}$.

Derivováním vztahu $$S=\pi r^2$$ podle $r$ získáváme $$\frac {\mathrm dS}{\mathrm dr}=2\pi r.$$ Derivováním podle $t$ dostaneme
$$\frac{\mathrm dS}{\mathrm dt} = \frac{\mathrm dS}{\mathrm dr}
\frac{\mathrm dr}{\mathrm dt}= 2\pi r \frac{\mathrm dr}{\mathrm dt}$$
a numericky
$$\frac{\mathrm dS}{\mathrm dt} = 2\pi \times 50 \times 1.5 \approx 471 \,\mathrm{m}^2\,\text{min}^{-1}.$$

<a href="https://sagecell.sagemath.org/?z=eJx1UjtPwzAQ3iPlP5zoQIKiCpAYvbGDhFhAIF1tl7hJfJUfgeTXc2niFhXIFPk-f6_zCp5bqhGc9gZiQ20FjRpg5ynCiArtAHtqqdMOGhfrCAwdZN2SD-CiDxEC1RQooeIa8mwFz8ykO9hpiE6acH6HNh7rmGd5FkSPrrgMlyWcfSt4dMxoLUKoQKLPMye20cpgyBYX7qKy6D68uCln8OLSwQ4bAgY2UrMBZTXsZyKdZ09FKMXewBUUjn_L99uT3MNkakn5kyMlq45NjNgbroudsS1m9TV9FhP1HyFeaONwNN3BBTRkg6P22G0_ktPyMKKT_FTMKdGvxpMh6HBnZiYNNSlLYcgzRR5HbY14nRIKcXddKbPdHvJW08HN-u5t8Zyw5ax4r53pkSPP-2Eh1eopI2f_Z4NquSIOGk-zRmJfZomdxdRUhCJIo1_uk4xIiLWPG39u9MWkUvtxTzJoy8_16BDZeJh2z-3YyE0Z2fAcuWX5ZTqUhvW9DsbaoQNpPD_VxXLiSBHs6aT8BnG_DrA=&lang=sage&interacts=eJyLjgUAARUAuQ==">Sage výpočet</a> (v tomto jednoduchém případě spíše jako ukázka zápisu, než jako nástroj pro urychlení výpočtu)

```

````

(pr-cv01-hromada-soli)=
````{prf:algorithm} Sůl nad zlato
:class: dropdown

\iffalse 

```{figure} kopec_soli.jpg
Že je u koule objem úměrný třetí mocnině poloměru vidíme přímo ze vzorce. Nejinak to je u těles, která si zachovávají proporce, tj. vzniknou zvětšením či zmenšením z jediného vzoru. Typickým příkladem je kromě koule i kužel s pevně zadaným vrcholovým úhlem. Tento tvar zachovávají volně sypané materiály. Obrázek: pixabay.com
```

\fi 

V pohádce _Sůl nad zlato_ sype Maruška z bezedné slánky sůl na hromadu soli ve tvaru kužele, který roste tak, že objem je v každém okamžiku svázán s výškou vzorcem $$V=\frac 14h^3.$$ Výška je $0.5$ metru a vydatnost solničky $10$ litrů (tj. $0.01$ krychlových metrů) soli za minutu. Určete, jak rychle roste hromada soli do výšky.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Je zadán vztah mezi dvěma veličinami a pro jednu z těchto veličin známe její hodnotu a derivaci podle času. Máme za úkol určit derivaci podle času druhé z veličin.

Podle zadání je $\frac{\mathrm dV}{\mathrm dt}=0.01$ krychlových metrů za minutu, $h=0.5$ metru a chceme znát $\frac{\mathrm dh}{\mathrm dt}$. Derivováním dostáváme
$$\frac{\mathrm dV}{\mathrm dt} = \frac{\mathrm dV}{\mathrm dh} \frac{\mathrm dh}{\mathrm dt} = \frac 34 h^2 \frac{\mathrm dh}{\mathrm dt}.$$
Odsud
$$\frac{\mathrm dh}{\mathrm dt} = \frac 43 \frac{\mathrm dV}{\mathrm dt} \frac 1{h^2}$$
a po dosazení
$$\frac{\mathrm dh}{\mathrm dt} = \frac 43 \times 0.01 \times \frac 1{0.5^2} \,\mathrm{m}\,\mathrm{min}^{-1}=0.053 \,\mathrm{m}\,\mathrm{min}^{-1}.$$
Hromada roste do výšky rychlostí 5.3 centimetru za minutu.

<a href="https://sagecell.sagemath.org/?z=eJx9kk2P0zAQhu-R8h9Gu4dNUFRaAUff9sANxKEHqoLceLp2k9iV7RjFvx7HH0u3AnLKfD3zzowtcVQ3T_aphbvvEb5qNaGUFGwHPTV1xcl5lr0VSjYP_KGTVL8Ysmtj8n4xA4ULHRSEpKFHuCCTCNcEwbra31Tv76q_nC44_bdaKydFj2Tf2JaQ3fuP8A4aHoz2x4ci-FvKgQm9ABWRFFwQpuZb9iTWcea6Mlz9albgX4b_rk6aejFFDTAoabUaZ_CUUbmA80pjH0Nrm7qqq0f4rJhUdolepgz1KEX4gSy9roqTHHicYrv5tO2YOJ-jiC65trtjVlbS24R_Ri0cDeNlHlwVGzGPwnKQRFzOCMSCyuGM2i8azaquoJznI7KwrwFyqgD-pkEqIEaNDl9x3SG240n98R_0DrJ9mhmCQS_p1IFHGCxq5Aqm2ayLDpfCEQerHLWwgq6aunA6YzWVc7DcjWJfSHMXOUt4MbnPlIdOVhDF-E9mSTIP2-NGc9O8bmaNlQ2HhbNVSThaGTFdHIGn44ZFLD0flbEkVm7MfDL3l_rzdpy3lKf3WOomUeRlR_sb5Qknag==&lang=sage&interacts=eJyLjgUAARUAuQ==">Sage výpočet</a> (v tomto jednoduchém případě spíše jako ukázka zápisu, než jako nástroj pro urychlení výpočtu)

```

````

(pr-cv01-rust-mesta)=
````{prf:algorithm} Růst města: rychlost, s jakou roste obsah kruhu
:class: dropdown

\iffalse 

```{figure} kyjov.jpg
http://mp.mestokyjov.cz/
```

\fi

Město má přibližně tvar kruhu o poloměru $10\,\mathrm{km}$ a žije v něm $300\,000$ obyvatel. Jak rychle musí růst poloměr kruhu (velikost
města), pokud počet obyvatel roste rychlostí $10\,000$ obyvatel za rok
a chceme udržet stejnou hustotu osídlení?

_Toto je mírná modifikace příkladu s požárem. Protože město má konstantní hustotu osídlení, jsou počet obyvatel i rozloha přímo úměrné a je to podobné, jako bychom jednu veličinu vyjadřovali ve dvou různých jednotkách._

```{prf:example} Řešení
:class: dropdown
:nonumber:

Ze zadání: $r=10\,\mathrm{km}$, $N=300\,000$, $\sigma=\frac{N}{\pi r^2}$ je hustota osídlení a ta je konstantní, $\frac {\mathrm dN}{\mathrm dt}=10\,000 \,\text{rok}^{-1}$. Zajímá nás $\frac{\mathrm dr}{\mathrm dt}$.

Výpočet: Pro počet obyvatel platí $N=\sigma \pi r^2$ a derivováním $$\frac{\mathrm dN}{\mathrm dt} = \frac{\mathrm dN}{\mathrm dr}\frac{\mathrm dr}{\mathrm dt}=\sigma \pi 2r\frac{\mathrm dr}{\mathrm dt}.$$ Odsud
$$
\frac{\mathrm dr}{\mathrm dt}=\frac 1{2\pi r\sigma}\frac{\mathrm dN}{\mathrm dt}
$$
a protože $\pi r\sigma=\frac Nr$, máme
$$
\frac{\mathrm dr}{\mathrm dt}=\frac {r}{2N}\frac{\mathrm dN}{\mathrm dt}=\frac {10}{2\times 300\,000}\times 10\,000=0.166 \,\mathrm{km}\,\mathrm{rok}^{-1}\approx 170\,\mathrm m\,\mathrm{rok}^{-1}
$$

Existuje ještě poněkud přímočařejší, ale na provedení mírně náročnější postup, protože je nutné derivovat podíl funkcí. Zderivujeme přímo definiční vztah pro hustotu osídlení $\sigma=\frac{N}{\pi r^2}$ podle času. Vlevo je derivace konstanty, tj. nula, vpravo derivace podílu. Proto
$$0=\frac{\frac{\mathrm dN}{\mathrm dt} \pi r^2 - N2\pi r\frac{\mathrm dr}{\mathrm dt}}{(\pi r^2)^2}$$
a odsud
$$\frac{\mathrm dN}{\mathrm dt} \pi r^2 - N2\pi r\frac{\mathrm dr}{\mathrm dt}=0.$$
Nyní osamostatníme derivaci poloměru a dostaneme
$$
\begin{aligned}
\frac{\mathrm dN}{\mathrm dt} \pi r^2 &= N2\pi r\frac{\mathrm dr}{\mathrm dt}\\
\frac{\mathrm dr}{\mathrm dt} &= \frac{\mathrm dN}{\mathrm dt} \frac r{2N} 
\end{aligned}
$$
a výsledek je stejný jako v předchozím postupu.

```

````

(pr-cv01-zapis-suseni-pomoci-derivace)=
## Zápis děje pomocí derivace: sušení

Vlhkost dílce $u$ v procentech klesá rychlostí úměrnou rozdílu mezi okamžitou vlhkostí a rovnovážnou vlhkostí $8\,\%$. Při vlhkosti $30\,\%$ klesá rychlostí $2{,}2\,\%$ za den.

1. Zapište děj pomocí derivace.
1. Určete konstantu úměrnosti.
1. Jak rychle dílec schne při vlhkosti $12\,\%$?

_V tomto příkladu se učíme, že tam, kde se pracuje s rychlostmi změn, hraje při kvantitativním popisu roli derivace. Ze střední školy známe tvary fyzikálních zákonů a vztahů v omezené platnosti, kdy se rychlost nemění (jako například  rovnoměrný pohyb) nebo mění jenom velmi speciálním způsobem (jako například  rovnoměrně zrychlený pohyb). Pomocí derivací tato omezení středoškolské fyziky padají._

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Rychlost růstu vlhkosti je $\frac{\mathrm du}{\mathrm dt}$. Protože vlhkost klesá, je $\frac{\mathrm du}{\mathrm dt}=-k(u-8)$, kde $k>0$.
1. $2{,}2=k(30-8)$, odkud $k=0{,}1\,\mathrm{den}^{-1}$.
1. $0{,}1\cdot(12-8)=0{,}4\,\%$ za den. Dosušování je mnohem pomalejší než začátek sušení.

```

(pr-cv01-chladnuti-mistnosti)=
````{prf:algorithm} Chladnutí místnosti: sestavení modelu
:class: dropdown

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

````

(pr-cv01-vyuzivani-prirodnich-zdroju)=
````{prf:algorithm} Logistická rovnice: využívání přírodních zdrojů
:class: dropdown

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

````

(pr-cv01-populace-jelenu)=
````{prf:algorithm} Populace jelenů
:class: dropdown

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

````

(pr-cv01-chripkova-epidemie)=
````{prf:algorithm} Hrubý model chřipkové epidemie
:class: dropdown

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

````

(pr-cv01-ropna-skvrna)=
````{prf:algorithm} Ropná skvrna
:class: dropdown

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

````

(pr-cv01-model-uceni)=
````{prf:algorithm} Model učení
:class: dropdown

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

````
