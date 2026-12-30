# Derivace funkce

```{admonition} Motivace
* Seznámíme se s pojmem derivace funkce. Tento pojem umožňuje u měnící se veličiny určovat, jak rychle se tato veličina mění. Zatímco v případě rovnoměrné změny je problematika rychlosti triviální a řešitelná středoškolskými prostředky, v případě změny jejíž rychlost akceleruje nebo klesá je nutné zapojit zcela nový aparát, nazývaný infinitezimální počet. Derivace je jeho prvním představitelem. S dalším, integrálem, se setkáme později.
* Ze střední školy je student zvyklý na to, že si má osvojit dovednosti, jak se to počítá. Pro nás je však už důležité si uvědomit, že vůbec nějak dokážeme zachytit rychlost změny. Že s tím dokážeme pracovat, že například dokážeme pomocí těchto pojmů naformulovat fyzikální zákony pracující s rychlostmi změn. A věřte či ne, takové jsou skoro všechny. V podstatě celá středoškolská fyzika je postavena na studiu veličin, měnících se konstantní rychlostí. S tím se dá modelovat mnoho dějů okolo nás, ale pro hlubší poznání světa je to žalostně málo. Derivace umožní pracovat s libovolnými rychlostmi změn. Nesoustřeďte se proto na počítání, soustřeďte se na význam a využití. Soustřeďte se na rozpoznání kontextu, ve kterém problematiku studujeme. 
* Po přečtení přednášky byste měli mít v hlavě vybudovanou spojnici mezi derivací a rychlostí. Pokud se ve slovním popisu děje mluví o rychlosti, v matematickém modelu tato rychlost figuruje prostřednictvím derivace. 
* Ve výrobě nábytku se s rychlostí změny setkáme například při chladnutí dílce vyjmutého z lisu, při sušení dřeva nebo při posuzování, kde je zatížená noha stolu nejvíc namáhána.
* V designu derivace popisuje sklon tvaru. Umožní navrhnout oblou hranu nebo opěradlo tak, aby na sebe části navazovaly bez zlomu, a odhadnout, jak citlivě reaguje nastavitelný výrobek, například skládací stolek.
```

https://youtu.be/yMcaw_J6MKE

## Funkce

https://youtu.be/eNOiuvZ8sas

\iffalse

<div class='obtekat'>

```{figure} strom_vitr.jpg
Strom je z mechanického hlediska také nosník. Svislý a velmi komplikovaný. Zdroj: pixabay.com
```

</div>

\fi

Při hlubším než povrchním studiu libovolného systému nás zajímají veličiny spojené se studovaným problémem a vztahy mezi těmito veličinami. Tyto vztahy jsou zprostředkovávány funkcemi. Jako příklad si představme nosník vetknutý do země a na konci zatížený vodorovnou silou $F$. Deformace nosníku $\delta$ na konci (skalární veličina) souvisí s velikostí zatěžující síly (skalární veličina). Pro studium problému je vhodné mít převodní pravidlo, které pro každé zatížení udává deformaci. Toto pravidlo bude z matematického úhlu pohledu funkce (funkce jedné proměnné). Může mít například formu
$$\delta=\frac 1k F,$$
kde $k$ je konstanta pro daný nosník (tuhost).

Na řadu použití stačí intuitivní chápání funkce i jejích vlastností. Někdy je však potřeba si myšlenky zpřesnit a plně formalizovat. V následujícím představíme definici funkce, rozdělíme funkce na rostoucí, klesající a ostatní a ukážeme si využití těchto vlastností. 

## Funkce jedné proměnné

```{prf:definition} Funkce jedné proměnné
:nonumber:
Buďte $A$ a $B$ neprázdné podmnožiny množiny reálných čísel.  Pravidlo
$f$, které každému prvku množiny $A$ přiřadí jediný prvek množiny $B$
se nazývá *funkce* (přesněji: *reálná funkce jedné reálné proměnné*).
Zapisujeme $f:A\to B$.  Skutečnost, že prvku $a\in A$ je přiřazen
prvek $b\in B$ zapisujeme $f(a)=b$. Přitom říkáme, že $b$ je *obrazem
prvku* $a$ při zobrazení $f$, resp. že $a$ je *vzorem prvku* $b$ při
zobrazení $f$.
```

```{prf:remark} Terminologie
:nonumber: 
Množina $A$ z definice funkce se nazývá *definiční obor funkce $f$*.
Označujeme $\mathrm D(f)$ (resp.  $\mathrm{Dom}(f)$). Je-li $M$
podmnožina definičního oboru, definujeme množinu $f(M)$ jako množinu
všech obrazů bodů množiny $M$. Množina $f(\mathrm{Dom}(f))$ se
nazývá *obor hodnot funkce $f$*.  Označujeme $\mathrm H(f)$ (resp.
$\mathrm{Im}(f)$).

Je-li $y=f(x)$ nazýváme proměnnou $x$ též *nezávislou proměnnou* a
proměnnou $y$ *závislou proměnnou*.  *Grafem* funkce rozumíme množinu
všech uspořádaných dvojic $[x,y]\in\mathbb R^2$ s vlastností $y=f(x)$.
```

## Přímá a nepřímá úměrnost

Je to až k nevíře, ale k popisu obrovského množství dějů stačí čtyři základní operace: sčítání, odčítání, násobení a dělení. Vzhledem k požadavku na konzistenci fyzikálních jednotek se nejčastěji setkáváme s násobením a dělením a proto funkce pracující s těmito operacemi mají výsadní postavení. Takové, že si vysloužily pojmenování běžně užívané i mezi nematematiky: přímá a nepřímá úměrnost. Je to formální popis situace, kdy souvislost mezi dvěma veličinami je zprostředkována násobením konstantou (přímá úměrnost), nebo kdy je násobením konstantou zprostředkována souvislost mezi jednou veličinou a převrácenou hodnotou druhé veličiny.

```{prf:definition} Přímá a nepřímá úměrnost
:nonumber:
Veličina $y$ je *přímo úměrná* veličině $x$ jestliže existuje konstanta $k$ taková, že platí $$y=kx.$$ 
Veličina $y$ je *nepřímo úměrná* veličině $x$ jestliže existuje konstanta $k$ taková, že platí $$y=\frac kx.$$
```

```{prf:remark}
:nonumber:
Je-li veličina $y$ úměrná veličině $x$, píšeme $$y\sim x\text{ nebo }y\propto x.$$ Je-li navíc konstanta úměrnosti blízká jedničce, tj. $x$ a $y$ jsou blízké, píšeme $$y\approx x.$$ Pro nepřímou úměrnost píšeme podobně $y\sim \frac 1x$, $y\propto \frac 1x$ a $y\approx \frac 1x$ s využitím toho, že nepřímá úměrnost je vlastně přímá úměrnost pro převrácenou hodnotu.
```

\iffalse

<div class='obtekat'>

```{figure} strom_vitr2.jpg
Některé stromy se při pohybu chovají spíše jako kyvadlo, jiné spíše jako nosník. Poznáme to podle toho, jaká veličina je ve vztahu úměrnosti s frekvencí vlastních kmitů (obecněji a více odborně mluvíme o korelaci veličin). Porozumění dynamické odezvě stromů umožní například lépe posuzovat bezpečnost stromů v městském prostředí. Zdroj: pixabay.com, Jan-Mallander.
```

</div>

\fi

**Příklad.**

* Při pohybu konstantní rychlostí je dráha $s$ úměrná času $t$. Příslušnou konstantou úměrnosti je rychlost $v$, tj. $s=vt$. Pro $t=1$ je dráha $s$ přímo rovna konstantě úměrnosti $v$. Proto můžeme konstantu úměrnosti reprezentovat jako dráhu za jednotku času. Takto rychlost i chápeme a v tomto smyslu čteme i její jednotku. Nečteme "kilometrů lomeno hodin" ale "kilometrů za hodinu".
* Při pohybu po předem stanovené dráze $s$ je čas nepřímo úměrný rychlosti $v$. Platí $t=\frac sv$. Konstantou úměrnosti je dráha $s$. Pro $v=1$ je čas přímo roven dráze. Proto je možno konstantu úměrnosti slovně vyjádřit tak, že udává čas, který je nutný pro projetí příslušné dráhy jednotkovou rychlostí.
* Při periodickém pohybu je frekvence $f$ nepřímo úměrná periodě $T$. Příslušnou konstantou úměrnosti je jednička, tj. $f=\frac 1T$.
* Objem $V$ koule o poloměru $r$ je přímo úměrný třetí mocnině poloměru. Existuje tedy konstanta $k$ taková, že platí $V=k r^3$. Pro $r=1$ je objem $V$ přímo roven konstantě $k$. Konstanta $k$ proto vyjadřuje objem koule jednotkového poloměru. Protože objem koule jednotkového poloměru je $\frac 43 \pi$ učí se žáci v matematice rovnou vzorec $V=\frac 43 \pi r^3$.
* Dynamická odezva stromů ve větru je častým námětem mnoha vědeckých prací.
  Souhrnná studie [Jackson, T. et al (2021) The motion of trees in the wind: a
  data synthesis.
  Biogeosciences.](https://bg.copernicus.org/preprints/bg-2020-427/) tvrdí, že v
  některých případech (zpravidla listnáče v lese) je základní frekvence
  vlastních kmitů stromů nepřímo úměrná odmocnině výšky, což je vztah známý pro
  kyvadlo. $$f=\frac 1T \sim \frac 1{\sqrt H}.$$ U jiných stromů (zpravidla
  jehličnaté stromy) je základní frekvence přímo úměrná průměru $d$ a nepřímo
  úměrná druhé mocnině výšky $H$, tj. $$f=\frac 1T\sim \frac{d}{H^2}.$$ Tento
  vztah je znám pro nosníky. Existence dvou různých vztahů ukazuje, že pro některé stromy je pro
  dynamické vlastnosti dominantní hmota v koruně, pro jiné stromy hmota podél
  kmene.
* Síla působící na těleso ve vzdálenosti $r$ od planety je dána vztahem $F=\frac{k}{r^2}$, kde $k$ je konstanta úměrnosti (závislá na hmotnosti planety i tělesa). Toto můžeme slovně vyjádřit tak, že síla je nepřímo úměrná druhé mocnině vzdálenosti. Pro $r$ rovno jedné je síla $F$ přímo rovna konstantě $k$. Konstanta úměrnosti $k$ proto udává sílu působící na těleso v jednotkové vzdálenosti od planety.

\iffalse

```{prf:proof} Vyzkoušejte si, jestli umíte přečíst výraz s přímou úměrností a jestli mu i naopak umíte dát matematickou podobu.


`ww2:problems/precalculus/umernost_slovne.pg`

`ww2:problems/precalculus/umernost_vzorcem.pg`


```

\fi

## Monotonie funkce

V následující definici jsou nejdůležitější pojmy
rostoucí a  klesající funkce. Názorně
řečeno, jsou to funkce které zachovávají (rostoucí) nebo obracejí
(klesající) směr nerovnosti při aplikaci funkce na obě strany
nerovnice.

```{prf:definition} Monotonie funkce
:nonumber:
Nechť $f$ je funkce a $M\subseteq \mathrm{Dom}(f)$ podmnožina definičního oboru   funkce $f$.

* Řekneme, že funkce $f$ je na množině $M$ *rostoucí*
 jestliže pro každé $x_1, x_2\in M$ s vlastností $x_1<x_2$, platí
 $f(x_1)<f(x_2)$.
 * Řekneme, že funkce $f$ je na množině $M$ *klesající*
 jestliže pro každé $x_1, x_2\in M$ s vlastností $x_1<x_2$, platí
 $f(x_1)>f(x_2)$.
 * Řekneme, že funkce $f$ je na množině $M$ *(ryze) monotonní*
 je-li buď rostoucí, nebo klesající na $M$.

Nespecifikujeme-li množinu $M$, máme na mysli, že uvedená vlastnost platí na celém definičním oboru funkce $f$.
```

```{prf:remark} Monotonie z hlediska řešitelnosti nerovnic
:nonumber:
Je-li funkce $f$ rostoucí nebo klesající, je i prostá a nerovnice uvedené v předchozí definici jsou dokonce ekvivalentní. Můžeme tedy na obě strany nerovnice aplikovat tutéž rostoucí funkci, nebo rostoucí funkci z obou stran nerovnice vynechat.

* Je-li $f$ rostoucí, platí $$x_1\leq x_2 \iff f(x_1)\leq f(x_2).$$
* Je-li $f$ klesající, platí $$x_1\leq x_2 \iff f(x_1)\geq f(x_2).$$
* Stejné vztahy platí i pro ostré nerovnosti.
```

Tyto poučky použijeme vždy, když rozvažujeme, zda můžeme k oběma
stranám nerovnice přičíst stejné číslo (můžeme), zda můžeme obě strany
nerovnice vynásobit stejným nenulovým číslem (můžeme, ale pokud
násobíme záporným číslem, obrací se směr nerovnosti), zda můžeme obě
strany nerovnice logaritmovat logaritmem o stejném základě (můžeme,
ale v případě logaritmu a základě menším než $1$ se obrací směr
nerovnosti), umocnit (nemůžeme, leda bychom měli dodatečnou informaci
například o tom, že obě strany nerovnice jsou kladné nebo obě strany
nerovnice jsou záporné) apod. Takových situací je mnoho a protože není
v lidských silách si všechny pamatovat, stačí je mít spojeny s
definicí rostoucí a klesající funkce.

````{prf:algorithm} Využití monotonie k práci s nerovnostmi
:class: dropdown

**Příklad (užitečnost monotonie při práci s nerovnicemi).** Funkce $\ln x$ a $\sqrt x$ jsou rostoucí a proto z nerovnic $$\ln x>\ln 6$$ a $$\sqrt x>\sqrt 6$$ plyne $$x>6.$$ Zejména v druhém případě je nutné si uvědomit, že používáme definici rostoucí funkce a skutečnost, že nezápornost obou stran nerovnice zajišťuje, že pracujeme na intervalu kladných hodnot $x$, kde je druhá mocnina rostoucí funkce. Nestačí říct, že umocňujeme obě strany nerovnice, jak by někdo mohl tento krok dezinterpretovat. Umocněním obou stran nerovnice se obecně může změnit obor pravdivosti, proto tato operace u nerovnic není povolena. Na celém svém definičním oboru totiž druhá mocnina rostoucí není. 

**Příklad (nerovnice obsahující nemonotonní funkce).** Funkce $\frac 1x$ a $y=x^2$ nejsou ani rostoucí ani klesající a proto z žádné z nerovností
$$\frac 1x \leq \frac 15$$
a
$$x^2 \leq 5^2$$
neplyne ani $x\leq 5$ ani $x\geq 5$. Tento příklad ukazuje, že nerovnice obsahující nemonotonní funkce jsou v obecném případě složitější, protože nemůžeme využít speciálních vlastností monotonních funkcí. Někdy však není nutné pracovat na celém definičním oboru, ale je možno definiční obor zúžit na množinu, kde funkce již monotonní je. Například funkce $\sqrt x$ nabývá nezáporných hodnot a funkce $\frac 1x$ je klesající na $(0,\infty)$. Proto z nerovnosti 
$$\frac 1{\sqrt x} \leq \frac 15$$
plyne 
$$\sqrt x\geq 5=\sqrt {25}.$$ 
Druhá mocnina je na intervalu $(5,\infty)$ rostoucí a proto odsud plyne dále $$x\geq 25.$$

````

## Přípravné úvahy pro zavedení derivace

https://youtu.be/e4bnDYi5nkc


\iffalse

### Různé pojetí rychlosti

<div class='obtekat'>

```{figure} rychlost.jpg
Rychlost chápeme v různých kontextech. Podle kontextu se mění i jednotky, ve kterých rychlost určujeme.  Zdroj: pixabay.com
```

</div>

Budeme se zajímat o to, jak rychle se mění funkční hodnoty v čase nebo při změnách vstupních dat. V souvislosti s obrázkem nás může napadnout mnoho významů pojmu rychlost. 

* Jakou rychlost (v kilometrech za hodinu) může automobil vyvinout?
* Jak rychle (v kilometrech za hodinu za sekundu) automobil zrychluje?
* Jak rychle (v metrech na kilometr za hodinu) se prodlužuje brzdná dráha při zvyšující se rychlosti?
* Jak rychle (v tisících kilometrů na kilopascal) klesá životnost pneumatik při přehuštění?
* Jak rychle (v litrech na 100 kilometrů na kilometr za hodinu) roste spotřeba auta při vyšší průměrné cestovní rychlosti?
* Jak rychle (v tisících Kč na automobil) rostou náklady výrobce automobilů při zvyšování produkce?

\fi

### Průměrná rychlost a okamžitá rychlost

\iffalse

<div class='obtekat'>

```{figure} mikroskop.jpg
Určování rychlosti na stále kratším intervalu je jako bychom se dívali na funkci stále lepším mikroskopem. Matematika se umí podívat dokonce "mikroskopem s nekonečně velkým rozlišením".  Zdroj: pixabay.com
```

</div>

\fi

manimp:derivace|Okamžitou rychlost můžeme určit jako průměrnou rychlost na velmi malém intervalu. V matematice dokážeme jít až na nekonečně malý interval.

Průměrnou rychlost určujeme tak, že změnu sledované veličiny
přepočteme na jednotku času (u závislosti na čase), délky (u
závislosti na poloze) nebo obecně na jednotku veličiny, na které
sledovaná veličina závisí.

Průměrná rychlost s jakou se mění funkce $f$ na intervalu $[x,x+h]$ je dána vztahem $$\frac{f(x+h)-f(x)}h.$$

Průměrná rychlost pracuje jenom s informací v koncových bodech intervalu a proto bohužel neobsahuje informaci, co přesně se děje uvnitř intervalu, přes který průměrujeme. Počítáme-li ale průměr přes stále kratší interval, nevýhoda průměrné
rychlosti mizí. Cílem je počítat průměr přes interval prakticky
nerozlišitelný od nuly. To by dalo okamžitou rychlost. [Numerický experiment](https://gist.github.com/robert-marik/09fea0d67b84461c9d2e6980b0a84530) ukazuje, že u některých funkcí toto funguje pěkně, u některých bohužel ne.

Pokud průměrujeme za stále kratší čas, čitatel i jmenovatel se blíží k
nule a jsou potíže s interpretací zlomku. Nulou totiž není možné
dělit. Musíme vytvořit koncept, který umožní sledovat, co se děje s
funkčními hodnotami funkce, pokud se vstupními daty jdeme "na krev" ke
kraji definičního oboru. K tomu použijeme pojem limita. Budeme se
(zatím) soustředit na tzv. vlastní limitu ve vlastním bodě. Tím se
oproti obecnému postupu mnohé usnadní. Zejména pojem limity můžeme
opřít o pojem spojitost, který je přece jenom intuitivnější.

### Spojitost

manimp:Spojitost|Díky limitě a spojitosti se naučíme dělit nulou a budeme moci počítat okamžitou rychlost pomocí rychlosti průměrné.

Definice spojitosti zavádí jakousi třídu funkcí, které jsou v jistém smyslu pěkné a můžeme pro ně použít postupy, které pro obecné funkce nefungují. Jsou zde funkce, jejichž funkční hodnoty se mění plynule a nemůžou se změnit skokově. Malá změna ve vstupních datech vyvolá malou změnu ve funkčních hodnotách.  

Buď $f\colon \mathbb R\to\mathbb R$ funkce jedné proměnné.

```{prf:definition} Okolí
:nonumber:
 *Okolím* bodu $x_0$ rozumíme libovolný otevřený interval obsahující bod $x_0$.
```


```{prf:definition} Spojitost
:nonumber:
 Řekneme, že funkce $f$ je *spojitá v bodě* $x_0$ jestliže je v tomto bodě definovaná a pro libovolnou předem zadanou toleranci (i extrémně malou) existuje okolí bodu $x_0$ takové, že všechny body z okolí bodu $x_0$ mají funkční hodnotu v rámci uvažované tolerance nerozlišitelnou od $f(x_0)$. Řekneme, že funkce $f$ je *spojitá* na otevřeném intervalu, je-li spojitá v každém jeho bodě.
```


Definice spojitosti sice není zcela názorná, ale následující definice a věta velmi pomůže. Zhruba řečeno vysvětlují, proč si v naprosté většině prakticky využitelných případů můžeme spojitost ověřit jenom tím, že zjistíme, zda je funkce definována. 

```{prf:definition} Elementární funkce
:nonumber:
 Všechny mnohočleny, goniometrické, cyklometrické,   exponenciální a logaritmické funkce a obecná mocnina se nazývají  *základní elementární funkce*. Všechny funkce, které ze základních  elementárních funkcí získáme konečným počtem operací sčítání,  odečítání, násobení, dělení a skládání těchto funkcí navzájem se  nazývají *elementární funkce*.
```


```{prf:theorem} Spojitost elementárních funkcí
:nonumber:
 Všechny elementární funkce jsou spojité v každém vnitřním bodě svého definičního oboru.
```


Podobně jako spojitost funkce jedné proměnné je definována spojitost funkcí více proměnných. Zůstane dokonce v platnosti předchozí věta. V naprosté většině základních praktických aplikací vystačíme s popisem pomocí elementárních funkcí a proto jsou funkce, se kterými pracujeme, zpravidla automaticky spojité. Opatrnost je nutná pouze tam, kde bychom se od elementárních funkcí odchýlili, například při použití nekonečných řad.

```{prf:remark} Body nespojitosti
Body, v jejichž okolí je funkce ohraničená, ale je zde porušena spojitost, jsou například následující.
 
**skok**
: Na jeho odhalení stačí zvolit toleranci v definici spojitosti menší, než je výška skoku. Například $f(x)=\frac{|x|+x}{2x}$ je jednotkový skok v nule.

**odstranitelná nespojitost**
: Tato nespojitost nás zajímá nejvíce. Je to nespojitost, která zmizí pokud vhodně dodefinujeme funkční hodnotu v bodě nespojitosti. Například funkce $$f(x)= \begin{cases}   \frac {\sin x}{x}& x\neq 0\\   1& x=0 \end{cases} $$ je spojitá funkce. Vznikla doplněním jedné funkční hodnoty do definice funkce $\frac{\sin x}x$, která má odstranitelnou nespojitost v bodě $x=0$.

 [Grafy (Python).](https://sagecell.sagemath.org/?z=eJxVyjsKwzAMgOHd4Dt4lNPECYWMPYxTChH4ISqHKrevTLoUDRL6fsxU382VI9PpIrtC1uD1y7FRqi3hFujsV3dKzRpxDw1DwsIUny-Y1lFnWbw16qG3ICPITaO4MYj3M9wHXX-BKmNRneUHvNcP-C-HCS-5&lang=python&interacts=eJyLjgUAARUAuQ==)
```

### Limita

Definici limity opřeme o pojem spojitosti. V podstatě pod limitu skryjeme buď funkční hodnotu spojité funkce (pokud existuje), nebo hodnotu, která danou funkci učiní spojitou. Můžeme tedy limitu považovat za  "nejlepší rozumnou náhradu" funkční hodnoty v tom smyslu, že po předefinování jedné funkční hodnoty se funkce stane spojitou, tj. relativně pěknou. 

```{prf:definition} Limita
:nonumber:
 Nechť $f$ je funkce definovaná v okolí bodu $x_0$, s případnou výjimkou bodu $x_0$. Řekneme, že funkce $f$ má v bodě $x_0$ *limitu* rovnu číslu $L$, jestliže funkce $g(x)$ definovaná vztahem $$g(x)= \begin{cases}   L& x=x_0\\ f(x)& \text {jinak,}\end{cases}$$ je spojitá v bodě $x_0$. Píšeme $$\lim_{x\to x_0}f(x)=L.$$
```


Velmi stručně řečeno: pokud se nedá nějaké číslo do funkce dosadit přímo, mohlo by to jít pomocí limity. Například funkce $$\frac{\sin x}{x}$$ není definována v nule. V okolí nuly se však chová v jistém smyslu pěkně: má funkční hodnoty prakticky nerozlišitelné od jedničky, viz graf v odstavci věnovaném spojitosti. Proto platí $$\lim_{x\to 0}\frac{\sin x}{x}=1.$$

## Derivace

https://youtu.be/Xh1opdJZy4k

Teď jsme připraveni (alespoň teoreticky) počítat průměrnou rychlost na
intervalu, jehož délka je nerozlišitelná od nuly. Vypočteme průměrnou rychlost na intervalu délky $h$ a poté položíme $h$ rovno nule. Ve smyslu limity, pokud je to nutné.

Buď $y=f(x)$ funkce definovaná na nějakém otevřeném intervalu.

```{prf:definition} Derivace
:nonumber:
 *Derivací* funkce $f$ v bodě $x$ rozumíme limitu $$\frac{\mathrm df}{\mathrm dx}:=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}.$$
```


Derivaci funkce $f$ v bodě $x_0$ označujeme $f'(x_0)$ nebo
$\frac{\mathrm df(x_0)}{\mathrm dx}$. Derivaci v libovolném bodě potom
$f'$, $f'(x)$ nebo $\frac{\mathrm df}{\mathrm dx}$. Zápis $\frac{\mathrm df}{\mathrm dx}$ je Leibnizova notace, zápis $f'$ je Lagrangeova notace. 

```{prf:remark} Slovní interpretace definice derivace
:nonumber:
* Výraz z čitatele, tj. $f(x+h)-f(x)$, je změna veličiny $f$ na intervalu $[x,x+h]$. Často označujeme též $\Delta f$.
* Podíl, tj. $\frac{f(x+h)-f(x)}h$ je změna veličiny $f$ na intervalu $[x,x+h]$ přepočítaná na jednotku veličiny $x$, tj. v jistém smyslu průměrná rychlost na tomto intervalu. Často označujeme též $\frac{\Delta f}{\Delta x}$.
* Limita v definici derivace stahuje délku intervalu, na kterém počítáme průměrnou rychlost, k nule. Tím se z průměrné rychlosti stane okamžitá rychlost.
```

|Část definičního vztahu|Slovní interpretace|
|:---|:---|
|$f(x)$|funkční hodnota v bodě|
|$f(x+h)$|funkční hodnota ve vedlejším bodě|
|$f(x+h)-f(x)$|změna funkce na intervalu $[x,x+h]$|
|$\displaystyle\frac{f(x+h)-f(x)}{h}$|průměrná rychlost změny funkce na intervalu $[x,x+h]$, též změna funkce po přepočtu na interval jednotkové délky|
|$\displaystyle\lim_{h\to 0}\cdots$|limita pro redukci průměrné rychlosti na okamžitou|
|$\displaystyle\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}$|okamžitá rychlost změny funkce v bodě $x$, derivace|

\iffalse

```{prf:proof} Definice derivace

`ww2:problems/derivace_pouziti/definice_derivace.pg`

`ww2:problems/derivace_pouziti/role_limity.pg`

```

\fi

<div class='obtekat'>

```{figure} derivace.png
Souvislost mezi chováním funkce a derivací této funkce
```

</div>

manimp:PrubehFunkce|Derivace je ideální nástroj pro popis toho, jak rychle rostou nebo klesají funkční hodnoty funkce.

Interpretace derivace $\frac{\mathrm df}{\mathrm dx}$ v
nematematických disciplínách je okamžitá rychlost s jakou veličina $f$
reaguje na změny veličiny $x$. Často studujeme veličiny závislé na
čase a v tomto případě jde tedy o rychlost, s jakou se veličina mění v
čase. Další možnosti a obraty používané pro slovní vyjádření derivace
jsou zmíněny níže v podkapitole věnované derivaci podle
času. Analogickou terminologii (rychlost růstu, rychlost změny)
zpravidla přenášíme i na případy, kdy nezávislou proměnnou není
čas. Rychlost potom chápeme v abstraktním slova smyslu.

Obecně, ať již je nezávislou proměnnou čas či jiná veličina, se derivace $f'(x)$ často slovně interpretuje jako změna veličiny $f$, odpovídající změně veličiny $x$ o jednotku. Je to podobné, jako údaj o rychlosti na tachometru v automobilu. Ten udává, kolik kilometrů ujedeme za hodinu. Od skutečně uražené dráhy se tento údaj může lišit, protože pohyb může trvat třeba jenom deset minut. A kdyby jízda opravdu trvala hodinu, mohlo vlivem jízdy v zácpě dojít k podstatnému nesouladu se skutečně uraženou dráhou. Přesto je okamžitá rychlost ukazovaná na tachometru při jízdě automobilem užitečná veličina a nemáme problémy s jejím chápáním. Stejně tak pohlížejme na derivaci.

\iffalse

```{prf:proof} Vyzkoušejte si, jestli dokážete popsat, co v konkrétních situacích představuje derivace.

`ww2:problems/derivace_pouziti/intepretace_d_dt.pg`

`ww2:problems/derivace_pouziti/derivace_teploty_hodnota.pg`

`ww2:problems/derivace_pouziti/derivace_v_aplikacich.pg`

`ww2:problems/derivace_pouziti/hromada.pg`

```

\fi

```{prf:remark} Jednotka derivace
:nonumber:
 Jednotka derivace $\frac{\mathrm df}{\mathrm dx}$ funkce $f(x)$ je stejná, jako jednotka podílu $\frac {f(x)}x$.
```


```{prf:theorem} Existence derivace implikuje spojitost
:nonumber:
 Má-li funkce $f$ derivaci na intervalu $I$, je na tomto intervalu spojitá.
```


```{prf:theorem} Znaménko derivace implikuje monotonii
:nonumber:
* Má-li funkce $f$ kladnou derivaci na intervalu $I$, je na tomto intervalu rostoucí.
* Má-li funkce $f$ zápornou derivaci na intervalu $I$, je na tomto intervalu klesající.
```

|Derivace funkce |Chování funkce |
|:---|:---|
|Derivace je nulová.|Funkce je konstantní. Sledovaná veličina se nemění při změně vstupních dat.|
|Derivace je kladná.|Funkce roste. Pokud data na vstupu rostou, sledovaná veličina také roste.|
|Derivace je záporná.|Funkce klesá. Pokud data na vstupu rostou, sledovaná veličina klesá.|
|Derivace je numericky malá (blízká k nule).|Funkce se mění pomalu. Sledovaná veličina reaguje na změny ve vstupních datech pouze málo.|
|Derivace je numericky velká (hodně kladná nebo hodně záporná).|Funkce se mění rychle. Malá změna na vstupu má velký vliv na sledovanou veličinu.|
|Derivace je konstantní.|Funkce je lineární. Klesá nebo roste pořád stejně rychle. Pokud vstup roste aritmetickou řadou (po stejných skocích), sledovaná veličina roste nebo klesá také aritmetickou řadou.|
|Derivace roste.|Funkce je nelineární a roste stále rychleji. Pokud je derivace kladná, rostoucí derivace znamená, že růst se stále zrychluje.|
|Derivace klesá k nule.|Funkce je nelineární a mění se stále pomaleji. Často se přibližuje k vodorovné asymptotě, ale není to pravidlem (například $\ln x$ nebo $\sqrt x$ rostou nade všechny meze). Pokud je funkce rostoucí, k nule klesající derivace znamená, že růst se stále zpomaluje.|

\iffalse

```{prf:proof} Derivace

`ww2:problems/derivace_pouziti/derivace_populace.pg`

```

\fi

## Aplikace derivací 1: Jak rychle? (změna v čase)

https://youtu.be/ysSFnm8Yrdo

```{prf:remark} Slovní vyjádření derivace podle času
:nonumber: 
Derivace v bodě, pokud ji nahlížíme z hlediska časové změny veličiny, je okamžitá rychlost s jakou se mění tato veličina. Protože kladná změna je růst, nahrazujeme někdy slovo "změna" slovem "růst". Protože rychlost je změna za jednotku času, nahrazujeme někdy slovo "rychlost" obratem "změna za jednotku času". Derivaci podle času můžete tedy přečíst libovolným z následujících obratů. Všechny se běžně používají a všechny chápeme stejně -- jako derivaci podle času.

* Rychlost růstu
* Rychlost změny (implicitně předpokládáme, že kladná změna odpovídá růstu a záporná změna poklesu)
* Nárůst za jednotku času
* Změna za jednotku času
* Časová změna veličiny 

Pokud potřebujeme pracovat s poklesem, násobíme derivaci faktorem $-1$. Toto čteme též jako "záporně vzatá derivace."
```

\iffalse

<div class='obtekat'>

```{figure} polivka.jpg
Rychlost ochlazování není konstantní, ale závisí na rozdílu teplot, který se během ochlazování stírá. Proces se v čase zpomaluje. Zdroj: Iva Balk, pixabay.com
```

</div>

\fi

### Zákon ochlazování

Horké těleso o teplotě $T$ je v chladnější místnosti o teplotě $T_0$. Z
fyziky je známo (Newtonův zákon tepelné výměny), že rychlost s jakou
klesá teplota tělesa je úměrná teplotnímu rozdílu. Tento rozdíl je $T-T_0$ (od většího odečítáme menší).

* Veličina $T$ je teplota tělesa měřená například ve stupních Celsia.
* Veličina $t$ je čas měřený například v hodinách.
* Derivace $\frac{\mathrm dT}{\mathrm dt}$ ve stupních Celsia
za hodinu je rychlost, s jakou roste teplota tělesa. 
   * Pokud je například derivace kladná a rovna hodnotě $5$ stupňů Celsia za hodinu, znamená to, že teplota roste rychlostí $5$ stupňů Celsia za hodinu. 
   * Pokud je například derivace záporná a rovna hodnotě $-5$ stupňů Celsia za hodinu, znamená to, že teplota klesá rychlostí $5$ stupňů Celsia za hodinu.
   * Pokud je derivace dána vztahem $-e^{-t}$, kde $t$ je čas v hodinách a derivace vychází ve stupních Celsia za hodinu, využijeme toho, že $e^0=1$ a $e^{-1}=0.37$. To znamená, že na počátku se teplota snižuje okamžitou rychlostí jeden stupeň Celsia za hodinu, tato rychlost ochlazování se pozvolna mění a například po hodině se teplota snižuje už jenom rychlostí $0.37$ stupně Celsia za hodinu.
* Matematickým vyjádřením toho, že rychlost s jakou se mění teplota  je úměrná 
teplotnímu rozdílu $T-T_0$ je rovnice $$\frac{\mathrm
dT}{\mathrm dt}=-k(T-T_0),$$ kde $k$ je konstanta úměrnosti a záporné znaménko vyjadřuje, že teplota klesá. 
* Neznámou v sestavené rovnici je funkce $T$ a v rovnici figuruje derivace této
funkce. Takové rovnice se naučíme řešit později.
* Na levé straně rovnice je derivace teploty podle času vyjádřená v jednotkách teploty na jednotku času, například ${}^\circ \mathrm {C}/\mathrm{min}$.  Na pravé straně je rozdíl teplot násobený konstantou $k$. Protože fyzikální jednotka na obou stranách musí souhlasit, platí $$\frac{{}^\circ \mathrm C}{\mathrm {min}}=[k]\times {}^\circ \mathrm C,$$ kde $[k]$ je jednotka konstanty $k$. Odsud plyne $$[k]=\frac{{}^\circ \mathrm C}{\mathrm {min}} \cdot \frac{1}{{}^\circ \mathrm C} = \frac{1}{\mathrm {min}}=\mathrm{min}^{-1},$$ a jednotka konstanty $k$ je rovna převrácené hodnotě jednotky času.
* Je-li teplotní rozdíl roven jedné, tj. je-li $(T-T_0)=1$, plyne z rovnice $$ \frac{\mathrm
  dT}{\mathrm dt}=-k(T-T_0).  $$ vztah $$k = -\frac{\mathrm dT}{\mathrm dt}\qquad (\text{pro }T-T_0=1).$$ To znamená, že v tomto případě je konstanta $k$ rovna záporně vzaté derivaci teploty podle času. To umožňuje vyslovit následující charakterizaci konstanty $k$: _Konstanta $k$ je číselně rovna rychlosti poklesu teploty v okamžiku, kdy je teplotní rozdíl teploty tělesa a okolí roven jedné._ 
* Protože káva v plechovém hrníčku chladne ve stejných podmínkách rychleji než káva v porcelánovém hrníčku, znamená to, že při modelování ochlazování kávy v plechovém hrníčku je hodnota konstanty $k$ větší.
* Stejná rovnice platí i pro studené těleso přemístěné do teplejší místnosti. Rychlost růstu teploty je úměrná teplotnímu rozdílu, tj.$$ \frac{\mathrm dT}{\mathrm dt}=k(T_0-T)$$ a rovnice je (až na algebraickou úpravu spojenou s roznásobením závorky záporným znaménkem) stejná.

V této chvíli je pro nás cenné to, že umíme přeformulovat fyzikální popis vývoje (rychlost změny teploty je úměrná rozdílu teplot) na kvantitativní popis, kde dokážeme realizovat numerickou simulaci. Realizace takové simulace může vypadat například tak, že na krátký časový krok budeme předpokládat konstantní rychlost. Tuto rychlost použijeme pro odhad nové teploty, tato nová teplota změní teplotní rozdíl, tím se změní i rychlost a postup opakujeme. Toto děláme [na počítači, vhodným nástrojem je Python](https://sagecell.sagemath.org/?z=eJxtU02L2zAQvRv8HwZySbJJmhQKpbDHngpLKb4ty6LYk0aRrBHSSFv713dkp7vZpfZFH2-e3rwnLeAh9Rh0axRE3SerWgQfCB7whcmlDKMy5IDas1UjZeU0dM2njuEetmBgDctm2-xXdbWAn0H3mnUWiKc0yhB4zDvoyAfsHML3ZDFQHqBHpm6YawicCtQ6vMS3OvyjI6eLhkgnmZty8ASYKzdS44M2VnXwK7nfuP2RmFVd6d5TYHCp9wOoCM6_rvWKvSW2-rjzQxmVfW-5rsrfPGuRfQ9f9yDfAhgLRN30jWeSVYtRjindT0BBjqpVjEaUBRSKVsVUV5M_-92hAGSl9GwCmcnZq826rswE-jLRGMKTbjU6BlGzl53P-_dKDFmp8dQiPxeyNGFmUOpUlgA9WRQnIUKH1lCCGXdVoB1jyMp-UNEIj_O7UaKJyxv6lfAWwo0ECEZKiwPH1GGPkIr1imVfYvJugDxkuly1DrNB_-WU4x73T7I7GV5XJwqgRRkEJTHeQreH1bfJvsHYFOuquM2P-u5QqmXwBHcgNr9-RWxMDnJpF2d8V3rbmvWyEXy5puu3igWEQcKVBmAUR1QW21hUDCBX1Gl5BnlwYtwRnZp8xF7Om3mbfzqaq47mnQ55Tlzuwtij0JlCLPFcJF44U-eIr_JK6g7bucV5SQK2vCsuLnnTrOZpPNPLcvUXy2kuJg==&lang=python&interacts=eJyLjgUAARUAuQ==). Alternativou je použít specializované postupy pro řešení [diferenciálních rovnic](https://gist.github.com/robert-marik/69021f700bcc7021d736445617ce3540), opět v Pythonu.

\iffalse

[![https://static.anaconda.cloud/content/a22d04e8445b700f28937ab3231b8cded505d0395c63b7a269696722196d5415](https://static.anaconda.cloud/content/a22d04e8445b700f28937ab3231b8cded505d0395c63b7a269696722196d5415)](https://anaconda.cloud/api/nbserve/launch_notebook?nb_url=https%3A%2F%2Fanaconda.cloud%2Fapi%2Fprojects%2Fcbcc30b1-5984-4491-b8db-68f9d9604342%2Fversions%2F5db43d6f-d13d-4d62-b23f-84b3b69efb1b%2Ffiles%2FMTK_Rovnice_ochlazovani.ipynb)

\fi


```{prf:remark} Smysl příkladu se zákonem ochlazování
:nonumber:
 Předchozí příklad je často v různých obměnách používán na modelování ochlazování kávy, což je proces, který většina lidí důvěrně zná. Nemáme pochopitelně ambice se domnívat, že bychom dokázali z této rovnice odvodit nějaké zásadní výsledky aplikovatelné při pití ranní kávy nebo při konzumaci horké polévky. Učíme se na malých věcech, abychom později mohli dělat věci velké. Na známých věcech se učíme aparát, který bude naším jediným nástrojem tam, kde intuice začne selhávat. Z tohoto příkladu je nutné si odnést, že derivace, jako rychlost změny, hraje roli při kvantitativním popisu dějů a při studiu procesů, kdy se mění veličiny. Ať už doopravdy (studium pohybu nebo dějů, probíhajících v čase) nebo virtuálně (problémy spojené s mechanikou, včetně statiky, stability a deformací, často pracují s virtuálními změnami, tj. se změnami, které jsou sice z hlediska úlohy přípustné, ale příroda je z nějakého důvodu nerealizuje). Tedy naprostá většina dějů a jevů, které studujeme a chceme jim rozumět. Jakmile se v popisu fyzikálního zákona objeví slovo *rychlost*, někdy nahrazené souslovím *časová změna*, znamená to, že kvantitativní popis se děje pomocí derivací.
```


\iffalse

```{prf:proof} Derivace

`ww2:problems/derivace_pouziti/Newtonuv_zakon_ochlazovani.pg`

`ww2:problems/derivace_pouziti/jednotka_konstanty.pg`

```

<div class='obtekat'>

```{figure} uhlik.jpg
Při datování pomocí radioaktivního uhlíku využíváme toho, že rychlost procesu souvisí s tím, jak dlouho proces probíhá. Podobně jako u ochlazování. Zdroj: http://geologylearn.blogspot.com/.
```

</div>

\fi

### Uhlík 14C a datování organických nálezů

V roce 1940 byl objeven uhlík $^{14}C$. Jedná se o
radioaktivní izotop s mnoha skvělými vlastnostmi. Jednou z nich je
vhodná rychlost rozpadu, která jej činí vhodným pro datování
archeologických nálezů pozůstatků živých organismů.

* Rychlost, s jakou se mění množství (a tedy i koncentrace $y$ v daném
  vzorku) nerozpadnutého radioaktivního materiálu je úměrná jeho množství (a tedy i koncentraci). Tato skutečnost je přirozeným
  důsledkem toho, že pro daný nestabilní izotop mají všechny atomy
  stejnou pravděpodobnost, že u nich dojde k rozpadu a tato
  pravděpodobnost se s časem nemění. Kvantitativně je proces rozpadu popsán rovnicí
  $$\frac{\mathrm dy}{\mathrm dt}=-\lambda y,$$
  kde $\lambda$ je konstanta úměrnosti. 
* Konstanta $\lambda$ má jednotku rovnu převrácené hodnotě jednotky času a udává rychlost radioaktivního rozpadu pro jednotkové množství látky. Zdůvodnění tohoto tvrzení je stejné jako u modelu zákona ochlazování.
* Uhlík je na datování vhodný, protože jej během života absorbují živé organismy a protože poločas rozpadu jej činí vhodným pro datování většiny archeologicky zajímavých nálezů. (Pro datování vzorků starších než 50 tisíc let je nutné použít jiný prvek, protože v tomto případě již uhlíku $^{14}C$ ve vzorku zůstane málo.)

\iffalse

```{prf:proof} Radioaktivní rozpad

`ww2:problems/derivace_pouziti/radioaktivni_rozpad.pg`

```

\fi


## Aplikace derivací 2: Jak strmě? (změna v prostoru)

https://youtu.be/cy2Mqw4KN4E

Derivace v bodě můžeme nahlížet z hlediska prostorové změny
veličiny. Tím zjistíme, jak nerovnoměrně je veličina rozložena v
prostoru. Často se derivace podle prostorové proměnné nazývá *gradient*,
zejména pokud nepracujeme v jednorozměrném případě, ale pokud
popisujeme děj probíhající v rovině nebo v prostoru.

\iffalse

`ww2:problems/derivace_pouziti/d_dx.pg`

\fi


### Sklon tvaru a hladké napojení (design, nábytek)

Nejnázornější veličinou závislou na poloze je výška. Obrys desky, opěradla nebo vázy nakreslený v souřadnicích je grafem funkce $y(x)$. Derivace $\frac{\mathrm dy}{\mathrm dx}$ potom udává *sklon* obrysu v daném místě, přesněji směrnici tečny. Kde je derivace nulová, je obrys vodorovný. Derivace $1$ znamená stoupání pod úhlem $45^\circ$, derivace $-1$ klesání pod stejným úhlem.

Obrys obvykle skládáme z několika částí, například z úseček a oblouků. Aby na sebe dvě části navazovaly bez mezery, musí mít v místě spojení stejnou funkční hodnotu. To ale nestačí. Mají-li v tomto místě různé derivace, změní se tam sklon skokem a na výrobku je vidět a cítit hrana. *Části na sebe navazují bez zlomu, mají-li v místě spojení stejnou funkční hodnotu i stejnou derivaci.*

**Příklad (oblá hrana desky).** Horní plocha desky je vodorovná, $y=0$ pro $x\leq 0$. Má plynule přejít do sražení, které klesá pod úhlem $45^\circ$. Přechod má tvar
$$y=-\frac{x^2}{40},\qquad 0\leq x\leq 20,$$
kde $x$ i $y$ jsou v milimetrech. Derivace funkce $x^2$ je $2x$ (vzorce pro derivování jsou níže), a proto je sklon přechodu
$$\frac{\mathrm dy}{\mathrm dx}=-\frac{2x}{40}=-\frac{x}{20}.$$

* Pro $x=0$ je výška i sklon nulový. Přechod navazuje na vodorovnou plochu bez zlomu.
* Pro $x=20$ je $y=-10$ a sklon je $-1$. Sražení má také sklon $-1$. Začíná-li v bodě $(20,-10)$, tj. deset milimetrů pod horní plochou, navazuje bez zlomu.

Kdybychom desku srazili pod úhlem $45^\circ$ rovnou, bez oblouku, sklon by skočil z nuly na minus jedničku.

```{figure} napojeni.png
Řez hranou desky. Vlevo mají obě části ve společném bodě stejnou výšku, ale různý sklon, a proto vznikne zlom. Vpravo se shoduje výška i sklon. Čárkovaně jsou tečny v místech napojení.
```

### Vedení tepla (dřevařství, nábytek, dřevostavby)

Nerovnoměrnost rozložení teploty v tělese vede k vyrovnávání teplot
přenosem tepla. Uvažujme teplotu $T$ tyče jako funkci polohy $x$ na
tyči. Ke kvantitativnímu vyjádření vedení tepla je nutné vědět, jaký
rozdíl teplot připadá na jednotku délky. V homogenním případě vydělíme
teplotní rozdíl vzdáleností. V obecném případě rychlost s jakou se
mění teplota podél tyče (gradient teploty) vyjadřujeme pomocí derivace
$$\frac{\mathrm dT}{\mathrm dx}.$$ 
Využívá se v posuzování izolačních
vlastností a při sušení dřeva.

\iffalse

<div class='obtekat'>

```{figure} channel.png
Řez korytem. Voda zaplňuje koryto odspodu, tj. změna v množství vody v korytě se projeví nahoře, kde je šířka koryta $B$. Zdroj: Wikipedia.
```

```{figure} jump.jpg
Derivace hraje roli při odvození podmínky pro vznik hydraulického skoku. Zdroj: Jonathan Ball, https://www.flickr.com/photos/jball359
```

</div>

\fi

### Koryto řeky (krajinářství)

Uvažujme příčný řez korytem řeky, jak je na obrázku. 
Z tohoto obrázku je
zřejmé, že při zvyšování obsahu průřezu roste hladina. Pokud by stěny byly svislé (tj. $B$ nezávislé na $h$), byl by podíl změny průřezu $\Delta A$ (například v milimetrech čtverečních) a změny výšky $\Delta h$ (například v milimetrech) roven šířce řeky $B$ v milimetrech, protože koryto by bylo obdélníkové a podíl obsahu obdélníka a jeho výšky je šířka. V případě nekonstantního $B$ dostáváme místo podílu derivaci, tj. $$\frac{\mathrm d A}{\mathrm dh}=B.$$ 
Derivace průřezu koryta podle výšky koryta hraje důležitou roli například při přechodu říčního proudění v bystřinné. Tato veličina vyjadřuje,
jak rychle se mění obsah průřezu s rostoucí hladinou. 
V praxi je
 možné ji spočítat pro speciální tvary koryta, proto jsou vzorce pro
vodní skok související s tímto přechodem k dispozici jenom ve speciálních případech, jako například
koryto obdélníkového tvaru.

(derivace-strain)=
### Deformace prutu při tahu a tlaku (pružnost a pevnost)

Uvažujme přímý prut (trám, sloupek, lano, kmen stromu, stonek rostliny, kost), jehož osa leží na ose $x$,
a namáhejme jej ve směru osy tahem nebo tlakem. Bod, který byl před
zatížením v místě $x$, se po zatížení posune do místa $x+u(x)$. Funkce
$u(x)$ se nazývá *posunutí*.

Krátký úsek prutu mezi body $x$ a $x+\Delta x$ měl před zatížením
délku $\Delta x$ a po zatížení se prodloužil o $u(x+\Delta x)-u(x)$.
Prodloužení vztahujeme k původní délce a dostáváme *relativní
prodloužení* úseku
$$\frac{u(x+\Delta x)-u(x)}{\Delta x}.$$
To je přesně podíl z definice derivace. Pro $\Delta x\to 0$ dostáváme
relativní prodloužení v bodě $x$, které se nazývá *deformace*
(poměrné prodloužení, anglicky *strain*)
$$\varepsilon=\frac{\mathrm du}{\mathrm dx}.$$
Kladná deformace znamená prodloužení (tah), záporná zkrácení (tlak).
Deformace je bezrozměrná, protože dělíme délku délkou.

**Proč deformace a ne posunutí?** Na první pohled by se zdálo, že
deformaci prutu nejlépe popíšeme tím, o kolik se jednotlivé body
posunuly. Pro posouzení namáhání materiálu je však posunutí nevhodné.

* *Posunutí celého prutu jako celku materiál nenamáhá.* Pokud prut jen
  posuneme o $5\,\mathrm{cm}$, je $u(x)=5\,\mathrm{cm}$ všude, ale
  materiál se nijak nenatáhl ani nestlačil. Derivace konstanty je nula,
  a deformace tedy správně vychází nulová. Namáhání nezpůsobuje
  posunutí, ale jeho *nerovnoměrnost*, a tu měří derivace.
* *Posunutí závisí na volbě vztažného bodu.* Posunutí měříme vzhledem k
  nějakému pevnému bodu, například k místu uchycení prutu. Přesuneme-li
  uchycení na druhý konec, změní se posunutí všech bodů, ale namáhání
  materiálu zůstane stejné. Deformace se nezmění, protože přičtení
  konstanty k funkci nemění derivaci.
* *Posunutí se sčítá po délce, deformace je místní veličina.* Posunutí
  konce prutu je součtem prodloužení všech jeho částí, a proto závisí
  na délce prutu. Deformace popisuje stav materiálu v daném místě a
  dává se přímo do souvislosti s napětím a s pevností materiálu
  (Hookův zákon $\sigma=E\varepsilon$, kde $E$ je modul pružnosti).
  Materiál se poruší tam, kde je deformace (napětí) příliš velká, ne
  tam, kde je velké posunutí.

Například dva smrkové sloupky stejného průřezu, jeden vysoký
$1\,\mathrm m$ a druhý $3\,\mathrm m$, zatížíme stejnou silou tak, že
v obou je deformace $\varepsilon=-2\cdot 10^{-4}$. Vrchol kratšího
sloupku klesne o $0{,}2\,\mathrm{mm}$, vrchol delšího o
$0{,}6\,\mathrm{mm}$. Posunutí jsou různá, ale materiál obou sloupků je
namáhán úplně stejně. To vystihuje deformace, nikoliv posunutí.

```{figure} obr_posun_prut.png
:name: fig-posun-prut
Ocelový prut délky $1\,\mathrm m$ a průřezu $1\,\mathrm{cm^2}$ uchycený vlevo a tažený vpravo silou $10\,\mathrm{kN}$, výpočet metodou konečných prvků. Prut je rozdělen na deset prvků. Každý prvek se prodlouží o stejný kus, a proto je deformace všude stejná. Posunutí se ale směrem od uchycení sčítá a na konci prutu je největší. U dvakrát delšího prutu by se posunutí konce zdvojnásobilo, deformace by zůstala stejná.
```

Ještě názornější je zkušební tyč pro zkoušku tahem. Uprostřed má
zúženou část, a pro svůj tvar se jí proto říká *kost*. Při tahu
posunutí roste od uchyceného konce k taženému konci, kde je největší.
Kde se ale tyč přetrhne? V zúžené části, protože tam je stejná síla
rozložena do menšího průřezu a materiál je nejvíce protažen. Na grafu
posunutí to poznáme podle toho, že je v zúžené části nejstrmější,
tedy podle největší derivace. Zúžená část je tam právě proto, aby se
tyč přetrhla v ní, a ne v čelistech zkušebního stroje. Deformace je v
zúžené části navíc konstantní, a proto se tam při zkoušce měří
přístrojem zvaným extenzometr. Měří se tedy deformace, nikoliv
posunutí čelistí.

```{figure} obr_posun_kost.png
:name: fig-posun-kost
Ocelová zkušební tyč v tahu, výpočet metodou konečných prvků. Shora: barevně vyznačené posunutí, barevně vyznačená deformace, posunutí podél osy tyče a deformace podél osy tyče. Posunutí je největší na taženém konci, deformace v zúžené části (šedě v grafech), kde je průřez poloviční a deformace dvojnásobná. Deformace je směrnice tečny ke grafu posunutí. Čárkovaně je výsledek jednorozměrného modelu s proměnným průřezem.
```

Oba obrázky vytvořil skript {download}`posun_vs_strain.py <posun_vs_strain.py>` v programu ANSYS.

Situace je stejná jako u vedení tepla. Teplo neteče kvůli vysoké
teplotě, ale kvůli rozdílům teplot, tedy kvůli derivaci teploty podle
polohy. Podobně materiál není namáhán kvůli posunutí, ale kvůli
derivaci posunutí podle polohy. Naopak, známe-li deformaci v každém
místě prutu, posunutí dopočítáme integrací. K tomu se vrátíme v
přednášce o mechanice kontinua.

## Výpočet derivace

https://youtu.be/-k_roagRII0

* **Nikdy** (nebo alespoň skoro nikdy) nederivujeme pomocí definice, ale používáme [vzorce](https://raw.githubusercontent.com/robert-marik/matematika/master/cheatsheet/cheatsheet.pdf) pro derivace základních elementárních funkcí a pro derivace matematických operací s funkcemi.
* Viz cvičení v prvním týdnu.
* Derivace je možno počítat i na počítači. Je možné počítat numericky (hodnota derivace z funkčních hodnot funkce, naučíme se později) nebo analyticky (k funkčnímu předpisu funkce nalezen funkční předpis pro její derivaci s použitím pravidel pro derivování, jak to dělá člověk). Pro analytický výpočet je nutné mít k dispozici program ze skupiny CAS (Computer algebra system). Nejjednodušší je [WolframAlpha](https://www.wolframalpha.com/input?i=find+derivative+of+x%5E4%2B4x%5E3-4x%5E2-24x), který má webové rozhraní, nebo [pythonovská knihovna Sympy](https://gist.github.com/robert-marik/cf41fe54729faf7c36c82bfbc3adfe67), kterou můžete snadno začlenit do rozsáhlejšího výpočtu nebo projektu.

````{prf:remark} Vzorce pro výpočet derivace

Derivace základních elementárních funkcí:

```{table}
:class: vzorce

|Funkce $f(x)$|Derivace $f'(x)$|
|:---|:---|
|$c$ (konstanta)|$0$|
|$x^n$|$nx^{n-1}$|
|$e^x$|$e^x$|
|$\ln x$|$\displaystyle \frac 1x$|
|$\sin x$|$\cos x$|
|$\cos x$|$-\sin x$|
```

Derivace matematických operací s funkcemi:

```{table}
:class: vzorce vzorce-siroka

|Operace|Pravidlo|
|:---|:---|
|násobek konstantou|$(cu)'=cu'$|
|součet a rozdíl|$(u\pm v)'=u'\pm v'$|
|součin|$(uv)'=u'v+uv'$|
|podíl|$\displaystyle\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$|
|složená funkce|$\bigl(u(v(x))\bigr)'=u'(v(x))\,v'(x)$|
```

Zde $c$ a $n$ jsou konstanty, $u$ a $v$ jsou funkce proměnné $x$. Vzorce platí všude, kde jsou výrazy na obou stranách definované a funkce $u$ a $v$ mají derivaci.

````

\iffalse

### Testové otázky s výpočtem derivace

Derivování si také můžete procvičit v následujících cvičeních. Se zápisem matematických výrazů Vám může pomoci [tento cheatsheet](https://raw.githubusercontent.com/robert-marik/hw-webwork/master/cheatsheet/cheatsheet.pdf).

```{prf:proof} Naučte se počítat derivace pomocí vzorců pro derivování.

`ww2:problems/derivace_vypocet/01.pg`

`ww2:problems/derivace_vypocet/02.pg`

`ww2:problems/derivace_vypocet/03.pg`

`ww2:problems/derivace_vypocet/04.pg`

`ww2:problems/derivace_vypocet/05.pg`

`ww2:problems/derivace_vypocet/06.pg`

`ww2:problems/derivace_vypocet/07.pg`

`ww2:problems/derivace_vypocet/08.pg`

`ww2:problems/derivace_vypocet/09.pg`

`ww2:problems/derivace_vypocet/10.pg`

`ww2:problems/derivace_vypocet/derivovani_slozena_funkce.pg`

Výpočet derivace a interpretace derivace

`ww2:problems/derivace_pouziti/dino.pg`

```

\fi

## Vztah mezi rychlostmi měnících se veličin

Derivace umožňují mimo jiné převést statické vztahy mezi hodnotami veličin na vztahy dynamické mezi rychlostmi, s nimiž se tyto veličiny mění. 

### Kruh s rostoucím poloměrem

Uvažujme kruh o poloměru 30 metrů, jehož poloměr roste rychlostí dva metry za hodinu. Rychlost růstu poloměru je dána derivací $\frac{\mathrm dr}{\mathrm dt}$. Zajímá nás, jak rychle roste obsah kruhu s časem, tj. jaký je nárůst obsahu v metrech čtverečních za hodinu. Je zřejmé, že pokud je kruh malý, je rychlost jiná, než pokud je kruh velký. Přesný vztah mezi těmito rychlostmi je možné najít pomocí derivací. Vztah mezi obsahem a poloměrem je $$S=\pi r^2.$$ Derivace obsahu podle poloměru je $$\frac{\mathrm dS}{\mathrm dr}=2\pi r.$$ To znamená, že zvětšení poloměru o metr způsobí zvětšení obsahu o $$2\pi \times 30 = 188$$ metrů čtverečních.  Rychlost růstu obsahu v čase je dána derivací obsahu podle času, tedy $$\frac{\mathrm dS}{\mathrm dt}=\frac{\mathrm dS}{\mathrm dr} \times \frac{\mathrm dr}{\mathrm dt} = 2\pi r \frac{\mathrm dr}{\mathrm dt}.$$ Pro zadané hodnoty $r=30\,\mathrm {m}$ a $\frac{\mathrm dr}{\mathrm dt}=2 \,\mathrm{m}\,\mathrm{h}^{-1}$ dostáváme $$\frac{\mathrm dS}{\mathrm dt}=\frac{\mathrm dS}{\mathrm dr} \times \frac{\mathrm dr}{\mathrm dt} = 2\pi r \frac{\mathrm dr}{\mathrm dt}=2\pi \times 30\,\mathrm{m} \times 2 \,\mathrm{m}\,\mathrm{h}^{-1}\approx 377 \,\mathrm{m}^2\,\mathrm{h}^{-1}.$$
Tedy obsah roste rychlostí 377 metrů čtverečních za hodinu.

### Skládací stolek

Stolek má zkřížené nohy délky $100\,\mathrm{cm}$. Výšku desky $h$ nastavujeme vzdáleností $b$, na kterou nohy dole rozevřeme. Nohy rozevíráme rychlostí $2\,\mathrm{cm}$ za sekundu. Určíme, jak rychle klesá deska při rozevření $60\,\mathrm{cm}$ a jak rychle při rozevření $95\,\mathrm{cm}$.

```{figure} stolek.png
Skládací stolek ve dvou polohách. Noha (modře), rozevření $b$ a výška $h$ tvoří pravoúhlý trojúhelník.
```

**Řešení.** Noha je přeponou pravoúhlého trojúhelníku s odvěsnami $b$ a $h$, a proto $$h=\sqrt{100^2-b^2}.$$ Derivujeme jako složenou funkci,
$$\frac{\mathrm dh}{\mathrm db}=\frac{1}{2\sqrt{100^2-b^2}}\cdot(-2b)=-\frac bh,\qquad \frac{\mathrm dh}{\mathrm dt}=\frac{\mathrm dh}{\mathrm db}\times\frac{\mathrm db}{\mathrm dt}=-\frac bh\,\frac{\mathrm db}{\mathrm dt}.$$

|$b$ (cm)|$h$ (cm)|$\displaystyle\frac{\mathrm dh}{\mathrm db}$|$\displaystyle\frac{\mathrm dh}{\mathrm dt}$ (cm/s)|
|---:|---:|---:|---:|
|$60$|$80$|$-0{,}75$|$-1{,}5$|
|$95$|$31{,}2$|$-3{,}0$|$-6{,}1$|

Záporné znaménko znamená, že deska klesá. Nohy rozevíráme pořád stejně rychle, ale nízko postavená deska klesá čtyřikrát rychleji. Derivace $\frac{\mathrm dh}{\mathrm db}$ říká, o kolik centimetrů se přibližně změní výška, posuneme-li nohu o centimetr. V nízkých polohách je tedy nastavení výšky hrubé a otvory pro aretaci tam musí být blíž u sebe.

**Alternativní výpočet derivace.** Odmocnině se můžeme vyhnout. Vyjdeme přímo z Pythagorovy věty ve tvaru $$h^2=100^2-b^2$$ a obě strany derivujeme podle $b$. Výška $h$ závisí na $b$, proto $h^2$ derivujeme jako složenou funkci: derivace druhé mocniny je $2h$ a násobíme ji derivací vnitřní složky $\frac{\mathrm dh}{\mathrm db}$. Na pravé straně je derivace konstanty $100^2$ nulová. Dostáváme
$$2h\,\frac{\mathrm dh}{\mathrm db}=-2b$$
a po vydělení výrazem $2h$
$$\frac{\mathrm dh}{\mathrm db}=-\frac bh,$$
což je stejný výsledek jako v předchozím postupu. Tento postup je v něčem jednodušší, protože se vyhneme odmocnině, ale platíme za to nutností derivovat složenou funkci. 



### Rychlost nabíjení kondenzátoru

\iffalse

<div class='obtekat'>

```{figure} how-to-measure-wood-moisture-content.jpg
Napětí na kondenzátoru při měření elektrického odporu RC členem se mění exponenciální rychlostí. Úloha najít vývoj napětí v čase má několik fází. První z nich je ze znalosti vztahu mezi napětím a nábojem najít souvislost mezi změnami těchto veličin. Zdroj: https://www.handymantips.org/
```

</div>

\fi

Elektrický odpor dřeva a mnoha dalších stavebních materiálů souvisí s vlhkostí a tato souvislost umožňuje sestrojení vlhkoměru. Protože elektrický odpor těchto materiálů je velký, není vhodné pro určení elektrického odporu použít Ohmův zákon a změřený proud a napětí. Jedna z možností je měření času nutného k nabití nebo vybití kondenzátoru přes odpor. Napětí $U$ na kondenzátoru o kapacitě $C$ souvisí s nábojem na kondenzátoru vztahem $$U=\frac 1C Q.$$ Derivováním tohoto vztahu podle času dostaneme vztah mezi rychlostmi změn těchto veličin ve tvaru
$$\frac{\mathrm dU}{\mathrm dt}=\frac 1C \frac{\mathrm dQ}{\mathrm dt}.$$
Veličina $\frac{\mathrm dQ}{\mathrm dt}$ je nabíjecí proud. Ten dokážeme určit analýzou elektrického obvodu, jak si ukážeme v přednášce o diferenciálních rovnicích. Tím budeme znát derivaci $\frac{\mathrm dU}{\mathrm dt}$ a najít napětí jako funkci času z derivace se naučíme v přednášce o integrálech. Důležitým prvním krokem při analýze uvažovaného elektrického zapojení je však souvislost časové změny napětí a časové změny náboje, tj. derivace dvou souvisejících veličin.


```{prf:proof} Příklady práce s rychlostmi.

`ww2:problems/derivace_pouziti/ondatra.pg`

`ww2:problems/derivace_pouziti/koreny.pg`

`ww2:problems/derivace_pouziti/metabolismus.pg`

`ww2:problems/derivace_pouziti/poldr.pg`


```

## Shrnutí, hlavní myšlenky

\iffalse

<div class='obtekat'>

```{figure} ../message.jpg
A jaká je hlavní message? Zdroj: pixabay.com
```

</div>

\fi

* Aplikované vědy (fyzika, biologie, nauka o materiálu, hydrologie) přirozeně formulují své zákony a poznatky mimo jiné i kvantitativně a pomocí pojmů vyjadřujících rychlosti změn. Doteď jsme aparátem střední školy uměli počítat jenom průměrné rychlosti za daný časový interval, s derivací dostáváme do ruky nástroj pro práci s okamžitými rychlostmi. 
* Jakmile ve slovním popisu procesu slyšíme slovo rychlost, znamená to, že při matematickém modelování hraje pravděpodobně důležitou roli derivace. Okamžitá rychlost je derivace. Jenom v krásných případech probíhajících konstantní rychlostí můžeme tuto rychlost počítat pomocí podílu, jak to známe u rychlosti pohybu. 
* Naučili jsme se nebo se naučíme pomocí vzorců derivovat běžné funkce.
* Derivace umožní předpovědět, co se stane s veličinou, která závisí na jiné veličině a tato jiná veličina se mění známou rychlostí. Ze vztahu, který dává do souvislosti hodnoty dvou veličin, můžeme určit pomocí derivací vztah, dávající do souvislosti rychlosti změn těchto veličin.
