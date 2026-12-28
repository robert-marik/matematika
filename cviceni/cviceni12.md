# Napětí a deformace

> * Vypočítáme napětí a deformaci taženého, tlačeného a ohýbaného dílce.
> * Z posunutí určíme složky tenzoru deformace a hlavní deformace.
> * Najdeme hlavní napětí a přepočítáme napětí do směru vláken.

(pr-cv12-noha-stolu)=
## Noha stolu

Stůl stojí na čtyřech nohách průřezu $40\times40\,\mathrm{mm}$ a délky $720\,\mathrm{mm}$ z buku s modulem pružnosti $E=12\,000\,\mathrm{MPa}$. Celkové zatížení včetně desky je $1600\,\mathrm N$ a rozdělí se rovnoměrně.

1. Určete napětí v jedné noze.
1. O kolik se noha zkrátí?
1. Pevnost v tlaku podél vláken je řádově $50\,\mathrm{MPa}$. Kolikrát je napětí menší? Co jiného by mohlo o únosnosti štíhlé nohy rozhodnout?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Na jednu nohu připadá $400\,\mathrm N$. Napětí je $\sigma=-\frac{400}{40\cdot 40}=-0{,}25\,\mathrm{MPa}$. Záporné znaménko značí tlak.
1. $\varepsilon=\frac{\sigma}{E}=-\frac{0{,}25}{12\,000}\approx-2{,}1\cdot 10^{-5}$ a zkrácení je $2{,}1\cdot10^{-5}\cdot 720\approx 0{,}015\,\mathrm{mm}$.
1. Napětí je asi dvěstěkrát menší než pevnost. Noha se tedy nerozdrtí. U štíhlých noh rozhoduje spíše vybočení do strany a tuhost spojů při vodorovné síle.

```

(pr-cv12-posunuti-deformace-a-otoceni)=
## Posunutí, deformace a otočení

Pro následující posunutí určete Jacobiho matici, tenzor malých deformací a zkos $\gamma_{xy}$. Rozhodněte, zda se materiál namáhá.

1. $u=0{,}003x+0{,}001y$, $v=0{,}002x-0{,}001y$
1. $u=-0{,}01y$, $v=0{,}01x$
1. $u=5$, $v=-3$
1. $u=0{,}001xy$, $v=0{,}002x^2$ v bodě $(1,2)$

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\nabla\vec u=\begin{pmatrix}0{,}003&0{,}001\\0{,}002&-0{,}001\end{pmatrix}$, $\varepsilon=\begin{pmatrix}0{,}003&0{,}0015\\0{,}0015&-0{,}001\end{pmatrix}$, $\gamma_{xy}=0{,}003$. Materiál se namáhá, prodlužuje se ve směru $x$, zkracuje se ve směru $y$ a zároveň se zkosí.
1. $\nabla\vec u=\begin{pmatrix}0&-0{,}01\\0{,}01&0\end{pmatrix}$, $\varepsilon$ je nulová matice a $\gamma_{xy}=0$. Jde o otočení o úhel $0{,}01$ radiánu, materiál se nenamáhá.
1. Všechny derivace jsou nulové, $\varepsilon$ je nulová matice. Těleso se jen posunulo.
1. Parciální derivace jsou $\frac{\partial u}{\partial x}=0{,}001y$, $\frac{\partial u}{\partial y}=0{,}001x$, $\frac{\partial v}{\partial x}=0{,}004x$, $\frac{\partial v}{\partial y}=0$. V bodě $(1,2)$ je $\nabla\vec u=\begin{pmatrix}0{,}002&0{,}001\\0{,}004&0\end{pmatrix}$, $\varepsilon=\begin{pmatrix}0{,}002&0{,}0025\\0{,}0025&0\end{pmatrix}$ a $\gamma_{xy}=0{,}005$. V jiných bodech by deformace byla jiná.

```

(pr-cv12-hlavni-napeti-v-lepenem-spoji)=
## Hlavní napětí v lepeném spoji

Simulace udává v jednom bodě spoje napětí $\sigma_x=8\,\mathrm{MPa}$, $\sigma_y=0\,\mathrm{MPa}$ a $\tau_{xy}=3\,\mathrm{MPa}$.

1. Sestavte tenzor napětí a najděte hlavní napětí.
1. Určete směry hlavních napětí a ověřte, že jsou na sebe kolmé.
1. Jaké napětí působí na řezu s normálou $\vec n=(0,1)$?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $\sigma=\begin{pmatrix}8&3\\3&0\end{pmatrix}$. Charakteristická rovnice je $(8-\lambda)(0-\lambda)-9=\lambda^2-8\lambda-9=(\lambda-9)(\lambda+1)=0$. Hlavní napětí jsou $9\,\mathrm{MPa}$ (tah) a $-1\,\mathrm{MPa}$ (tlak).
1. Pro $\lambda=9$ řešíme $-x+3y=0$, směr je $(3,1)$. Pro $\lambda=-1$ řešíme $9x+3y=0$, směr je $(-1,3)$. Skalární součin je $3\cdot(-1)+1\cdot 3=0$, směry jsou kolmé.
1. $\vec t=\sigma\vec n=\begin{pmatrix}3\\0\end{pmatrix}$. Na tomto řezu tedy působí jen smyk $3\,\mathrm{MPa}$.

```

(pr-cv12-deformace-dreva-v-osach-vlaken)=
## Deformace dřeva v osách vláken

Smrkový dílec má v osách podél vláken a napříč vlákny konstanty $E_L=10\,000\,\mathrm{MPa}$, $E_R=800\,\mathrm{MPa}$, $G_{LR}=600\,\mathrm{MPa}$, $\nu_{LR}=0{,}4$. Působí v něm napětí $\sigma_L=10\,\mathrm{MPa}$, $\sigma_R=1\,\mathrm{MPa}$, $\tau_{LR}=1{,}2\,\mathrm{MPa}$. Určete $\varepsilon_L$, $\varepsilon_R$ a $\gamma_{LR}$ a výsledky porovnejte.

```{prf:example} Řešení
:class: dropdown
:nonumber:

Dosadíme do Hookova zákona pro dřevo.
$$\begin{aligned}
\varepsilon_L&=\frac{\sigma_L}{E_L}-\frac{\nu_{LR}}{E_L}\sigma_R=\frac{10}{10\,000}-\frac{0{,}4}{10\,000}\cdot 1=0{,}00096\\
\varepsilon_R&=-\frac{\nu_{LR}}{E_L}\sigma_L+\frac{\sigma_R}{E_R}=-\frac{0{,}4}{10\,000}\cdot 10+\frac{1}{800}=0{,}00085\\
\gamma_{LR}&=\frac{\tau_{LR}}{G_{LR}}=\frac{1{,}2}{600}=0{,}002
\end{aligned}$$
Napětí napříč vlákny je desetkrát menší než podél vláken, a přesto vyvolá srovnatelnou deformaci. Příčina je malý modul $E_R$. Největší je zkos, protože dřevo je velmi poddajné ve smyku.

```

(pr-cv12-lat-se-sklonenymi-vlakny)=
## Lať se skloněnými vlákny

Lať je tažena napětím $\sigma_x$ ve směru své délky. Vlákna jsou od osy odkloněná o $30^\circ$. Pevnost podél vláken je $70\,\mathrm{MPa}$, napříč vlákny $3\,\mathrm{MPa}$ a ve smyku podél vláken $7\,\mathrm{MPa}$. Hodnoty jsou orientační.

1. Pomocí matice rotace $R=\begin{pmatrix}\cos\alpha&-\sin\alpha\\\sin\alpha&\cos\alpha\end{pmatrix}$ a vzorce $R^T\sigma R$ přepočítejte napětí do os vláken.
1. Určete složky pro $\sigma_x=10\,\mathrm{MPa}$.
1. Při jakém napětí $\sigma_x$ se lať poruší a jakým způsobem? Každou složku porovnejte s příslušnou pevností samostatně.

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Označme $c=\cos\alpha$, $s=\sin\alpha$. Pak
   $$R^T\begin{pmatrix}\sigma_x&0\\0&0\end{pmatrix}R=\sigma_x\begin{pmatrix}c^2&-cs\\-cs&s^2\end{pmatrix}.$$
1. Pro $30^\circ$ je $c^2=0{,}75$, $s^2=0{,}25$, $cs\approx0{,}433$. Tedy $\sigma_L=7{,}5\,\mathrm{MPa}$, $\sigma_R=2{,}5\,\mathrm{MPa}$ a $\tau_{LR}\approx-4{,}3\,\mathrm{MPa}$. Znaménko smyku souvisí jen se směrem, pro pevnost je důležitá velikost.
1. Podél vláken by se pevnost vyčerpala při $\sigma_x=\frac{70}{0{,}75}\approx93\,\mathrm{MPa}$, smyk při $\frac{7}{0{,}433}\approx16\,\mathrm{MPa}$ a tah napříč vlákny při $\frac{3}{0{,}25}=12\,\mathrm{MPa}$. Nejmenší hodnota rozhoduje. Lať se poruší přibližně při $12\,\mathrm{MPa}$ roztržením napříč vlákny. S vlákny podél osy by vydržela $70\,\mathrm{MPa}$. Skutečné kritérium porušení navíc zohledňuje, že složky působí současně, a skutečná mez by tak byla ještě o něco nižší.

```

(pr-cv12-dlouha-police-pevnost-nebo-tuhost)=
## Dlouhá police: pevnost, nebo tuhost?

Police má šířku $250\,\mathrm{mm}$, tloušťku $18\,\mathrm{mm}$, modul pružnosti $2500\,\mathrm{MPa}$ a zatížení $0{,}3\,\mathrm N/\mathrm{mm}$. Rozpětí je tentokrát $1200\,\mathrm{mm}$.

1. Určete největší ohybový moment a napětí.
1. Určete průhyb ze vzorce $w=\frac{5qL^4}{384EI}$.
1. Jaká je nejmenší tloušťka, chceme-li napětí nejvýše $5\,\mathrm{MPa}$? A jaká, chceme-li průhyb nejvýše $\frac{L}{200}$?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. $M=\frac{qL^2}8=\frac{0{,}3\cdot 1200^2}8=54\,000\,\mathrm{N\,mm}$, $I=\frac{250\cdot 18^3}{12}=121\,500\,\mathrm{mm}^4$ a $\sigma_{\max}=\frac{54\,000}{121\,500}\cdot 9=4\,\mathrm{MPa}$.
1. $w=\frac{5\cdot0{,}3\cdot1200^4}{384\cdot2500\cdot121\,500}\approx 26{,}7\,\mathrm{mm}$. Proti rozpětí $800\,\mathrm{mm}$ je to $1{,}5^4\approx5$krát víc.
1. Z podmínky $\frac{6M}{bh^2}\leq 5$ je $h^2\geq\frac{6\cdot54\,000}{250\cdot5}=259{,}2$, tedy $h\geq16{,}1\,\mathrm{mm}$. Pro průhyb $6\,\mathrm{mm}$ je $\frac{5qL^4}{32Ebh^3}\leq 6$, odkud $h^3\geq\frac{5\cdot0{,}3\cdot1200^4}{32\cdot2500\cdot250\cdot6}=25\,920$, tedy $h\geq29{,}6\,\mathrm{mm}$. O tloušťce rozhoduje tuhost.

```

(pr-cv12-operadlo-zidle)=
## Opěradlo židle

Opěradlo drží dvě zadní nohy. Člověk se opře silou $300\,\mathrm N$ ve výšce $400\,\mathrm{mm}$ nad sedákem. Každá noha má v místě sedáku průřez $25\times40\,\mathrm{mm}$, delší rozměr je ve směru síly.

1. Jaký ohybový moment působí v místě sedáku na jednu nohu?
1. Určete největší napětí.
1. Jak se napětí změní, vydlabeme-li do nohy uprostřed výšky průřezu dlab široký $10\,\mathrm{mm}$ přes celou šířku nohy?

```{prf:example} Řešení
:class: dropdown
:nonumber:

1. Na jednu nohu připadá $150\,\mathrm N$ na rameni $400\,\mathrm{mm}$, tedy $M=150\cdot400=60\,000\,\mathrm{N\,mm}$.
1. $\sigma_{\max}=\frac{6M}{bh^2}=\frac{360\,000}{25\cdot1600}=9\,\mathrm{MPa}$.
1. Kvadratický moment se zmenší o moment odebraného obdélníku, který má střed ve stejné ose. $I=\frac{25(40^3-10^3)}{12}=131\,250\,\mathrm{mm}^4$ místo $133\,333\,\mathrm{mm}^4$. Napětí je $\frac{60\,000}{131\,250}\cdot20\approx9{,}1\,\mathrm{MPa}$, vzroste jen asi o $1{,}6\,\%$. Materiál uprostřed průřezu ohyb téměř nepřenáší. Ostré rohy dlabu ale napětí místně zvyšují a to tento výpočet nezachytí.

```
