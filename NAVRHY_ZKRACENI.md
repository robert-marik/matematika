# Návrhy na zkrácení a zpřehlednění (21. 12. 2026)

Fáze 1 (věcné chyby a překlepy) je hotová. Tento soubor obsahuje zbývající fáze 2–5.

- Čísla řádků platí pro commit `251c986` i pro stav po fázi 1 (počet řádků se změnil jen v `dvojny_integral` za ř. 400, čísla níže už to zohledňují). Při dalších úpravách se posunou, hledejte proto podle textu.
- Úspory jsou ve slovech zdroje včetně vzorců a jsou orientační.
- `\iffalse…\fi` není mrtvý obsah. Chybí jen v PDF, na webu je vidět (`scripts/build.sh` maže pouze značky). Bez dopadu na čtenáře lze mazat jen `<!-- -->`.
- Hlavní duplicity jsou ověřené ve zdroji. Drobnější položky pocházejí z jednoho čtení, před úpravou je zkontrolujte.

## Hlavní zjištění

1. Totéž se vykládá několikrát: rovnice vedení tepla, deformace, diagonalizace, předpoklady difuzní rovnice.
2. Text odkazuje na zakomentovanou látku: Eulerova metoda, per partes, hodnost, Gaussova eliminace.
3. Přetížené přednášky: `derivace_I`, `matice`, `vektorove_pole`.
4. V komentářích `<!-- -->` je asi 7 100 slov, která čtenář nikdy neuvidí.

Z viditelného textu lze ubrat odhadem 10–12 tisíc slov škrtem nebo přesunem do dropdownu.

## Rozhodnutí autora

1. **Per partes:** vrátit, nebo smazat zmínky (`integraly2:779`, `shrnuti:595`)? Doporučení: smazat.
2. **Hodnost a Gaussova eliminace:** odkazují na ně `matice:261-263`, `mkp:6, 129, 148` a `cviceni09`. Doporučení: krátký dropdown v `soustavy`, asi 10 řádků.
3. **Značení tepelné vodivosti** ($k$, $D$, $\lambda$): doporučení je neměnit. $k$ koliduje s konstantou ochlazování, $\lambda$ s vlastními čísly a změna se může dotknout úloh ve WeBWorKu.

## Fáze 2: mrtvý text a `shrnuti`

- Smazat bloky `<!-- -->`. Předtím zachránit:
  - Eulerovu metodu (`ode:515-530`)
  - důkaz stability přes linearizaci (`ode:761-775`), hodí se do dropdownu
  - vypočtený příklad diagonalizace (`inverzni_matice:534-578`), v přednášce jediný
- `shrnuti`:
  - smazat zakomentovaný druhý přehled (295–657, asi 2 700 slov zdroje)
  - odstranit sekce „Bude doplněno“ (120–130, 136–138, 152–154)
  - část 13–185 nahradit tabulkou *vztah – k čemu slouží – odkaz na kapitolu* (−1 800)
  - matematickou část 187–293 nechat jako základ
  - doplnit odkaz na kapitolu Mechanika kontinua
  - u voltmetru (177) zvážit formulaci: 230 V je efektivní hodnota, prostý průměr střídavého napětí je nula
- `cviceni14` se nesestavuje a nic na něj neodkazuje. Zachránit kapkovou závlahu (458–469), případně rovnici podzemní vody krok za krokem (471–582), zbytek smazat. Při záchraně opravit na ř. 726 „zmenšená o 273.15“ na „zvětšená“.

## Fáze 3: duplicity a zkrácení

### Každé téma jen na jednom místě

| Téma | Kde nechat | Kde zkrátit | Úspora |
|---|---|---|---|
| Předpoklady difuzní rovnice | `vektorove_pole:749-800` jako tabulka „co chybí → předpoklad“ | tamtéž 5–14, 841–855; `cviceni11:25-46` | 600 |
| Závěr `vektorove_pole` | jedno shrnutí: bilance → kontinuita → konstitutivní zákon → difuzní rovnice | 808–855; pokyn ke zkoušce (828) dát na začátek kapitoly | 400 |
| Rovnice vedení tepla v 1D | odvození a tabulka v `derivace_I` | odrážky 889–918, číselné příklady do dropdownu | 400 |
| Tenzor malých deformací | `mechanika:114-146` | `matice:744-820`; nechat rozklad 722–730 | 400 |
| Deformace prutu | definice $\varepsilon$ v `derivace_I`, podrobnosti v `mechanika` | `derivace_I:624-682`, opakování v `mechanika:14-38` | 400 |
| Hookův zákon ve 3D | `mechanika:250-303` | dropdown `inverzni_matice:583-665`; upravit odkaz v `mechanika:298` | 550 |
| Diagonalizace | jedna sekce: $P^{-1}AP$ → vlastní vektory → věta → dřevo | `inverzni_matice:176-186, 307-397` | 300 |
| MKP | `mkp` | `mechanika:366-428` do dropdownu; 3D odstavec je v `mechanika:470-474` i `mkp:247-251` | 600 |

### Přednášky

- `derivace_I`: monotonie 121–181 (−200), ochlazování 460–496 (−300).
- `derivace_II`: připomenutí 4–18, tři poznámky k jednomu vzorci 111–139, trojí úvod 541–556 (−350). Bod shrnutí 726 je doslova i v `derivace_III:644`, v II ho smazat.
- `derivace_III`: Buckingham 407–529, nechat větu a dva příklady (−500). Symetrie nosníku 72–96 (−350). Triky 368–396 sloučit. Historie Bolzanovy věty 248–254 do poznámky.
- `integraly`: Další motivace 405–459 (−210), Thiemova rovnice 393–395 (−130), provazochodec a Mojžíšův most 566–576, 703–715 (−120).
- `integraly2`: praskání trubek 26–66 do `mechanika` (−420), druhé řešení práce 706–763 na dvě věty (−330).
- `ode`: přehled úspěchů 8–47 (−300). Ostrovy do dropdownu, kambium k soustavám v `numerika` (275–327, −560). Z příkladů 329–469 nechat jezera a RC obvod (−700). Konečné diference 1005–1101 do `numerika` (−500). Transformace 597–645 říká totéž třikrát (−180).
- `matice`: motivace 3–11 (−200), neutrální prvek 363–380 (−170), tenzory 396–398 a 598–609 (−250). Sítě 510–538 a Leslieho matice 473–508 do dropdownu (−550).
- `inverzni_matice`: 112–121 (−80), schodovitý tvar 459–487 (−120), obecná definice determinantu 403–429 do dropdownu.
- `soustavy`: 65–102 a 445–456 (−160).
- `mechanika`: komentář tabulky 457–462 (−150).
- `vektorove_pole`: výklady divergence 336–407 (−450), COVID 857–881 do dropdownu (−350). Do dropdownů podle oboru: piezometrická hladina 195–206, bezrozměrné veličiny 456–472, mělká voda a mechanika kontinua 482–536 (−500).
- `dvojny_integral`: trojí motivace 15–83 (−250), šikmá hráz a zatěžovací obrazec 527–592 do dropdownu (−250).
- `tomograf`: ladění SIRT a tabulky chyb (223–282, 357–371, 390–410) do dropdownu (−500).

### Cvičení

- `cviceni01`: poznámky k mezním nákladům 162–166 (−150), alternativní řešení 295–306 (−100).
- `cviceni02`: model učení 275–289 má stejnou rovnici jako růst ryb, sloučit.
- `cviceni04:25-72`: jedno vzorové řešení, ostatní jako tabulka znamének (−250).
- `cviceni05:52-157`: čtyři téměř stejné úlohy, dvě nechat na doma.
- `cviceni06:34-63`: vypsat první substituci, u dalších jen klíčové kroky (−130).
- `cviceni07`: obě úlohy o hromadě (191–230) sloučit.
- `cviceni11:204-216`: zrušit poznámky k online výuce (−330).

## Fáze 4: krátká doplnění, bez kterých text nedrží

- `ode`: řešený příklad $y'=2xy,\ y(0)=3$ za postup separace. Text ho slibuje na ř. 85 a 119.
- `numerika`: na začátek Eulerova metoda (asi 120 slov ze zachráněného textu).
- `vektorove_pole:409-413`: místo „Viz přednáška“ jeden výpočet gradientu a divergence. Vysvětlit kvaziderivaci, používá se už na ř. 14.
- `vektorove_pole:854`: „postupujeme zpětně v čase“ nesedí. Nestacionární řešení se hledá jako součet stacionárního řešení a odchylky, která s časem mizí.
- `vektorove_pole:664-665`: ověřit, zda pro proudění v atmosféře není míněna rovnice kontinuity.
- `integraly:492-498`: vzorec $\int_a^b f\,\mathrm dx=\lim\sum f(x_i)\Delta x$. Jeden příklad na sčítání příspěvků (přehrada) vyndat z dropdownu.
- `derivace_I:734`: jedna věta o řetězovém pravidle, jinak je poprvé až v `cviceni01:42`.
- `cviceni06:69-78`: doplnit výsledky.
- `cviceni09`: 2–3 kroky Jacobiho metody a soustava 2×2 jako příprava na vlastní vektory.
- `cviceni12`: první úloha je zkopírovaná z přednášky. Nahradit ji T-průřezem (těžiště a Steinerova věta) a dopsat zadání úloh „Viz video“.
- `cviceni04:18-23`: ze šesti zadaných funkcí jsou řešené jen tři.
- Chybí úlohy na paritu, gradient, transformaci rovnice, směrové pole a integrál jako funkci meze.
- PDF odkazuje na obsah skrytý v `\iffalse`: `derivace_I:594`, `cviceni00:71, 77`, `numerika:14, 19, 152`, `integraly:237`.

## Fáze 5: přeuspořádání (největší zásah, až nakonec)

- `derivace_I`: opakování funkcí (33–181) přesunout k `cviceni00`, nechat jen úměrnost.
- `derivace_III`: extrémy → gradient → parita → Buckingham. Motivace extrémů (116) dnes závisí na volitelném obsahu v `derivace_II:490-539`.
- `integraly2`: vlastnosti → střední hodnota → numerika → funkce meze → substituce. Výpočet práce (232–337) přesunout k Riemannovu integrálu.
- `ode`: pojmy → modely → směrové pole → separace → stabilita → transformace. Nadpisy uvnitř dropdownů (381, 1066) změnit na tučný text.
- `matice`: transpozice a symetrie před vlastní čísla. Místo „Aplikace maticového součinu I/II/III“ věcné nadpisy. Desku (823–901) přesunout do `soustavy`, kde se s ní pracuje.
- `inverzni_matice:504-525`: samostatný nadpis „Výpočet vlastních čísel“.
- `vektorove_pole`: 16 hlavních sekcí sloučit do šesti (tok a konstitutivní zákony, tvary matice, divergence, rovnice kontinuity, difuzní rovnice, zjednodušení).
- `dvojny_integral`: z nadpisů vypustit „Aplikace dvojného integrálu –“.
- `cviceni11`: výpočet parciálních derivací (136–152) na začátek.

## Co neškrtat

Definici derivace s tabulkou interpretací, lineární aproximaci a Newtonovu metodu, nosník maximální tuhosti, střední hodnotu, stabilitu autonomních rovnic, matici jako zobrazení, význačné směry, ortotropní materiál a skloněná vlákna, Jacobiho metodu na desce, rovnici kontinuity, Steinerovu větu.

## Postup

- Samostatný commit po fázi, ve fázích 3 a 5 po kapitole.
- Před přesunem návěští najít odkazy `{ref}`, `{eq}` a odkazy na `index.md`.
- Po každé fázi porovnat varování Sphinxu se stavem před úpravou, na konci zkontrolovat i PDF.
- Nové a změněné příklady přepočítat.
