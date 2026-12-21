# Symetrie matice poddajnosti: poloviční, nebo dvojnásobné smyky?

Poznámka k větě „matice $S$ je určitě symetrická“ v `inverzni_matice/index.md` (volitelný obsah o Hookově zákoně).

**Závěr.** Pro ortotropní materiál v osách souměrnosti je $S$ symetrická při obou volbách. Pro obecný anizotropní materiál je symetrická jen tehdy, když ve sloupci deformací vystupují zkosy $\gamma_{ij}=2\varepsilon_{ij}$.

## Odkud se symetrie bere

Hustota energie pružné deformace je

$$W=\frac12\sum_{i,j}\sigma_{ij}\varepsilon_{ij}=\frac12\left(\sigma_{11}\varepsilon_{11}+\sigma_{22}\varepsilon_{22}+\sigma_{33}\varepsilon_{33}+\sigma_{23}\,2\varepsilon_{23}+\sigma_{13}\,2\varepsilon_{13}+\sigma_{12}\,2\varepsilon_{12}\right).$$

Dvojky vzniknou tím, že se každá smyková složka v součtu vyskytuje dvakrát ($\sigma_{23}\varepsilon_{23}+\sigma_{32}\varepsilon_{32}$). Označme

$$\vec\sigma=(\sigma_{11},\sigma_{22},\sigma_{33},\sigma_{23},\sigma_{13},\sigma_{12})^T,\qquad \vec e=(\varepsilon_{11},\varepsilon_{22},\varepsilon_{33},2\varepsilon_{23},2\varepsilon_{13},2\varepsilon_{12})^T.$$

Pak $W=\frac12\vec\sigma^T\vec e$. Pro $\vec e=S\vec\sigma$ je $W=\frac12\vec\sigma^TS\vec\sigma$ a deformace jsou derivacemi energie podle napětí, $e_i=\frac{\partial W}{\partial\sigma_i}$. Proto

$$S_{ij}=\frac{\partial e_i}{\partial\sigma_j}=\frac{\partial^2W}{\partial\sigma_i\partial\sigma_j}=S_{ji}.$$

## Co se stane s polovičními smyky

Sloupec s polovičními smyky je $\vec\varepsilon=K\vec e$, kde $K=\mathrm{diag}\left(1,1,1,\frac12,\frac12,\frac12\right)$. Tedy

$$\vec\varepsilon=\tilde S\vec\sigma,\qquad \tilde S=KS.$$

Čtvrtý až šestý **řádek** se vydělí dvěma, sloupce zůstanou. Například

$$\tilde S_{41}=\frac12S_{41}=\frac12S_{14}=\frac12\tilde S_{14}.$$

Matice $\tilde S$ je proto symetrická právě tehdy, když $S_{ij}=0$ pro všechna $i\in\{4,5,6\}$ a $j\in\{1,2,3\}$.

* **Ortotropní materiál v osách souměrnosti:** tyto prvky jsou nulové a smykový blok je diagonální. Symetrie platí pro poloviční i dvojnásobné smyky, mění se jen hodnoty $S_{44}$, $S_{55}$, $S_{66}$.
* **Obecný materiál, nebo ortotropní materiál v pootočených osách:** tyto prvky obecně nulové nejsou a s polovičními smyky se symetrie ztratí.

## Příklad z přednášky Mechanika kontinua

Pro dřevo se sklonem vláken $30^\circ$ vychází v `mechanika/index.md` se zkosem $\gamma_{xy}$ symetrická matice tuhosti (v GPa)

$$\begin{pmatrix}\sigma_x\\\sigma_y\\\tau_{xy}\end{pmatrix}=\begin{pmatrix}6{,}32&1{,}80&2{,}87\\1{,}80&1{,}66&1{,}16\\2{,}87&1{,}16&2{,}08\end{pmatrix}\begin{pmatrix}\varepsilon_x\\\varepsilon_y\\\gamma_{xy}\end{pmatrix}.$$

Po dosazení $\gamma_{xy}=2\varepsilon_{xy}$ se zdvojnásobí třetí sloupec a matice symetrická není:

$$\begin{pmatrix}\sigma_x\\\sigma_y\\\tau_{xy}\end{pmatrix}=\begin{pmatrix}6{,}32&1{,}80&5{,}74\\1{,}80&1{,}66&2{,}32\\2{,}87&1{,}16&4{,}16\end{pmatrix}\begin{pmatrix}\varepsilon_x\\\varepsilon_y\\\varepsilon_{xy}\end{pmatrix}.$$

V osách vláken jsou prvky spojující smyk s normálovými složkami nulové, a proto tam na volbě nezáleží.

## Případná úprava textu

Ve vztahu $\vec\varepsilon=S\vec\sigma$ a v inverzním vztahu v `inverzni_matice/index.md` stačí psát $2\varepsilon_{23}$, $2\varepsilon_{13}$, $2\varepsilon_{12}$. Tvrzení o symetrii a 21 konstantách pak platí i pro obecný materiál. Tenzorový zápis $\varepsilon_{ij}=\sum_{k,l} s_{ijkl}\sigma_{kl}$ má symetrii $s_{ijkl}=s_{klij}$ vždy, rozdíl vzniká až při přepisu do matice $6\times6$.
