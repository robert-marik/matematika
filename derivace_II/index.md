# Citlivost a lineární aproximace

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Police má mít tloušťku $18\,\mathrm{mm}$, ale výrobce dodal desku o tři desetiny milimetru tenčí. Vadí to? A který rozměr je třeba hlídat nejpřísněji?

Po této přednášce budete umět

* odhadnout pomocí derivace, co způsobí malá změna vstupní veličiny,
* poznat, kdy takový odhad přestává stačit,
* porovnat vliv několika veličin najednou a určit, která rozhoduje,
* vysvětlit, co znamená druhá derivace a k čemu slouží Newtonova metoda.
```

## Jak citlivě? Reakce na změnu vstupu

https://youtu.be/uKO6IZwraOQ

manimp:Chyby|Derivace ukazuje, jak citlivě funkční hodnoty reagují na změny ve vstupních datech. Pokud jsou například vstupní data pro funkci produktem nějakého měření, zjistíme, jak se nepřesnosti v tomto měření projeví na nepřesnostech vypočtených funkčních hodnot.

V minulé přednášce jsme derivaci četli jako rychlost. Udává, o kolik se změní výstup, když se vstup změní o jednotku. Změní-li se vstup o $\Delta x$, změní se výstup přibližně $\Delta x$-krát víc.

```{prf:remark} Derivace jako měřítko citlivosti
:nonumber:
Změní-li se $x$ z hodnoty $x_0$ o malou hodnotu $\Delta x$, změní se funkce přibližně o
$$\Delta f\approx f'(x_0)\,\Delta x.$$
```

Celým semestrem nás bude provázet jednoduchá police.

```{admonition} Police
Deska délky $L=800\,\mathrm{mm}$, šířky $b=250\,\mathrm{mm}$ a tloušťky $h=18\,\mathrm{mm}$ leží na koncích na podpěrách. Je z materiálu s modulem pružnosti $E=2500\,\mathrm{MPa}$, což řádově odpovídá dřevotřísce. Nese rovnoměrné zatížení $q=0{,}3\,\mathrm{N}/\mathrm{mm}$, asi $24\,\mathrm{kg}$ knih. Největší průhyb je uprostřed a mechanika pro něj dává vzorec

$$w=\frac{5qL^4}{32Ebh^3}.$$ (police-pruhyb)
```

Odkud vzorec pochází, uvidíme v přednáškách o integrálu. Zatím ho použijeme hotový. Nezapočítává *dotvarování*, tedy to, že průhyb desek na bázi dřeva při trvalém zatížení postupně roste.

**Příklad (tenčí deska).** Jak se změní průhyb police, bude-li deska o $0{,}3\,\mathrm{mm}$ tenčí?

**Řešení.** Všechny veličiny kromě $h$ jsou konstantní. Po dosazení
$$w(h)=\frac{30\,720}{h^3}=30\,720\,h^{-3},\qquad w(18)\approx 5{,}27\,\mathrm{mm},$$
kde $h$ i $w$ jsou v milimetrech. Derivace je
$$\frac{\mathrm dw}{\mathrm dh}=30\,720\cdot(-3)h^{-4}=-\frac{92\,160}{h^4},\qquad w'(18)\approx-0{,}88.$$
Každý milimetr tloušťky navíc tedy sníží průhyb zhruba o $0{,}88\,\mathrm{mm}$. Pro $\Delta h=-0{,}3\,\mathrm{mm}$ vychází
$$\Delta w\approx-0{,}88\cdot(-0{,}3)\approx 0{,}26\,\mathrm{mm}.$$
Průhyb vzroste z $5{,}27$ na $5{,}53\,\mathrm{mm}$. Přesný výpočet dává $w(17{,}7)=5{,}54\,\mathrm{mm}$.

Proč nepočítáme rovnou přesně? Derivace neodpovídá jen na jednu otázku. Číslo $-0{,}88$ mm na milimetr platí pro všechny malé odchylky najednou a prozradí, jak je návrh citlivý.

## Lineární aproximace

https://youtu.be/-3h53Ivl_Pc

Přičteme-li odhad změny k původní hodnotě, dostaneme odhad nové hodnoty.

```{prf:theorem} Lineární aproximace
:nonumber:
Buď $f$ funkce, která má v bodě $x_0$ derivaci. Pro $x$ blízké k $x_0$ platí přibližný vzorec
$$f(x)\approx f(x_0)+f'(x_0)(x-x_0),$$
neboli
$$f(x+\Delta x)\approx f(x)+f'(x)\,\Delta x.$$
```

|Část vzorce|Význam|
|:---|:---|
|$f(x_0)$|známá výchozí hodnota|
|$f'(x_0)$|změna funkce na jednotku změny $x$|
|$x-x_0$|o kolik jsme se od výchozího bodu vzdálili|
|$f'(x_0)(x-x_0)$|odhad celkové změny|

Složitou funkci jsme nahradili lineární funkcí, tedy tou nejjednodušší možnou. Jejím grafem je přímka, která se nazývá *tečna*. Prochází bodem $[x_0,f(x_0)]$ a má směrnici $f'(x_0)$. Derivace je tedy směrnice tečny a tečna udává směr křivky v daném bodě.

**Aproximace platí jen v okolí výchozího bodu.** Ukažme si to na polici.

|Tloušťka $h$|Lineární odhad průhybu|Přesný průhyb|
|---:|---:|---:|
|17,7 mm|5,53 mm|5,54 mm|
|20 mm|3,51 mm|3,84 mm|
|25 mm|−0,88 mm|1,97 mm|

Pro tři desetiny milimetru je odhad výborný a pro dva milimetry ještě použitelný. Pro sedm milimetrů dává nesmysl, protože police se nemůže prohnout nahoru.

```{figure} police_tecna.png
Průhyb police v závislosti na tloušťce desky a jeho lineární aproximace v bodě $h=18\,\mathrm{mm}$. V blízkosti bodu dotyku obě čáry splývají, dál se rozcházejí.
```

**Příklad (užitečné aproximace pro malá $x$).** Pro výchozí bod $x_0=0$ dostáváme
$$\sin x\approx x,\qquad \cos x\approx 1,\qquad (1+x)^n\approx 1+nx.$$
Odvodíme třetí z nich. Pro $f(x)=(1+x)^n$ je $f'(x)=n(1+x)^{n-1}$, takže $f(0)=1$ a $f'(0)=n$. První dva vzorce platí pro úhly v radiánech a použijeme je u malých pootočení.

### Procentní změny

U vzorců, které jsou součinem mocnin, se výsledek dá zapamatovat velmi snadno. Zvětšíme-li $h$ o malou část $p$, změní se $h^n$ podle posledního vzorce na
$$\bigl(h(1+p)\bigr)^n=h^n(1+p)^n\approx h^n(1+np).$$

```{prf:remark} Pravidlo pro mocniny
:nonumber:
Změní-li se veličina o malé procento, změní se její $n$-tá mocnina přibližně o $n$-násobek tohoto procenta.
```

Ze vzorce {eq}`police-pruhyb` tak můžeme číst vliv všech veličin bez počítání.

|Veličina|Exponent|Zvětšení o 1 % změní průhyb přibližně o|
|:---|---:|---:|
|rozpětí $L$|4|+4 %|
|zatížení $q$|1|+1 %|
|šířka $b$|−1|−1 %|
|modul pružnosti $E$|−1|−1 %|
|tloušťka $h$|−3|−3 %|

Průhyb nejcitlivěji reaguje na rozpětí, potom na tloušťku. U procent nesmíme zapomenout, že jde o malé změny. Tuhost desky, tedy podíl zatížení a průhybu, je úměrná $bh^3$. Zvětšíme-li tloušťku o $10\,\%$, odhadneme nárůst tuhosti o $30\,\%$. Přesně je to $1{,}1^3-1\approx 33\,\%$.

```{admonition} Otázka
:class: tip
Dvě desky tloušťky $18\,\mathrm{mm}$ položíme volně na sebe, nebo je slepíme v jednu. Kolikrát se zvětší tuhost proti jedné desce?
```

````{admonition} Odpověď
:class: dropdown
Volně položené desky si zatížení rozdělí a tuhost je dvojnásobná. Slepené se chovají jako jedna deska dvojnásobné tloušťky a tuhost je $2^3=8$krát větší. Slepení tedy znamená čtyřikrát vyšší tuhost ze stejného množství materiálu. Změna tloušťky na dvojnásobek už není malá, a proto pravidlo o trojnásobku procent použít nelze.

\iffalse

```{figure} ../derivace_III/nosniky_unod.jpg
:width: 60%
Stejný pokus se třemi lištami. Tři volně položené lišty mají třikrát větší tuhost než jedna. Kdybychom je slepili, byla by tuhost $3^3=27$krát větší. Slepením se tedy tuhost zvětší devětkrát.
```

\fi
````

## Více vstupů najednou: parciální derivace

https://youtu.be/ewpboJPe-Dc

Průhyb police nezávisí na jedné veličině, ale na pěti. Taková závislost je *funkce více proměnných*. Její citlivost zkoumáme postupně. Měníme vždy jen jednu proměnnou a ostatní držíme konstantní.

```{prf:definition} Parciální derivace
:nonumber:
Buď $f(x,y)$ funkce dvou proměnných. Výraz
$$\frac{\partial f}{\partial x}:=\lim_{h\to 0}\frac{f(x+h,y)-f(x,y)}h$$ se nazývá *parciální derivace funkce $f$ podle $x$*. Podobně
$$\frac{\partial f}{\partial y}:=\lim_{h\to 0}\frac{f(x,y+h)-f(x,y)}h$$ je *parciální derivace funkce $f$ podle $y$*.
```

Počítáme je podle stejných vzorců jako dosud. Proměnnou, podle které nederivujeme, považujeme za konstantu.

**Příklad.** Pro $f(x,y)=x^2y+3y$ je
$$\frac{\partial f}{\partial x}=2xy,\qquad\frac{\partial f}{\partial y}=x^2+3.$$

Změní-li se obě proměnné, vlivy se při malých změnách sečtou,
$$\Delta f\approx\frac{\partial f}{\partial x}\Delta x+\frac{\partial f}{\partial y}\Delta y.$$

**Příklad (tolerance rozměrů).** Deska má délku $a=800\pm 1\,\mathrm{mm}$, šířku $b=250\pm 1\,\mathrm{mm}$, tloušťku $h=18\pm 0{,}3\,\mathrm{mm}$ a hustotu $\rho=650\,\mathrm{kg}/\mathrm m^3$. S jakou přesností známe její hmotnost?

**Řešení.** Hmotnost je $m=\rho abh=650\cdot 0{,}8\cdot 0{,}25\cdot 0{,}018=2{,}34\,\mathrm{kg}$. Určíme vliv každého rozměru.

|Rozměr|Parciální derivace|Tolerance|Vliv na hmotnost|
|:---|:---|---:|---:|
|délka $a$|$\rho bh=2{,}93\,\mathrm{kg}/\mathrm m$|0,001 m|0,003 kg|
|šířka $b$|$\rho ah=9{,}36\,\mathrm{kg}/\mathrm m$|0,001 m|0,009 kg|
|tloušťka $h$|$\rho ab=130\,\mathrm{kg}/\mathrm m$|0,0003 m|0,039 kg|

V nejhorším případě se vlivy sečtou na $0{,}051\,\mathrm{kg}$, tedy asi $2{,}2\,\%$ hmotnosti. Naprostou většinu nepřesnosti způsobuje tloušťka, přestože má nejpřísnější toleranci. Zpřesňovat délku by nemělo smysl.

S parciálními derivacemi se setkáme i u veličin, které závisejí na čase i na poloze. Teplota uvnitř dílce v lisu je funkcí $T(x,t)$. Derivace $\frac{\partial T}{\partial t}$ říká, jak rychle se dané místo ohřívá, a $\frac{\partial T}{\partial x}$, jak prudce se teplota v daném okamžiku mění napříč dílcem.

## Proč jsou materiálové zákony lineární

https://youtu.be/yX6azlYcEs0

\iffalse

<div class='obtekat'>

```{figure} Stress_Strain_Ductile_Material.jpg
Podnět a materiálová odezva v případě mechanického namáhání oceli s malým obsahem uhlíku. Pěkně vidíme lineární závislost v okolí počátku a odklon od lineární závislosti pro velké namáhání. Zdroj: https://en.wikipedia.org, Breakeydown
```

</div>

\fi

Materiál reaguje na podnět odezvou. Na sílu se prodlouží, na rozdíl teplot odpoví tokem tepla. Bez podnětu není odezva, a proto platí $f(0)=0$. Lineární aproximace v bodě $x_0=0$ potom dává
$$f(x)\approx f'(0)\,x,$$
tedy přímou úměrnost. Pro malé podněty je odezva skoro každého materiálu přímo úměrná podnětu. Konstanta úměrnosti $f'(0)$ je materiálová vlastnost, kterou najdeme v tabulkách.

|Zákon|Podnět|Odezva|Konstanta|
|:---|:---|:---|:---|
|Hookův|deformace|napětí|modul pružnosti $E$|
|Fourierův|spád teploty|tok tepla|tepelná vodivost $\lambda$|
|Fickův|spád koncentrace|tok vlhkosti|difuzní koeficient $D$|

Pro velké podněty linearita selže. U oceli je to patrné z obrázku, u plastů a dřeva se to stává také. Důležitá je proto otázka, *do jaké hranice* lineární zákon platí.

## Druhá derivace a zakřivení

https://youtu.be/PyZcNSio8J0

*Druhá derivace* je derivace derivace. Značíme ji $f''(x)$ nebo $\frac{\mathrm d^2f}{\mathrm dx^2}$. Podobně zavádíme třetí, čtvrtou a další derivace.

**Příklad.** Pro $f(x)=x^4$ je $f'(x)=4x^3$, $f''(x)=12x^2$, $f'''(x)=24x$ a $f^{(4)}(x)=24$.

Je-li $f$ poloha v závislosti na čase, je první derivace rychlost a druhá zrychlení. Pro nás bude důležitější geometrický význam. První derivace udává sklon křivky a druhá říká, jak rychle se sklon mění, tedy jak je křivka *zakřivená*. Přímka má druhou derivaci nulovou.

Má-li křivka malý sklon, je její druhá derivace přibližně rovna převrácené hodnotě poloměru oblouku,
$$\frac 1R\approx\left|\frac{\mathrm d^2y}{\mathrm dx^2}\right|.$$

**Příklad (ohýbání lamely).** Lamelu tloušťky $t$ ohýbáme přes formu do oblouku s poloměrem $R$. Vnitřní strana se zkracuje, vnější natahuje a vrstva uprostřed délku nemění. Jak velká je deformace na povrchu?

**Řešení.** Oblouk se středovým úhlem $\varphi$ má uprostřed lamely délku $R\varphi$ a na vnějším povrchu délku $\left(R+\frac t2\right)\varphi$. Relativní prodloužení povrchu je
$$\varepsilon=\frac{\left(R+\frac t2\right)\varphi-R\varphi}{R\varphi}=\frac{t}{2R}.$$
Pro lamelu $t=2\,\mathrm{mm}$ a poloměr $R=500\,\mathrm{mm}$ vychází $\varepsilon=0{,}002$, tedy $0{,}2\,\%$. Desetkrát silnější deska by měla deformaci $2\,\%$, a tu běžné dřevo bez plastifikace nevydrží. Proto se ohýbané dílce lepí z tenkých lamel.

Zakřivení tedy určuje, jak moc je ohýbaný materiál namáhán. V přednášce o integrálu tuto myšlenku obrátíme. Ze zatížení určíme zakřivení police a z něj její průhyb.

## Řešení rovnic: Newtonova metoda

https://youtu.be/1DxpXD8YEYY

Často známe požadovaný výsledek a hledáme vstup, který k němu vede. To znamená řešit rovnici. Mnoho rovnic nejde vyřešit vzorcem, ale lineární aproximace dovolí řešení najít postupným zpřesňováním.

Řešíme rovnici $f(x)=0$ a máme odhad $x_n$. Funkci v okolí odhadu nahradíme lineární aproximací a jako další odhad $x_{n+1}$ vezmeme bod, kde je tato lineární funkce nulová,
$$0=f(x_n)+f'(x_n)(x_{n+1}-x_n).$$
Odsud plyne vzorec Newtonovy metody
$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.$$
Výpočet opakujeme, dokud se výsledek v požadované přesnosti nepřestane měnit.

**Příklad (jak silná má být police).** Chceme, aby se police prohnula nejvýše o $4\,\mathrm{mm}$, což je $\frac{1}{200}$ rozpětí. Započítáme i vlastní tíhu desky s hustotou $650\,\mathrm{kg}/\mathrm m^3$.

**Řešení.** Silnější deska je tužší, ale také těžší. Vlastní tíha přidá k zatížení asi $0{,}0016h$ newtonů na milimetr. Po dosazení do vzorce {eq}`police-pruhyb` a úpravě vyjde podmínka
$$h^3-40{,}8\,h-7680=0.$$
Označíme $f(h)=h^3-40{,}8\,h-7680$, takže $f'(h)=3h^2-40{,}8$. Začneme odhadem $h_0=20$.
$$h_1=20-\frac{f(20)}{f'(20)}=20-\frac{-496}{1159{,}2}\approx 20{,}43$$
Další krok dá $h_2\approx 20{,}42$ a dál už se druhé desetinné místo nemění. Potřebujeme tedy desku aspoň $20{,}4\,\mathrm{mm}$, prakticky nejbližší vyráběnou tloušťku nad touto hodnotou, například $22\,\mathrm{mm}$.

Metoda je velmi rychlá. Je-li počáteční odhad rozumný, každý krok zhruba zdvojnásobí počet správných číslic. Stejný princip používají výpočetní programy pro materiály s nelineárním chováním.

## Pro zájemce a další obory

````{prf:algorithm} Taylorův polynom
:class: dropdown

https://youtu.be/PyZcNSio8J0

**Motivace: Je možné chtít více než je lineární aproximace?**

\iffalse

<div class='obtekat'>

```{figure} laser.jpg
Teorie založené na lineárních aproximacích vyřešily mnoho důležitých úloh, ale pokud by příroda fungovala lineárně jako celek, nemohli bychom sestrojit například laser. Ten je založený na nelineární optice a materiálech s nelineární materiálovou odezvou. Neměli bychom řezací stroje, ale ani laserová ukazovátka. Zdroj: pixabay.com
```

</div>

\fi

Lineární aproximace vychází z předpokladu, že rychlost růstu (nebo
poklesu) se příliš nemění. Někdy můžeme mít dodatečnou informaci o tom, jak se tato rychlost změní. Například pokud se bude rychlost
zpomalovat, bude skutečná hodnota funkce menší než lineární
aproximace. 

Je otázka, zda a jak je možné informaci o tom, jak rychle roste
rychlost, případně jak rychle roste rychlost růstu rychlosti, využít.
To znamená že budeme studovat derivaci derivace, derivaci derivace
derivace atd.

Aproximaci funkce $\cos x\approx 1$ zmíněnou výše (odvodíme ve
cvičení), kdy aproximujeme vlastně konstantní funkcí, je možné také
chápat jako selhání lineární aproximace. Následující odstavce a pojem
Taylorův polynom nám umožní najít prostředek pro aproximaci i v těchto
případech.

**Derivace vyšších řádů**

```{prf:definition} Druhá a další vyšší derivace
:nonumber:

* *Druhou derivací* rozumíme derivaci derivace. Označujeme $f''(x)$ nebo $\frac{\mathrm d^2 f}{\mathrm dx^2}$. 
* Podobně *$k$-tou derivací* rozumíme derivaci $(k-1)$-ní derivace. Označujeme $f^{(k)}(x)$ nebo $\frac{\mathrm d^k f}{\mathrm dx^k}$. 

Platí tedy $$\frac {\mathrm d^2 f}{\mathrm dx^2}:=\frac {\mathrm d}{\mathrm dx} \left(\frac {\mathrm d f}{\mathrm dx}\right),\quad  
\frac {\mathrm d^kf}{\mathrm dx^k}:=\frac {\mathrm d}{\mathrm dx}
\left(\frac {\mathrm d^{k-1}f}{\mathrm dx^{k-1}}\right)  $$
aneb
$$f'':=(f')', 
\quad f'''=(f'')', \quad f^{(k)}={(f^{(k-1)})'}.$$
```


Označení derivací pomocí čárek se nazývá Lagrangeova notace, označení
pomocí podílu diferenciálů Leibnizova notace. Ještě se někdy používá i
Eulerova notace, používající $\mathrm Df$, $\mathrm D^2 f$ a $\mathrm
D^k f$ pro první, druhou a $k$-tou derivaci.

**Příklad.** 

* Exponenciální funkce $e^x$ má všechny derivace stejné. 
* U mocninné funkce se každým derivováním sníží exponent. Je-li
exponentem přirozené číslo, po konečném počtu kroků se exponent sníží
na nulu, funkce tedy bude konstantní a všechny další derivace budou
nulové. 
* Polynomy mají všechny derivace od jistého řádu rovny nule.

Podobně je možné pracovat s parciálními derivacemi parciálních derivací. Například $$\frac{\partial ^2 f}{\partial x^2}:=\frac{\partial }{\partial x}\left(\frac{\partial f}{\partial x}\right)$$
$$\frac{\partial ^2 f}{\partial y^2}:=\frac{\partial }{\partial y}\left(\frac{\partial f}{\partial y}\right)$$
nebo 
$$\frac{\partial ^2 f}{\partial x\partial y}:=\frac{\partial }{\partial y}\left(\frac{\partial f}{\partial x}\right).$$

**Taylorův polynom a polynomiální aproximace v 1D**

```{prf:definition} Taylorův polynom
:nonumber:

*Taylorův polynom* stupně $n$ pro funkci $f$ v bodě $x_0$ je polynom 
\dm$$T(x)=f(x_0)+f'(x_0)(x-x_0)+\frac{1}{2!}f''(x_0)(x-x_0)^2+\cdots +\frac{1}{n!}f^{(n)}(x_0)(x-x_0)^n,$$ 
tj.
\dm$$T(x)=f(x_0)+\frac {\mathrm df(x_0)}{\mathrm dx}(x-x_0)+\frac{1}{2!} \frac {\mathrm d^2f(x_0)}{\mathrm dx^2} (x-x_0)^2+\cdots +\frac{1}{n!}\frac {\mathrm d^nf(x_0)}{\mathrm dx^n}(x-x_0)^n.$$
```


Taylorův polynom je nejlepší aproximace funkce $f$ polynomem. Je možné
ukázat, že rozdíl $$f(x)-T(x)$$ je blízký k nule, pokud je $n$
dostatečně velké, $x$ dostatečně blízko k $x_0$ a $(n+1)$-ní derivace
funkce $f$ je relativně malá. V těchto případech je $$f(x)\approx
T(x).$$  V tomto případě dostáváme
následující větu. V ní $O((x-x_0)^{n+1})$ je takzvané [Landauovo velké
O](https://cs.wikipedia.org/wiki/Landauova_notace). Tímto zápisem je
vyjádřen člen, který je pro $x$ blízké k $x_0$ v absolutní hodnotě
menší než násobek funkce $(x-x_0)^{n+1}$, tj. v bodě $x_0$ konverguje k nule
stejně rychle nebo rychleji jako mocninná funkce s exponentem $n+1$.

```{prf:theorem} Taylorova aproximace
:nonumber:

Platí
\dm$$f(x)=T(x)+O((x-x_0)^{n+1}),$$
resp. pro $x=x_0+h$
\dm$$f(x_0+h)=f(x_0)+f'(x_0)h+\frac{1}{2!}f''(x_0)h^2+\cdots +\frac{1}{n!}f^{(n)}(x_0)h^n+O(h^{n+1}),$$
pokud existují spojité derivace funkce $f$ do řádu $n+1$.

Často používáme aproximaci v nule. Potom dostáváme pro aproximaci v okolí nuly
\dm$$f(x)=f(0)+f'(0)x+\frac{1}{2!}f''(0)x^2+\cdots +\frac{1}{n!}f^{(n)}(0)x^n+O(x^{n+1}).$$
```

**Příklad.** $$
\begin{aligned}
\ln \frac{1+x}{1-x}&\approx 2x+\frac 23 x^3+\frac 25 x^5+\frac 27 x^7 +\frac 29 x^9\\
\ln 2=\ln\frac {1+\frac 13}{1-\frac 13}&\approx 0.69314604
\end{aligned}$$
Po tomto výpočtu je prvních pět cifer aproximace $\ln 2$ správně. Tady vidíme i jeden zajímavý trik. Pokud bychom se snažili napsat Taylorův polynom funkce $\ln (x+1)$, která vypadá příjemněji, chyba aproximace by byla mnohem větší.

[Online výpočet.](https://sagecell.sagemath.org/?z=eJx1jrsKwkAQRfuF_YcBmxmMidHKws4_0E4sloQ8IJkJMYm7fr2bNSAErGY4F869BVo6N4yYbi0lmO4skVblQmeolVYbuEwGbsY10svkoJPGsbROqyIeAkUb7aMTxc9KXjgb_vDZdfUONlxDJTnL4MA3HQgM5JOMYLpebN2arPY1rfjTj292WfXr9_-yYNQqmO9BETNStFqEaXL8BuU6CPhBH7pTT2k=&lang=sage)

````

````{prf:algorithm} Prostá a inverzní funkce
:class: dropdown

https://youtu.be/1DxpXD8YEYY

V praxi se setkáváme s případy, kdy je znám výsledek po aplikování funkce na vstupní data a je nutné rekonstruovat tato vstupní data. Řešíme tedy rovnici, kde neznámá je argumentem funkce a je známa funkční hodnota. Pojmy nutné pro korektní formulaci a jednu z velmi rychlých přibližných metod řešení rovnic si představíme v následujících pasážích.

Nejprve se budeme zabývat tím, jestli se k funkční hodnotě dají vstupní data rekonstruovat jednoznačně (prostá funkce). Pokud ano, představíme si pravidlo, které toto přiřazení vstupních dat k výsledku po aplikaci funkce dokáže realizovat (inverzní funkce). A na závěr si ukážeme metodu, jak při řešení rovnic (resp. při výpočtu funkčních hodnot inverzních funkcí) využít derivaci. To vede k velmi rychlé a velmi obecné metodě numerického řešení (Newtonova metoda).

**Prostá funkce**

Někdy jsme v situaci, že známe výsledek po působení nějaké funkce a
potřebujeme zrekonstruovat vstupní hodnotu. Řešíme tedy pro zadanou
funkci $f$ a hodnotu $y_0$ rovnici $$f(x)=y_0.$$ Řešení této rovnice,
pokud existuje, nemusí být určeno jednoznačně. Pro funkce, pro které
je určeno jednoznačně, zavádíme následující pojem.

```{prf:definition} Prostá funkce
:nonumber:

  Nechť $f$ je funkce a $M\subseteq \mathrm{Dom}(f)$ podmnožina definičního oboru funkce $f$.   Řekneme, že funkce $f$ je *prostá*,
  jestliže každý obraz má jen jediný vzor, tj. pro každé $y_0\in f(M)$
  existuje jediné $x\in M$ s vlastností $f(x)=y_0$.
  Nespecifikujeme-li množinu $M$, máme na mysli, že uvedená vlastnost
  platí na celém definičním oboru funkce $f$.
```


```{prf:theorem} Rovnice s prostou funkcí
:nonumber:
 Pokud je $f$ prostá funkce a platí $$f(x)=f(a),$$ potom platí $x=a.$
```


**Příklad.** Vlastnost být či nebýt prostá je zásadní pro vyslovení odpovědi na  otázku, zda rovnice má jediné řešení, či zda řešení může být více. 

* Funkce $\frac 1x$ je prostá a proto z rovnosti $\frac 1x = \frac 15$ 
plyne $x=5$.
* Funkce $x^2$ není prostá a proto z rovnosti $x^2 = 7^2$ neplyne $x=7$. Ve skutečnosti pro každou rovnici ve které není prostá funkce, potřebujeme speciální metodu. Proto máme speciální vzorec pro řešení kvadratické rovnice, nebo například speciální postupy pro řešení goniometrických rovnic.

**Inverzní funkce**

Inverzní úloha je tak trošku jako reverzní inženýrství. Máme výsledek
a potřebujeme znát vstupní data. U funkcí to je supersnadné, u
konstrukcí supersložité. Užitečné je ale obojí.

```{prf:definition} Inverzní funkce
:nonumber:
   Nechť funkce $f: A\to B$ je prostá. Pravidlo, které každému $x$   z množiny $f(A)$ přiřadí to (jediné) $y$, pro které platí $f(y)=x$ se nazývá *inverzní funkce* k funkci $f$, označujeme   $f^{-1}$.
```


```{prf:remark} Inverzní funkce při řešení rovnic
:nonumber:
 Jinak zapsáno, je-li $$f(y)=x$$ a $f$ má inverzní funkci, platí
$$y=f^{-1}(x).$$ Jedná se o zobecnění pouček jak "převádět výrazy na druhou stranu rovnice".
```


Symbol $f^{-1}(x)$ lze tedy chápat buď jako hodnotu inverzní funkce
  k funkci $f$ v bodě $x$, nebo jako převrácenou hodnotu k číslu
  $f(x)$, tj. jako $[f(x)]^{-1}=\frac{1}{f(x)}$. Nebude-li z kontextu
  zřejmé, o kterou variantu se jedná, musíme toto upřesnit.

**Příklad.** Funkce $y=x^2$ není prostá na $\mathbb R$ a proto zde nemá inverzní funkci. Pokud definiční obor funkce $y=x^2$ zúžíme na nezáporná čísla, tj. požadujeme $x\geq 0$, je taková funkce prostá a má inverzní funkci. Protože tato úloha má praktický význam, vyplatí se pro tuto inverzní funkci zavést speciální označení. Jak dobře víme, inverzní funkcí je druhá odmocnina, tj. funkce $y=\sqrt x$.

````

````{prf:algorithm} Newtonova metoda: jak rychle konverguje
:class: dropdown

Rovnici $$x=\cos x$$ nejprve přepíšeme do tvaru $$x-\cos x=0$$ a hledáme vlastně nulový bod funkce $f(x)=x-\cos x$. Po dosazení $f'(x)=1+\sin x$ získáváme iterační vzorec $$x_{n+1}=x_n-\frac{x_n-\cos x_n}{1+\sin x_n}$$ a jednotlivé iterace s počátečním odhadem $x_0=1$ a s aproximací na 60 desetinných míst [dávají postupně](https://sagecell.sagemath.org/?z=eJyrsDXk5UrLL1LIVMjMUyhKzEtP1TDXtOLlUgCCCluNCl0gSs4v1qjQ1NTXMNQuzswDMTX18jRSMtMzS4ptLQw0IaoLijLzShSAsgDDoBas&lang=sage&interacts=eJyLjgUAARUAuQ==) následující hodnoty.

\bgroup \scriptsize

~~~
0.7503638678402438930349423066821768532469930658553590309665831
0.7391128909113616703605852909048902340028928367356569073234079
0.7390851333852839697601251208568043328895331231701889796312306
0.7390851332151606416617026256850263723252232625296426915134025
0.7390851332151606416553120876738734040134207763670352584051590
0.7390851332151606416553120876738734040134117589007574649656806
0.7390851332151606416553120876738734040134117589007574649656806
~~~

\egroup

Vidíme, že proces opravdu neuvěřitelně rychle konverguje k řešení rovnice.
Rychlost konvergence je důležitá, pokud je výpočet funkční hodnoty "drahý".
Například při modelování namáhání dřevěné konstrukce s nelineární
charakteristikou aproximujeme rovnici pomocí konečných diferencí soustavou
rovnic, která má desítky tisíc proměnných. Každé kolo iterační metody vyžaduje
mnoho výpočtů a rychlost konvergence je zásadní. 

[Python skript](https://gist.github.com/robert-marik/7eb864d3bc5d995772164baf13299e79)

````

````{prf:algorithm} Ad hoc iterace
:class: dropdown

**Ad hoc iterace**

Newtonovu metodu je možné chápat také tak, že rovnici $$f(x)=0$$ přepíšeme do ekvivalentního tvaru 

$$x = x - \frac{f(x)}{f'(x)}$$ (newton*)

a poté hledáme iteracemi 
$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$ takové $x$, kdy se levá strana rovná pravé. Někdy je možné použít analogickou iterační techniku, kdy však zadanou rovnici převedeme do jiného tvaru, než {eq}`newton*`. Zpravidla snížíme šance, že proces konverguje a snížíme rychlost konvergence, ale i tak to může být výhodné, protože nemusíme počítat derivaci funkce. Ad hoc iterace použijeme například při odvození Jacobiho metody pro iterační řešení soustavy lineárních rovnic.


**Příklad (ad hoc iterace).** Například rovnici $$x^4+7x-7=0$$ můžeme přepsat do tvaru $$x=\frac 17 (7-x^4)$$ a iterační vzorec
$$x_{n+1}=\frac 17 (7-x_n^4)$$ s počátečním odhadem $x=1$ dává po deseti iteracích [tři desetinná místa shodná](https://sagecell.sagemath.org/?z=eJxTVqiIM9E2r9A1tzXg5VJWqLA11DdX0DDXBQpr8nLxcgEFeLnS8osUMhUy8xSKEvPSUzVMDTSteLkUgKDCNk8DqEELqkETIlpQlJlXoqCRqVOhCQAgthZa&lang=sage&interacts=eJyLjgUAARUAuQ==).

~~~
0 0.857142857142857
1 0.922889272327007
2 0.896366455780602
3 0.907775917517455
4 0.902989981267125
5 0.905019667139163
6 0.904162819564782
7 0.904525248412642
8 0.904372074163256
9 0.904436833065177
~~~

Vidíme konvergenci a iterační vzorec jsme našli s minimálním úsilím. Rychlost konvergence však není nijak velká a riziko, že výpočet nebude konvergovat roste se složitostí rovnice a silně závisí na zkušenostech uživatele s touto technikou. Newtonova metoda $$x_{n+1}=x_n-\frac{x_n^4+7x_n-7}{4x_n^3+7}$$ je jistější a se stejným počátečním odhadem konverguje mnohem rychleji, což ukazuje následující [výpočet](https://sagecell.sagemath.org/?z=eJwljDEKgDAMAPdA_hBwSdTSikpA6FcEB5UuVYpDnm_RG4_jGrJ16tScxoDQkMXBK7G6qgUBoQqE4yqUKGUqWz53noMsCFSxmNkcf4-2TsTz1No6diryF3dJ-SFOvckLTdwZiw==&lang=sage&interacts=eJyLjgUAARUAuQ==).

~~~
0 0.909090909090909
1 0.904428379310109
2 0.904417592410086
3 0.904417592352745
4 0.904417592352745
~~~

````

````{prf:algorithm} Od vazeb mezi atomy k materiálovým vlastnostem
:class: dropdown

**Odbočka: od vazeb mezi atomy k materiálovým vlastnostem**


\iffalse

<div class='obtekat'>

```{figure} table-detail.jpg
Stůl z kompozitního materiálu. U řady materiálů je možné ze struktury vypočítat fyzikální vlastnosti ještě dříve, než tyto materiály vůbec vyrobíme. Zdroj: http://seiboncarbon.com.au
```

</div>

\fi

Výraz $$V(r)=\frac 1{r^{12}}-\frac 2{r^6}=r^{-12}-2r^{-6}$$ je (až na konstanty, které pro pohodlí volíme pevně) Lennard-Jonesův potenciál často používaný pro interakci mezi atomy nebo molekulami. Napíšeme Taylorův polynom druhého stupně v bodě $r=1$. K tomu potřebujeme znát funkční hodnotu a hodnotu prvních dvou derivací v tomto bodě.
$$\begin{aligned}
V(1)&=1-2=-1\\
\frac{\mathrm dV}{\mathrm dr}&=-12r^{-13}-2(-6)r^{-7}\Bigr|_{r=1}=-12+12=0\\
\frac{\mathrm d^2V}{\mathrm dr^2}&=12\cdot 13 r^{-14}-2\cdot6\cdot 7r^{-8}\Bigr|_{r=1}=12\cdot 13-12\cdot 7=72\\
V(r)&\approx -1+\frac 12 72 (r-1)^2
\end{aligned}
$$
Konstanta $-1$ je nezajímavá, souvisí s nulovou hladinou potenciálu a nulovou hladinu potenciálu si můžeme volit libovolně.

Lineární člen chybí a kvadratický člen je analogický potenciální
energii pružiny o tuhosti $k$ ve tvaru $$U=\frac 12 kx^2.$$ Molekuly či
atomy popsané tímto potenciálem se chovají jako tělesa na pružině o tuhosti $k=72$ kmitající okolo rovnovážné polohy odpovídající $r=1$. Pro atom o hmotnosti $m$ tedy například platí vzorec pro
úhlovou frekvenci oscilací $\omega = \sqrt{\frac km}$, odvozený
původně pro těleso na pružině. Analogicky se chovají pružné konstrukce. V klidu jsou ve stavu s minimální potenciální energií a při vychýlení z tohoto stavu o malou hodnotu začínají kmitat.

* Pokud aproximujeme potenciál pomocí Taylorova polynomu, z koeficientu u kvadratického členu můžeme určit frekvenci oscilací.
* Dále můžeme tímto způsobem určit pevnost vazby a tím pro daný materiál určit Youngův modul pružnosti, tj. konstantu úměrnosti mezi deformací materiálu a tahovým nebo tlakovým napětím v materiálu.
* Poloha rovnovážné polohy, resp. její závislost na teplotě (pokud bychom do matematického modelu dodali skutečné parametry i s jejich teplotní závislostí) zase definuje koeficient teplotní roztažnosti materiálu.

Takovým způsobem můžeme u materiálu se známou strukturou odhadnout fyzikální vlastnosti výpočtem. To je důležité, protože teoretické předpovídání vlastností materiálu otevírá cestu k navrhování nových materiálů s výhodnějšími vlastnostmi. Materiál můžeme prozkoumat ještě dříve, než jej vyrobíme a dostaneme na stůl.

\iffalse

[Online výpočet a obrázek.](https://gist.github.com/robert-marik/e53bfb4b0bf91809c489780ddcff447c)

\fi

````

````{prf:algorithm} Další příklady: průhyb nosníku a růst stromu
:class: dropdown

například i na tom, jak se funkce "vzpírá" tomu, být aproximována
výrazem úměrným $\Delta x$. Přesněji tuto podmínku zformulujeme po
probrání Taylorova polynomu, kdy se použije o něco obecnější postup.

**Příklad.** Nosník výšky $h$, šířky $a$ a délky $L$ je uprostřed
  zatížený silou $F$. Průhyb $s$ uprostřed nosníku je dán vztahem
  
  $$s=\frac {F L^3}{4Eah^3},$$  (2.1)
  
  kde $E$ je materiálová
  konstanta. Pro $h=20\,\mathrm{cm}$ je průhyb
  $s=10\,\mathrm{cm}$. Zjistěte, jak se průhyb mění při změnách výšky nosníku. Odhadněte, jak se průhyb změní, pokud se $h$ sníží na
  $18\,\mathrm{cm}$?

**Řešení.** Relevantními veličinami jsou $s$ a $h$ a vzorec je tedy
možno shrnout do tvaru $$s=\frac k{h^3},$$ kde $k$ je konstanta
charakterizující danou situaci. Pro zadané hodnoty výšky a průhybu
vychází konstanta $$k=s h^3=10\times 20^3=80\,000.$$ Vzorec {eq}`2.1` tedy
redukujeme na $$s={80\,000}{h^{-3}}.$$ Derivováním obdržíme
$$\frac{\mathrm ds}{\mathrm dh}=80\,000\times(-3)
h^{-4}=-\frac{3\times 80\,000}{h^4}.$$ Změna výšky nosníku je $$\Delta
h=18-20=-2\,\mathrm{cm}$$ a tomu odpovídá změna průhybu $$\Delta
s=-\frac{3\times 80\,000}{(20)^4}(-2)=3\,\mathrm{cm}.$$ Průhyb se tedy
zvětší o $3\,\mathrm{cm}$.

```{prf:remark} Smysl předchozího příkladu
:nonumber:
 Proč nepočítáme přesně? Stačila by selská logika a změna
funkce $s=\frac k{h^3}$ by byla

$$\Delta s=\frac k{(h+\Delta h)^3}-\frac k{h^3}.$$  (2.2)

Odpověď je
překvapivá: pomocí derivací je vyjádření změny v naprosté většině
případů jednodušší. V tomto našem případě máme
$$\Delta s\approx -\frac{3k}{h^4}\Delta h,$$ což je na další práci
mnohem příjemnější výraz, než rozdíl dvou zlomků {eq}`2.2`. Skutečnost, že platí
pouze pro malé $\Delta h$ nás nijak neomezuje. Většinou se tento
aparát používá tam, kde se chyba limitním přechodem "stáhne na
nulu". Navíc, ukazujeme koncept. *Důležité je si z příkladu odnést, že derivace umožní analyzovat, jak vypočítané veličiny reagují na změny ve vstupních datech. Výsledkem může být například maximální teoretická přesnost se kterou je možné vypočítat výslednou veličinu při vstupních datech zatížených chybou nebo nějakým způsobem nejistých (zákon šíření chyb).*
```

**Příklad (růst stromu).** Strom má v roce 2019 výšku 3 metry a roste
  rychlostí 0.5 metru za rok. V roce $x$ je jeho výška dána vzorcem
  $$h(x)=3+0.5(x-2019).$$

````

````{prf:algorithm} Lineární aproximace ve fyzikálních zákonech: gravitace a kinetická energie
:class: dropdown

**Příklad (aproximace důležitých funkcí v okolí nuly).** Ve cvičení
ukážeme platnost následujících přibližných vzorců, které platí pro $x$
blízké k nule.  $$\sin x\approx x, \quad \cos x\approx 1,\qquad
(1+x)^n\approx 1+nx.$$ První dva vzorce využijeme později při popisu malých
rotací v rovině. Mnoho důležitých aplikací těchto vzorců ve fyzice je na webu [fyzikální olympiády](http://fyzikalniolympiada.cz/studijni-texty) v dokumentu [Aproximace ve fyzikálních úlohách](http://fyzikalniolympiada.cz/texty/aproxim.pdf).

manim:Linearni_aproximace|aOvVJzeWy3o|Lineární aproximace může pomoci zjednodušit komplikované funkční vztahy v případě, kdy vstupní data nejsou příliš variabilní.


**Lineární aproximace v některých fyzikálních zákonech**

\iffalse

<div class='obtekat'>

```{figure} chimborazo.jpg
Vrcholek hory Chimborazo je místo nejvzdálenější od středu  Země. Roli hraje nadmořská výška a zploštění Země. Gravitační  zrychlení zde je nejmenší.  Zdroj: pixabay.com
```

</div>

\fi

**Příklad (gravitační potenciál v malých výškách nad zemí).**
Gravitační potenciál $V$ ve vzdálenosti $r$ od středu koule
o hmotnosti $M$ je dán vztahem $$V(r)=-G\frac Mr=-GMr^{-1},$$ kde $G$
je gravitační konstanta. Najdeme lineární aproximaci v bodě $R$.

Dosazením obdržíme $$V(R)=-GMR^{-1}$$ a derivováním $$\frac{\mathrm
dV}{\mathrm dr}=GMr^{-2}, \quad \frac{\mathrm dV(R)}{\mathrm
dr}=GMR^{-2}.  $$ Odsud poté získáme lineární aproximaci $$V(r)\approx
-GMR^{-1}+GMR^{-2}(r-R)$$ Pro Zemi jako kouli o poloměru $R$ je $r-R$
výška nad Zemí $h$ a aproximaci je možno po přeznačení napsat ve tvaru
$$V(r)\approx V_0 +gh.$$ V tomto označení je $V_0=-GMR^{-1}$ konstanta
související s volbou nulové hladiny potenciálu a vzhledem
k libovolnosti volby nulové hladiny je tato hodnota
nepodstatná. Veličina $g=GMR^{-2}$ je tíhové zrychlení vyjádřené
pomocí gravitační konstanty $G$ a parametrů Země. Veličina $gh$ je
potenciál v tíhovém poli Země. Tuto veličinu známe lépe ze vzorce pro
potenciální energii tělesa o hmotnosti $m$, který má tvar $$E=mgh.$$

[Online výpočet tíhového zrychlení](https://sagecell.sagemath.org/?z=eJxNjrEKgzAUAPdA_uFBB6Ngmlir7fDGji4OjoVHRQ22Rp6p31916nhwHDfSPBMWuihzc0usearU2hjgBD3T6oLzE73h5acl0BSkqLG4lNYYsytMrfsu4Dt4EIdBigqv-l5mRyfLj8yHln-DcSVWEUexFI3iGNNxP0iq8wYgRY-Nbl3XbaQY683qf4UjLIo=&lang=sage)

**Příklad (potenciální a [kinetická](https://cs.wikipedia.org/wiki/Kinetick%C3%A1_energie) energie).**
V předchozím příkladě je možné využít vztah 
$$(1\pm x)^n\approx 1\pm nx
,\quad \text{pro malé }x.$$
Přepsáním gravitačního potenciálu $V$ do tvaru obsahujícího výšku nad zemí $h$
a využitím lineární aproximace získáme
\dm $$V = -G \frac{M}{R+h} =-G \frac{M}{R}\left (1+\frac hR\right)^{-1} \approx -G \frac MR\left(1+(-1)\frac hR\right) =-G \frac{M}{R} + G \frac{M}{R^2} h$$
a po zavedení nových konstant
$$ V\approx V_0+ g h,$$
kde $g=G \frac{M}{R^2}$.

Podobně
aproximací přesných vztahů plynoucích z Einsteinovy teorie relativity získáme složku energie související s pohybem, tj. kinetickou energii
\dm $$E=\frac{m_0c^2}{\sqrt{1-\frac {v^2}{c^2}}} =m_0 c^2 \left(1-\frac {v^2}{c^2}\right)^{-1/2} \approx m_0 c^2 \left(1+\left(-\frac 12\right)\left(-\frac {v^2}{c^2}\right)\right)=m_0c^2+\frac 12 m_0v^2 $$
pro $v$ mnohem menší než $c$. Snadno rozšifrujeme, že s rychlostí souvisí jenom druhý sčítanec a že se jedná o klasický vzorec pro kinetickou energii $\frac 12 mv^2$.

Ač se jedná "jenom" o lineární aproximaci, je  vzorec $E=\frac 12 mv^2$ dokonce mnohem použitelnější, protože výpočet kinetické energie pomocí univerzálně platného relativistického vzorce při malých rychlostech v praxi obvykle zhavaruje na [zaokrouhlovacích chybách](https://gist.github.com/robert-marik/40a475b8a566bb1dc9ef58da2766228a).

````

````{prf:algorithm} Lineární materiálové vztahy podrobněji
:class: dropdown

\iffalse

<div class='obtekat'>

```{figure} Stress_Strain_Ductile_Material.jpg
Podnět a materiálová odezva v případě mechanického namáhání oceli s malým obsahem uhlíku. Pěkně vidíme lineární závislost v okolí počátku a odklon od lineární závislosti pro velké namáhání. Zdroj: https://en.wikipedia.org, Breakeydown
```

</div>

\fi

V inženýrské praxi často potřebujeme modelovat odezvu materiálu reagujícího na vnější podnět. Může se jednat například o změnu délky při mechanickém namáhání, tok tepla materiálem při tepelném namáhání, tok tekutiny porézním materiálem (dřevo, půda) při difuzi nebo rozdílu tlaků a podobně. 

Pokusíme se modelovat funkci dávající do souvislosti velikost podnětu a reakci materiálu.

* Je přirozené, že při nulovém podnětu není žádná odezva a proto funkce  prochází počátkem.
* S velikostí podnětu odezva na tento podnět roste a proto funkce v okolí počátku má kladnou derivaci a roste.
* Z lineární aproximace vidíme, že pro $x_0=0$ a $f(0)=0$ se vzorec pro lineární aproximaci redukuje na $$f(x)\approx f'(0)x,$$ tj. na přímou úměrnost.
* Ukazuje se, že v řadě praktických úloh je uvedená aproximace dobrá na dostatečně dlouhém intervalu a podle typu úlohy má tato aproximace povahu fyzikálního zákona a svůj vlastní název.  Nejčastěji se setkáme s *Hookovým zákonem* pro deformaci materiálu (relativní prodloužení je úměrné normálovému napětí), *Darcyho zákonem* pro tok tekutiny půdou (filtrační rychlost je úměrná záporně vzatému hydraulickému gradientu), *Fickovým zákonem* pro difuzi (hustota difuzního toku je úměrná záporně vzatému gradientu koncentrace) a *Fourierovým zákonem* pro vedení tepla v materiálu (hustota tepelného toku je úměrná záporně vzatému gradientu teploty). Později, v přednášce o zákonech zachování ve vektorovém poli ke konci semestru, si tyto závislosti naformulujeme ve vícerozměrném prostředí a hlavně ve tvaru, který umožní zohlednit práci s neizotropními materiály (různé fyzikální vlastnosti v různých směrech).
* Matematicky je tedy povaha přímé úměrnosti v materiálových vztazích zřejmá a experimentálně je možné ověřit, pro jaké oblasti platí. Toto nám však mnohdy nestačí a snažíme se tyto vztahy ještě odvodit ze základních fyzikálních vztahů a z představy jak daný proces funguje. To otevírá možnosti potvrdit si, že naše představa o chování materiálu je správná.
* V některých velmi speciálních případech dokonce umíme určit materiálovou charakteristiku výpočtem namísto měření. Pro praktické využití tato dovednost není významná (můžeme vypočítat například koeficient filtrace pro půdu složenou z částic ve tvaru stejně velkých kuliček, v praxi se však s takovým materiálem setkáme nanejvýš při speciálních aplikacích v laboratoři), ale dává nám to důležitý prostor pro ověření fyzikálních hypotéz a matematických postupů.

````

## Shrnutí, hlavní myšlenky

* Derivace měří citlivost. Malá změna $\Delta x$ změní výsledek přibližně o $f'(x_0)\Delta x$.
* Lineární aproximace nahrazuje složitou funkci přímkou. Platí jen v okolí výchozího bodu.
* U součinu mocnin se procentní změny násobí exponenty. Průhyb police je úměrný $L^4$ a nepřímo úměrný $h^3$.
* Parciální derivace ukazují vliv jednotlivých veličin zvlášť. Díky nim poznáme, na které toleranci záleží.
* Druhá derivace popisuje zakřivení. Čím větší zakřivení a tloušťka, tím větší deformace při ohybu.

**Ke zkoušce** si odneste lineární odhad změny pro zadanou funkci, pravidlo o procentech, jednoduchou parciální derivaci a význam první a druhé derivace. U Newtonovy metody stačí princip a jeden krok výpočtu.

### Vzorové otázky

1. Rozpětí police se zvětší o $5\,\%$. O kolik procent přibližně vzroste průhyb?
1. Pro funkci $f$ platí $f(10)=50$ a $f'(10)=-2$. Odhadněte $f(10{,}5)$. Proč není rozumné takto odhadovat $f(40)$?
1. Který rozměr police je třeba dodržet přísněji, šířku, nebo tloušťku?
1. Najděte obě parciální derivace objemu válce $V=\pi r^2h$. Co vyjadřují?
1. Proč se zakřivené dílce lepí z tenkých lamel a neohýbají z jednoho kusu?

```{admonition} Odpovědi
:class: dropdown
1. Přibližně o $4\cdot 5\,\%=20\,\%$. Přesně je to $1{,}05^4-1\approx 21{,}6\,\%$.
1. $f(10{,}5)\approx 50+(-2)\cdot 0{,}5=49$. Bod $40$ je daleko a derivace se mezitím může výrazně změnit.
1. Tloušťku. Tuhost závisí na její třetí mocnině, na šířce jen lineárně. Navíc stejná odchylka v milimetrech je u tloušťky mnohem větším procentem.
1. $\frac{\partial V}{\partial r}=2\pi rh$ a $\frac{\partial V}{\partial h}=\pi r^2$. Udávají, jak rychle roste objem při zvětšování poloměru, respektive výšky, zůstane-li druhý rozměr stejný.
1. Deformace povrchu je $\frac{t}{2R}$, je tedy úměrná tloušťce. Tenká lamela se při stejném poloměru deformuje méně a nepraskne.
```
