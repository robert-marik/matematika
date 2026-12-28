# Soustavy rovnic, opakování semestru

> * Zapíšeme soustavu rovnic maticí a vyřešíme ji přímo i Jacobiho metodou.
> * Sestavíme malou úlohu metody konečných prvků.
> * Zopakujeme semestr na úlohách z jednotlivých témat.

(pr-cv13-soustava-rovnic-jako-nasobeni-matic)=
## Soustava rovnic jako násobení matic

Zapište soustavu rovnic pomocí maticového násobení
$$
  \begin{aligned}
2x_1-3x_2+2x_3&{}=12\\
2x_1+\phantom{1}x_2+\phantom{1}x_3&{}=21\\
-x_1+3x_2+\phantom{1}x_3&{}=0\\
\end{aligned}
$$

```{prf:example} Řešení
:class: dropdown
:nonumber:

$$
  \begin{pmatrix}
  2 & -3 & 2 \\ 2 & 1 & 1 \\ -1 & 3& 1
\end{pmatrix}
\begin{pmatrix}
  x_1\\x_2\\x_3
\end{pmatrix} = \begin{pmatrix}
  12\\21\\0
\end{pmatrix}
$$
```

(pr-cv13-soustava-dvou-rovnic)=
## Soustava dvou rovnic

Soustavy dvou rovnic o dvou neznámých můžeme řešit dosazovací nebo sčítací metodou. Dosazovací metoda je jednodušší, ale sčítací metodu je snadné rozšířit na libovolný počet rovnic a libovolný počet neznámých. Zopakujeme si (ze střední školy) obě metody.

Truhlárna vyrábí stolek a lavici. Na stolek potřebuje $2$ hodiny práce a $3$ metry čtvereční desky, na lavici $1$ hodinu a $4$ metry čtvereční. Za týden odpracovala $40$ hodin a spotřebovala $85$ metrů čtverečních. Kolik kterých výrobků vyrobila?

```{prf:example} Řešení
:class: dropdown
:nonumber:

Počet stolků označíme $x$, počet lavic $y$. Platí
$$2x+y=40,\qquad 3x+4y=85.$$
**Dosazovací metoda.** Z první rovnice je $y=40-2x$. Po dosazení $3x+160-8x=85$, tedy $5x=75$, $x=15$ a $y=10$.

**Sčítací metoda.** První rovnici vynásobíme číslem $-4$ a přičteme k druhé. Dostaneme $-5x=-75$, tedy opět $x=15$ a z první rovnice $y=10$.

Truhlárna vyrobila $15$ stolků a $10$ lavic. Zkouška: $30+10=40$ a $45+40=85$.
```

(pr-cv13-soustava-s-jedinym-resenim)=
## Soustava lineárních rovnic s jediným řešením

Vyřešte soustavu rovnic.

$$
  \begin{pmatrix}
1 &2 &2 \\
2 &2 &-1\\
2 &3 &1 \\
\end{pmatrix}
\begin{pmatrix}
  x_1\\x_2\\x_3
\end{pmatrix} =  \begin{pmatrix}
  3\\1\\-1
\end{pmatrix}
$$

Soustava rovnic je asi nejdůležitější aplikace lineární algebry, ale v dnešním světě není důvod ji řešit ručně. Je však užitečné si alespoň základní manipulace vyzkoušet na jednoduchém příkladě. Tento moc času nezabere.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Rozepíšeme soustavu do rovnic
$$\begin{aligned}
x_1+2x_2+2x_3&=3\\
2x_1+2x_2-x_3&=1\\
2x_1+3x_2+x_3&=-1
\end{aligned}$$
a z druhé i třetí rovnice vyloučíme $x_1$ odečtením dvojnásobku první rovnice,
$$\begin{aligned}
-2x_2-5x_3&=-5\\
-x_2-3x_3&=-7.
\end{aligned}$$
Z druhé rovnice je $x_2=7-3x_3$. Dosazení do první dává $-14+6x_3-5x_3=-5$, tedy $x_3=9$. Zpětně $x_2=7-27=-20$ a $x_1=3-2\cdot(-20)-2\cdot 9=25$.

Zkouška v poslední rovnici: $2\cdot25+3\cdot(-20)+9=-1$.
```

(pr-cv13-teplota-v-tyci-jacobiho-metodou)=
## Teplota v tyči Jacobiho metodou

Konce tyče mají teplotu $20\,^\circ\mathrm C$ a $80\,^\circ\mathrm C$. Uvnitř sledujeme tři stejně vzdálené body. V ustáleném stavu je teplota každého bodu průměrem teplot obou sousedů.

1. Sestavte soustavu rovnic a zapište ji maticí.
1. Proveďte dva kroky Jacobiho metody z nulového odhadu.
1. Uhodněte přesné řešení z toho, co víte o ustáleném vedení tepla, a ověřte ho.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Platí $x_1=\frac{20+x_2}2$, $x_2=\frac{x_1+x_3}2$, $x_3=\frac{x_2+80}2$. Po úpravě
   $$\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}=\begin{pmatrix}20\\0\\80\end{pmatrix}.$$
1. První krok dá $x_1=10$, $x_2=0$, $x_3=40$. Druhý krok dá $x_1=10$, $x_2=\frac{10+40}2=25$, $x_3=40$.
1. V homogenní tyči je teplota lineární funkcí polohy, a proto $35$, $50$, $65\,^\circ\mathrm C$. Kontrola: $\frac{20+50}2=35$, $\frac{35+65}2=50$, $\frac{50+80}2=65$.

```

(pr-cv13-osazeny-cep-ze-dvou-prvku)=
## Osazený čep ze dvou prvků

Čep délky $400\,\mathrm{mm}$ má v levé polovině průřez $400\,\mathrm{mm}^2$, v pravé $200\,\mathrm{mm}^2$. Modul pružnosti je $12\,000\,\mathrm{MPa}$. Levý konec je upevněný, pravý táhneme silou $1000\,\mathrm N$. Každou polovinu považujte za jeden prvek.

1. Určete tuhosti prvků $k=\frac{EA}{h}$.
1. Sestavte matici tuhosti pro všechny tři uzly a zaveďte upevnění.
1. Vypočtěte posunutí uzlů a napětí v obou prvcích.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $k_1=\frac{12\,000\cdot400}{200}=24\,000\,\mathrm N/\mathrm{mm}$, $k_2=\frac{12\,000\cdot200}{200}=12\,000\,\mathrm N/\mathrm{mm}$.
1. V prostředním uzlu se tuhosti sečtou,
   $$K=\begin{pmatrix}24\,000&-24\,000&0\\-24\,000&36\,000&-12\,000\\0&-12\,000&12\,000\end{pmatrix}.$$
   Protože $u_0=0$, vynecháme první řádek a sloupec a zbude
   $$\begin{pmatrix}36\,000&-12\,000\\-12\,000&12\,000\end{pmatrix}\begin{pmatrix}u_1\\u_2\end{pmatrix}=\begin{pmatrix}0\\1000\end{pmatrix}.$$
1. Sečtením rovnic $24\,000u_1=1000$, tedy $u_1\approx0{,}042\,\mathrm{mm}$. Z první rovnice $u_2=3u_1=0{,}125\,\mathrm{mm}$. Napětí je $\sigma=E\varepsilon$, v levém prvku $12\,000\cdot\frac{0{,}0417}{200}=2{,}5\,\mathrm{MPa}$, v pravém $12\,000\cdot\frac{0{,}125-0{,}0417}{200}=5\,\mathrm{MPa}$. Kontrola: $\frac{1000}{400}=2{,}5$ a $\frac{1000}{200}=5$.

```

(pr-cv13-posouzeni-simulace)=
## Posouzení simulace

Kolegyně počítala průhyb lavice na třech sítích a dostala $3{,}1\,\mathrm{mm}$, $4{,}4\,\mathrm{mm}$ a $4{,}6\,\mathrm{mm}$. Ruční odhad pro prostě podepřený nosník je $4{,}7\,\mathrm{mm}$, pro nosník na obou koncích vetknutý $0{,}9\,\mathrm{mm}$.

1. Je poslední síť dost jemná?
1. Které podepření je v simulaci zadáno?
1. Jak byste ověřili zatížení?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Změna mezi druhou a třetí sítí je asi $5\,\%$, mezi první a druhou byla $42\,\%$. Výsledek se ustaluje. Pro běžný návrh stačí, pro jistotu lze provést ještě jedno zjemnění.
1. Odpovídá prostě podepřenému nosníku.
1. Součet svislých sil v podporách musí být roven celkovému zatížení.

```

(pr-cv13-opakovani-spolecne-ulohy)=
## Opakování: společné úlohy

Tyto úlohy jsou pro průmyslový design i výrobu nábytku. Skutečné otázky z písemek najdete na konci jednotlivých přednášek.

1. Lepený spoj chladne podle funkce $T=20+60e^{-0{,}1t}$, kde $T$ je ve stupních Celsia a $t$ v minutách. Vypočtěte $T'(10)$, uveďte jednotku a slovní význam.
1. Průhyb police je úměrný čtvrté mocnině rozpětí. Odhadněte pomocí derivace, o kolik procent vzroste, zvětší-li se rozpětí o $3\,\%$.
1. Deska tloušťky $30\,\mathrm{mm}$ s vodivostí $0{,}15\,\mathrm W/(\mathrm m\,\mathrm K)$ je polepená vrstvou plsti tloušťky $10\,\mathrm{mm}$ s vodivostí $0{,}05\,\mathrm W/(\mathrm m\,\mathrm K)$. Rozdíl povrchových teplot je $12\,^\circ\mathrm C$. Určete ustálený tok tepla a pokles teploty na každé vrstvě.
1. Jaké předpoklady jsou skryté v rovnici $\frac{\partial c}{\partial t}=D\frac{\partial^2c}{\partial x^2}$?
1. Ověřte, že vektor $(1,1)$ je vlastním vektorem matice $\begin{pmatrix}3&1\\1&3\end{pmatrix}$, a určete vlastní číslo. Co to znamená, popisuje-li matice napětí?
1. Po zjemnění sítě se průhyb v simulaci změnil z $2{,}0$ na $2{,}6\,\mathrm{mm}$. Co uděláte dál?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $T'(t)=-6e^{-0{,}1t}$, $T'(10)=-6e^{-1}\approx-2{,}2\,^\circ\mathrm C/\mathrm{min}$. Po deseti minutách spoj chladne rychlostí asi $2{,}2$ stupně za minutu.
1. Přibližně o $4\cdot3\,\%=12\,\%$.
1. Odpory jsou $\frac{0{,}03}{0{,}15}=0{,}2$ a $\frac{0{,}01}{0{,}05}=0{,}2$, celkem $0{,}4\,\mathrm m^2\mathrm K/\mathrm W$. Tok je $\frac{12}{0{,}4}=30\,\mathrm W/\mathrm m^2$. Na každé vrstvě klesne teplota o $6\,^\circ\mathrm C$.
1. Jednorozměrný děj bez zdrojů v homogenním materiálu, ve kterém difuzní koeficient nezávisí na koncentraci. Rovnice je nestacionární.
1. $\begin{pmatrix}3&1\\1&3\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}4\\4\end{pmatrix}=4\begin{pmatrix}1\\1\end{pmatrix}$, vlastní číslo je $4$. Ve směru $(1,1)$ působí hlavní napětí $4$ a na řezu kolmém k tomuto směru není smyk.
1. Změna je $30\,\%$, síť je příliš hrubá. Budu ji dál zjemňovat, dokud se výsledek neustálí, a porovnám ho s ručním odhadem.

```

(pr-cv13-opakovani-ulohy-pro-vyrobu-nabytku)=
## Opakování: úlohy pro výrobu nábytku

1. Otevřený box se čtvercovým dnem má mít objem $108\,\mathrm{dm}^3$. Najděte rozměry, při kterých je spotřeba desky na dno a čtyři stěny nejmenší. Tloušťku desky zanedbejte.
1. Vlhkost dílce tloušťky $20\,\mathrm{mm}$ je v hloubce $x$ dána funkcí $w(x)=14-0{,}06(x-10)^2$ v procentech. Vypočtěte střední hodnotu vlhkosti.
1. Vlhkost dílce $m$ (v procentech) klesá rychlostí $0{,}2(m-10)$ procentních bodů za den a na začátku je $30\,\%$. Sestavte diferenciální rovnici, vyřešte ji a určete, kdy vlhkost klesne na $12\,\%$.
1. Uzavřený profil má vnější rozměry $40\times60\,\mathrm{mm}$ a dutinu $30\times50\,\mathrm{mm}$ se společným středem. Určete kvadratický moment pro ohyb, při kterém je výška průřezu $60\,\mathrm{mm}$, a porovnejte ho s plným průřezem.
1. Teplota v desce je $T=x^2-3y^2$, vodivost je $\lambda=2$ (bez jednotek). Určete tok tepla a jeho divergenci. Deska nemá zdroje. Ohřívá se, nebo chladne?
1. Najděte hlavní napětí a hlavní směry pro tenzor napětí $\begin{pmatrix}4&2\\2&1\end{pmatrix}\,\mathrm{MPa}$.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Strana dna je $a$, výška $h=\frac{108}{a^2}$. Spotřeba je $S(a)=a^2+4ah=a^2+\frac{432}a$. Z rovnice $S'(a)=2a-\frac{432}{a^2}=0$ plyne $a^3=216$, $a=6\,\mathrm{dm}$ a $h=3\,\mathrm{dm}$. Pro menší $a$ je derivace záporná, pro větší kladná, jde tedy o minimum. Spotřeba je $108\,\mathrm{dm}^2$.
1. $\frac1{20}\int_0^{20}\left(14-0{,}06(x-10)^2\right)\mathrm dx=14-\frac{0{,}06}{20}\left[\frac{(x-10)^3}3\right]_0^{20}=14-\frac{0{,}06}{20}\cdot\frac{2000}3=12\,\%$.
1. $\frac{\mathrm dm}{\mathrm dt}=-0{,}2(m-10)$, $m(0)=30$. Separací $\int\frac{\mathrm dm}{m-10}=-0{,}2\int\mathrm dt$, odkud $m=10+20e^{-0{,}2t}$. Podmínka $12=10+20e^{-0{,}2t}$ dává $t=\frac{\ln 10}{0{,}2}\approx11{,}5$ dne.
1. $I=\frac{40\cdot60^3-30\cdot50^3}{12}=\frac{8\,640\,000-3\,750\,000}{12}=407\,500\,\mathrm{mm}^4$. Plný průřez má $720\,000\,\mathrm{mm}^4$. Profil má $57\,\%$ tuhosti plného průřezu, ale jen $37{,}5\,\%$ jeho materiálu.
1. $\nabla T=\begin{pmatrix}2x\\-6y\end{pmatrix}$, $\vec q=-2\nabla T=\begin{pmatrix}-4x\\12y\end{pmatrix}$, $\nabla\cdot\vec q=-4+12=8$. Divergence je kladná, z každého místa více tepla odtéká, než přitéká, a deska chladne.
1. $(4-\lambda)(1-\lambda)-4=\lambda^2-5\lambda=0$, hlavní napětí jsou $5\,\mathrm{MPa}$ a $0$. Pro $\lambda=5$ je směr $(2,1)$, pro $\lambda=0$ směr $(-1,2)$. Materiál je tedy ve skutečnosti namáhán jen tahem v jediném směru.

```
