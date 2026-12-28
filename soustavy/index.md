# Od modelu k simulaci

```{admonition} O čem je tato přednáška
**Otázka z praxe.** Program metody konečných prvků vykreslil průhyb police $1{,}8\,\mathrm{mm}$. Ruční výpočet dává $5{,}3\,\mathrm{mm}$. Komu věřit a proč se liší?

Po této přednášce budete umět

* zapsat soustavu rovnic maticí a řešit ji postupným zpřesňováním,
* vysvětlit, jak se z rovnice pro materiál stane soustava rovnic pro uzly,
* vyjmenovat vstupy, které simulace potřebuje,
* poznat příliš hrubou síť a chybné podepření,
* zkontrolovat výsledek simulace ručním odhadem.
```

## Proč simulace

https://youtu.be/yAozKR9QBls

Pro popis přírodních dějů je ideální jazyk derivací, protože umožňuje pracovat s okamžitými rychlostmi změn fyzikálních veličin. Pokud mechanismus děje známe, je snadné naformulovat pomocí derivací příslušný matematický model, poté ovšem přijde fáze řešení. Tady málokdy vystačíme s analytickými metodami, které jsme si ukázali v přednášce věnované diferenciálním rovnicím. Často se uchylujeme k numerickému řešení. V naprosté většině případů se toto řešení redukuje na řešení soustav lineárních rovnic. Tyto soustavy ovšem bývají obrovské, řádově obsahující tisíce rovnic a neznámých a proto středoškolské metody nejsou použitelné (například nejsou dostatečně rychlé, nebo mohou být numericky nestabilní). Z tohoto důvodu je nutné se problematice soustav rovnic věnovat podrobněji.

Pro polici, homogenní stěnu nebo kvádr umíme rovnice vyřešit na papíře. Židle, úhelník nebo dílec s otvory mají tvar, pro který žádný vzorec není. Počítač ale vzorec nepotřebuje. Těleso rozdělí na mnoho malých jednoduchých částí a místo neznámé funkce hledá její hodnoty v konečném počtu bodů. Tomu se říká *diskretizace*. Z diferenciální rovnice vznikne **soustava lineárních rovnic**, často o tisících až milionech neznámých.

Se soustavami jsme se setkali i jinde. Nalezení vlastních směrů matice je zásadní pro zjednodušení popisu anizotropního materiálu, protože díky tomu, že matice má v soustavě respektující vlastní směry diagonální tvar, se redukuje počet materiálových konstant. Hledání těchto směrů je vlastně řešení soustavy lineárních rovnic. Situace je relativně jednoduchá, protože soustava má dimenzi dva nebo tři a k tomu nekonečně mnoho řešení, což výpočty urychluje. (Například ve dvourozměrném případě to znamená, že jedna rovnice je násobkem druhé a nemusíme ji uvažovat.)

Podrobněji viz [zde](https://user.mendelu.cz/marik/mtk/soustavy_motivace.pdf). Numerický výpočet vlastních čísel [zde](https://sagecell.sagemath.org/?z=eJyVVbtu4zgU7Q34H4gEgaWBVhtnMY0BFe4WWGyQYpDGMRa0zNiMJZLDh2LpH_IBi6lSThHMF2Qb2f-194qS7HiSYgxDosjLc1-Hh-fkRktS0SUV0pGcWp5yUpRKptxSUmTUWMFJyk1GyeG7YBsrdRkPB-fkRlpGFIAIupZLwbrFA4qSS56RJcvYhsiFppVrbRxCVvBugL4wYWVr_MBIzioOD2E4WjEL7849-pFW-m235UYzk_GckTU3Vq40zYmWVSYrBrYNnosJmv6N6TEEN2XOrObpBrNSsuKWFxD6kt1zwcEFIA8HPFdSWyJcrkpCDRGqn4NCqUzajC9iVeII11VmewPD6EJqgdNGGESbJkLFVGtaBrPZVTSeR7Nx9Md8HhJyjg2on0X9cgis_u67wYaDx4gUJAH3ccYFzVYx46tgCvtgY1G_Krl7YrYtTv2SrsnuqX4xLGvqhnXe_8AAIDmyYvYfk1LAWQUumoaT4QBgyNR5fPCYuyyYRi70C5pZB1kEB99C6jyYuvD3kykXhujkOhlfwm84cOusBNDZ1ScwVByfmoqlzJtXEJJ7qQknXBD4XrHgOpxDOh2HTM50ORx0VAKco-LBMJUm4CGUEMaGCxzPQ_RhvmobnPo6coZhHTvqPJh2Bg4BEHUj3XDgmQiuT4vWoDlEa3cj4Dskb8mNZVGaCxuctQS8ExfmTpxdTMN-5fb4pE3IhTm7eGyY0bXVNxVOYc8Q1hPkLboBguP52EggR84P5xGWMulUihyZ3InGSdE4yX9hZ-_uLymslhARFwXTlZDG8g72wKUiKuIvoSerhXYYJYUsqKifO694HKXbPVEjdt86MEi4WYZ3AOJi4TCTB2AFKELGDzXoNetQyd8--p1hEKS3u2YPXl2W0lCQitK3cNLFT3PgVTPVRi_e33AM6GXqQ0C6PQV8bwMWRGm6gbQ2JShZwYTXv9x1CggjJEpDLTy6xWwSXc7JG7745hG1_xd54_YgL6-op_tnXOysvJTuvmEWcglNbkQz-UkoiKd4_QIcr7-_R_K2CjdNCngfvL0sgFy-eqci7utz5D3EJg0H93wVEbo1EAwIa2zcAnXWBOPoKiKwaHjFkmB8FX32ykO3YAn2s8s5fsR4GfhyR2TBBeJ8vgybJQPJWW4zFoz-7K8Mf1E0p788SW7UOGhCmXHAh_9BUToNGA7K1mD8kUEf4hg-4FqIocLWMo2JBdtkayJSJiU8144lbeiKZgxskpFh3OQ8Hf2Uwi2vHDSqonCWlHT7_7itX-EWgCOGNW7G3T1wtJsaxVIbjNhX2N3OZ2zFQDAb4GR0c9xvX4OmE2v5GIT_A0gl31s=&lang=python&interacts=eJyLjgUAARUAuQ==)

Přednáška proto začne soustavami a potom se vrátí k polici.

## Soustava rovnic jako jedna maticová rovnice

https://youtu.be/E1Ey_xz6_ig

Uvažujme následující tři problémy: 

1. Najděte všechna reálná čísla $x_1$, $x_2$, splňující dvojici rovnic $$ \begin{aligned}   4x_1&+5x_2=7\\   \phantom{4}x_1&-2x_2=4 \end{aligned} $$
1. Najděte všechna reálná čísla $x_1$, $x_2$, splňující vektorovou rovnici $$   \begin{aligned} \begin{pmatrix}       4\\1     \end{pmatrix}     x_1     +     \begin{pmatrix}       5\\-2     \end{pmatrix}     x_2     =     \begin{pmatrix}       7\\4     \end{pmatrix}   \end{aligned}$$
1. Najděte všechna reálná čísla $x_1$, $x_2$, splňující maticovou rovnici $$\begin{aligned}     \begin{pmatrix}       4&5\\1&-2     \end{pmatrix}     \begin{pmatrix}       x_1\\x_2     \end{pmatrix}     =     \begin{pmatrix}       7\\4     \end{pmatrix}   \end{aligned} $$

Všechny problémy jsou ekvivalentní a jedná se o jiný zápis téhož.
Jednou však používáme soustavu rovnic, vektory a jejich lineární
kombinaci a jednou matice a maticový součin!

Obecně zapisujeme soustavu ve tvaru

$$AX=B,$$ (so-axb)

kde $A$ je matice soustavy, $X$ sloupec neznámých a $B$ sloupec pravých stran. V mechanice bude $A$ popisovat tuhost výrobku, $B$ zatížení a $X$ hledané posunutí.

````{prf:algorithm} Soustava lineárních rovnic: obecná definice
:class: dropdown

```{prf:definition} Soustava lineárních rovnic
:nonumber:
 *Soustavou $m$ lineárních rovnic  o $n$ neznámých* nazýváme soustavu rovnic 
 
 $$  \begin{gathered}   a_{11}x_1+a_{12}x_2+a_{13}x_3+\cdots+a_{1n}x_n=b_1 \\   a_{21}x_1+a_{22}x_2+a_{23}x_3+\cdots+a_{2n}x_n=b_2 \\   a_{31}x_1+a_{32}x_2+a_{33}x_3+\cdots+a_{3n}x_n=b_3 \\   \vdots \\   a_{m1}x_1+a_{m2}x_2+a_{m3}x_3+\cdots+a_{mn}x_n=b_m \end{gathered} $$ (soustava1)
 
 Proměnné $x_1$, $x_2$, ..., $x_n$ nazýváme *neznámé*. Reálná čísla $a_{ij}$ nazýváme *koeficienty levých stran*, reálná čísla $b_i$ *koeficienty pravých stran* soustavy rovnic. *Řešením soustavy rovnic* rozumíme uspořádanou $n$-tici reálných čísel $[t_1, t_2, \ldots, t_n]$ po jejichž dosazení za neznámé (v tomto pořadí) do soustavy dostaneme ve všech rovnicích identity.
```


```{prf:definition} Matice soustavy
:nonumber:
 Matici 
  $$
   A=\left(
    \begin{matrix}
      a_{11}& a_{12}& a_{13}& \cdots{}& a_{1n}\\
      a_{21}& a_{22}& a_{23}& \cdots{}& a_{2n}\\
      \vdots{} &\vdots{}& {} &\ddots{}& \vdots{}\\
      a_{m1}& a_{m2}& a_{m3}& \cdots{}& a_{mn}\\      
    \end{matrix}\right)
  $$
nazýváme *maticí soustavy* {eq}`soustava1`.
Matici $$
A_r=\left(
  \begin{array}{ccccc|c}
    a_{11}& a_{12}& a_{13}& \cdots{}& a_{1n}&b_1\\
    a_{21}& a_{22}& a_{23}& \cdots{}& a_{2n}&b_2\\
    \vdots{} &\vdots{}& {} &\ddots{}& \vdots{}&\vdots\\
    a_{m1}& a_{m2}& a_{m3}& \cdots{}& a_{mn}&b_m\\
  \end{array}
\right)
$$
nazýváme *rozšířenou maticí soustavy* {eq}`soustava1`.
```

````

````{prf:algorithm} Vektorový a maticový zápis soustavy
:class: dropdown

  Soustavu {eq}`soustava1` lze ekvivalentně přepsat do vektorového
  tvaru
\dm $$    \begin{pmatrix}      a_{11}\\a_{21}\\\vdots\\a_{m1}    \end{pmatrix}    x_1+    \begin{pmatrix}      a_{12}\\a_{22}\\\vdots\\a_{m2}    \end{pmatrix}    x_2+    \begin{pmatrix}      a_{13}\\a_{23}\\\vdots\\a_{m3}    \end{pmatrix}    x_3+\cdots+    \begin{pmatrix}      a_{1n}\\a_{2n}\\\vdots\\a_{mn}    \end{pmatrix}    x_n=     \begin{pmatrix}      b_{1}\\b_{2}\\\vdots\\b_{m}    \end{pmatrix}. $$
  Vidíme tedy, že se vlastně jedná o problém, vyjádřit vektor složený
  z čísel na pravé straně soustavy rovnic jako  lineární
  kombinaci vektorů, které tvoří sloupce  matice
  soustavy.

Soustavu {eq}`soustava1` lze ekvivalentně přepsat do maticového
tvaru pomocí  maticového součinu
$$
\left(
    \begin{matrix}
      a_{11}& a_{12}& \cdots{}& a_{1n}\\
      a_{21}& a_{22}&  \cdots{}& a_{2n}\\
      \vdots{} &\vdots{} &\ddots{}& \vdots{}\\
      a_{m1}& a_{m2}&  \cdots{}& a_{mn}\\
    \end{matrix}\right) 
\left(  \begin{matrix}
    x_1\\x_2\\ \vdots \\x_n
  \end{matrix}
\right)    = \left(  \begin{matrix}
    b_1\\b_2\\ \vdots \\b_m
  \end{matrix}
\right).
$$
  Tento tvar se používá často v inženýrských výpočtech pro
  úspornost. Symbolicky zpravidla píšeme soustavu lineárních rovnic ve
  tvaru 
$$
    A\vec x=\vec b,
    $$
    nebo $$AX=B$$
  kde $A$ je  matice soustavy a $\vec b$ resp. $B$ je vektor pravých stran.

````

### Řešení pomocí inverzní matice

https://youtu.be/YpbOWJ_6ZS4

\iffalse

<div class='obtekat'>

```{figure} matrix.jpg
Inverzní matice umožní zapsat elegantně řešení i neuvěřitelně komplexní a složité soustavy rovnic. Pro praktické počítání se však tato metoda moc nehodí a budeme ji muset ještě o něco vylepšit na iterační metodu. Zdroj: pixabay.com.
```

</div>

\fi

Víme už, že pomocí maticového násobení je možné soustavu lineárních rovnic zapsat ve tvaru $$AX=B.$$ Pokud má matice $A$ inverzní matici, můžeme pomocí této matice soustavu vyřešit. Po vynásobení rovnice inverzní maticí zleva dostáváme
$$A^{-1}(AX)=A^{-1}B$$
a po uplatnění asociativního zákona 
$$(A^{-1}A)X=A^{-1}B.$$
Protože výraz v závorce je součinem matice s maticí inverzní, je tento
součin roven jednotkové matici, která je neutrálním prvkem při
násobení a proto okamžitě dostáváme řešení soustavy ve tvaru 
$$X=A^{-1}B.$$
Jako přirozený důsledek vidíme, že řešení je určeno
jednoznačně. Známe-li inverzní matici, můžeme řešení dokonce vypočítat
pro libovolnou pravou stranu velmi pohodlně a rychle pomocí maticového
násobení. Bohužel, výpočet inverzní matice je zpravidla velmi drahý
(vyžaduje velké množství operací) a numericky málo stabilní. Proto je
tento postup užitečným teoretickým nástrojem, ale v praxi postupujeme
poněkud odlišně.

Inverzní matici má čtvercová matice $A$ právě tehdy, když má nenulový determinant. Podmínka $\det A\neq0$ tedy stačí k tomu, aby soustava měla řešení a aby toto řešení bylo jediné.

Výjimkou, u které je výpočet inverzní matice snadný, je *diagonální matice*, tj. matice, která má nenulové prvky jenom na hlavní diagonále. Diagonální matice se násobí tak, že se vynásobí odpovídající prvky na diagonále. Aby v součinu vyšly jedničky, stačí čísla na diagonále nahradit převrácenými hodnotami,
$$\begin{pmatrix}2&0\\0&5\end{pmatrix}^{-1}=\begin{pmatrix}\frac12&0\\0&\frac15\end{pmatrix}.$$
Této vlastnosti využívají iterační metody, ke kterým se dostaneme za chvíli.

````{prf:algorithm} Inverzní matice k diagonální matici
:class: dropdown

Diagonální matice (tj. matice, které mají nenulové prvky jenom na hlavní
diagonále) se vzhledem k násobení chovají velice hezky: součinem je
taková matice, která je diagonální a na hlavní diagonále má prvky
vytvořené jako součin odpovídajících prvků násobených matic.

$$\begin{pmatrix}  2&0&0 \\  0&3&0 \\  0&0&12  \end{pmatrix}\begin{pmatrix}  5&0&0 \\  0&7&0 \\  0&0&1  \end{pmatrix}=\begin{pmatrix}  10&0&0 \\  0&21&0 \\  0&0&12  \end{pmatrix}$$

Proto je snadné zařídit, aby v hlavní diagonále vyšly jedničky. Stačí
uvažovat podobně jako v následujícím příkladě.
$$\begin{pmatrix}  2&0&0 \\  0&3&0 \\  0&0&12  \end{pmatrix}\begin{pmatrix}  \frac 12&0&0 \\  0&\frac 13&0 \\  0&0&\frac1{12}  \end{pmatrix}=\begin{pmatrix}  1&0&0 \\  0&1&0 \\  0&0&1  \end{pmatrix}$$
a tedy
$$\begin{pmatrix}  2&0&0 \\  0&3&0 \\  0&0&12  \end{pmatrix}^{-1}=\begin{pmatrix}  \frac 12&0&0 \\  0&\frac 13&0 \\  0&0&\frac1{12}  \end{pmatrix}.$$

````

(pr-soustavy-teplota-desky-ve-ctyrech-uzlech)=
## Teplota desky ve čtyřech uzlech

https://youtu.be/xV46lYgdHSQ

<div class='obtekat'>

```{figure} ../matice/deska.png
Rozložení teploty na tepelně vodivé desce je možné přibližně zkoumat metodami lineární algebry. A až na některé triviální případy jinou možnost vlastně nemáme, protože přesné řešení rovnice vedení tepla je v prakticky zajímavých případech nereálné. Podobně to je s mechanickým namáháním nebo transportem látek porézním prostředím.
```

</div>

Uvažujme čtvercovou desku, kterou si rozdělíme sítí na $12$ uzlových bodů
(rohy zanedbáme) jak je uvedeno na obrázku.  V uzlových bodech na
okraji desky je teplota zadána (okrajová podmínka), zajímá nás
rozložení teploty v ostatních uzlových bodech.

Učiníme (poměrně realistický) předpoklad, že teplota v každém uzlovém
bodě je díky tepelné vodivosti desky ovlivněna sousedními uzlovými
body. Každý sousední bod má stejný vliv, proto teplota v uzlovém bodě
bude přibližně rovna aritmetickému průměru teplot v sousedních
bodech. Kvantitativně zformulováno, platí 

$$\begin{aligned}  x_1&=\frac 14(10+20+x_2+x_4)\\  x_2&=\frac 14(20+40+x_1+x_3)\\  x_3&=\frac 14(30+40+x_2+x_4)\\  x_4&=\frac 14(10+30+x_1+x_3)\end{aligned}$$ (s1)

anebo po úpravě
$$
\begin{aligned}
  4x_1-x_2-\qquad x_4&=30\\
  -x_1+4x_2-x_3\qquad&=60\\
  \qquad-x_2+4x_3-x_4&=70\\
  -x_1\qquad-x_3+4x_4&=40
\end{aligned}
$$
Dostali jsme soustavu lineárních rovnic o čtyřech neznámých. Tuto úlohu je možno zformulovat pomocí maticového násobení (s vynechanými nulami uvnitř matice)
$$\begin{pmatrix} \phantom{-}4&-1&&-1\\ -1& \phantom{-}4&-1&\\ &-1& \phantom{-}4&-1\\ -1&&-1& \phantom{-}4\end{pmatrix}\begin{pmatrix}  x_1\\x_2\\x_3\\x_4\end{pmatrix} = \begin{pmatrix}  30\\60\\70\\40\end{pmatrix}.$$
Úloha je tedy převoditelná na úlohu řešení soustavy lineárních
rovnic. Pro podrobnější popis použijeme stejnou myšlenku, ale mnohem
více uzlových bodů. Postup je stejný, pouze vznikne soustava s více
neznámými a více rovnicemi.

**Poznámka.** Rovnice popisující vedení tepla na základě fyzikálních
principů je poměrně komplikovaně řešitelná a proto se zpravidla
převádí na problém lineární algebry. Může to znít překvapivě, ale
skončíme u něčeho podobného jako v našem jednoduchoučkém modelu. Výše
uvedený postup se nazývá metoda konečných diferencí, ale jsou i další
metody, například metoda konečných prvků. Společným znakem je
rozdělení oblasti našeho zájmu na velké množství bodů a aproximace
fyzikálních zákonů pro sledovaný jev v každém bodě pomocí lineární
rovnice. Tím vznikne úloha na řešení soustavy rovnic. Používá se k
modelování proudění tepla nebo vody, k modelování mechanického
namáhání od jednoduchých nosníků po komplikované konstrukce nebo stromy.
Soustava vytvořená pomocí takových modelů je velmi řídká, má hodně
nul. Je proto možné ji rychle vyřešit i v případě tisíců rovnic.

### Jacobiho metoda

Soustavu {eq}`s1` je možno vyřešit *iterační metodou*. To znamená, že opakujeme stále stejný výpočet a výsledek jednoho kroku použijeme jako vstup do kroku dalšího. Výsledkem je stále přesnější odhad řešení. Představíme si nejjednodušší, přesto však velmi mocnou metodu, *Jacobiho metodu*.

Z první rovnice známe $x_1$, z druhé $x_2$ a tak dále, vždy pomocí ostatních neznámých. Přesně v tomto tvaru je soustava {eq}`s1`. Zvolíme libovolný odhad, dosadíme ho do pravých stran a dostaneme lepší odhad. Postup opakujeme, dokud nejsou dvě následující iterace dostatečně blízké. Osamostatnit neznámé na diagonále je snadné právě proto, že inverzní matici k diagonální matici najdeme pomocí převrácených hodnot.

**Příklad.** Začneme nulovým odhadem. V prvním kroku je
$$\begin{aligned}x_1&=\tfrac14(10+20+0+0)=7{,}5,&x_2&=\tfrac14(20+40+0+0)=15,\\x_3&=\tfrac14(30+40+0+0)=17{,}5,&x_4&=\tfrac14(10+30+0+0)=10.\end{aligned}$$
Tyto hodnoty dosadíme znovu, například $x_1=\frac14(30+15+10)=13{,}75$.

|Krok|$x_1$|$x_2$|$x_3$|$x_4$|
|---:|---:|---:|---:|---:|
|0|0|0|0|0|
|1|7,50|15,00|17,50|10,00|
|2|13,75|21,25|23,75|16,25|
|3|16,88|24,38|26,88|19,38|
|4|18,44|25,94|28,44|20,94|
|8|19,90|27,40|29,90|22,40|
|12|19,99|27,49|29,99|22,49|

Hodnoty se blíží k řešení $20$; $27{,}5$; $30$; $22{,}5$. Chyba se s každým krokem zmenší na polovinu. Správnost ověříme dosazením, například $\frac14(30+27{,}5+22{,}5)=20$.

Metoda má jednoduchou fyzikální představu. Každý bod opakovaně přebírá průměr svých sousedů, až se teploty vyrovnají.

**Kdy to funguje.** Předchozí postup je možné použít jenom v případě, že
iterační proces konverguje, tj. ustaluje se. Pokud by nekonvergoval, není možné o
řešení rovnice nic říct, pouze to, že Jacobiho metoda
nefunguje. Postačující podmínka, kdy Jacobiho metoda konverguje, je
aby každý řádek měl v hlavní diagonále číslo, které je v absolutní
hodnotě větší než je součet absolutních hodnot zbylých čísel v tomto
řádku. Zde je $4>1+1$. Matice, která splňuje tuto podmínku se nazývá *řádkově ostře
diagonálně dominantní matice* a pro takovou matici Jacobiho metoda
konverguje. I přes
jednoduchost tohoto kriteria se s diagonálně dominantními maticemi
setkáváme v aplikacích poměrně často. Podíváme-li se, jak byla
odvozena soustava popisující rozložení teploty na tepelně vodivé
desce (požadavek, že teplota je průměrem teplot okolních bodů), není to až takové překvapení.

Podobnými iteračními metodami je možné efektivně řešit soustavy o
tisících rovnic a neznámých. Výpočty probíhají rychle a nejsou náročné
na paměť jako u přímých metod, známých například ze střední
školy. Tímto způsobem se řeší soustavy rovnic při modelování namáhání
konstrukcí, vedení tepla, proudění vody apod.

```{admonition} Otázka
:class: tip
Desku rozdělíme jemnější sítí na $100\times100$ vnitřních uzlů. Kolik má soustava neznámých? Kolik nenulových čísel je v jednom řádku matice?
```

```{admonition} Odpověď
:class: dropdown
Neznámých je $10\,000$ a matice má sto milionů prvků. V každém řádku je ale nejvýš pět nenulových čísel, jedno pro uzel sám a čtyři pro sousedy. Takové matici říkáme *řídká*. Program ukládá jen nenulové prvky, a proto zvládne i miliony neznámých.
```

````{prf:algorithm} Deska: zápis pomocí lineární kombinace vektorů, výpočty online
:class: dropdown

Následující text je motivační příklad ukazující aplikaci soustav lineárních rovnic na problém vedení tepla, souvislost s maticovým počtem a zejména přirozenou numerickou metodu řešení soustavy rovnic.


Ukážeme, že pomocí lineární algebry a maticového počtu je možno popsat funkci dvou proměnných popisující rozložení teploty na tepelně vodivé desce. Postup je takový, že budeme sledovat teplotu v referenčních bodech. Požadavek, že teploty v okolních bodech mají odpovídat našim představám o vedení tepla vyjádříme kvantitativně pomocí vhodné matice.

Tuto úlohu je možno zformulovat pomocí lineární kombinace
$$\begin{pmatrix}  4\\-1\\0\\-1\end{pmatrix} x_1+\begin{pmatrix}  -1\\4\\-1\\0\end{pmatrix} x_2+\begin{pmatrix}  0\\-1\\4\\-1\end{pmatrix} x_3+\begin{pmatrix}  -1\\0\\-1\\4\end{pmatrix} x_4 = \begin{pmatrix}  30\\60\\70\\40\end{pmatrix}. $$

Soustavu je možné vyřešit i na počítači.


[Online výpočet maticově.](https://sagecell.sagemath.org/?z=eJxljcEKgzAMhu-C75Cb6Ra2WMsGAw_6FAXx0IPbPGhHlS2PvzoYIoaEhD__l1Tl4ObQCzYNU06xWmp-nThOe61VaVKvUMF0YboymWV1moMbp5efOoy2twuYSQ6iQQoQk0XNrqjkJJqkIDE7dHr6DyBWB3us1dlsQc30zx149wF66EeI4qMD1KxuaQIxbDluDi4v0KovMJNFkw==&lang=sage&interacts=eJyLjgUAARUAuQ==)

[Online výpočet rovnicemi.](https://sagecell.sagemath.org/?z=eJxdj81qwzAQhO8Gv8NALlJtqPVzKvhhVEdJRM3KyKqr-Om7JiYxWZjDMszsfkW1RbfFtMWih-7ag4ATpji47AcKIDdnt3gKdXWJCQGBkBxdPYTu5Fddgaco6kmoT_shVNforim6KVZKbF3Lndt8BsXlPtyQ_TTGvOf0M8chyznVFCPl7pqnax7uo3V37fGmec--AHv-jheWYVnafvod48pMmFLE2Y0zY2Wf3MCUdTXf4p8Qh4YN5IQ1fie3hsxA8-jP_ucflI1XEg==&lang=sage&interacts=eJyLjgUAARUAuQ==)

````

````{prf:algorithm} Jacobiho metoda maticově a podmínky konvergence
:class: dropdown

Výše jsme viděli, že je jednoduché najít inverzní
matici k matici diagonální. Toho využijeme pro řešení soustavy
lineárních rovnic iterační metodou. Představíme si nejjednodušší, přesto však velmi mocnou metodu, **Jacobiho metodu**.

Výše jsme modelovali rozložení teploty ve dvourozměrné
desce pomocí soustavy rovnic
$$\begin{pmatrix} \phantom{-}4&-1& \phantom{-}0&-1\\ -1& \phantom{-}4&-1& \phantom{-}0\\ \phantom{-}0 &-1& \phantom{-}4&-1\\ -1& \phantom{-}0&-1& \phantom{-}4\end{pmatrix}\begin{pmatrix}  x_1\\x_2\\x_3\\x_4\end{pmatrix}=\begin{pmatrix}  30\\60\\70\\40\end{pmatrix}.$$
Pro
$$A=\begin{pmatrix} \phantom{-}4&-1& \phantom{-}0&-1\\ -1& \phantom{-}4&-1& \phantom{-}0\\ \phantom{-}0 &-1& \phantom{-}4&-1\\ -1& \phantom{-}0&-1& \phantom{-}4\end{pmatrix}, \quad X=\begin{pmatrix}  x_1\\x_2\\x_3\\x_4\end{pmatrix},\quad B=\begin{pmatrix}  30\\60\\70\\40\end{pmatrix}$$ tedy 

$$AX=B.$$ (soustava1b)

Rozdělíme matici $A$ na součet diagonální matice a matice s nulami v hlavní diagonále, tj. na součet matic
$$D=\begin{pmatrix} 4&0&0&0\\ 0& 4&0&0\\0 &0& 4&0\\ 0&0&0& 4\end{pmatrix}\quad \text{a}\quad T=\begin{pmatrix} \phantom{-}0&-1& \phantom{-}0&-1\\ -1& \phantom{-}0&-1& \phantom{-}0\\ \phantom{-}0 &-1& \phantom{-}0&-1\\ -1& \phantom{-}0&-1& \phantom{-}0\end{pmatrix}$$
Potom můžeme psát rovnici ve tvaru
$$(D+T)X=B$$
a odsud
$$\begin{aligned}DX+TX&=B\\ DX&=B-TX\end{aligned}$$ a využitím inverzní matice

$$X=D^{-1}(B-TX).$$ (soustava2b)

Definujme nyní iterační vzorec

$$X_{k+1}=D^{-1}(B-TX_k).$$ (soustava3b)

Podobně jako u Markovových řetězců můžeme najít postupnými iteracemi z
vhodného (nebo libovolného) počátečního stavu stacionární stav, kdy se
$X_k$ dalšími iteracemi nemění a tím dostaneme řešení rovnice {eq}`soustava2b`,
která je ekvivalentní rovnici {eq}`soustava1b`. Protože inverzní matici počítáme
pro matici diagonální, je tento výpočet velice rychlý a levný. Vlastně
není vůbec nutné mít k dispozici maticový počet. Iterace dostaneme
tak, že z první rovnice osamostatníme $x_1$, z druhé rovnice $x_2$
atd. Výchozí odhad dosadíme do pravých stran a obdržíme zpřesněný
odhad. Postup opakujeme, dokud nejsou dvě následující iterace
dostatečně blízké.

Stejně jako řádkově ostře diagonálně dominantní matice je možné uvažovat *sloupcově ostře diagonálně
dominantní matice* porovnáním absolutních hodnot diagonálních prvků se
součty absolutních hodnot ostatních prvků v daných sloupcích a i pro
sloupcově ostře diagonálně dominantní matice metoda konverguje.

[Online výpočet.](https://sagecell.sagemath.org/?z=eJxtj8FqwzAMhu-BvIPoLk5wMnfzOij4kJDTTjv0EMjC8GK31aFycMzY3n5O03YMZozRL_3SJ1fqpIPHL9Z1khdrLuLT8y5Gi4zxnDqrJb_Ivs_SpL41Pwq-EfxZcCn6rAxe0zS6ybJoSpNGyRyNpYDh-_3SIWOlQfpU6_v_iztVFU2atDfEk-DX-xcBdzC6QQc7EIIzR23A28kSzuy984CABNF_sOxBZNs0gXhaRWxeIGd1scvbLCJHjxSArV704D7w6OBkgzN6C2-04m1JzOABw6Rkdv7W1f4aaWQvzMVMrCrjbOvn_fKaw2_nD3USakw=&lang=sage&interacts=eJyLjgUAARUAuQ==)


````

````{prf:algorithm} Gaussova-Seidelova iterační metoda
:class: dropdown

https://youtu.be/KBg1tllDhxM

Gaussova-Seidelova iterační metoda je modifikace Jacobiho
iterační metody. Postupujeme jako v Jacobiho
metodě, ale všechny zpřesněné hodnoty použijeme okamžitě, když jsou k
dispozici. Nikoliv až v další iteraci jako u Jacobiho metody. Metoda
konverguje za stejných podmínek jako Jacobiho metoda, ale rychleji a
přesto nevznikají vyšší nároky na výpočetní výkon.

Použijeme příklad z [Wikipedie](https://en.wikipedia.org/wiki/Gauss%E2%80%93Seidel_method#An_example_for_the_equation_version).
Soustavu $$\begin{array}{rrrrl}
10x_1 &-   x_2 &+  2x_3 &       & = 6, \\
 -x_1 &+ 11x_2 &-   x_3 &+ 3x_4 & =  25, \\
 2x_1 &-   x_2 &+ 10x_3 &-  x_4 & =  -11, \\
      &   3x_2 &-   x_3 &+ 8x_4 & =  15.
\end{array}$$
s diagonálně dominantní maticí převedeme na iterační tvar
$$
\begin{aligned}
  x_1 & = x_2/10 - x_3/5 + 3/5, \\           
x_2 & = x_1/11 + x_3/11 - 3x_4/11 + 25/11, \\
x_3 & = -x_1/5  + x_2/10 + x_4/10  - 11/10, \\
x_4 & = -3x_2/8  + x_3/8 + 15/8.
\end{aligned}
$$
Poté vyjdeme z počátečního odhadu řešení a dosazujeme do pravých
stran.

U Jacobiho metody pro počáteční odhad vypočteme nejprve všechny
pravé strany a dosadíme do proměnných na levé straně jako zpřesnění
počáteční aproximace. Tento postup opakujeme.

U Gaussovy-Seidelovy metody nejprve pomocí počátečního odhadu vypočteme
z první rovnice $x_1$ a tuto hodnotu ihned použijeme při výpočtu $x_2$
z další rovnice. Obojí, $x_1$ i $x_2$ už využijeme při výpočtu $x_3$ a
tak dále. Po výpočtu $x_4$ je první iterace dokončena a postup opět
opakujeme, dokud dvě po sobě jdoucí iterace nejsou dostatečně blízké.

S nulovou počáteční aproximací dostáváme v prvním průchodu
$$
\begin{aligned}
x_1 & = 3/5 = 0.6, \\
x_2 & = 0.6/11 + 25/11 = 2.3272, \\
x_3 & = -0.6/5 +(2.3272)/10-11/10 = -0.9873,\\ 
x_4 & = -3(2.3272)/8 +(-0.9873)/8+15/8 = 0.8789.
\end{aligned}
$$
Jak vidno, vypočtenou hodnotu $x_1$ ihned použijeme pro výpočet $x_2$. Obě tyto hodnoty ihned použijeme pro výpočet $x_3$ a tak dále. V dalších iteracích postup [opakujeme](https://sagecell.sagemath.org/?z=eJytUMGKwjAQvRf6D0NPraakk6RShJ4X9rpXL3WtEpAorcLk73eyCYt4UJFNIC8z782DeefJuguUxefwfdrajevjKao8IxSkBGlBpm_E782z_WkCC9bBNLjDWGJTrfMM-HiEHkhJbKAG0rKFJYQXEq0CjRKR-0wz1qAXZGJHtYxJqVlZs5Rnl8mR0QTkGcTwSVITpOyiZAfRt2PAVnZRcLuCR-GV8Fp4E8lzXN0KV7IOdvZgL3O_qkKt7mp9V5ubmqNKVsXGfQzXea6_Rrsbj39pvhkpPY6UXo6UXo-UnkX6b6n9AO8SliU=&lang=sage&interacts=eJyLjgUAARUAuQ==). Mimo jiné hodnoty v paměti přímo přepisujeme a nemusíme držet v paměti starou a novou hodnotu. 

````

## Metoda konečných prvků

Dosud jsme sledovali hodnoty v pravidelné mřížce bodů. Skutečné výrobky pravidelné nejsou. *Metoda konečných prvků* proto rozdělí těleso na *prvky*, nejčastěji trojúhelníky nebo čtyřstěny. Jejich vrcholy se nazývají *uzly* a dohromady tvoří *síť*. Uvnitř prvku se posunutí nahradí jednoduchou funkcí, například lineární. Hledáme jen posunutí uzlů.

Každý prvek se chová jako malá pružina. Posuneme-li jeho uzly, vzniknou v něm síly. Tuto vlastnost popisuje *matice tuhosti* prvku. Sečtením příspěvků všech prvků dostaneme soustavu

$$K\vec u=\vec f,$$ (so-kuf)

kde $K$ je matice tuhosti celého výrobku, $\vec u$ jsou posunutí uzlů a $\vec f$ síly v uzlech.

(pr-soustavy-tazeny-prut-ze-dvou-prvku)=
### Nejmenší příklad: tažený prut

**Příklad.** Prut průřezu $20\times20\,\mathrm{mm}$ a délky $400\,\mathrm{mm}$ s modulem $E=12\,000\,\mathrm{MPa}$ je vlevo upevněný a vpravo ho táhneme silou $1000\,\mathrm N$. Rozdělte ho na dva prvky a určete posunutí uzlů.

**Řešení.** Prvek má délku $200\,\mathrm{mm}$. Z Hookova zákona je síla v prvku úměrná jeho prodloužení s konstantou
$$k=\frac{EA}{h}=\frac{12\,000\cdot400}{200}=24\,000\,\mathrm N/\mathrm{mm}.$$
Uzly mají posunutí $u_0$, $u_1$, $u_2$. Matice prvku je $\begin{pmatrix}k&-k\\-k&k\end{pmatrix}$ a v prostředním uzlu se příspěvky obou prvků sečtou,
$$\begin{pmatrix}k&-k&0\\-k&2k&-k\\0&-k&k\end{pmatrix}\begin{pmatrix}u_0\\u_1\\u_2\end{pmatrix}=\begin{pmatrix}f_0\\0\\1000\end{pmatrix}.$$
Tato matice má nulový determinant. Prut totiž zatím nic nedrží a může se celý posunout. Upevnění znamená $u_0=0$, a tak první řádek a sloupec vynecháme. Zbude
$$2ku_1-ku_2=0,\qquad -ku_1+ku_2=1000.$$
Sečtením obou rovnic je $ku_1=1000$, tedy $u_1\approx0{,}042\,\mathrm{mm}$ a $u_2=2u_1\approx0{,}083\,\mathrm{mm}$. To je stejné prodloužení, jaké jsme v minulé přednášce spočítali přímo z Hookova zákona.

### Co simulace potřebuje

|Vstup|Matematický význam|Častá chyba|
|:---|:---|:---|
|tvar a síť|oblast, na které rovnici řešíme|příliš hrubá síť|
|materiál|konstanty Hookova nebo Fourierova zákona|izotropní dřevo, vlákna ve špatném směru|
|podepření|okrajová podmínka pro posunutí|příliš tuhé, nebo chybějící podepření|
|zatížení|pravá strana a okrajová podmínka pro napětí|špatné jednotky, chybějící vlastní tíha|

Stejný postup platí i pro teplo a vlhkost. Místo posunutí jsou v uzlech teploty a místo tuhosti vodivost.

Vlastnosti materiálu vystupují jen v materiálových konstantách uvnitř matic prvků. Změnit izotropní materiál na ortotropní nebo pootočit vlákna tedy znamená jen dosadit jiná čísla, postup se nezmění. To je jeden z důvodů, proč je metoda konečných prvků tak univerzální.

````{prf:algorithm} Základy metody konečných prvků pro pružnost
:class: dropdown

V případové studii o [metodě konečných prvků](../mkp/index.md) jsme si ukázali, jak Galerkinova metoda převede diferenciální rovnici na soustavu lineárních rovnic. Nyní stejný postup použijeme pro rovnice pružnosti. Zopakujeme jen hlavní kroky, podrobnosti jsou v případové studii.

**Princip virtuálních prací**

Začneme jednorozměrným prutem. Rovnici {eq}`mk4` vynásobíme *testovací funkcí* $w(x)$, která je nulová v místech s předepsaným posunutím, a integrujeme po délce prutu. Integrací per partes (pomocí vzorce pro derivaci součinu, jako v případové studii) se zbavíme druhé derivace a dostaneme

$$\int_0^L EA\,u'(x)\,w'(x)\,\mathrm dx=\int_0^L f(x)\,w(x)\,\mathrm dx+F\,w(L),$$

kde $F$ je síla působící na konci prutu. Pro trojrozměrné těleso je postup stejný, jen integrál po délce se změní v integrál přes objem tělesa a místo per partes se použije Gaussova věta o divergenci. Vyjde

$$\iiint_\Omega\vec\varepsilon(\vec w)^T D\,\vec\varepsilon(\vec u)\,\mathrm dV=\iiint_\Omega\vec f\cdot\vec w\,\mathrm dV+\iint_{\Gamma}\vec t\cdot\vec w\,\mathrm dS,$$ (mk12)

kde $\vec w$ je libovolné posunutí, které je nulové na podporách, a $\Gamma$ je zatížená část povrchu. Rovnost {eq}`mk12` má názornou fyzikální interpretaci. Představíme-li si $\vec w$ jako malé myšlené (virtuální) posunutí, je na pravé straně práce vnějších sil a na levé straně práce vnitřních sil (napětí $D\vec\varepsilon(\vec u)$ na deformaci $\vec\varepsilon(\vec w)$). Rovnost se proto nazývá *princip virtuálních prací*. Těleso je v rovnováze právě tehdy, když se při libovolném virtuálním posunutí obě práce rovnají.

Výhoda tohoto tvaru je stejná jako v případové studii. Vystupují v něm jen první derivace posunutí, a proto můžeme posunutí aproximovat po částech lineárními funkcemi.

**Diskretizace**

Těleso (ve 2D stěnu) rozdělíme na trojúhelníky. Každá složka posunutí bude spojitá funkce, lineární na každém trojúhelníku, a zapíšeme ji jako součet stříšek vynásobených hodnotami v uzlech, $u_h=\sum_i u_i\varphi_i$, $v_h=\sum_i v_i\varphi_i$. Neznámými jsou posunutí $u_i$, $v_i$ ve všech uzlech, ve 2D jsou to dvě čísla na uzel, ve 3D tři.

Na jednom trojúhelníku s vrcholy $1,2,3$ je posunutí lineární a jeho parciální derivace jsou konstantní. Deformace je tedy na trojúhelníku konstantní a lze ji zapsat jako součin matice s vektorem posunutí vrcholů,

$$\vec\varepsilon=\begin{pmatrix}\varepsilon_x\\\varepsilon_y\\\gamma_{xy}\end{pmatrix}=\begin{pmatrix}b_1&0&b_2&0&b_3&0\\0&c_1&0&c_2&0&c_3\\c_1&b_1&c_2&b_2&c_3&b_3\end{pmatrix}\begin{pmatrix}u_1\\v_1\\u_2\\v_2\\u_3\\v_3\end{pmatrix}=B\,\vec u_e,$$

kde $b_i=\frac{\partial\varphi_i}{\partial x}$ a $c_i=\frac{\partial\varphi_i}{\partial y}$ jsou konstantní derivace stříšek. Matice $B$ je diskrétní podobou geometrických vztahů {eq}`mk5`. Dosazením do {eq}`mk12` dostane trojúhelník s obsahem $A_e$ a tloušťkou $t$ příspěvek k matici soustavy

$$K_e=t\,A_e\,B^TDB.$$ (mk13)

Je to matice typu $6\times6$. V 1D by stejný vzorec dal matici prvku $\frac{EA}h\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ z případové studie.

Další postup je přesně stejný jako u nosníku v případové studii.

1. **Sestavení.** Matice prvků se přičtou na řádky a sloupce odpovídající neznámým v jejich vrcholech. Vznikne řídká symetrická *matice tuhosti* $K$. Do vektoru $\vec f$ se zapíší síly působící v uzlech.
2. **Okrajové podmínky.** Z matice a vektoru pravých stran se vyškrtnou řádky a sloupce neznámých s předepsaným nulovým posunutím. Bez tohoto kroku by matice byla singulární, protože posunutí a otočení tělesa jako celku nevyvolá žádnou deformaci.
3. **Řešení soustavy** $K\vec u=\vec f$ dá posunutí všech uzlů.
4. **Dopočet napětí.** Pro každý trojúhelník spočítáme deformaci $\vec\varepsilon=B\vec u_e$ a napětí $\vec\sigma=DB\vec u_e$. Napětí jsou na trojúhelnících konstantní, a proto se zobrazují obarvením trojúhelníků.

Materiál vystupuje jen v matici $D$ ve vzorci {eq}`mk13`. Změnit izotropní materiál na ortotropní nebo pootočit vlákna znamená jen dosadit jinou matici $D$, postup se nezmění. To je jeden z důvodů, proč je metoda konečných prvků tak univerzální.

**Jádro výpočtu v Pythonu**

```python
def B_matice(p):                  # p = souřadnice tří vrcholů trojúhelníku
    (x1, y1), (x2, y2), (x3, y3) = p
    A2 = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)   # dvojnásobek obsahu
    b = np.array([y2 - y3, y3 - y1, y1 - y2]) / A2       # derivace stříšek podle x
    c = np.array([x3 - x2, x1 - x3, x2 - x1]) / A2       # derivace stříšek podle y
    B = np.zeros((3, 6))
    B[0, 0::2], B[1, 1::2] = b, c
    B[2, 0::2], B[2, 1::2] = c, b
    return B, A2 / 2

K = np.zeros((2 * len(uzly), 2 * len(uzly)))
for t in trojuhelniky:                                   # sestavení
    B, A = B_matice(uzly[t])
    idx = np.ravel(np.column_stack([2 * t, 2 * t + 1]))  # neznámé u, v ve vrcholech
    K[np.ix_(idx, idx)] += tloustka * A * B.T @ D @ B
u[volne] = np.linalg.solve(K[np.ix_(volne, volne)], f[volne])
```

````

(pr-soustavy-police-v-metode-konecnych-prvku)=
## Police v metodě konečných prvků

Polici s rozpětím $800\,\mathrm{mm}$, šířkou $250\,\mathrm{mm}$ a tloušťkou $18\,\mathrm{mm}$, s modulem $E=2500\,\mathrm{MPa}$ a zatížením $0{,}3\,\mathrm N/\mathrm{mm}$ jsme rozdělili na trojúhelníky s lineárním posunutím. Poissonovo číslo jsme zvolili $0{,}3$. Podle vzorce je průhyb $5{,}27\,\mathrm{mm}$.

|Vrstev prvků přes tloušťku|Trojúhelníků|Neznámých|Průhyb|Rozdíl proti vzorci|
|---:|---:|---:|---:|---:|
|1|40|81|0,60 mm|−89 %|
|2|160|243|1,77 mm|−66 %|
|4|640|807|3,52 mm|−33 %|
|8|2 560|2 895|4,69 mm|−11 %|
|16|10 240|10 911|5,12 mm|−3 %|
|32|40 960|42 303|5,23 mm|−1 %|

```{figure} police_mkp.png
Nahoře police se sítí o osmi vrstvách prvků, obarvená podle napětí ve směru délky. Dole průhyb v závislosti na hustotě sítě.
```

Výpočet provedl skript {download}`police_mkp.py <police_mkp.py>`. Plyne z něj několik poučení.

* **Hrubá síť je příliš tuhá.** Trojúhelník s lineárním posunutím se neumí ohnout, jen natáhnout a zkosit. S jednou vrstvou prvků vyšel průhyb devětkrát menší. Výsledek přitom vypadá na obrázku úplně normálně.
* **Zjemňujeme, dokud se výsledek nepřestane měnit.** Mezi posledními dvěma sítěmi je rozdíl asi $2\,\%$, a to už stačí.
* **Volba prvku je důležitá.** Pro desky a nosníky mají programy speciální prvky, které umějí ohyb, a ty dají dobrý výsledek i na velmi hrubé síti. Trojúhelníky s jedinou vrstvou do ohýbané desky nepatří.
* **Napětí** vychází uvnitř krajních prvků nejvýše $1{,}77\,\mathrm{MPa}$, ručně jsme na povrchu dostali $1{,}78\,\mathrm{MPa}$.

Hodnota $1{,}8\,\mathrm{mm}$ z úvodní otázky je tedy výsledek sítě se dvěma vrstvami. Věřit máme ručnímu výpočtu.

### Vliv podepření

Síť s šestnácti vrstvami jsme ponechali a změnili jsme jen podepření.

|Podepření konců|Průhyb|
|:---|---:|
|volně položená, jeden konec se může posouvat|5,12 mm|
|spodní hrany obou konců se nemohou posunout ani vodorovně|2,16 mm|
|oba konce pevně vetknuté|1,03 mm|

Druhá varianta vypadá v programu skoro stejně jako první. Stačí na obou koncích zaškrtnout i vodorovný směr. Police se pak chová jako mělký oblouk zapřený mezi stěny a vyjde méně než poloviční průhyb. Žádná síť takovou chybu neopraví. Skutečná police položená na kolících má blíž k první variantě.

```{admonition} Otázka
:class: tip
Zjemnili jste síť a průhyb vzrostl o $20\,\%$. Můžete výsledek odevzdat?
```

```{admonition} Odpověď
:class: dropdown
Ne. Tak velká změna znamená, že síť byla příliš hrubá a ani nová nemusí stačit. Zjemňujeme dál, dokud změna neklesne na několik procent. V naší tabulce změnil přechod ze čtyř na osm vrstev průhyb o třetinu a ani osm vrstev ještě nestačilo.
```

### Kontrola výsledku

Než výsledku uvěříte, projděte pět otázek.

1. **Tvar deformace.** Prohýbá se výrobek tam, kam má, a drží v místech podepření?
1. **Řád.** Souhlasí výsledek s ručním odhadem na zjednodušeném tvaru?
1. **Síť.** Změní se výsledek po zjemnění jen o několik procent?
1. **Rovnováha.** Je součet sil v podporách roven zatížení? U naší police je zatížení $0{,}3\cdot800=240\,\mathrm N$, na každou podporu tedy připadá $120\,\mathrm N$.
1. **Napětí v ostrých rozích.** Roste s každým zjemněním? Ve vnitřním rohu bez zaoblení růst nepřestane. Není to chyba výpočtu, ale vlastnost modelu.

Podrobnější odvození metody najdete v rozšiřující kapitole [Metoda konečných prvků](../mkp/index.md).

(pr-soustavy-simulace-deformace-dreveneho-nosniku)=
````{prf:algorithm} Ukázka: deformace dřevěného nosníku
:class: dropdown

Spočítáme průhyb smrkového trámu průřezu $10\times20\,\mathrm{cm}$, který je prostě podepřen na obou koncích a uprostřed rozpětí zatížen silou $F=5\,\mathrm{kN}$. Trám budeme modelovat jako stěnu v rovině $xy$ s rovinnou napjatostí, osa $x$ vede podél trámu. Stěnu rozdělíme na čtverce o straně $1$ až $2\,\mathrm{cm}$ a každý čtverec na dva trojúhelníky. Úloha má podle rozpětí přibližně $4\,200$ až $4\,400$ neznámých. Porovnáme tři materiály:

1. izotropní materiál s $E=10\,\mathrm{GPa}$ a $\nu=0{,}3$, tedy $G=3{,}8\,\mathrm{GPa}$,
2. smrk s vlákny podél osy trámu (matice $D$ z volitelného obsahu o rovinné napjatosti v přednášce [Napětí a deformace](../mechanika/index.md)),
3. smrk s vlákny skloněnými o $30^\circ$ (matice $D_{xy}$ z volitelného obsahu o skloněných vláknech tamtéž).

Výsledky porovnáme s teorií nosníků. *Bernoulliho teorie* (rovnice z případové studie) předpokládá, že průřezy zůstávají kolmé na osu, a zanedbává tedy smykovou deformaci. Dává průhyb uprostřed $w=\frac{FL^3}{48EI}$. *Timošenkova teorie* přidává člen vyjadřující zkosení průřezů,

$$w=\frac{FL^3}{48EI}+\frac{FL}{4\kappa GA},\qquad \kappa=\frac56.$$

První člen roste se třetí mocninou rozpětí, druhý jen s první mocninou. U dlouhých nosníků proto smyk nehraje roli, u krátkých ano, a to tím více, čím menší je $G$.

\iffalse

```{figure} ../mechanika/obr_nosnik.png
Krátký nosník (rozpětí $1\,\mathrm m$) pro tři materiály. Deformovaná síť je obarvena podle napětí $\sigma_x$ ve směru osy, šedě je nedeformovaný tvar. Pro všechny tři materiály je použito stejné zvětšení deformace. Pro přehlednost je zobrazena hrubší síť $50\times 10$ čtverců než ve výpočtech pro tabulku, průhyby se proto mírně liší.
```

\fi

| Rozpětí | Materiál | MKP | Bernoulli | Timošenko |
|---|---|---|---|---|
| $4\,\mathrm m$ | izotropní | 9,74 mm | 10,00 mm | 10,08 mm |
| $4\,\mathrm m$ | smrk, vlákna podél osy | 10,27 mm | 10,00 mm | 10,50 mm |
| $4\,\mathrm m$ | smrk, vlákna skloněná o $30^\circ$ | 42,45 mm | – | – |
| $1\,\mathrm m$ | izotropní | 0,173 mm | 0,156 mm | 0,176 mm |
| $1\,\mathrm m$ | smrk, vlákna podél osy | 0,277 mm | 0,156 mm | 0,281 mm |
| $1\,\mathrm m$ | smrk, vlákna skloněná o $30^\circ$ | 0,745 mm | – | – |

Co z výpočtu vyčteme:

* **Napětí.** Ve všech případech jsou horní vlákna tlačena a dolní tažena, uprostřed výšky je napětí $\sigma_x$ nulové (neutrální osa). Největší napětí je uprostřed rozpětí pod silou. Největší napětí je asi $2\,\mathrm{MPa}$ u krátkého a $7{,}5\,\mathrm{MPa}$ u dlouhého nosníku, tedy hluboko pod pevností smrku v ohybu (řádově $70\,\mathrm{MPa}$). Podle teorie nosníků je největší napětí $\frac{FL}4\big/\frac{bh^2}6$. U krátkého nosníku vychází MKP o něco vyšší, protože v blízkosti síly se namáhání nedá popsat jednoduchou teorií nosníků.
* **Dlouhý nosník.** Výsledky MKP souhlasí s teorií nosníků. Smyk přidává k průhybu izotropního nosníku jen $1\,\%$ a u smrku $5\,\%$. Pro dlouhé nosníky tedy stačí jednoduchá Bernoulliho teorie s modulem pružnosti $E_L$ a ostatní materiálové konstanty dřeva nehrají roli.
* **Krátký nosník.** U izotropního materiálu zvětší smyk průhyb o $12\,\%$, u smrku o $80\,\%$. Bernoulliho teorie by průhyb krátkého dřevěného nosníku výrazně podcenila. To je přímý důsledek malého modulu pružnosti ve smyku $G_{LR}$. Výsledky MKP jsou o $1{,}5$ až $3{,}5\,\%$ menší než podle Timošenkovy teorie. To je zčásti chyba sítě (lineární trojúhelníky jsou v ohybu tužší než skutečnost, jak je vidět v případové studii) a zčásti zjednodušení samotné Timošenkovy teorie.
* **Skloněná vlákna.** Při sklonu vláken $30^\circ$ je nosník více než čtyřikrát poddajnější. To odpovídá poklesu modulu pružnosti $E_x$ z $10$ na $2{,}3\,\mathrm{GPa}$. Na obrázku je také vidět, že deformace už není symetrická. Kvůli nenulovým prvkům mimo diagonálu matice $D_{xy}$ se nosník při ohybu zároveň zkosí. Na tento případ už jednoduchá teorie nosníků nestačí, metoda konečných prvků jej však zvládne bez jakékoliv změny postupu.

\iffalse

```{figure} ../mechanika/obr_pruhyby.png
Vlevo průhyb uprostřed rozpětí vztažený k průhybu podle Bernoulliho teorie. Vpravo průhyb krátkého nosníku v závislosti na sklonu vláken (výpočet na hrubší síti $50\times10$ čtverců). Pro vlákna kolmá na osu nosníku je průhyb sedmkrát větší než pro vlákna podél osy.
```

\fi

Ve skutečném trámu jsou vlákna skloněná jen místy, například v okolí suku, a sklon se mění od místa k místu. V metodě konečných prvků to není problém. Každý trojúhelník může mít vlastní matici $D$ podle místního sklonu vláken. Podobně je možné modelovat lepené lamelové nosníky, ve kterých se střídají lamely s různými vlastnostmi, nebo překližku, kde jsou vlákna sousedních vrstev na sebe kolmá.

Ve 3D se těleso rozdělí na čtyřstěny, v každém uzlu jsou tři neznámé posuny, matice $B$ je typu $6\times12$ a matice $D$ je ortotropní matice $6\times 6$ s devíti konstantami. Jinak se postup nemění. Výsledek takového výpočtu ukazuje následující obrázek. Pro dřevo se navíc často uvažuje nelineární chování materiálu při velkém zatížení. Výpočet se pak provádí postupně po malých přírůstcích zatížení a v každém kroku se řeší soustava lineárních rovnic, jak bylo zmíněno v rozšiřujícím textu k přednáškám o derivacích.

\iffalse

```{figure} ../derivace_III/nosnik_3bodovy.png
Trojrozměrný model tříbodového ohybu nosníku. Barevně je napětí ve směru osy nosníku.
```

\fi

* Metoda konečných prvků vychází z principu virtuálních prací. Matice prvku je $tA\,B^TDB$, materiál vstupuje jen v matici $D$, a proto lze stejným programem počítat izotropní i anizotropní materiál.
* U krátkých dřevěných nosníků je smyková deformace významná a jednoduchá teorie nosníků průhyb podceňuje.

````

## Co jsme se naučili za semestr

|Otázka|Nástroj|Přednáška|
|:---|:---|---:|
|Jak rychle se to mění?|derivace|1|
|Co udělá odchylka rozměru?|lineární aproximace, parciální derivace|2|
|Který rozměr je nejlepší?|extrém funkce|3|
|Jaký je součet malých příspěvků?|integrál|4, 5|
|Proč je profil tuhý?|kvadratický moment|6|
|Jak se děj vyvíjí v čase?|diferenciální rovnice|7|
|Jak popsat otočení a tvar?|matice|8|
|Které směry jsou významné?|vlastní vektory|9|
|Co když materiál závisí na směru?|gradient a tenzor|10|
|Kudy teče teplo a voda?|divergence a bilance|11|
|Kde se to poruší?|tenzor napětí|12|
|Jak to spočítat pro skutečný tvar?|soustava rovnic, konečné prvky|13|

Police prošla celým semestrem. Zjistili jsme, že je citlivá hlavně na rozpětí a tloušťku, odvodili jsme její průhyb $5{,}3\,\mathrm{mm}$, lištou jsme ho snížili na $0{,}9\,\mathrm{mm}$, ověřili jsme, že napětí $1{,}8\,\mathrm{MPa}$ nehrozí zlomením, a nakonec jsme ručním výpočtem zkontrolovali simulaci. Pokaždé šlo o stejné kroky: popsat situaci rovnicí, vyřešit ji a posoudit, zda výsledek dává smysl. Prostřední krok dnes často udělá počítač, první a poslední ne.

## Shrnutí, hlavní myšlenky

https://youtu.be/aeUs2y2QrRw

* Řada numerických metod pro řešení modelů založených na matematickém modelování fyzikálních zákonů se v nějaké fázi redukuje na řešení soustav lineárních rovnic. Kromě toho se se soustavami lineárních rovnic setkáváme při hledání vlastních směrů matic, což je důležité pro matice reprezentující materiálové charakteristiky. 
* Ukázali jsme si tři různé formulace soustav lineárních rovnic, klasickou pomocí rovnic, vektorovou pomocí jedné vektorové rovnice a maticovou pomocí jediné maticové rovnice a jediné maticové operace, maticového součinu. 
* Ukázali jsme si, že v případě známé inverze k matici soustavy se řešení redukuje na součin inverzní matice s maticí pravých stran.
* Kromě možnosti využít inverzní matici jsme si ukázali další metody řešení.
* Diskretizace nahradí neznámou funkci hodnotami v uzlech. Z rovnice pro materiál vznikne soustava $AX=B$.
* Velké soustavy se řeší iteračně. Jacobiho metoda opakovaně dosazuje poslední odhad do pravých stran.
* Metoda konečných prvků skládá matici tuhosti výrobku z malých příspěvků jednotlivých prvků.
* Výsledek závisí na síti, materiálu, podepření a zatížení. Správné podepření je stejně důležité jako správné rozměry.
* Hrubá síť může průhyb výrazně podcenit. Výsledek kontrolujeme zjemněním a ručním odhadem.

Další využití soustav lineárních rovnic najdete v případových studiích věnovaných [akustickému tomografu](../tomograf/index.md) a [metodě konečných prvků](../mkp/index.md).

**Ke zkoušce** si odneste zápis soustavy jedním maticovým součinem, řešení pomocí inverzní matice včetně podmínky, kdy inverzní matice existuje, a inverzní matici k diagonální matici. Pro práci se simulacemi se hodí umět dva kroky Jacobiho metody, význam pojmů prvek, uzel, síť a matice tuhosti, seznam vstupů simulace a způsoby, jak výsledek zkontrolovat.

(pisemky-soustavy)=
### Otázky z písemek

1. Zapište pomocí jednoho maticového součinu soustavu lineárních rovnic $$\begin{aligned}3x_1-x_2&=4\\x_1+2x_2&=-1\end{aligned}$$
1. Zapište pomocí maticového součinu soustavu $$\begin{aligned}x_1+7x_2&=1\\2x_1+4x_2&=-1\end{aligned}$$ Vysvětlete, co je to inverzní matice a jak by se dala použít pro práci s touto soustavou.
1. Maticový součin můžeme použít ke studiu soustav lineárních rovnic. Vysvětlete, jak je možné využít inverzní matici, a uveďte alespoň jednu dostatečnou podmínku, aby tato inverzní matice existovala.
1. V iterační metodě pro řešení soustav lineárních rovnic využíváme toho, že určit inverzní matici k diagonální matici je snadné. Jak tedy vypadá inverzní matice k diagonální matici?

```{admonition} Odpovědi
:class: dropdown
1. $\begin{pmatrix}3&-1\\1&2\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}4\\-1\end{pmatrix}$.
1. $\begin{pmatrix}1&7\\2&4\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}1\\-1\end{pmatrix}$. Inverzní matice $A^{-1}$ je matice, pro kterou je $A^{-1}A=AA^{-1}=I$. Zde $\det A=4-14=-10\neq0$, inverzní matice tedy existuje. Vynásobíme jí soustavu zleva a dostaneme $X=A^{-1}B$. Řešením je $x_1=-1{,}1$ a $x_2=0{,}3$.
1. Soustavu zapíšeme ve tvaru $AX=B$. Po vynásobení inverzní maticí zleva je $X=A^{-1}B$. Inverzní matice ke čtvercové matici $A$ existuje, je-li $\det A\neq0$. Řešení je potom jediné.
1. Je také diagonální a na diagonále má převrácené hodnoty původních čísel.
```

### Kontrolní otázky

1. Které vstupy simulace potřebuje?
1. Výsledek se po zjemnění sítě změnil o $20\,\%$. Co to znamená?
1. Jak poznáte špatně zadané podepření?
1. Proveďte dva kroky Jacobiho metody pro soustavu $4x+y=9$, $x+3y=5$ z nulového odhadu. Konverguje metoda?
1. Proč program ohlásí chybu, když zapomeneme výrobek podepřít?

```{admonition} Odpovědi
:class: dropdown
1. Tvar a síť, materiálové konstanty (u dřeva i směr vláken), podepření a zatížení.
1. Síť je příliš hrubá. Je třeba ji zjemňovat, dokud se výsledek téměř nemění.
1. Zobrazíme zvětšenou deformaci a sledujeme, zda se podepřená místa chovají jako ve skutečnosti. Porovnáme průhyb s ručním odhadem a reakce v podporách se zatížením.
1. Iterujeme $x=\frac{9-y}4$, $y=\frac{5-x}3$. První krok dá $x=2{,}25$, $y\approx1{,}67$, druhý $x\approx1{,}83$, $y\approx0{,}92$. Metoda konverguje, protože $4>1$ a $3>1$. Přesné řešení je $x=2$, $y=1$.
1. Těleso se může volně posunout nebo otočit, aniž by se deformovalo. Řešení proto není jediné a matice tuhosti nemá inverzní matici.
```
