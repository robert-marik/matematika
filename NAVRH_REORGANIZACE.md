# Návrh reorganizace: výroba nábytku a průmyslový design

Stav k 27. 12. 2026. Čísla řádků a mapa přesunů se vztahují k původní verzi, commit `b86e94a`, tag `vsechny-obory`.

**Zadání**

- Výroba nábytku má přednášku i cvičení, průmyslový design (technický směr) jen přednášku.
- Rozsah přednášky je 13 týdnů po 2 hodinách, počítá se se 100 minutami.
- U zkoušky má design porozumění a jednoduché výpočty, nábytek navíc počítání ze cvičení.
- Páteř tvoří tuhost a pevnost, teplo a vlhkost, anizotropie, tvar a optimalizace.

## Co se změní

1. **Přednáška bude uzavřená.** Každá má otázku z praxe, pojem, vyřešený příklad, krátkou otázku pro posluchače a bod „co si odnést ke zkoušce“.
2. **Cvičení jen prohlubuje.** Žádný pojem se nezavádí až tam a přednáška tam neposílá pro vysvětlení.
3. **Semestrem vedou dva příklady,** police a dřevěný dílec. Stejný výrobek se vrací s novým nástrojem.
4. **Průřezy přijdou dřív.** Kvadratický moment se přesune z 11. kapitoly do 6. týdne, hned za integrály.
5. **Vodohospodářské, populační a krajinářské příklady odejdou.** Nahradí je nábytek a výrobky.

### Kde dnes přednáška bez cvičení nestojí

| Problém | Místo | Náprava |
|---|---|---|
| Přednáška odkazuje na cvičení | `derivace_I:689`, `derivace_II:10, 157, 312`, `integraly2:523`, `matice:287, 425`, `inverzni_matice:323`, `ode:1120` | odkaz odstranit, krok předvést na přednášce |
| Slovní úlohy na extrémy | `cviceni04` | krabička do přednášky 3 |
| Střední hodnota z tabulky | `cviceni06` | do přednášky 5 s vlhkostí dílce |
| Posunutí jako matice | `cviceni08` | do přednášky 8 |
| Výpočet $bh^3/12$ | `cviceni12` | do přednášky 6 |
| Procvičování jen přes WeBWorK | 67 odkazů v 7 kapitolách | nahradit vzorovými otázkami s odpověďmi |

## Průběžné příklady

**Police.** Rozpětí $L=800$ mm, šířka $b=250$ mm, tloušťka $h=18$ mm, $E=2500$ MPa (řádově dřevotříska), rovnoměrné zatížení $q=0{,}3$ N/mm (asi 24 kg knih). Prostě podepřená.

| Přednáška | Co se o polici dozvíme | Výsledek |
|---|---|---|
| 2 | tloušťka o 10 % větší | tuhost +33 % (lineární odhad +30 %) |
| 4 | rovnice průhybu, $I$ je zadané | $w_{\max}=\frac{5qL^4}{384EI}\approx 5{,}3$ mm |
| 6 | výpočet $I$; lišta 18 × 40 mm pod policí | $I=121\,500$ mm⁴; s lištou asi 6,1krát víc a průhyb 0,9 mm |
| 12 | napětí v ohybu | $\sigma_{\max}\approx 1{,}8$ MPa, rozhoduje tedy průhyb, ne pevnost |
| 13 | tatáž police v MKP | porovnání s ručním výpočtem |

Lišta je ze stejného materiálu a dokonale přilepená. Dotvarování se zanedbává. U desek na bázi dřeva je podstatné, text na to musí upozornit.

**Dřevěný dílec.** Ochlazování (1), průměrná vlhkost (5), sušení (7), vlákna pod úhlem (10), tok tepla a vlhkosti (11).

## Osnova po týdnech

Minuty v rozvrhu jsou orientační: motivace / výklad / vyřešené příklady / otázky a shrnutí.

### 1. Derivace jako rychlost změny

*Jak rychle chladne lepený spoj a jak se natahuje prut?*

- **Cíl:** číst derivaci jako rychlost změny v čase i v prostoru, určit její jednotku a znaménko.
- **Rozvrh:** 10 / 50 / 30 / 10
- **Obsah:** funkce a úměrnost stručně; průměrná a okamžitá rychlost; definice derivace; základní vzorce, součin a řetězové pravidlo; tepelný tok $q=-\lambda\,\mathrm dT/\mathrm dx$; deformace $\varepsilon=\mathrm du/\mathrm dx$.
- **Vyřešený příklad:** spoj chladne z 80 °C v místnosti s 20 °C a po 5 minutách má 50 °C. Pak $T=20+60e^{-kt}$, $k=\ln 2/5\approx 0{,}139$ min⁻¹. Na začátku klesá teplota rychlostí 8,3 °C/min, po 10 minutách má spoj 35 °C.
- **Vzorové otázky:** Co znamená $T'(5)=-4{,}2$ a v jakých jednotkách? Kde ve stěně je největší tok, známe-li graf teploty? Proč posunutí celého prutu nevyvolá deformaci?
- **Cvičení:** technika derivování, řetězové pravidlo.

### 2. Citlivost a lineární aproximace

*Co udělá odchylka rozměru?*

- **Cíl:** odhadnout vliv malé změny a poznat, kdy lineární odhad nestačí.
- **Rozvrh:** 10 / 50 / 30 / 10
- **Obsah:** derivace jako citlivost; $f(x+\Delta x)\approx f(x)+f'(x)\Delta x$; relativní změna u mocnin; parciální derivace a tolerance více rozměrů; Hookův zákon jako linearizace; Newtonova metoda; druhá derivace a křivost, ohýbání lamely.
- **Vyřešený příklad:** tuhost police je úměrná $bh^3$. Tloušťka 17,7 mm místo 18 mm sníží tuhost podle odhadu o 5,0 %, přesně o 4,9 %. U +10 % je rozdíl znatelný: 30 % proti 33 %.
- **Vzorové otázky:** Který rozměr police hlídat přísněji, šířku nebo tloušťku? Průhyb roste se čtvrtou mocninou rozpětí, co udělá rozpětí o 5 % větší? Kdy lineární odhad selže?
- **Cvičení:** aproximace, tolerance, parciální derivace, numerická derivace.

### 3. Optimalizace a rozměrová analýza

*Jak ušetřit materiál a co prozradí zmenšený model?*

- **Cíl:** přeložit zadání na funkci jedné proměnné, najít extrém a posoudit ho.
- **Rozvrh:** 10 / 40 / 40 / 10
- **Obsah:** lokální extrém, nutná podmínka, znaménko derivace; omezení a krajní body; bezrozměrné veličiny a Buckinghamova věta na jednom příkladu.
- **Vyřešené příklady:** (a) krabice ze čtvercového archu 60 × 60 cm: výřez 10 cm, objem 16 litrů; (b) box o objemu 32 litrů s nejmenší spotřebou desky; (c) nejtužší trám z kulatiny, poměr stran $\sqrt3:1$; (d) přenos průhybu z modelu police na skutečnou polici.
- **Vzorové otázky:** Co je v úloze proměnná, co omezení a co se optimalizuje? Proč nejtužší trám není nejpevnější? Kdy leží optimum na kraji intervalu?
- **Cvičení:** extrémy, slovní úlohy, průběh funkce.

### 4. Integrál: od změny k celku

*Jak se prohne police?*

- **Cíl:** rozlišit neurčitý integrál, změnu veličiny a součet příspěvků.
- **Rozvrh:** 10 / 55 / 25 / 10
- **Obsah:** primitivní funkce a integrační konstanta; Newtonův integrál jako celková změna; Riemannův integrál jako součet; integrace mocnin a exponenciály; ohybový moment a jeho vztah k zakřivení (asi 10 minut); okrajové podmínky.
- **Vyřešený příklad:** police z rovnice $EIy^{(4)}=q$ (průhyb kladný dolů) s podmínkami $y=y''=0$ na obou koncích. $I$ je zadané číslo, vysvětlí se v 6. týdnu.
- **Vzorové otázky:** Proč je k výpočtu teploty potřeba počáteční hodnota, ale k její změně ne? Kolik okrajových podmínek potřebuje rovnice čtvrtého řádu? Jak by se podmínky změnily u vetknuté police?
- **Cvičení:** neurčitý a určitý integrál, určení konstant.

### 5. Střední hodnota a numerický integrál

*Jak pracovat s naměřenými daty?*

- **Cíl:** spočítat průměr spojitě rozložené veličiny ze vzorce i z tabulky.
- **Rozvrh:** 10 / 45 / 35 / 10
- **Obsah:** vlastnosti integrálu; střední hodnota; lichoběžníkové pravidlo a vliv kroku; integrál $\int f(ax+b)\,\mathrm dx$, potřebný v 7. týdnu; práce proměnné síly (pružina).
- **Vyřešený příklad:** vlhkost v hloubkách 0, 5, 10, 15, 20 mm je 8, 12, 14, 12, 8 %. Střední hodnota je 11,5 %, prostý průměr dá 10,8 %, protože přeceňuje okraje.
- **Vzorové otázky:** Proč se prostý průměr liší? Co se stane při dvakrát hustším měření? Co fyzikálně znamená plocha pod křivkou síly a prodloužení?
- **Cvičení:** substituce, střední hodnota funkce, data z tabulky.

### 6. Integrál přes průřez

*Proč je I-profil tuhý?*

- **Cíl:** rozumět tomu, že o tuhosti rozhoduje rozložení materiálu.
- **Rozvrh:** 10 / 45 / 35 / 10
- **Obsah:** dvojný integrál jako součet přes plochu; výpočet přes obdélník; těžiště; kvadratický moment; Steinerova věta; obecná oblast jen myšlenkově.
- **Vyřešené příklady:** (a) $I=bh^3/12$ a dokončení police; (b) T-průřez, pásnice 100 × 20 mm a stojina 20 × 100 mm: těžiště 80 mm od spodní hrany, $I\approx 5{,}33\cdot10^6$ mm⁴; (c) police s lištou.
- **Vzorové otázky:** Kam přidat materiál, aby průhyb klesl nejvíc? Proč nestačí sečíst $I$ částí? Který ze dvou nakreslených průřezů je tužší?
- **Cvičení:** dvojný integrál přes neobdélníkovou oblast, pořadí integrace, složené průřezy.

### 7. Diferenciální rovnice

*Jak dlouho schne dílec?*

- **Cíl:** sestavit rovnici ze slovního popisu a předpovědět chování řešení.
- **Rozvrh:** 10 / 45 / 35 / 10
- **Obsah:** rovnice a počáteční podmínka; směrové pole; separace proměnných; rovnovážný stav a stabilita; Eulerova metoda.
- **Vyřešený příklad:** vlhkost klesá k rovnovážným 10 %, na začátku je 30 % a po 5 dnech 20 %. Na 12 % klesne za 16,6 dne. Eulerova metoda dá po 5 dnech 19,5 % s krokem 1 den a 16,1 % s krokem 5 dní, přesně je to 20 %.
- **Vzorové otázky:** Zapište rovnicí „rychlost je úměrná rozdílu od rovnováhy“. Proč schnutí ke konci zpomaluje? Co se stane při změně vlhkosti vzduchu?
- **Cvičení:** separace, sestavení modelu, stabilita.
- **Poznámka:** jde o zjednodušený model celého dílce. Rozložení vlhkosti uvnitř řeší až 11. týden.

### 8. Vektory a matice: tvar v CAD

*Jak program otočí, posune a zakřiví objekt?*

- **Cíl:** chápat matici jako zobrazení a skládání zobrazení jako součin.
- **Rozvrh:** 10 / 50 / 30 / 10
- **Obsah:** vektory a lineární kombinace; součin matic; změna měřítka, zrcadlení, rotace; posunutí v homogenních souřadnicích; na pořadí záleží. **Nově** Bézierova křivka jako lineární kombinace řídicích bodů, její tečna z derivace.
- **Vyřešené příklady:** (a) bod $(1,0)$: otočení o 90° a posunutí o $(2,0)$ dá $(2,1)$, v opačném pořadí $(0,3)$; (b) křivka s body $(0,0)$, $(1,2)$, $(3,0)$ prochází pro $t=\frac12$ bodem $(1{,}25;\ 1)$.
- **Vzorové otázky:** Co udělá daná matice s jednotkovým čtvercem? Proč nelze posunutí zapsat maticí 2 × 2? Jak navázat dvě křivky bez zlomu?
- **Cvičení:** násobení matic, skládání transformací, projekce.

### 9. Determinant, inverze a vlastní směry

*Které směry se zachovají?*

- **Cíl:** najít vlastní směry matice 2 × 2 a vysvětlit jejich význam.
- **Rozvrh:** 10 / 50 / 30 / 10
- **Obsah:** inverze jako vrácení transformace; determinant jako změna obsahu; transponovaná, symetrická a ortogonální matice; vlastní čísla a vektory; symetrická matice má kolmé vlastní směry.
- **Vyřešený příklad:** $\begin{pmatrix}5&2\\2&2\end{pmatrix}$ má vlastní čísla 6 a 1 a kolmé vlastní směry $(2,1)$ a $(-1,2)$.
- **Vzorové otázky:** Ověřte, že daný vektor je vlastní. Co znamená nulový determinant? Proč rotace o 30° nemá reálný vlastní směr?
- **Cvičení:** determinanty 2 × 2 a 3 × 3, výpočet vlastních vektorů, diagonalizace.

### 10. Anizotropie

*Co se stane, když vlákna nejdou podél hrany?*

- **Cíl:** vědět, kdy materiálu stačí jedno číslo a kdy potřebuje matici.
- **Rozvrh:** 15 / 45 / 30 / 10
- **Obsah:** gradient jako směr nejrychlejšího růstu; podnět a odezva; izotropní, ortotropní a anizotropní materiál; transformace $K'=RKR^T$; anatomické směry dřeva jako vlastní směry; překližka a kompozit jako ukázka.
- **Vyřešený příklad:** vodivost podél vláken 0,30 a napříč 0,15 W/(m·K), vlákna odkloněná o 30° od osy $x$. $K'\approx\begin{pmatrix}0{,}263&0{,}065\\0{,}065&0{,}188\end{pmatrix}$. Klesá-li teplota ve směru $x$, teče teplo odchýlené asi o 14° k vláknům.
- **Vzorové otázky:** Kdy má tok stejný směr jako pokles teploty? Co prozradí nuly mimo diagonálu? Proč se vrstvy překližky kladou křížem?
- **Cvičení:** transformace tenzoru, zpětná transformace do anatomických směrů.

### 11. Teplo a vlhkost v materiálu

*Kudy teče teplo a voda?*

- **Cíl:** přečíst difuzní rovnici jako bilanci a zjednodušit ji podle situace.
- **Rozvrh:** 10 / 55 / 25 / 10
- **Obsah:** tok; Fourierův a Fickův zákon; divergence; rovnice kontinuity; difuzní rovnice; stacionární děj, homogenní a izotropní materiál; okrajové podmínky.
- **Vyřešený příklad:** dřevo 20 mm ($\lambda=0{,}15$) a izolace 100 mm ($\lambda=0{,}04$), rozdíl povrchových teplot 20 °C. Tok je 7,6 W/m², na dřevě klesne teplota o 1 °C, na izolaci o 19 °C.
- **Vzorové otázky:** Co vyjadřuje který člen rovnice? Který člen zmizí ve stacionárním stavu? Jaký předpoklad stojí za $\lambda\,\partial^2T/\partial x^2$?
- **Cvičení:** parciální derivace, gradient a divergence, zjednodušování rovnice.

### 12. Napětí a deformace

*Kde se výrobek poruší?*

- **Cíl:** rozumět složkám napětí a deformace a barevné mapě ze simulace.
- **Rozvrh:** 10 / 50 / 30 / 10
- **Obsah:** tah prutu; tenzor malých deformací a zkos; tenzor napětí; hlavní směry jako vlastní vektory; Hookův zákon v rovině, izotropní a dřevo; napětí v ohybu.
- **Vyřešené příklady:** (a) prut 20 × 20 × 400 mm, $E=12\,000$ MPa, síla 1 kN: napětí 2,5 MPa, prodloužení 0,08 mm; (b) posunutí $(0{,}002x+0{,}003y;\ 0{,}001x-0{,}001y)$ má tenzor deformace $\begin{pmatrix}0{,}002&0{,}002\\0{,}002&-0{,}001\end{pmatrix}$ a hlavní deformace 0,003 a −0,002; (c) napětí v polici.
- **Vzorové otázky:** Jaký je rozdíl mezi posunutím a deformací? Proč dřevo praská podél vláken? Co jsou hlavní směry napětí?
- **Cvičení:** složky deformace z posunutí, hlavní napětí, skloněná vlákna.

### 13. Od modelu k simulaci

*Co dělá metoda konečných prvků a kdy jí věřit?*

- **Cíl:** vědět, co simulace počítá, co potřebuje na vstupu a jak výsledek zkontrolovat.
- **Rozvrh:** 10 / 45 / 25 / 20 (delší závěr kvůli shrnutí předmětu)
- **Obsah:** soustava rovnic $AX=B$; diskretizace a Jacobiho metoda; prvky, uzly, matice tuhosti; hustota sítě; okrajové podmínky; kontrola ručním odhadem; shrnutí semestru.
- **Vyřešené příklady:** (a) deska se čtyřmi uzly konverguje k teplotám 20; 27,5; 30; 22,5; (b) police v MKP proti hodnotě 5,3 mm.
- **Vzorové otázky:** Které vstupy simulace potřebuje? Výsledek se po zjemnění sítě změnil o 20 %, co to znamená? Jak poznáte špatně zadané podepření?
- **Cvičení:** soustavy rovnic, Jacobiho metoda, opakování a ukázková písemka.

## Kontrola návazností

| Pojem | Zavádí | Používá |
|---|---|---|
| derivace, vzorce | 1 | všechny další |
| parciální derivace, druhá derivace | 2 | 4, 10–12 |
| lineární aproximace | 2 | 5, 7, 12 |
| integrál, okrajové podmínky | 4 | 5, 6, 7, 11 |
| kvadratický moment | 6 (v 4 jen zadané číslo) | 12, 13 |
| součin matic, rotace | 8 | 9, 10, 12, 13 |
| vlastní směry, symetrická matice | 9 | 10, 12 |
| gradient | 10 | 11 |
| tok jako odezva na gradient | 1 (v 1D), 10 | 11 |
| soustava rovnic | 9 (jen 2 × 2) | 13 |

Gradient je proti schválenému plánu přesunutý z 11. do 10. týdne, protože ho potřebuje už tenzor vodivosti.

## Zkouška

| Část | Design | Nábytek |
|---|---|---|
| Interpretace pojmu, jednotky, čtení grafu | ano | ano |
| Volba nebo sestavení modelu | ano | ano |
| Krátký výpočet typu předvedeného na přednášce | ano | ano |
| Posouzení výsledku (řád, předpoklady) | ano | ano |
| Početní úlohy ze cvičení | ne | ano |

Kapitoly končí skutečnými otázkami z písemek (`pisemka/`), témata, která písemky nezkoušejí, mají vlastní kontrolní otázky. Pro design nahradí část procvičování.

## Mapa přesunů

Mapa vznikla před přepracováním a slouží jako přehled, kam se látka přesunula.

**P*n*** je nová přednáška, **C*n*** nové cvičení, **V** volitelný obsah, **V (jiné obory)** sbaleno přímo u příslušného tématu pro budoucí výuku všech oborů. Značka † označuje sekci, která je dnes celá zakomentovaná.

### `derivace_I/index.md`

| Dnešní sekce | Kam |
|---|---|
| Funkce | P1 stručně |
| Funkce jedné proměnné | P1 stručně |
| Přímá a nepřímá úměrnost | P1 stručně |
| Monotonie funkce | V; znaménko derivace zůstane v P1 |
| Přípravné úvahy pro zavedení derivace | P1, zkrátit; limita a spojitost jen myšlenka |
| Derivace | P1 |
| Aplikace derivací 1: Jak rychle? (změna v čase) | P1; radiouhlík V (jiné obory) |
| Aplikace derivací 2: Jak strmě? (změna v prostoru) | P1; koryto řeky V (jiné obory) |
| Výpočet derivace | P1 s příklady |
| Vztah mezi rychlostmi měnících se veličin | V |
| Funkce více proměnných | P2 stručně |
| Parciální derivace | P2 |
| Rovnice vedení tepla  v 1D | P11; v P1 jen tok $q=-\lambda T'$ |
| Shrnutí, hlavní myšlenky | P1 |

### `derivace_II/index.md`

| Dnešní sekce | Kam |
|---|---|
| Aplikace derivací 3: Jak citlivě? (reakce na změnu) | P2 |
| Lineární aproximace | P2 |
| Lineární aproximace a jednorozměrné materiálové vztahy | P2 |
| Derivace a tečna | P2 stručně, tečnu potřebuje P8 |
| Aproximace vyššího řádu | P2 druhá derivace a křivost; V Taylorův polynom |
| Konečné diference a numerická aproximace derivace | P13 a `numerika`; vzorec pro první derivaci v C2 |
| Řešení rovnic | P2 Newtonova metoda; V prostá a inverzní funkce |
| Shrnutí, hlavní myšlenky | P2 |

### `derivace_III/index.md`

| Dnešní sekce | Kam |
|---|---|
| Parita funkce | V; symetrie nosníku jako poznámka v P6 |
| Lokální extrémy | P3 |
| Postačující podmínka pro lokální extrém | P3; V Bolzanova věta a izolace trubky |
| Odbočka: triky pro práci s funkcemi 1 | P3, sloučit s trámem |
| Buckinghamův $\Pi$-teorém | P3, jeden příklad |
| Vektorové funkce, gradient | P10 |
| Shrnutí, hlavní myšlenky | P3 |

### `integraly/index.md`

| Dnešní sekce | Kam |
|---|---|
| Neurčitý integrál | P4 |
| Určitý integrál (Newtonův) | P4 |
| Určitý integrál (Riemannův) | P4; přehradu, řeku a potrubí nahradit policí |
| Shrnutí, hlavní myšlenky | P4 |

### `integraly2/index.md`

| Dnešní sekce | Kam |
|---|---|
| Vlastnosti integrálu | P5 |
| Střední hodnota | P5 |
| Výpočet práce pomocí integrálu | P5 pružina; řetěz a čerpání vody V (jiné obory) |
| Numerická aproximace určitého integrálu | P5 |
| Integrace metodou per partés † | vypustit |
| Integrace substituční metodou | C5; v P5 jen $f(ax+b)$ |
| Integrál jako funkce meze | V |
| Model eliminace chřipky † | vypustit |
| Shrnutí, hlavní myšlenky | P5 |

### `ode/index.md`

| Dnešní sekce | Kam |
|---|---|
| Obyčejná diferenciální rovnice prvního řádu | P7 |
| Modely využívající diferenciální rovnice | P7 tepelná výměna a nově sušení; V RC obvod; ostatní V (jiné obory) |
| Geometrická interpretace a transformace jednotek | P7 směrové pole; V transformace jednotek |
| Numerické řešení IVP † | P7, vrátit Eulerovu metodu |
| Malá odbočka - zaokrouhlovací chyby v numerických výpočtech † | vypustit |
| ODE tvaru $\frac{\mathrm dy}{\mathrm dx}=f(y)$, autonomní ODE | P7 |
| Příklad - časový rozestup mezi trolejbusy † | vypustit |
| ODE tvaru $\frac{\mathrm dy}{\mathrm dx}=f(x)g(y)$ (rovnice se separovanými proměnnými) | P7; kapku V (jiné obory) |
| Diferenciální rovnice metodou konečných diferencí | P13 stručně |
| Shrnutí, hlavní myšlenky | P7 |

### `matice/index.md`

| Dnešní sekce | Kam |
|---|---|
| Vektory | P8; Markovovy řetězce V (jiné obory) |
| Pootočení vektoru | P8 |
| Matice | P8 |
| Aplikace maticového součinu I | V (jiné obory) |
| Aplikace maticového součinu II | V derivace diskrétní funkce; Markov, Leslie a sítě V (jiné obory) |
| Aplikace maticového součinu III: matice jako zobrazení, tenzory | P8 geometrie; P10 materiály |
| Vlastní čísla a vlastní vektory | P9 |
| Transponovaná matice | P9 |
| Tenzor malých deformací | P12 |
| Shrnutí, hlavní myšlenky | P8–P10 rozdělit |

### `inverzni_matice/index.md`

| Dnešní sekce | Kam |
|---|---|
| Inverzní matice | P9 |
| Matice přechodu | V |
| Zobrazení v různých soustavách souřadnic | P10 |
| Praktická aplikace: transformace tenzoru | P10 |
| Role vlastních vektorů při transformaci matic | P10 |
| Transformace symetrické matice na diagonální tvar | P9 věta; P10 dřevo |
| Determinant matice | V obecná definice; P9 význam |
| Determinant matice $2\times 2$ (křížové pravidlo) | P9 |
| Determinant matice $3\times 3$ (Sarrusovo pravidlo) | C9 |
| Determinant matice ve schodovitém tvaru | V |
| Souvislost některých pojmů | P9 |
| Transformace matice na diagonální tvar † | C10, vypočtený příklad zachránit |
| Shrnutí, hlavní myšlenky | P9–P10 rozdělit |

### `soustavy/index.md`

| Dnešní sekce | Kam |
|---|---|
| Varianty zápisu soustavy lineárních rovnic | P13 |
| Soustava lineárních rovnic | P13 |
| Vektorový zápis soustavy lineárních rovnic | P13 |
| Maticový zápis soustavy lineárních rovnic | P13 |
| Využití inverzní matice pro řešení soustavy lineárních rovnic | P13 stručně |
| Inverzní matice k diagonální matici | P13 |
| Iterační metoda řešení soustav lineárních rovnic | P13 |
| Hodnost matice † | vypustit |
| Výpočet hodnosti † | vypustit |
| Existence a jednoznačnost řešení soustavy lineárních rovnic † | vypustit |
| Gaussova eliminace † | vypustit |
| Gaussova-Seidelova iterační metoda | V |
| Využití soustav lineárních rovnic | P13 |
| Shrnutí, hlavní myšlenky | P13 |

### `vektorove_pole/index.md`

| Dnešní sekce | Kam |
|---|---|
| Připomenutí derivací | vypustit, je v P1 a P2 |
| Transportní jevy | P11 |
| Tok a gradient v konstitutivních zákonech | P11 |
| Vícerozměrné konstitutivní zákony | P11 Fourier a Fick; V Soret; Darcy V (jiné obory) |
| Speciální případy vztahu mezi gradientem a tokem | P10 |
| Divergence | P11 |
| Výpočet gradientu a divergence | P11, doplnit výpočet |
| Rovnice kontinuity | P11 |
| Rovnice mělké vody | V (jiné obory) |
| Proudění tekutiny v mechanice kontinua | V |
| Difuzní rovnice | P11 |
| Vedení tepla | P11 |
| Voda v porézním materiálu | P11 vlhkost dřeva; ostatní V (jiné obory) |
| Rovnice podzemní vody | V (jiné obory) |
| Rovnice vedení tepla ve 2D v různých podmínkách | P11 |
| Umění identifikace předpokladů z tvaru difuzní rovnice | P11 |
| Shrnutí, hlavní myšlenky | P11, sloučit s dalším řádkem |
| Shrnutí více matematickou formou | P11, základ závěru |
| Praktická aplikace (zajímavost z jiné oblasti než nauky o materiálu) | V (jiné obory) |

### `dvojny_integral/index.md`

| Dnešní sekce | Kam |
|---|---|
| Motivace | P6, jen deska; jezero a řeku V (jiné obory) |
| Dvojný integrál | P6 |
| Linearita a aditivita | P6 |
| Výpočet | P6 obdélník; C6 obecná oblast a pořadí integrace |
| Aplikace dvojného integrálu | P6 těžiště, moment, Steiner; vrstevnice a tlak na hráz V (jiné obory) |
| Shrnutí, hlavní myšlenky | P6 |

### `numerika/index.md`

| Dnešní sekce | Kam |
|---|---|
| Numerické řešení diferenciálních rovnic | P7 Eulerova metoda |
| Numerické řešení diferenciálních rovnic ve 2D a 3D | V (jiné obory) populace a epidemie; V zbytek |
| Nondimenzionalizace a bezrozměrné veličiny | P3 myšlenka; V zbytek |
| Metoda konečných diferencí | P13 |
| Ukázka programu FlexPDE | V |

### `mechanika/index.md`

| Dnešní sekce | Kam |
|---|---|
| Tah a tlak prutu | P12; kmen stromu nahradit nábytkem |
| Deformace ve 2D a 3D | P12 |
| Napětí | P12 |
| Rovnice statické rovnováhy | P12 stručně; V odvození |
| Hookův zákon ve 2D a 3D | P12; V Navierovy rovnice |
| Základy metody konečných prvků | P13; V kód v Pythonu |
| Ukázka: deformace dřevěného nosníku | P13 |
| Shrnutí, hlavní myšlenky | P12 |
| Přehled symbolů | P12 |

### `mkp/index.md`

| Dnešní sekce | Kam |
|---|---|
| Rovnice nosníku | P4 a P13 |
| Galerkinova metoda | V |
| Výpočet průhybu nosníku | P13 výsledek; V výpočet |
| Rozšíření na 2D a 3D | P13 obrázky |
| Shrnutí, hlavní myšlenky | P13 |
| Přehled symbolů | V |

### `tomograf/index.md`

Všech 12 sekcí zůstává beze změny jako nepovinná případová studie (V).

### `shrnuti/index.md`

| Dnešní sekce | Kam |
|---|---|
| Matematika a dřevo/půda/příroda/materiál | P13 jako tabulka; vodu a buben V (jiné obory) |
| Čísla a funkce | P13 |
| Derivace | P13 |
| Lineární aproximace | P13 |
| Diferenciální rovnice | P13 |
| Transportní děje | P13 |
| Od gradientu k toku | P13 |
| Difuzní rovnice | P13 |
| Numerická aproximace | P13 |
| zbylých 16 sekcí druhého přehledu † | vypustit |

### `cviceni/cviceni00.md`

| Dnešní sekce | Kam |
|---|---|
| Informační zdroje | intro.md |
| Bakterie _Escherichia coli_ (_E. coli_) | V (jiné obory) |
| Rychlost se může měnit | P1 jako opakování |
| Rychlost nemusí být jenom pro funkce času | P1 jako opakování |
| Rychlost může záviset na jiné rychlosti | P1 jako opakování |
| Soustavy lineárních rovnic | C13 |

### `cviceni/cviceni01.md`

| Dnešní sekce | Kam |
|---|---|
| Základní vzorce. | C1; přehled i v P1 |
| Triky, které se často hodí. | C1 |
| Derivace matematických operací mezi funkcemi | C1; přehled i v P1 |
| Výpočet derivace | C1 |
| Růst ryby | V (jiné obory) |
| Bazální metabolismus | V (jiné obory) |
| Mezní náklady (marginal cost) | C2 volitelně |
| Vzdálenost k horizontu | V (jiné obory) |
| Rychlost s jakou roste obsah kruhu | C1 |
| Sůl nad zlato | V (jiné obory) |
| Rychlost s jakou roste obsah kruhu II | C1, sloučit |

### `cviceni/cviceni02.md`

| Dnešní sekce | Kam |
|---|---|
| Tepelná výměna podle Newtonova zákona | C1; sestavení modelu i v P7 |
| Veličiny z rovnice vedení tepla | C1 |
| Okrajové podmínky pro rovnici vedení tepla (volitelný obsah) | C11 |
| Model růstu úměrného vzdálenosti od cílové hodnoty | C7 |
| Kontaminace a čištění | C7 jen jedna úloha |
| Logistická rovnice: model využívání přírodních zdrojů | V (jiné obory) |
| Populace jelenů | V (jiné obory) |
| Hrubý model chřipkové epidemie | V (jiné obory) |
| Ropná skvrna | V (jiné obory) |
| Model učení | V (jiné obory) |
| Výpočet derivace (volitelný obsah) | C1 |

### `cviceni/cviceni03.md`

| Dnešní sekce | Kam |
|---|---|
| Výpočet derivace součinu a podílu | C1 |
| Základní lineární aproximace | C2 |
| Lineární aproximace | C2 |
| Kinetika chemických reakcí pro malé koncentrace | V (jiné obory) |
| Lineární aproximace kvalifikovaným odhadem | C2 |
| Numerické derivování a závislost tepelné vodivosti mědi na teplotě | C2 |
| Iterační metoda | C2 |

### `cviceni/cviceni04.md`

| Dnešní sekce | Kam |
|---|---|
| Lokální extrémy bez slovního zadání | C3 |
| Krabička z papíru | P3; varianta v C3 |
| Plot ze tří stran pozemku | C3, jiné zadání |
| Optimální trám vyřezaný z kulatiny | C3 pevnost; tuhost je v P3 |
| Ryba migrující proti proudu | V (jiné obory) |

### `cviceni/cviceni05.md`

| Dnešní sekce | Kam |
|---|---|
| Výpočet integrálu | C4 |
| Vytékání oleje | C4 jedna úloha z podobných |
| Populace včel | V (jiné obory) |
| Napouštění nádrže | C4 |
| Prasklá kanalizace | V (jiné obory) |
| Rychlost učení | V (jiné obory) |
| Určení parametru tak, aby integrál měl zadanou hodnotu | C4 |
| Práce na pružině (volitelné) | P5; varianta v C5 |

### `cviceni/cviceni06.md`

| Dnešní sekce | Kam |
|---|---|
| Výpočet integrálu substitucí | C5 |
| Střední hodnota funkce | C5 |
| Vedení tepla stěnou, lineární materiálové vztahy | C5 |
| Vedení tepla stěnou, nelineární materiálové vztahy (volitelné) | C5 volitelně |
| Střední hodnota funkce dané tabulkou | P5 s daty o vlhkosti; další data v C5 |
| Růst populace a přežívání jedinců | V (jiné obory) |
| Rodičovské stromy (volitelné) | V (jiné obory) |

### `cviceni/cviceni07.md`

| Dnešní sekce | Kam |
|---|---|
| Řešení ODE a IVP | C7 |
| Tloušťka ledu | C7 |
| Model vypouštění nádrže | C7 |
| Problematika jednoznačnosti v modelu vypouštění nádrže | V |
| Stavebniny vedle čebínského nádraží: model | C7, sloučit; látku změnit na dřevo nebo piliny |
| Stavebniny vedle čebínského nádraží: stabilita řešení | C7, sloučit |

### `cviceni/cviceni08.md`

| Dnešní sekce | Kam |
|---|---|
| Násobení matic | C8 |
| Soustava rovnic jako násobení matic | C13 |
| Timmyho transformace | C8 |
| Matice rotace | P8 a C8 |
| Matice posunutí | P8 |
| Matice, zachovávající význačné směry | P10 a C9 |
| Matice derivování | V |
| Matice projekce (volitelný obsah) | C8, pohledy v CAD |

### `cviceni/cviceni09.md`

| Dnešní sekce | Kam |
|---|---|
| Určete následující determinanty | C9 |
| Soustava lineárních rovnic s jediným řešením | C13 |
| Soustava lineárních rovnic s nekonečně mnoha řešeními | C9, jen 2 × 2 a 3 × 3 |

### `cviceni/cviceni10.md`

| Dnešní sekce | Kam |
|---|---|
| Vektor, který není vlastním směrem | C9 |
| Vektor, který je vlastním směrem | C9 |
| Vlastní čísla a vektory matice $2\times 2$ | P9 a C9 |
| Transformace matice $2\times 2$ na diagonální tvar | C9 |
| Poměr délky vzoru a obrazu vektoru | C9 volitelně |
| Transformace tenzoru pootočením | C10 |
| Vlastní čísla a vektory matice $3\times 3$. | C9 volitelně |

### `cviceni/cviceni11.md`

| Dnešní sekce | Kam |
|---|---|
| Difuzní rovnice ve 2D | C11 |
| Stacionární vedení tepla, lineární materiál | P11; varianta v C11 |
| Stacionární vedení tepla, nelineární materiál | C11 volitelně |
| Stacionární vedení tepla v žebru chladiče | C11 volitelně |
| Výpočet  parciálních derivací | C11 na začátek |
| Rovnice vedení tepla ve dvourozměrném materiálu | C11 |
| Poznámky k online výuce | V (jiné obory) |

### `cviceni/cviceni12.md`

| Dnešní sekce | Kam |
|---|---|
| Kvadratický moment pro obdélník | P6; C6 složené průřezy |
| Těžiště trojúhelníku | C6 |
| Velikost tlakové síly na hráz přehrady | V (jiné obory) |
| Působiště tlakové síly na hráz přehrady | V (jiné obory) |

### `cviceni/cviceni13.md`

Bez sekcí. Zůstane jako C13: opakování a ukázková písemka.

### `cviceni/cviceni14.md`

Archiv se dnes nesestavuje. Převzaty byly jen některé úlohy, soubor zůstává beze změny a nic z něj se nemaže:

| Dnešní sekce | Kam |
|---|---|
| Hmotnost dřeva s proměnnou vlhkostí. Součástí mola je dřevěný | C5 |
| Konstitutivní vztahy při konstantních parametrech | C11 |
| Nábytek bez atestu | P7 jako úvodní úloha |
| Rychlost zvuku ve dřevě | C2 |
| Termohrnek z rozemleté televize | C1 nebo C7 |
| Kvadratický moment kruhu | C6 |
| Stacionární vedení tepla ve válcovém prostředí | V |
| Akumulátor Teplota studeného akumulátoru přeneseného … | C7 |

Texty před první sekcí patří k úvodu příslušné přednášky. Výjimkou je praskání trubek v `integraly2:26–66`, které se hodí jako volitelný obsah k přednášce 12.

## Vztah k `NAVRHY_ZKRACENI.md`

| Část | Stav po reorganizaci |
|---|---|
| Rozhodnutí 1, per partes | platí: smazat i zbylé zmínky |
| Rozhodnutí 2, hodnost a Gaussova eliminace | mění se: nevracet, místo toho odstranit odkazy v `matice:261-263`, `mkp:6, 129, 148` a `cviceni09` |
| Rozhodnutí 3, značení vodivosti | platí: neměnit |
| Fáze 2, mrtvý text a `shrnuti` | platí a udělat ji první; kapkovou závlahu a podzemní vodu už nezachraňovat |
| Fáze 3, každé téma na jednom místě | platí; rovnice vedení tepla ale patří do přednášky 11, ne do `derivace_I` |
| Fáze 3, krácení po přednáškách | z velké části odpadá, protože se zkracované příklady sbalí celé |
| Fáze 3, šikmá hráz, COVID, Leslieho matice, sítě | mění se: zůstává dropdown |
| Fáze 4, doplnění | platí: separace, Eulerova metoda, výpočet gradientu a divergence, Riemannův součet, T-průřez. Příklad v Riemannově součtu má být police, ne přehrada. T-průřez půjde do přednášky |
| Fáze 5, přeuspořádání | nahrazuje ji tato osnova |

## Postup realizace

Kapitoly, cvičení, `intro.md` i `_toc.yml` jsou hotové. Zbývá:

1. přečíst nové texty a ověřit materiálové hodnoty,
2. zkontrolovat PDF na počítači s potřebnými fonty,
3. zkrátit `shrnuti`, zatím je v původní podobě,
4. projít `NAVRHY_ZKRACENI.md`, fázi 2.

Commit po kapitole. Při každém přesunu zkontrolovat:

- návěští a odkazy `{eq}` a `{ref}`, hlavně `s1` v `matice`, `r1` a `autonomni` v `ode`, `mk*` v `mechanika`, `mkp*` v `mkp` a `derivace-strain`,
- odkazy z `mechanika` a `mkp` na `../inverzni_matice/index.md`, `../vektorove_pole/index.md` a na sebe navzájem,
- slovní odkazy „v minulé přednášce“ a „ve cvičení“,
- varování Sphinxu před změnou a po ní, nakonec i PDF.

## Rozhodnutí a otevřené otázky

**Rozhodnuto**

- **WeBWorK se nebude používat.** Odkazy na úlohy se odstraňují vždy při přepracování kapitoly, nahrazují je vzorové otázky s odpověďmi. Po poslední kapitole odstranit i jeho podporu ve skriptech.
- **Studenti neznají ohybový moment.** Přednáška 2 proto používá hotový vzorec pro průhyb a zakřivení vysvětluje geometricky. Moment se zavede v přednášce 4, asi 10 minut.
- **Adresy kapitol se měnit smějí.** Složky `derivace_I` až `derivace_III` přesto zůstávají, protože názvy odpovídají obsahu.

**Zatím není známo:** jestli je cvičení před přednáškou, nebo po ní, a kam připadnou svátky. Návrh je proto udělaný tak, aby na tom nezáleželo.

### Cvičení o týden pozadu

Cvičení v týdnu *n* procvičuje přednášku z týdne *n* − 1. Funguje to v obou případech a nevadí, když svátek odpadne jen některé skupině. V prvním týdnu se opakuje střední škola: funkce, úměrnost, mocniny, jednotky. Označení C*n* v osnově a v mapě znamená cvičení k přednášce *n*, ne cvičení v *n*-tém týdnu. Cvičení k přednášce 13 tím odpadá, soustavy rovnic se krátce předvedou na přednášce.

### Co udělat, když přednáška odpadne

| Odpadne | Řešení |
|---|---|
| jedna | zrušit samostatnou přednášku 5: střední hodnotu přesunout do 6, lichoběžníkové pravidlo do cvičení |
| dvě | navíc spojit 9 a 10: determinant a inverzi jen stručně, důraz na vlastní směry a dřevo |
| tři | navíc rozměrovou analýzu z 3 a Eulerovu metodu ze 7 nechat k samostudiu |

O spojení je třeba rozhodnout na začátku semestru podle kalendáře. Přednášky 1, 2, 4 a 6 vynechat nelze, stojí na nich ostatní.

**Zbývá ověřit:** materiálové hodnoty ve vzorových příkladech jsou zvolené řádově. Je třeba je sladit s navazujícími předměty.

## Stav prací

Všech 13 přednášek a cvičení 0–13 je přepracováno (27. 12. 2026).

**Nic se nevypouští.** Předmět se má časem znovu přednášet pro všechny obory. Látka mimo nábytek a design je proto sbalená jako volitelný obsah přímo u tématu, ke kterému patří. Text, který už dříve skrývaly komentáře (†), se neobnovoval, zůstává v tagu `vsechny-obory`.

Pokud se podrobnosti v mapě liší od kapitol, platí kapitoly. Kapitoly `numerika`, `mkp`, `tomograf` a `shrnuti` jsou v obsahu jako rozšiřující.
