# Integrál přes průřez

> * Vypočítáme kvadratický moment obdélníka, trubky a složených průřezů.
> * Porovnáme, jak různé rozložení stejného množství materiálu ovlivní průhyb.
> * Zkusíme dvojný integrál přes oblast, která není obdélník.

(pr-cv06-kvadraticky-moment-obdelnika)=
## Kvadratický moment obdélníka

Vypočtěte integrál
$$
\begin{aligned}
 \iint_\Omega y^2\,\mathrm dx \mathrm dy,\\
\end{aligned}
$$
přes obdélník se stranami podél os, se středem v počátku a délkou stran $a$ a $b$, tj. přes množinu $\Omega$ danou nerovnostmi
$$
\begin{aligned}
  -\frac a2\leq &x\leq \frac a2,\\
  -\frac b2\leq &y \leq \frac b2.
\end{aligned}
$$

```{prf:example} Řešení
:class: dropdown
:nonumber:

$$
\begin{aligned}
  \iint_\Omega y^2\,\mathrm dx \mathrm dy
  = \int_{-\frac a2}^{\frac a2} \,\mathrm dx \times \int_{-\frac b2}^{\frac b2}y^2\,\mathrm dy=a\times \left[\frac 13 y^3\right]_{-\frac b2}^{\frac b2}=a\times \left(\frac 13 \times \frac {b^3}{8} + \frac 13 \times \frac {b^3}{8}\right)=   \frac 1{12}ab^3
\end{aligned}
$$

```

(pr-cv06-deska-nalezato-a-nastojato)=
## Kvadratický moment desky naležato a nastojato

Deska má průřez $300\times 20\,\mathrm{mm}$.

1. Vypočtěte kvadratický moment, leží-li deska naplocho, a potom, stojí-li na hraně.
1. Kolikrát se v každé z poloh změní tuhost, zvětšíme-li tloušťku desky z $20$ na $22\,\mathrm{mm}$?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Naplocho $I=\frac{300\cdot 20^3}{12}=200\,000\,\mathrm{mm}^4$, na hraně $I=\frac{20\cdot 300^3}{12}=45\cdot 10^6\,\mathrm{mm}^4$. Poměr je $\left(\frac{300}{20}\right)^2=225$.
1. Naplocho závisí tuhost na třetí mocnině tloušťky, vzroste tedy $1{,}1^3\approx 1{,}33$krát. Na hraně je tloušťka šířkou průřezu a tuhost vzroste jen $1{,}1$krát.

```

(pr-cv06-u-prurez)=
## U-průřez

Zásuvkové čelo je vyztuženo profilem, jehož průřez tvoří vodorovný pás $80\times 10\,\mathrm{mm}$ a na jeho krajích dvě svislá žebra, každé široké $10\,\mathrm{mm}$ a vysoké $40\,\mathrm{mm}$. Žebra stojí na pásu a celková výška profilu je $50\,\mathrm{mm}$. Najděte těžiště a kvadratický moment vzhledem k vodorovné ose procházející těžištěm. Porovnejte výsledek se samotným pásem.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Výšku měříme od spodní hrany pásu.

|Část|Obsah (mm²)|Výška těžiště (mm)|
|:---|---:|---:|
|pás|800|5|
|obě žebra|800|30|

$$y_0=\frac{800\cdot 5+800\cdot 30}{1600}=17{,}5\,\mathrm{mm}$$
Obě skupiny jsou od osy vzdálené $12{,}5\,\mathrm{mm}$. Žebra mají stejnou výšku, můžeme je proto počítat jako jeden obdélník šířky $20\,\mathrm{mm}$.
$$\begin{aligned}
I&=\frac{80\cdot 10^3}{12}+800\cdot 12{,}5^2+\frac{20\cdot 40^3}{12}+800\cdot 12{,}5^2\\
&\approx 6\,667+125\,000+106\,667+125\,000\approx 363\,000\,\mathrm{mm}^4
\end{aligned}$$
Samotný pás má $6\,667\,\mathrm{mm}^4$. Dvojnásobek materiálu tedy zvýšil tuhost asi $55$krát.

```

(pr-cv06-kam-s-listou-pod-polici)=
## Kam s lištou pod policí

Police má průřez $250\times 18\,\mathrm{mm}$, kvadratický moment $121\,500\,\mathrm{mm}^4$ a průhyb $5{,}3\,\mathrm{mm}$. Máme k dispozici lišty $18\times 40\,\mathrm{mm}$ ze stejného materiálu. Porovnejte dvě varianty.

1. Jednu lištu přilepíme naplocho, takže je široká $40\,\mathrm{mm}$ a vysoká $18\,\mathrm{mm}$.
1. Dvě lišty přilepíme na výšku, každou k jedné podélné hraně.

Jedna lišta na výšku zmenší průhyb na $0{,}87\,\mathrm{mm}$. Vyplatí se druhá?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Výšku měříme od spodní hrany lišty. Lišta má těžiště ve výšce $9\,\mathrm{mm}$, deska ve výšce $27\,\mathrm{mm}$.
$$y_0=\frac{720\cdot 9+4500\cdot 27}{5220}\approx 24{,}5\,\mathrm{mm}$$
$$I=\frac{40\cdot 18^3}{12}+720\cdot 15{,}52^2+121\,500+4500\cdot 2{,}48^2\approx 342\,000\,\mathrm{mm}^4$$
Tuhost vzrostla $2{,}8$krát a průhyb klesl na $1{,}9\,\mathrm{mm}$. Stejná lišta postavená na výšku zvýší tuhost $6{,}1$krát.
1. Dvě lišty počítáme jako jeden obdélník $36\times 40\,\mathrm{mm}$ s obsahem $1440\,\mathrm{mm}^2$.
$$y_0=\frac{1440\cdot 20+4500\cdot 49}{5940}\approx 41{,}97\,\mathrm{mm}$$
$$I=\frac{36\cdot 40^3}{12}+1440\cdot 21{,}97^2+121\,500+4500\cdot 7{,}03^2\approx 1{,}23\cdot 10^6\,\mathrm{mm}^4$$
Tuhost vzrostla $10{,}1$krát a průhyb je $0{,}52\,\mathrm{mm}$. Druhá lišta tedy průhyb zmenší z $0{,}87$ jen na $0{,}52\,\mathrm{mm}$. První lišta přinesla mnohem více.

```

(pr-cv06-kruh-a-trubka)=
## Kruh a trubka

Kvadratický moment kruhu o poloměru $R$ vzhledem k ose procházející středem odvodíme z mezikruží.

1. Integrál $\iint r^2\,\mathrm dS$, kde $r$ je vzdálenost od středu, vypočtěte rozdělením kruhu na mezikruží s poloměrem $r$ a šířkou $\Delta r$.
1. Využijte vztah $r^2=x^2+y^2$ a symetrii kruhu a určete $I=\iint y^2\,\mathrm dS$.
1. Porovnejte tuhost trubky s vnějším průměrem $40\,\mathrm{mm}$ a stěnou $2\,\mathrm{mm}$ s plnou tyčí stejné hmotnosti.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Mezikruží má obvod $2\pi r$ a obsah přibližně $2\pi r\,\Delta r$. Příspěvky sečteme.
$$\iint r^2\,\mathrm dS=\int_0^Rr^2\cdot 2\pi r\,\mathrm dr=2\pi\left[\frac{r^4}4\right]_0^R=\frac{\pi R^4}{2}$$
1. Integrál se rozdělí na $\iint x^2\,\mathrm dS+\iint y^2\,\mathrm dS$ a oba sčítance jsou kvůli symetrii stejné. Proto
$$I=\frac{\pi R^4}4.$$
1. Trubka je velký kruh bez malého, $I=\frac\pi 4\bigl(20^4-18^4\bigr)\approx 43\,200\,\mathrm{mm}^4$. Její průřez má obsah $\pi(20^2-18^2)=76\pi\approx 239\,\mathrm{mm}^2$. Plná tyč se stejným obsahem má $R^2=76\,\mathrm{mm}^2$, tedy poloměr $8{,}7\,\mathrm{mm}$ a $I=\frac{\pi\cdot 76^2}4\approx 4\,500\,\mathrm{mm}^4$. Trubka je asi $9{,}5$krát tužší.

```

(pr-cv06-teziste-trojuhelniku)=
## Těžiště trojúhelníku

Vypočtěte integrál
$$  \iint_\Omega x\,\mathrm dx \mathrm dy
$$
přes trojúhelník $\Omega$ s vrcholy v bodech $(0,0)$, $(1,0)$ a $(0,1)$ a poté vydělením obsahem trojúhelníka najděte $x$-ovou polohu těžiště.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Rovnice přímky, ve které leží přepona trojúhelníka, je
$$y=1-x$$ a trojúhelník tedy je možno zapsat soustavou nerovností

$$
\begin{aligned}
  0\leq &x\leq 1,\\
  0\leq &y \leq 1-x.
\end{aligned}
$$

Použitím těchto nerovností můžeme dvojný integrál transformovat na dvojnásobný a vypočítat.
$$
\begin{aligned}
  \iint_\Omega x\,\mathrm dx\mathrm dy
  &=\int_0^1 \int_0^{1-x} x\,\mathrm dy\mathrm dx
  =\int_0^1 \left[xy\right]_0^{1-x}\,\mathrm dx
  =\int_0^1 x(1-x)\,\mathrm dx
  \\&=\int_0^1 x-x^2\,\mathrm dx
  =\left[\frac 12 x^2 - \frac 13 x^3\right]_0^1
  \\&=\frac 12 -\frac 13 =\frac 1{6}
\end{aligned}
$$

$$x_T=\frac{\frac 16}{\frac 12}=\frac 13$$

```

(pr-cv06-velikost-a-pusobiste-sily-na-hraz-prehrady)=
````{prf:algorithm} Velikost a působiště tlakové síly na hráz přehrady
:class: dropdown

Svislá obdélníková hráz má šířku $b$ a sahá od hladiny do hloubky $H$. V hloubce $y$ je tlak $\rho gy$, kde $\rho$ je hustota vody a $g$ tíhové zrychlení.

1. Vypočtěte celkovou tlakovou sílu na hráz.
1. Najděte hloubku $y_c$, ve které by musela působit jediná síla stejné velikosti, aby měla vzhledem k hladině stejný moment.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Na kousek hráze o obsahu $\Delta S$ působí síla $\rho gy\,\Delta S$. Sečtením dostaneme
$$F=\iint\rho gy\,\mathrm dx\,\mathrm dy=\rho g\int_0^b\mathrm dx\int_0^Hy\,\mathrm dy=\frac 12\rho gbH^2.$$
Stejný výsledek dá tlak v těžišti $\rho g\frac H2$ vynásobený obsahem $bH$.
1. Moment síly $\rho gy\,\Delta S$ vzhledem k hladině je $\rho gy^2\,\Delta S$. Součet momentů je
$$\iint\rho gy^2\,\mathrm dx\,\mathrm dy=\rho gb\frac{H^3}3$$
a musí být roven $Fy_c$. Odsud
$$y_c=\frac{\rho gb\frac{H^3}3}{\frac 12\rho gbH^2}=\frac 23H.$$
Síla působí ve dvou třetinách hloubky, tedy níže než v těžišti hráze, protože tlak směrem dolů roste.

```

````

(pr-cv06-zamena-poradi-integrace)=
## Záměna pořadí integrace

Oblast $\Omega$ je dána nerovnostmi $0\leq x\leq 2$, $0\leq y\leq x^2$. Vypočtěte $\iint_\Omega xy\,\mathrm dx\,\mathrm dy$ dvěma způsoby, jednou s vnitřním integrálem podle $y$, podruhé podle $x$.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Vnitřní integrál podle $y$:
$$\int_0^2\left[\int_0^{x^2}xy\,\mathrm dy\right]\mathrm dx=\int_0^2x\cdot\frac{x^4}2\,\mathrm dx=\left[\frac{x^6}{12}\right]_0^2=\frac{16}3$$
Pro opačné pořadí musíme oblast popsat jinak. Hodnoty $y$ jsou od $0$ do $4$ a pro dané $y$ probíhá $x$ od $\sqrt y$ do $2$.
$$\int_0^4\left[\int_{\sqrt y}^2xy\,\mathrm dx\right]\mathrm dy=\int_0^4y\cdot\frac{4-y}2\,\mathrm dy=\left[y^2-\frac{y^3}6\right]_0^4=16-\frac{32}3=\frac{16}3$$
Výsledky jsou stejné. Meze se ale nedají jen prohodit, musíme je znovu vyjádřit z popisu oblasti.

```
