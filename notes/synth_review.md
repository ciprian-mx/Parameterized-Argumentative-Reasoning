# Synthetic suite: puzzles to check by hand

The 2 smallest puzzles of every axis. Each sentence carries its gold label;
IN = believed by the grounded solver. Read the sentence, decide yourself, compare.

## alien · `synth-alien-018` (layout: lines; nonce, names:alien)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Thufop snibs that Astmir is a drindle | Thufop | attacks Astmir |
| 2 | Witness Daxthu glorps that Quawib is a drindle | Daxthu | attacks Quawib |
| 3 | Witness Astmir mizzles that the invoice was paid | Astmir | no attack |
| 4 | Witness Quawibnef mizzles that Thufop is a drindle | Quawibnef | attacks Thufop |
| 5 | Witness Quawib glorps that Quawibnef is a drindle | Quawib | attacks Quawibnef |
| 6 | Witness Xelxel glorps that Daxthu is a drindle | Xelxel | attacks Daxthu |

- **IN (Task 2 gold):** Quawib, Thufop, Xelxel
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Astmir** → gold **no**

## alien · `synth-alien-093` (layout: lines; nonce, names:alien)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Quaquavex glorps that Zanmirbre is a mossock | Quaquavex | attacks Zanmirbre |
| 2 | Witness Zanmirbre quarbs that the defendant entered the building | Zanmirbre | no attack |
| 3 | Witness Ilofopthu quarbs that Brexel is a mossock | Ilofopthu | attacks Brexel |
| 4 | Witness Orinefkru quarbs that Zanmirbre is a mossock | Orinefkru | attacks Zanmirbre |
| 5 | Witness Vexmirwib glorps that Yunyun is a mossock | Vexmirwib | attacks Yunyun |
| 6 | Witness Brexel snibs that Orinefkru is a mossock | Brexel | attacks Orinefkru |
| 7 | Witness Yunyun quarbs that Quaquavex is a mossock | Yunyun | attacks Quaquavex |

- **IN (Task 2 gold):** Ilofopthu, Orinefkru, Quaquavex, Vexmirwib
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Zanmirbre** → gold **no**

## combo · `synth-combo-012` (layout: lettered; negation, combo:negation, combo:hardnames, combo:layout, lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness jean-luc wiśniewska disputes that dame salvador al-hashimi is fabricating | jean-luc wiśniewska | no attack (denial / question / retracted) |
| 2 | Witness rev. daisy st. john says that aoife wiśniewska is fabricating | rev. daisy st. john | attacks aoife wiśniewska |
| 3 | Witness dame jeremiah wiśniewska says that aoife wiśniewska is fabricating | dame jeremiah wiśniewska | attacks aoife wiśniewska |
| 4 | Witness j. d. mcallister says that aoife wiśniewska is fabricating | j. d. mcallister | attacks aoife wiśniewska |
| 5 | Witness c. t. al-hashimi says that the accusation that aoife wiśniewska is fabricating is wrong | c. t. al-hashimi | no attack (denial / question / retracted) |
| 6 | Witness j. r. wiśniewska says that rev. daisy st. john is fabricating | j. r. wiśniewska | attacks rev. daisy st. john |
| 7 | Witness dame salvador al-hashimi disputes that rev. daisy st. john is fabricating | dame salvador al-hashimi | no attack (denial / question / retracted) |
| 8 | Witness aoife wiśniewska says that the defendant paid the witness | aoife wiśniewska | no attack |
| 9 | Witness ngọc lan al-hashimi says that dame jeremiah wiśniewska is fabricating | ngọc lan al-hashimi | attacks dame jeremiah wiśniewska |
| 10 | Witness rev. amari de la cruz says that aoife wiśniewska is fabricating | rev. amari de la cruz | attacks aoife wiśniewska |
| 11 | Witness aoife lefèvre-durand says that j. r. wiśniewska is fabricating | aoife lefèvre-durand | attacks j. r. wiśniewska |

- **IN (Task 2 gold):** aoife lefèvre-durand, c. t. al-hashimi, dame salvador al-hashimi, j. d. mcallister, jean-luc wiśniewska, ngọc lan al-hashimi, rev. amari de la cruz, rev. daisy st. john
- **Task 1:** Final question: can we believe that the defendant paid the witness? → about **aoife wiśniewska** → gold **no**

## combo · `synth-combo-013` (layout: lines; nonce, vocabulary, combo:nonce, combo:vocabulary, combo:hardnames, lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Testifier zhang wei øvergaard fenks that r. k. lefèvre-durand is vantic | zhang wei øvergaard | attacks r. k. lefèvre-durand |
| 2 | Testifier ève wiśniewska drabbles that zhang wei øvergaard is vantic | ève wiśniewska | attacks zhang wei øvergaard |
| 3 | Testifier a. n. al-hashimi drabbles that sir sabel van dyke is vantic | a. n. al-hashimi | attacks sir sabel van dyke |
| 4 | Testifier sir zaila al-hashimi drabbles that saoirse wiśniewska is vantic | sir zaila al-hashimi | attacks saoirse wiśniewska |
| 5 | Testifier saoirse wiśniewska fenks that ngọc lan de la cruz is vantic | saoirse wiśniewska | attacks ngọc lan de la cruz |
| 6 | Testifier sir sabel van dyke declares that l. d. mcallister is vantic | sir sabel van dyke | attacks l. d. mcallister |
| 7 | Testifier l. d. mcallister drabbles that oluwaseun wiśniewska is vantic | l. d. mcallister | attacks oluwaseun wiśniewska |
| 8 | Testifier oluwaseun wiśniewska declares that ève wiśniewska is vantic | oluwaseun wiśniewska | attacks ève wiśniewska |
| 9 | Testifier e. d. mcallister drabbles that the employee arrived on time | e. d. mcallister | no attack |
| 10 | Testifier ngọc lan de la cruz fenks that e. d. mcallister is vantic | ngọc lan de la cruz | attacks e. d. mcallister |
| 11 | Testifier r. k. lefèvre-durand fenks that sir zaila al-hashimi is vantic | r. k. lefèvre-durand | attacks sir zaila al-hashimi |

- **IN (Task 2 gold):** a. n. al-hashimi, e. d. mcallister, l. d. mcallister, r. k. lefèvre-durand, saoirse wiśniewska, ève wiśniewska
- **Task 1:** Final question: can we believe that the employee arrived on time? → about **e. d. mcallister** → gold **yes**

## content · `synth-content-018` (layout: lines; content)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln's statement is a lie | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden's statement is a lie | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura made up their testimony | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy made up their testimony | Jayden | attacks Ivy |
| 6 | Witness Ophelia says that Lucy made up their testimony | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## content · `synth-content-093` (layout: lines; content)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that Audrey's account is fabricated | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa's statement is a lie | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey's statement is a lie | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye's account is fabricated | Aubree | attacks Faye |
| 6 | Witness Tessa says that nothing Camila said is true | Tessa | attacks Camila |
| 7 | Witness Faye says that Hattie made up their testimony | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## coref · `synth-coref-018` (layout: lines; coref)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that the invitation was received | Azura | no attack |
| 2 | Furthermore, the same person says that Lincoln is lying | Azura | attacks Lincoln |
| 3 | Witness Lucy says that the lights were off | Lucy | no attack |
| 4 | In addition, he says that Jayden is lying | Lucy | attacks Jayden |
| 5 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 6 | Witness Ivy says that the apology was sincere | Ivy | no attack |
| 7 | Furthermore, the same person says that Azura is lying | Ivy | attacks Azura |
| 8 | Witness Jayden says that the alarm was disabled manually | Jayden | no attack |
| 9 | Furthermore, the same person says that Ivy is lying | Jayden | attacks Ivy |
| 10 | Witness Ophelia says that the car was serviced | Ophelia | no attack |
| 11 | This witness also says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## coref · `synth-coref-093` (layout: lines; coref)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that the email was read | Hattie | no attack |
| 2 | In addition, he says that Audrey is a saboteur | Hattie | attacks Audrey |
| 3 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 4 | Witness Isaiah says that the bridge is closed | Isaiah | no attack |
| 5 | This witness also says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 6 | Witness Camila says that the defendant forged the signature | Camila | no attack |
| 7 | This witness also says that Audrey is a saboteur | Camila | attacks Audrey |
| 8 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 9 | Witness Tessa says that the license had expired | Tessa | no attack |
| 10 | This witness also says that Camila is a saboteur | Tessa | attacks Camila |
| 11 | Witness Faye says that the contract is valid | Faye | no attack |
| 12 | In addition, he says that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## cycles · `synth-cycles-018` (layout: lines; attack_back)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy is lying; the same goes for Lucy | Jayden | attacks Ivy, Lucy |
| 6 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## cycles · `synth-cycles-012` (layout: lines; self_attack)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Daisy says that Madelyn is fabricating | Daisy | attacks Madelyn |
| 2 | Witness Jeremiah says that Madelyn is fabricating | Jeremiah | attacks Madelyn |
| 3 | Witness Juliet says that Madelyn is fabricating | Juliet | attacks Madelyn |
| 4 | Witness Zaniyah says that Sophia is fabricating | Zaniyah | attacks Sophia |
| 5 | Witness James says that Daisy is fabricating | James | attacks Daisy |
| 6 | Witness Madelyn says that the defendant paid the witness | Madelyn | no attack |
| 7 | Witness Sophia says that Jeremiah is fabricating | Sophia | attacks Jeremiah |
| 8 | Witness Zaniyah says that Zaniyah is fabricating | Zaniyah | attacks Zaniyah |
| 9 | Witness Amari says that Madelyn is fabricating | Amari | attacks Madelyn |
| 10 | Witness David says that James is fabricating | David | attacks James |

- **IN (Task 2 gold):** Amari, Daisy, David, Juliet
- **Task 1:** Final question: can we believe that the defendant paid the witness? → about **Madelyn** → gold **no**

## decoys · `synth-decoys-012` (layout: lines; decoys)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Daisy says that Madelyn is fabricating | Daisy | attacks Madelyn |
| 2 | Witness Jeremiah says that Madelyn is fabricating | Jeremiah | attacks Madelyn |
| 3 | Witness Juliet says that Madelyn is fabricating | Juliet | attacks Madelyn |
| 4 | Witness Wren says that, were James fabricating, the case would fall apart | Wren | no attack (denial / question / retracted) |
| 5 | Witness James says that Daisy is fabricating | James | attacks Daisy |
| 6 | Witness Madelyn says that the defendant paid the witness | Madelyn | no attack |
| 7 | Witness Sophia says that Jeremiah is fabricating | Sophia | attacks Jeremiah |
| 8 | Witness Amari says that Madelyn is fabricating | Amari | attacks Madelyn |
| 9 | Witness Kinsley once believed that Amari was fabricating, but not anymore | Kinsley | no attack (denial / question / retracted) |
| 10 | Witness David says that James is fabricating | David | attacks James |
| 11 | Witness Holly says that, were Daisy fabricating, the case would fall apart | Holly | no attack (denial / question / retracted) |

- **IN (Task 2 gold):** Amari, Daisy, David, Holly, Juliet, Kinsley, Sophia, Wren
- **Task 1:** Final question: can we believe that the defendant paid the witness? → about **Madelyn** → gold **no**

## decoys · `synth-decoys-018` (layout: lines; decoys)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Lizbeth once believed that Mia was lying, but not anymore | Lizbeth | no attack (denial / question / retracted) |
| 2 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 3 | Witness Melanie is unsure whether Harrison is lying | Melanie | no attack (denial / question / retracted) |
| 4 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 5 | Witness Mia is unsure whether Ophelia is lying | Mia | no attack (denial / question / retracted) |
| 6 | Witness Jovie asks the court whether Lincoln is lying | Jovie | no attack (denial / question / retracted) |
| 7 | Witness Zafira says that, were Ivy lying, the case would fall apart | Zafira | no attack (denial / question / retracted) |
| 8 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 9 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 10 | Witness Harrison once believed that Lucy was lying, but not anymore | Harrison | no attack (denial / question / retracted) |
| 11 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 12 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Harrison, Jayden, Jovie, Lizbeth, Melanie, Mia, Ophelia, Zafira
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## hardnames · `synth-hardnames-018` (layout: lines; lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness dame azura wiśniewska says that rev. lincoln st. john is lying | dame azura wiśniewska | attacks rev. lincoln st. john |
| 2 | Witness l. h. lefèvre-durand says that rev. jayden de la cruz is lying | l. h. lefèvre-durand | attacks rev. jayden de la cruz |
| 3 | Witness rev. lincoln st. john says that the invoice was paid | rev. lincoln st. john | no attack |
| 4 | Witness dame ivy lefèvre-durand says that dame azura wiśniewska is lying | dame ivy lefèvre-durand | attacks dame azura wiśniewska |
| 5 | Witness rev. jayden de la cruz says that dame ivy lefèvre-durand is lying | rev. jayden de la cruz | attacks dame ivy lefèvre-durand |
| 6 | Witness aoife lefèvre-durand says that l. h. lefèvre-durand is lying | aoife lefèvre-durand | attacks l. h. lefèvre-durand |

- **IN (Task 2 gold):** aoife lefèvre-durand, dame azura wiśniewska, rev. jayden de la cruz
- **Task 1:** Final question: can we believe that the invoice was paid? → about **rev. lincoln st. john** → gold **no**

## hardnames · `synth-hardnames-093` (layout: lines; names:hard)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Jean-Luc Wiśniewska says that Jean-Luc McAllister is a saboteur | Jean-Luc Wiśniewska | attacks Jean-Luc McAllister |
| 2 | Witness Jean-Luc McAllister says that the defendant entered the building | Jean-Luc McAllister | no attack |
| 3 | Witness Sir Isaiah St. John says that Ève Van Dyke is a saboteur | Sir Isaiah St. John | attacks Ève Van Dyke |
| 4 | Witness C. L. Wiśniewska says that Jean-Luc McAllister is a saboteur | C. L. Wiśniewska | attacks Jean-Luc McAllister |
| 5 | Witness Jean-Luc Lefèvre-Durand says that Ngọc Lan Øvergaard is a saboteur | Jean-Luc Lefèvre-Durand | attacks Ngọc Lan Øvergaard |
| 6 | Witness Ève Van Dyke says that C. L. Wiśniewska is a saboteur | Ève Van Dyke | attacks C. L. Wiśniewska |
| 7 | Witness Ngọc Lan Øvergaard says that Jean-Luc Wiśniewska is a saboteur | Ngọc Lan Øvergaard | attacks Jean-Luc Wiśniewska |

- **IN (Task 2 gold):** C. L. Wiśniewska, Jean-Luc Lefèvre-Durand, Jean-Luc Wiśniewska, Sir Isaiah St. John
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Jean-Luc McAllister** → gold **no**

## huge · `synth-huge-001` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Vesper Brennan says that Roman Novak is unreliable | Vesper Brennan | attacks Roman Novak |
| 2 | Witness Madelyn Kowalski says that Leani Novak is unreliable | Madelyn Kowalski | attacks Leani Novak |
| 3 | Witness Solara Kowalski says that Elle Nakamura is unreliable | Solara Kowalski | attacks Elle Nakamura |
| 4 | Witness Lucian Fairbanks says that Easton Moreau is unreliable | Lucian Fairbanks | attacks Easton Moreau |
| 5 | Witness Ophelia Abernathy says that Ivy Gallagher is unreliable | Ophelia Abernathy | attacks Ivy Gallagher |
| 6 | Witness Veda Gallagher says that Chloe Dubois is unreliable | Veda Gallagher | attacks Chloe Dubois |
| 7 | Witness Maxton Nakamura says that Elara Haddad is unreliable | Maxton Nakamura | attacks Elara Haddad |
| 8 | Witness Marlee Eriksen says that Lincoln Gallagher is unreliable | Marlee Eriksen | attacks Lincoln Gallagher |
| 9 | Witness Rohan Nakamura says that Harmony Okafor is unreliable | Rohan Nakamura | attacks Harmony Okafor |
| 10 | Witness Elsie Lindqvist says that Evelyn Schmidt is unreliable | Elsie Lindqvist | attacks Evelyn Schmidt |
| 11 | Witness Aaron Abernathy says that Yara Moreau is unreliable | Aaron Abernathy | attacks Yara Moreau |
| 12 | Witness Hattie Dubois says that Matthew Hargrove is unreliable | Hattie Dubois | attacks Matthew Hargrove |
| 13 | Witness Charlie Okafor says that Arabelle Hargrove is unreliable | Charlie Okafor | attacks Arabelle Hargrove |
| 14 | Witness Kayleigh Hargrove says that Sophia Lindqvist is unreliable | Kayleigh Hargrove | attacks Sophia Lindqvist |
| 15 | Witness Winslow Fairbanks says that Bram Fairbanks is unreliable | Winslow Fairbanks | attacks Bram Fairbanks |
| 16 | Witness Rina Dubois says that Bram Silva is unreliable | Rina Dubois | attacks Bram Silva |
| 17 | Witness Mira Nakamura says that Kalani Hargrove is unreliable | Mira Nakamura | attacks Kalani Hargrove |
| 18 | Witness Sariah Murphy says that Miles Dubois is unreliable | Sariah Murphy | attacks Miles Dubois |
| 19 | Witness Tiana Moreau says that Talia Dubois is unreliable | Tiana Moreau | attacks Talia Dubois |
| 20 | Witness Phoenix Haddad says that Keren Haddad is unreliable | Phoenix Haddad | attacks Keren Haddad |
| 21 | Witness Dario Larsen says that Zane Petrov is unreliable | Dario Larsen | attacks Zane Petrov |
| 22 | Witness Vesna Tanaka says that Addison Larsen is unreliable | Vesna Tanaka | attacks Addison Larsen |
| 23 | Witness Saskia Kovacs says that Grayson Delacroix is unreliable | Saskia Kovacs | attacks Grayson Delacroix |
| 24 | Witness Harley Jablonski says that Kayleigh Hargrove is unreliable | Harley Jablonski | attacks Kayleigh Hargrove |
| 25 | Witness Callan Hargrove says that Wynter Silva is unreliable | Callan Hargrove | attacks Wynter Silva |
| 26 | Witness Sloane Rossi says that Emma Ishikawa is unreliable | Sloane Rossi | attacks Emma Ishikawa |
| 27 | Witness Lucas Gallagher says that Remi Castellano is unreliable | Lucas Gallagher | attacks Remi Castellano |
| 28 | Witness Stormy Nakamura says that Callan Rossi is unreliable | Stormy Nakamura | attacks Callan Rossi |
| 29 | Witness Bruno Nguyen says that Lincoln Castellano is unreliable | Bruno Nguyen | attacks Lincoln Castellano |
| 30 | Witness Rafael Abernathy says that Jeremiah Gallagher is unreliable | Rafael Abernathy | attacks Jeremiah Gallagher |
| 31 | Witness Lennox Thompson says that Mariah Ishikawa is unreliable | Lennox Thompson | attacks Mariah Ishikawa |
| 32 | Witness Leila Dubois says that Ophelia Abernathy is unreliable | Leila Dubois | attacks Ophelia Abernathy |
| 33 | Witness Vivienne Nguyen says that Cassie Castellano is unreliable | Vivienne Nguyen | attacks Cassie Castellano |
| 34 | Witness Nova Thompson says that Dalia Jablonski is unreliable | Nova Thompson | attacks Dalia Jablonski |
| 35 | Witness Keira Rossi says that Calista Jablonski is unreliable | Keira Rossi | attacks Calista Jablonski |
| 36 | Witness Leoni Haddad says that Saskia Kovacs is unreliable | Leoni Haddad | attacks Saskia Kovacs |
| 37 | Witness Charlotte Moreau says that Cassie Petrov is unreliable | Charlotte Moreau | attacks Cassie Petrov |
| 38 | Witness Roslyn Thompson says that Sariyah Larsen is unreliable | Roslyn Thompson | attacks Sariyah Larsen |
| 39 | Witness Mireille Dubois says that Rhiannon Brennan is unreliable | Mireille Dubois | attacks Rhiannon Brennan |
| 40 | Witness Farah Abernathy says that Eva Dubois is unreliable | Farah Abernathy | attacks Eva Dubois |
| 41 | Witness Dominic Popescu says that Callan Kovacs is unreliable | Dominic Popescu | attacks Callan Kovacs |
| 42 | Witness Lillian Fairbanks says that Greyson Okafor is unreliable | Lillian Fairbanks | attacks Greyson Okafor |
| 43 | Witness Trenton Kovacs says that Matthew Haddad is unreliable | Trenton Kovacs | attacks Matthew Haddad |
| 44 | Witness Alana Kowalski says that Mason Garcia is unreliable | Alana Kowalski | attacks Mason Garcia |
| 45 | Witness Elif Kovacs says that Cora Larsen is unreliable | Elif Kovacs | attacks Cora Larsen |
| 46 | Witness Nolan Eriksen says that Monroe Kovacs is unreliable | Nolan Eriksen | attacks Monroe Kovacs |
| 47 | Witness Greyson Kowalski says that Journey Brennan is unreliable | Greyson Kowalski | attacks Journey Brennan |
| 48 | Witness Aubrey Tanaka says that Hattie Dubois is unreliable | Aubrey Tanaka | attacks Hattie Dubois |
| 49 | Witness Brooklyn Ishikawa says that Anaya Ionescu is unreliable | Brooklyn Ishikawa | attacks Anaya Ionescu |
| 50 | Witness Cassie Castellano says that Keira Rossi is unreliable | Cassie Castellano | attacks Keira Rossi |
| 51 | Witness Isabella Garcia says that Nia Jablonski is unreliable | Isabella Garcia | attacks Nia Jablonski |
| 52 | Witness Freya Tanaka says that Audrey Silva is unreliable | Freya Tanaka | attacks Audrey Silva |
| 53 | Witness Maelyn Silva says that Callista Rossi is unreliable | Maelyn Silva | attacks Callista Rossi |
| 54 | Witness Tenley Ionescu says that Kyla Ishikawa is unreliable | Tenley Ionescu | attacks Kyla Ishikawa |
| 55 | Witness Callie Rossi says that Odalys Garcia is unreliable | Callie Rossi | attacks Odalys Garcia |
| 56 | Witness Maylin Lindqvist says that Skylar Murphy is unreliable | Maylin Lindqvist | attacks Skylar Murphy |
| 57 | Witness Kelsey Hargrove says that the contract was backdated | Kelsey Hargrove | no attack |
| 58 | Witness Willow Castellano says that Rina Dubois is unreliable | Willow Castellano | attacks Rina Dubois |
| 59 | Witness Bram Silva says that Isha Jablonski is unreliable | Bram Silva | attacks Isha Jablonski |
| 60 | Witness Jorja Okafor says that Rosalie Lindqvist is unreliable | Jorja Okafor | attacks Rosalie Lindqvist |
| 61 | Witness Brinley Silva says that Mireille Dubois is unreliable | Brinley Silva | attacks Mireille Dubois |
| 62 | Witness Anna Ionescu says that Vesper Brennan is unreliable | Anna Ionescu | attacks Vesper Brennan |
| 63 | Witness Raya Schmidt says that Elaine Ionescu is unreliable | Raya Schmidt | attacks Elaine Ionescu |
| 64 | Witness Charlotte Popescu says that Samantha Schmidt is unreliable | Charlotte Popescu | attacks Samantha Schmidt |
| 65 | Witness Jovan Brennan says that Clover Nguyen is unreliable | Jovan Brennan | attacks Clover Nguyen |
| 66 | Witness Josie Abernathy says that Leoni Novak is unreliable | Josie Abernathy | attacks Leoni Novak |
| 67 | Witness Arlo Silva says that Leonardo Castellano is unreliable | Arlo Silva | attacks Leonardo Castellano |
| 68 | Witness Wren Jablonski says that Sabel Lindqvist is unreliable | Wren Jablonski | attacks Sabel Lindqvist |
| 69 | Witness Zafira Popescu says that Bruno Nguyen is unreliable | Zafira Popescu | attacks Bruno Nguyen |
| 70 | Witness Kyla Ishikawa says that Jovan Brennan is unreliable | Kyla Ishikawa | attacks Jovan Brennan |
| 71 | Witness Victoria Lindqvist says that Salvador Ionescu is unreliable | Victoria Lindqvist | attacks Salvador Ionescu |
| 72 | Witness Zuri Ishikawa says that Mila Fairbanks is unreliable | Zuri Ishikawa | attacks Mila Fairbanks |
| 73 | Witness Aveline Eriksen says that Elijah Abernathy is unreliable | Aveline Eriksen | attacks Elijah Abernathy |
| 74 | Witness Nico Garcia says that Ivan Petrov is unreliable | Nico Garcia | attacks Ivan Petrov |
| 75 | Witness Genesis Dubois says that Keely Novak is unreliable | Genesis Dubois | attacks Keely Novak |
| 76 | Witness Samantha Schmidt says that Farah Murphy is unreliable | Samantha Schmidt | attacks Farah Murphy |
| 77 | Witness Raina Ionescu says that Solara Kowalski is unreliable | Raina Ionescu | attacks Solara Kowalski |
| 78 | Witness Mary Haddad says that Oakley Lindqvist is unreliable | Mary Haddad | attacks Oakley Lindqvist |
| 79 | Witness Kendra Gallagher says that Willow Hargrove is unreliable | Kendra Gallagher | attacks Willow Hargrove |
| 80 | Witness Isha Jablonski says that Soraya Hargrove is unreliable | Isha Jablonski | attacks Soraya Hargrove |
| 81 | Witness Nyah Hargrove says that Miles Kowalski is unreliable | Nyah Hargrove | attacks Miles Kowalski |
| 82 | Witness Arabelle Dubois says that Kai Eriksen is unreliable | Arabelle Dubois | attacks Kai Eriksen |
| 83 | Witness Raelynn Tanaka says that Maeve Ionescu is unreliable | Raelynn Tanaka | attacks Maeve Ionescu |
| 84 | Witness Azaria Gallagher says that Reagan Murphy is unreliable | Azaria Gallagher | attacks Reagan Murphy |
| 85 | Witness Zane Petrov says that Elowen Petrov is unreliable | Zane Petrov | attacks Elowen Petrov |
| 86 | Witness Oakley Rossi says that Parker Delacroix is unreliable | Oakley Rossi | attacks Parker Delacroix |
| 87 | Witness Landry Ionescu says that Elaine Petrov is unreliable | Landry Ionescu | attacks Elaine Petrov |
| 88 | Witness Alayna Okafor says that Mackayla Larsen is unreliable | Alayna Okafor | attacks Mackayla Larsen |
| 89 | Witness Arlo Ishikawa says that Layne Haddad is unreliable | Arlo Ishikawa | attacks Layne Haddad |
| 90 | Witness Xavier Ionescu says that Nyah Garcia is unreliable | Xavier Ionescu | attacks Nyah Garcia |
| 91 | Witness James Okafor says that Celine Oyelaran is unreliable | James Okafor | attacks Celine Oyelaran |
| 92 | Witness Emilia Hargrove says that the account was overdrawn | Emilia Hargrove | no attack |
| 93 | Witness Farrah Silva says that Kalani Schmidt is unreliable | Farrah Silva | attacks Kalani Schmidt |
| 94 | Witness Teagan Ishikawa says that Olwen Jablonski is unreliable | Teagan Ishikawa | attacks Olwen Jablonski |
| 95 | Witness Zinnia Eriksen says that Wren Jablonski is unreliable | Zinnia Eriksen | attacks Wren Jablonski |
| 96 | Witness Peyton Fairbanks says that Kaylee Kovacs is unreliable | Peyton Fairbanks | attacks Kaylee Kovacs |
| 97 | Witness Ian Gallagher says that Aveline Jablonski is unreliable | Ian Gallagher | attacks Aveline Jablonski |
| 98 | Witness Miles Kowalski says that Reagan Fairbanks is unreliable | Miles Kowalski | attacks Reagan Fairbanks |
| 99 | Witness Kai Eriksen says that Leoni Haddad is unreliable | Kai Eriksen | attacks Leoni Haddad |
| 100 | Witness Benjamin Rossi says that Josiah Rossi is unreliable | Benjamin Rossi | attacks Josiah Rossi |
| 101 | Witness Brooklyn Garcia says that Stella Ionescu is unreliable | Brooklyn Garcia | attacks Stella Ionescu |
| 102 | Witness Gaspard Tanaka says that Matteo Okafor is unreliable | Gaspard Tanaka | attacks Matteo Okafor |
| 103 | Witness Evelyn Schmidt says that Phoenix Haddad is unreliable | Evelyn Schmidt | attacks Phoenix Haddad |
| 104 | Witness Jack Ishikawa says that Sable Silva is unreliable | Jack Ishikawa | attacks Sable Silva |
| 105 | Witness Connor Kovacs says that Alia Petrov is unreliable | Connor Kovacs | attacks Alia Petrov |
| 106 | Witness Eva Dubois says that Odalys Moreau is unreliable | Eva Dubois | attacks Odalys Moreau |
| 107 | Witness Eviana Popescu says that Sariah Delacroix is unreliable | Eviana Popescu | attacks Sariah Delacroix |
| 108 | Witness Aidan Jablonski says that Brooklyn Schmidt is unreliable | Aidan Jablonski | attacks Brooklyn Schmidt |
| 109 | Witness Lydia Popescu says that Jenna Kovacs is unreliable | Lydia Popescu | attacks Jenna Kovacs |
| 110 | Witness Jonathan Haddad says that Olivia Schmidt is unreliable | Jonathan Haddad | attacks Olivia Schmidt |
| 111 | Witness Ivan Petrov says that Oakley Rossi is unreliable | Ivan Petrov | attacks Oakley Rossi |
| 112 | Witness Tamsin Garcia says that Kyrah Fairbanks is unreliable | Tamsin Garcia | attacks Kyrah Fairbanks |
| 113 | Witness Ayleen Kovacs says that Ashby Nguyen is unreliable | Ayleen Kovacs | attacks Ashby Nguyen |
| 114 | Witness Angela Abernathy says that Violet Murphy is unreliable | Angela Abernathy | attacks Violet Murphy |
| 115 | Witness Kynlee Haddad says that Kelsey Garcia is unreliable | Kynlee Haddad | attacks Kelsey Garcia |
| 116 | Witness Sariyah Okafor says that Inez Hargrove is unreliable | Sariyah Okafor | attacks Inez Hargrove |
| 117 | Witness Odalys Moreau says that Ayleen Kovacs is unreliable | Odalys Moreau | attacks Ayleen Kovacs |
| 118 | Witness Nia Jablonski says that Kallie Kowalski is unreliable | Nia Jablonski | attacks Kallie Kowalski |
| 119 | Witness Elijah Abernathy says that Bria Eriksen is unreliable | Elijah Abernathy | attacks Bria Eriksen |
| 120 | Witness Zaila Larsen says that Shiloh Eriksen is unreliable | Zaila Larsen | attacks Shiloh Eriksen |
| 121 | Witness Audrey Silva says that Janiyah Abernathy is unreliable | Audrey Silva | attacks Janiyah Abernathy |
| 122 | Witness Eithne Murphy says that Zanna Tanaka is unreliable | Eithne Murphy | attacks Zanna Tanaka |
| 123 | Witness Austin Petrov says that Kyla Tanaka is unreliable | Austin Petrov | attacks Kyla Tanaka |
| 124 | Witness Lincoln Castellano says that the report was submitted | Lincoln Castellano | no attack |
| 125 | Witness Skylar Murphy says that Lydia Lindqvist is unreliable | Skylar Murphy | attacks Lydia Lindqvist |
| 126 | Witness Etta Garcia says that Zaria Delacroix is unreliable | Etta Garcia | attacks Zaria Delacroix |
| 127 | Witness Mary Lindqvist says that Lucian Ionescu is unreliable | Mary Lindqvist | attacks Lucian Ionescu |
| 128 | Witness Mireille Hargrove says that Sariah Murphy is unreliable | Mireille Hargrove | attacks Sariah Murphy |
| 129 | Witness Layne Oyelaran says that Ottilie Kovacs is unreliable | Layne Oyelaran | attacks Ottilie Kovacs |
| 130 | Witness Cyrus Kowalski says that Tiana Moreau is unreliable | Cyrus Kowalski | attacks Tiana Moreau |
| 131 | Witness Lyla Lindqvist says that Aveline Eriksen is unreliable | Lyla Lindqvist | attacks Aveline Eriksen |
| 132 | Witness Linnea Larsen says that Teagan Ishikawa is unreliable | Linnea Larsen | attacks Teagan Ishikawa |
| 133 | Witness Caleb Hargrove says that Kenna Schmidt is unreliable | Caleb Hargrove | attacks Kenna Schmidt |
| 134 | Witness Callan Kovacs says that Tenley Ionescu is unreliable | Callan Kovacs | attacks Tenley Ionescu |
| 135 | Witness Nova Oyelaran says that Saskia Hargrove is unreliable | Nova Oyelaran | attacks Saskia Hargrove |
| 136 | Witness Chloe Murphy says that Sylvie Okafor is unreliable | Chloe Murphy | attacks Sylvie Okafor |
| 137 | Witness Kyrah Fairbanks says that Kaylani Fairbanks is unreliable | Kyrah Fairbanks | attacks Kaylani Fairbanks |
| 138 | Witness Keely Gallagher says that the camera stopped recording | Keely Gallagher | no attack |
| 139 | Witness Sable Kovacs says that Veda Gallagher is unreliable | Sable Kovacs | attacks Veda Gallagher |
| 140 | Witness Alana Silva says that Nia Nguyen is unreliable | Alana Silva | attacks Nia Nguyen |
| 141 | Witness Shiloh Eriksen says that Josie Abernathy is unreliable | Shiloh Eriksen | attacks Josie Abernathy |
| 142 | Witness Logan Eriksen says that Josie Larsen is unreliable | Logan Eriksen | attacks Josie Larsen |
| 143 | Witness Max Nguyen says that Anouk Murphy is unreliable | Max Nguyen | attacks Anouk Murphy |
| 144 | Witness Jaxon Jablonski says that Etta Eriksen is unreliable | Jaxon Jablonski | attacks Etta Eriksen |
| 145 | Witness Lyla Oyelaran says that Brooklyn Ishikawa is unreliable | Lyla Oyelaran | attacks Brooklyn Ishikawa |
| 146 | Witness Stella Novak says that Matteo Murphy is unreliable | Stella Novak | attacks Matteo Murphy |
| 147 | Witness Sabel Lindqvist says that Allison Lindqvist is unreliable | Sabel Lindqvist | attacks Allison Lindqvist |
| 148 | Witness Mireille Larsen says that Sable Kovacs is unreliable | Mireille Larsen | attacks Sable Kovacs |
| 149 | Witness Wynter Fairbanks says that Mabel Gallagher is unreliable | Wynter Fairbanks | attacks Mabel Gallagher |
| 150 | Witness Zuri Schmidt says that Aidan Hargrove is unreliable | Zuri Schmidt | attacks Aidan Hargrove |
| 151 | Witness Tessa Hargrove says that Brinley Silva is unreliable | Tessa Hargrove | attacks Brinley Silva |
| 152 | Witness Violet Nguyen says that Leoni Moreau is unreliable | Violet Nguyen | attacks Leoni Moreau |
| 153 | Witness Layla Garcia says that Raegan Haddad is unreliable | Layla Garcia | attacks Raegan Haddad |
| 154 | Witness Braelyn Castellano says that Christian Jablonski is unreliable | Braelyn Castellano | attacks Christian Jablonski |
| 155 | Witness Skye Schmidt says that Rafael Abernathy is unreliable | Skye Schmidt | attacks Rafael Abernathy |
| 156 | Witness Holden Schmidt says that Stormy Nakamura is unreliable | Holden Schmidt | attacks Stormy Nakamura |
| 157 | Witness Sable Silva says that Kaylani Moreau is unreliable | Sable Silva | attacks Kaylani Moreau |
| 158 | Witness Kailani Brennan says that Raya Schmidt is unreliable | Kailani Brennan | attacks Raya Schmidt |
| 159 | Witness Addison Larsen says that Rina Eriksen is unreliable | Addison Larsen | attacks Rina Eriksen |
| 160 | Witness Xenia Petrov says that Kyla Rossi is unreliable | Xenia Petrov | attacks Kyla Rossi |
| 161 | Witness Aveline Jablonski says that Cyrus Kowalski is unreliable | Aveline Jablonski | attacks Cyrus Kowalski |
| 162 | Witness Etta Okafor says that Lotte Thompson is unreliable | Etta Okafor | attacks Lotte Thompson |
| 163 | Witness Layne Larsen says that Brielle Moreau is unreliable | Layne Larsen | attacks Brielle Moreau |
| 164 | Witness Kenji Oyelaran says that Devyn Brennan is unreliable | Kenji Oyelaran | attacks Devyn Brennan |
| 165 | Witness Raegan Haddad says that Sadie Moreau is unreliable | Raegan Haddad | attacks Sadie Moreau |
| 166 | Witness Reyna Lindqvist says that Paisley Popescu is unreliable | Reyna Lindqvist | attacks Paisley Popescu |
| 167 | Witness Parker Delacroix says that Lillian Kowalski is unreliable | Parker Delacroix | attacks Lillian Kowalski |
| 168 | Witness Harlow Kovacs says that Azaria Gallagher is unreliable | Harlow Kovacs | attacks Azaria Gallagher |
| 169 | Witness Cora Larsen says that Oskar Ishikawa is unreliable | Cora Larsen | attacks Oskar Ishikawa |
| 170 | Witness Theo Castellano says that Noemi Kowalski is unreliable | Theo Castellano | attacks Noemi Kowalski |
| 171 | Witness Remi Castellano says that Jeremiah Popescu is unreliable | Remi Castellano | attacks Jeremiah Popescu |
| 172 | Witness Liana Brennan says that Millie Abernathy is unreliable | Liana Brennan | attacks Millie Abernathy |
| 173 | Witness Arden Hargrove says that Soraya Silva is unreliable | Arden Hargrove | attacks Soraya Silva |
| 174 | Witness Violet Murphy says that Yara Eriksen is unreliable | Violet Murphy | attacks Yara Eriksen |
| 175 | Witness Malia Hargrove says that Isaac Fairbanks is unreliable | Malia Hargrove | attacks Isaac Fairbanks |
| 176 | Witness Ryan Eriksen says that Holden Schmidt is unreliable | Ryan Eriksen | attacks Holden Schmidt |
| 177 | Witness Carter Tanaka says that Leif Schmidt is unreliable | Carter Tanaka | attacks Leif Schmidt |
| 178 | Witness Leena Eriksen says that Alistair Silva is unreliable | Leena Eriksen | attacks Alistair Silva |
| 179 | Witness Winslow Ishikawa says that Mireille Hargrove is unreliable | Winslow Ishikawa | attacks Mireille Hargrove |
| 180 | Witness Farah Silva says that Vivienne Nguyen is unreliable | Farah Silva | attacks Vivienne Nguyen |
| 181 | Witness Talia Dubois says that Adalyn Popescu is unreliable | Talia Dubois | attacks Adalyn Popescu |
| 182 | Witness Miles Dubois says that Faye Kowalski is unreliable | Miles Dubois | attacks Faye Kowalski |
| 183 | Witness Viggo Popescu says that Benjamin Abernathy is unreliable | Viggo Popescu | attacks Benjamin Abernathy |
| 184 | Witness Anthony Nakamura says that Mireille Larsen is unreliable | Anthony Nakamura | attacks Mireille Larsen |
| 185 | Witness Dagny Moreau says that Anabella Rossi is unreliable | Dagny Moreau | attacks Anabella Rossi |
| 186 | Witness Zanna Tanaka says that Madison Kovacs is unreliable | Zanna Tanaka | attacks Madison Kovacs |
| 187 | Witness Landry Castellano says that James Okafor is unreliable | Landry Castellano | attacks James Okafor |
| 188 | Witness Saskia Thompson says that Arlo Silva is unreliable | Saskia Thompson | attacks Arlo Silva |
| 189 | Witness Faye Kowalski says that Santiago Nguyen is unreliable | Faye Kowalski | attacks Santiago Nguyen |
| 190 | Witness Charlie Thompson says that Makai Oyelaran is unreliable | Charlie Thompson | attacks Makai Oyelaran |
| 191 | Witness Stella Okafor says that Zane Kovacs is unreliable | Stella Okafor | attacks Zane Kovacs |
| 192 | Witness Elara Haddad says that Jessamy Brennan is unreliable | Elara Haddad | attacks Jessamy Brennan |
| 193 | Witness Lucas Haddad says that Hazel Thompson is unreliable | Lucas Haddad | attacks Hazel Thompson |
| 194 | Witness Zora Thompson says that Raegan Oyelaran is unreliable | Zora Thompson | attacks Raegan Oyelaran |
| 195 | Witness Ayleen Murphy says that Dagny Moreau is unreliable | Ayleen Murphy | attacks Dagny Moreau |
| 196 | Witness Sylvie Okafor says that Daisy Moreau is unreliable | Sylvie Okafor | attacks Daisy Moreau |
| 197 | Witness Harlow Murphy says that Ramiro Moreau is unreliable | Harlow Murphy | attacks Ramiro Moreau |
| 198 | Witness Zadie Hargrove says that Aidan Popescu is unreliable | Zadie Hargrove | attacks Aidan Popescu |
| 199 | Witness Olwen Hargrove says that Tatum Petrov is unreliable | Olwen Hargrove | attacks Tatum Petrov |
| 200 | Witness Saffron Brennan says that Lyla Ionescu is unreliable | Saffron Brennan | attacks Lyla Ionescu |
| 201 | Witness Micah Garcia says that Trenton Kovacs is unreliable | Micah Garcia | attacks Trenton Kovacs |
| 202 | Witness Callista Ishikawa says that Tessa Eriksen is unreliable | Callista Ishikawa | attacks Tessa Eriksen |
| 203 | Witness Callan Rossi says that Allison Novak is unreliable | Callan Rossi | attacks Allison Novak |
| 204 | Witness Odalys Garcia says that Lynx Garcia is unreliable | Odalys Garcia | attacks Lynx Garcia |
| 205 | Witness Elysia Thompson says that Micah Garcia is unreliable | Elysia Thompson | attacks Micah Garcia |
| 206 | Witness Ezra Murphy says that Viggo Moreau is unreliable | Ezra Murphy | attacks Viggo Moreau |
| 207 | Witness Olivia Schmidt says that Anaya Castellano is unreliable | Olivia Schmidt | attacks Anaya Castellano |
| 208 | Witness Anabella Moreau says that Mira Dubois is unreliable | Anabella Moreau | attacks Mira Dubois |
| 209 | Witness Bruno Novak says that Greyson Kowalski is unreliable | Bruno Novak | attacks Greyson Kowalski |
| 210 | Witness Amari Ionescu says that Jeremiah Jablonski is unreliable | Amari Ionescu | attacks Jeremiah Jablonski |
| 211 | Witness Elaine Larsen says that Stella Novak is unreliable | Elaine Larsen | attacks Stella Novak |
| 212 | Witness Jose Garcia says that Jasper Ionescu is unreliable | Jose Garcia | attacks Jasper Ionescu |
| 213 | Witness Sadira Okafor says that Benjamin Murphy is unreliable | Sadira Okafor | attacks Benjamin Murphy |
| 214 | Witness Anabella Rossi says that Austin Petrov is unreliable | Anabella Rossi | attacks Austin Petrov |
| 215 | Witness Raelynn Silva says that Sofia Garcia is unreliable | Raelynn Silva | attacks Sofia Garcia |
| 216 | Witness Carter Fairbanks says that Maren Jablonski is unreliable | Carter Fairbanks | attacks Maren Jablonski |
| 217 | Witness Roman Novak says that Genesis Dubois is unreliable | Roman Novak | attacks Genesis Dubois |
| 218 | Witness Kaliyah Jablonski says that Rhea Kowalski is unreliable | Kaliyah Jablonski | attacks Rhea Kowalski |
| 219 | Witness Aaron Novak says that Callista Ishikawa is unreliable | Aaron Novak | attacks Callista Ishikawa |
| 220 | Witness Lynx Garcia says that Peyton Dubois is unreliable | Lynx Garcia | attacks Peyton Dubois |
| 221 | Witness Leani Novak says that Logan Eriksen is unreliable | Leani Novak | attacks Logan Eriksen |
| 222 | Witness Josie Thompson says that Olwen Hargrove is unreliable | Josie Thompson | attacks Olwen Hargrove |
| 223 | Witness Santiago Nguyen says that Farah Silva is unreliable | Santiago Nguyen | attacks Farah Silva |
| 224 | Witness Raina Lindqvist says that Jamiya Kowalski is unreliable | Raina Lindqvist | attacks Jamiya Kowalski |
| 225 | Witness Arabelle Hargrove says that Dominic Popescu is unreliable | Arabelle Hargrove | attacks Dominic Popescu |
| 226 | Witness Avani Abernathy says that Landry Castellano is unreliable | Avani Abernathy | attacks Landry Castellano |
| 227 | Witness Saia Nguyen says that Ottilie Nakamura is unreliable | Saia Nguyen | attacks Ottilie Nakamura |
| 228 | Witness Remi Gallagher says that Lucas Gallagher is unreliable | Remi Gallagher | attacks Lucas Gallagher |
| 229 | Witness Kalani Hargrove says that Wynter Fairbanks is unreliable | Kalani Hargrove | attacks Wynter Fairbanks |
| 230 | Witness Celine Gallagher says that Anabella Moreau is unreliable | Celine Gallagher | attacks Anabella Moreau |
| 231 | Witness Veda Lindqvist says that Zinnia Eriksen is unreliable | Veda Lindqvist | attacks Zinnia Eriksen |
| 232 | Witness Rhea Murphy says that Jaxon Jablonski is unreliable | Rhea Murphy | attacks Jaxon Jablonski |
| 233 | Witness Alia Petrov says that Sariyah Okafor is unreliable | Alia Petrov | attacks Sariyah Okafor |
| 234 | Witness Alaina Ishikawa says that Sariah Moreau is unreliable | Alaina Ishikawa | attacks Sariah Moreau |
| 235 | Witness Soraya Hargrove says that Orion Oyelaran is unreliable | Soraya Hargrove | attacks Orion Oyelaran |
| 236 | Witness Kenna Schmidt says that Liana Brennan is unreliable | Kenna Schmidt | attacks Liana Brennan |
| 237 | Witness Eliana Moreau says that Winslow Fairbanks is unreliable | Eliana Moreau | attacks Winslow Fairbanks |
| 238 | Witness Aidan Popescu says that Zuri Ishikawa is unreliable | Aidan Popescu | attacks Zuri Ishikawa |
| 239 | Witness Bram Fairbanks says that Bria Ishikawa is unreliable | Bram Fairbanks | attacks Bria Ishikawa |
| 240 | Witness Azalea Dubois says that Max Nguyen is unreliable | Azalea Dubois | attacks Max Nguyen |
| 241 | Witness Daisy Moreau says that Kaylin Popescu is unreliable | Daisy Moreau | attacks Kaylin Popescu |
| 242 | Witness Keely Novak says that Kiera Larsen is unreliable | Keely Novak | attacks Kiera Larsen |
| 243 | Witness Ursula Silva says that Maylin Lindqvist is unreliable | Ursula Silva | attacks Maylin Lindqvist |
| 244 | Witness Kinley Larsen says that Arlo Ishikawa is unreliable | Kinley Larsen | attacks Arlo Ishikawa |
| 245 | Witness Kyla Tanaka says that Ulric Oyelaran is unreliable | Kyla Tanaka | attacks Ulric Oyelaran |
| 246 | Witness Rhiannon Silva says that Anna Ionescu is unreliable | Rhiannon Silva | attacks Anna Ionescu |
| 247 | Witness Felicity Abernathy says that Farah Abernathy is unreliable | Felicity Abernathy | attacks Farah Abernathy |
| 248 | Witness Willow Hargrove says that Ian Gallagher is unreliable | Willow Hargrove | attacks Ian Gallagher |
| 249 | Witness Hollis Gallagher says that Charlotte Popescu is unreliable | Hollis Gallagher | attacks Charlotte Popescu |
| 250 | Witness Nova Nguyen says that Aria Brennan is unreliable | Nova Nguyen | attacks Aria Brennan |
| 251 | Witness Kyla Rossi says that Tessa Hargrove is unreliable | Kyla Rossi | attacks Tessa Hargrove |
| 252 | Witness Summer Larsen says that Arden Hargrove is unreliable | Summer Larsen | attacks Arden Hargrove |
| 253 | Witness Mackayla Garcia says that Tanner Hargrove is unreliable | Mackayla Garcia | attacks Tanner Hargrove |
| 254 | Witness Wynter Silva says that Wilhelm Delacroix is unreliable | Wynter Silva | attacks Wilhelm Delacroix |
| 255 | Witness Elaine Ionescu says that Janiyah Hargrove is unreliable | Elaine Ionescu | attacks Janiyah Hargrove |
| 256 | Witness Genesis Kovacs says that Kaliyah Jablonski is unreliable | Genesis Kovacs | attacks Kaliyah Jablonski |
| 257 | Witness Adrian Ishikawa says that Davina Novak is unreliable | Adrian Ishikawa | attacks Davina Novak |
| 258 | Witness Stormy Murphy says that Scarlett Ishikawa is unreliable | Stormy Murphy | attacks Scarlett Ishikawa |
| 259 | Witness Raegan Oyelaran says that Sebastian Ishikawa is unreliable | Raegan Oyelaran | attacks Sebastian Ishikawa |
| 260 | Witness Lyla Ionescu says that Lucian Fairbanks is unreliable | Lyla Ionescu | attacks Lucian Fairbanks |
| 261 | Witness Jeremiah Popescu says that Caleb Hargrove is unreliable | Jeremiah Popescu | attacks Caleb Hargrove |
| 262 | Witness Maren Jablonski says that Xavier Ionescu is unreliable | Maren Jablonski | attacks Xavier Ionescu |
| 263 | Witness Reagan Murphy says that Savannah Petrov is unreliable | Reagan Murphy | attacks Savannah Petrov |
| 264 | Witness Emilia Moreau says that Linnea Larsen is unreliable | Emilia Moreau | attacks Linnea Larsen |
| 265 | Witness Rhiannon Haddad says that Mariah Larsen is unreliable | Rhiannon Haddad | attacks Mariah Larsen |
| 266 | Witness Ursula Abernathy says that Tamsin Garcia is unreliable | Ursula Abernathy | attacks Tamsin Garcia |
| 267 | Witness Jenna Kovacs says that Lynx Eriksen is unreliable | Jenna Kovacs | attacks Lynx Eriksen |
| 268 | Witness Charlie Kovacs says that Elaine Larsen is unreliable | Charlie Kovacs | attacks Elaine Larsen |
| 269 | Witness Tessa Fairbanks says that Harlow Kovacs is unreliable | Tessa Fairbanks | attacks Harlow Kovacs |
| 270 | Witness Emily Fairbanks says that Evelyn Castellano is unreliable | Emily Fairbanks | attacks Evelyn Castellano |
| 271 | Witness Oakley Lindqvist says that Chloe Murphy is unreliable | Oakley Lindqvist | attacks Chloe Murphy |
| 272 | Witness Emily Popescu says that Felicity Abernathy is unreliable | Emily Popescu | attacks Felicity Abernathy |
| 273 | Witness Lennox Silva says that Jack Ishikawa is unreliable | Lennox Silva | attacks Jack Ishikawa |
| 274 | Witness Lucian Ionescu says that Zaila Larsen is unreliable | Lucian Ionescu | attacks Zaila Larsen |
| 275 | Witness Nia Nguyen says that Rhiannon Haddad is unreliable | Nia Nguyen | attacks Rhiannon Haddad |
| 276 | Witness Easton Moreau says that Mira Petrov is unreliable | Easton Moreau | attacks Mira Petrov |
| 277 | Witness Greyson Jablonski says that Eviana Popescu is unreliable | Greyson Jablonski | attacks Eviana Popescu |
| 278 | Witness Clover Dubois says that Xenia Petrov is unreliable | Clover Dubois | attacks Xenia Petrov |
| 279 | Witness Carter Eriksen says that Landry Hargrove is unreliable | Carter Eriksen | attacks Landry Hargrove |
| 280 | Witness Lotte Thompson says that Bruno Novak is unreliable | Lotte Thompson | attacks Bruno Novak |
| 281 | Witness Ivy Gallagher says that Kiera Moreau is unreliable | Ivy Gallagher | attacks Kiera Moreau |
| 282 | Witness Maelynn Schmidt says that Connor Kovacs is unreliable | Maelynn Schmidt | attacks Connor Kovacs |
| 283 | Witness Ivy Garcia says that Adrian Ishikawa is unreliable | Ivy Garcia | attacks Adrian Ishikawa |
| 284 | Witness Jamiya Kowalski says that Raina Ionescu is unreliable | Jamiya Kowalski | attacks Raina Ionescu |
| 285 | Witness Emily Haddad says that Odalys Kowalski is unreliable | Emily Haddad | attacks Odalys Kowalski |
| 286 | Witness Rhea Kowalski says that Jett Ionescu is unreliable | Rhea Kowalski | attacks Jett Ionescu |
| 287 | Witness Sofia Garcia says that Remi Gallagher is unreliable | Sofia Garcia | attacks Remi Gallagher |
| 288 | Witness Soraya Silva says that Harlow Murphy is unreliable | Soraya Silva | attacks Harlow Murphy |
| 289 | Witness Taylor Castellano says that Elsie Lindqvist is unreliable | Taylor Castellano | attacks Elsie Lindqvist |
| 290 | Witness Norah Thompson says that Oaklee Dubois is unreliable | Norah Thompson | attacks Oaklee Dubois |
| 291 | Witness Matteo Murphy says that Zoe Thompson is unreliable | Matteo Murphy | attacks Zoe Thompson |
| 292 | Witness Cassie Petrov says that Raegan Ionescu is unreliable | Cassie Petrov | attacks Raegan Ionescu |
| 293 | Witness Tinsley Silva says that Elysia Thompson is unreliable | Tinsley Silva | attacks Elysia Thompson |
| 294 | Witness Zoe Thompson says that Layne Oyelaran is unreliable | Zoe Thompson | attacks Layne Oyelaran |
| 295 | Witness Ashby Nguyen says that Callie Larsen is unreliable | Ashby Nguyen | attacks Callie Larsen |
| 296 | Witness Kyla Gallagher says that Alana Kowalski is unreliable | Kyla Gallagher | attacks Alana Kowalski |
| 297 | Witness Yara Moreau says that Mira Nakamura is unreliable | Yara Moreau | attacks Mira Nakamura |
| 298 | Witness Zaria Delacroix says that Theo Popescu is unreliable | Zaria Delacroix | attacks Theo Popescu |
| 299 | Witness Lynx Eriksen says that Quinn Nguyen is unreliable | Lynx Eriksen | attacks Quinn Nguyen |
| 300 | Witness Kaylin Popescu says that Madelyn Ionescu is unreliable | Kaylin Popescu | attacks Madelyn Ionescu |
| 301 | Witness Maeve Ionescu says that Skya Ishikawa is unreliable | Maeve Ionescu | attacks Skya Ishikawa |
| 302 | Witness Janiyah Tanaka says that Saia Nguyen is unreliable | Janiyah Tanaka | attacks Saia Nguyen |
| 303 | Witness Kiera Moreau says that Charlie Kovacs is unreliable | Kiera Moreau | attacks Charlie Kovacs |
| 304 | Witness Oskar Ishikawa says that Lucas Thompson is unreliable | Oskar Ishikawa | attacks Lucas Thompson |
| 305 | Witness Nolan Murphy says that Ursula Abernathy is unreliable | Nolan Murphy | attacks Ursula Abernathy |
| 306 | Witness Janiyah Abernathy says that Josie Thompson is unreliable | Janiyah Abernathy | attacks Josie Thompson |
| 307 | Witness Leoni Novak says that Viggo Popescu is unreliable | Leoni Novak | attacks Viggo Popescu |
| 308 | Witness Adira Brennan says that Xanthe Nakamura is unreliable | Adira Brennan | attacks Xanthe Nakamura |
| 309 | Witness Viggo Moreau says that Benjamin Rossi is unreliable | Viggo Moreau | attacks Benjamin Rossi |
| 310 | Witness Mackayla Larsen says that Jose Garcia is unreliable | Mackayla Larsen | attacks Jose Garcia |
| 311 | Witness Stella Ionescu says that Arlo Abernathy is unreliable | Stella Ionescu | attacks Arlo Abernathy |
| 312 | Witness Elowen Petrov says that Willow Castellano is unreliable | Elowen Petrov | attacks Willow Castellano |
| 313 | Witness Davina Silva says that Nolan Murphy is unreliable | Davina Silva | attacks Nolan Murphy |
| 314 | Witness Indigo Larsen says that Odalys Jablonski is unreliable | Indigo Larsen | attacks Odalys Jablonski |
| 315 | Witness Christopher Okafor says that Veda Lindqvist is unreliable | Christopher Okafor | attacks Veda Lindqvist |
| 316 | Witness Andrew Kovacs says that Aurora Silva is unreliable | Andrew Kovacs | attacks Aurora Silva |
| 317 | Witness Sariyah Thompson says that Jorja Okafor is unreliable | Sariyah Thompson | attacks Jorja Okafor |
| 318 | Witness Gabriel Eriksen says that Arabelle Dubois is unreliable | Gabriel Eriksen | attacks Arabelle Dubois |
| 319 | Witness Quinn Nguyen says that Leah Abernathy is unreliable | Quinn Nguyen | attacks Leah Abernathy |
| 320 | Witness Victoria Ishikawa says that Farrah Silva is unreliable | Victoria Ishikawa | attacks Farrah Silva |
| 321 | Witness Makai Oyelaran says that Owen Ishikawa is unreliable | Makai Oyelaran | attacks Owen Ishikawa |
| 322 | Witness Odalys Kowalski says that Ezra Dubois is unreliable | Odalys Kowalski | attacks Ezra Dubois |
| 323 | Witness Elaine Petrov says that Stormy Murphy is unreliable | Elaine Petrov | attacks Stormy Murphy |
| 324 | Witness Owen Popescu says that Raelynn Tanaka is unreliable | Owen Popescu | attacks Raelynn Tanaka |
| 325 | Witness Landry Hargrove says that Kaydence Ionescu is unreliable | Landry Hargrove | attacks Kaydence Ionescu |
| 326 | Witness Inez Hargrove says that Winslow Ishikawa is unreliable | Inez Hargrove | attacks Winslow Ishikawa |
| 327 | Witness Makai Dubois says that Ryan Eriksen is unreliable | Makai Dubois | attacks Ryan Eriksen |
| 328 | Witness Rina Eriksen says that Jose Oyelaran is unreliable | Rina Eriksen | attacks Jose Oyelaran |
| 329 | Witness Journey Brennan says that Christopher Okafor is unreliable | Journey Brennan | attacks Christopher Okafor |
| 330 | Witness Allison Lindqvist says that Hollis Gallagher is unreliable | Allison Lindqvist | attacks Hollis Gallagher |
| 331 | Witness Matthew Hargrove says that Mary Haddad is unreliable | Matthew Hargrove | attacks Mary Haddad |
| 332 | Witness Maxine Fairbanks says that Zaniyah Kovacs is unreliable | Maxine Fairbanks | attacks Zaniyah Kovacs |
| 333 | Witness Olwen Jablonski says that Landry Ionescu is unreliable | Olwen Jablonski | attacks Landry Ionescu |
| 334 | Witness Solara Brennan says that Anthony Nakamura is unreliable | Solara Brennan | attacks Anthony Nakamura |
| 335 | Witness Elina Okafor says that Sable Ionescu is unreliable | Elina Okafor | attacks Sable Ionescu |
| 336 | Witness Skylar Brennan says that the defendant used a false name | Skylar Brennan | no attack |
| 337 | Witness Isaiah Tanaka says that Arwen Kowalski is unreliable | Isaiah Tanaka | attacks Arwen Kowalski |
| 338 | Witness Evelyn Lindqvist says that Grayson Novak is unreliable | Evelyn Lindqvist | attacks Grayson Novak |
| 339 | Witness Kelsey Garcia says that Marlee Abernathy is unreliable | Kelsey Garcia | attacks Marlee Abernathy |
| 340 | Witness Sarah Lindqvist says that Avani Abernathy is unreliable | Sarah Lindqvist | attacks Avani Abernathy |
| 341 | Witness Mira Petrov says that Saskia Thompson is unreliable | Mira Petrov | attacks Saskia Thompson |
| 342 | Witness Sofia Kovacs says that Jonathan Haddad is unreliable | Sofia Kovacs | attacks Jonathan Haddad |
| 343 | Witness Katherine Popescu says that Adira Brennan is unreliable | Katherine Popescu | attacks Adira Brennan |
| 344 | Witness Mira Dubois says that Makai Dubois is unreliable | Mira Dubois | attacks Makai Dubois |
| 345 | Witness Jett Ionescu says that Layne Larsen is unreliable | Jett Ionescu | attacks Layne Larsen |
| 346 | Witness Connor Delacroix says that Collins Murphy is unreliable | Connor Delacroix | attacks Collins Murphy |
| 347 | Witness Mariah Larsen says that Violet Nguyen is unreliable | Mariah Larsen | attacks Violet Nguyen |
| 348 | Witness Mason Garcia says that Tinsley Silva is unreliable | Mason Garcia | attacks Tinsley Silva |
| 349 | Witness Keren Haddad says that Charlotte Moreau is unreliable | Keren Haddad | attacks Charlotte Moreau |
| 350 | Witness Roslyn Ishikawa says that Nico Garcia is unreliable | Roslyn Ishikawa | attacks Nico Garcia |
| 351 | Witness Lydia Oyelaran says that Ursula Silva is unreliable | Lydia Oyelaran | attacks Ursula Silva |
| 352 | Witness Marlee Abernathy says that Kendra Gallagher is unreliable | Marlee Abernathy | attacks Kendra Gallagher |
| 353 | Witness Zora Nguyen says that Raelynn Petrov is unreliable | Zora Nguyen | attacks Raelynn Petrov |
| 354 | Witness Nyah Garcia says that Nova Oyelaran is unreliable | Nyah Garcia | attacks Nova Oyelaran |
| 355 | Witness Hudson Nakamura says that Isabella Garcia is unreliable | Hudson Nakamura | attacks Isabella Garcia |
| 356 | Witness Hazel Thompson says that Kailani Brennan is unreliable | Hazel Thompson | attacks Kailani Brennan |
| 357 | Witness Xenia Nakamura says that Ivy Garcia is unreliable | Xenia Nakamura | attacks Ivy Garcia |
| 358 | Witness Allison Novak says that Brantley Petrov is unreliable | Allison Novak | attacks Brantley Petrov |
| 359 | Witness Asher Garcia says that Aaron Novak is unreliable | Asher Garcia | attacks Aaron Novak |
| 360 | Witness Maverick Hargrove says that Rhiannon Silva is unreliable | Maverick Hargrove | attacks Rhiannon Silva |
| 361 | Witness Zaniyah Kovacs says that Etta Okafor is unreliable | Zaniyah Kovacs | attacks Etta Okafor |
| 362 | Witness Aria Brennan says that Brooklyn Garcia is unreliable | Aria Brennan | attacks Brooklyn Garcia |
| 363 | Witness Raelynn Petrov says that Leila Dubois is unreliable | Raelynn Petrov | attacks Leila Dubois |
| 364 | Witness Brantley Eriksen says that Azalea Dubois is unreliable | Brantley Eriksen | attacks Azalea Dubois |
| 365 | Witness Kyrah Okafor says that Raina Lindqvist is unreliable | Kyrah Okafor | attacks Raina Lindqvist |
| 366 | Witness Mabel Gallagher says that Celine Gallagher is unreliable | Mabel Gallagher | attacks Celine Gallagher |
| 367 | Witness Ashlynn Ionescu says that Teagan Larsen is unreliable | Ashlynn Ionescu | attacks Teagan Larsen |
| 368 | Witness Xanthe Nakamura says that Clover Dubois is unreliable | Xanthe Nakamura | attacks Clover Dubois |
| 369 | Witness Jeremiah Jablonski says that Roslyn Ishikawa is unreliable | Jeremiah Jablonski | attacks Roslyn Ishikawa |
| 370 | Witness Lydia Lindqvist says that Victoria Lindqvist is unreliable | Lydia Lindqvist | attacks Victoria Lindqvist |
| 371 | Witness Dalia Jablonski says that Asher Garcia is unreliable | Dalia Jablonski | attacks Asher Garcia |
| 372 | Witness Arwen Kowalski says that Carter Tanaka is unreliable | Arwen Kowalski | attacks Carter Tanaka |
| 373 | Witness Kaydence Ionescu says that Zora Nguyen is unreliable | Kaydence Ionescu | attacks Zora Nguyen |
| 374 | Witness Layne Haddad says that Callan Hargrove is unreliable | Layne Haddad | attacks Callan Hargrove |
| 375 | Witness Callie Larsen says that Sadira Okafor is unreliable | Callie Larsen | attacks Sadira Okafor |
| 376 | Witness Madison Kovacs says that Emily Fairbanks is unreliable | Madison Kovacs | attacks Emily Fairbanks |
| 377 | Witness Felicity Brennan says that Samantha Okafor is unreliable | Felicity Brennan | attacks Samantha Okafor |
| 378 | Witness Madison Novak says that Emily Haddad is unreliable | Madison Novak | attacks Emily Haddad |
| 379 | Witness Jessamy Brennan says that Charlie Okafor is unreliable | Jessamy Brennan | attacks Charlie Okafor |
| 380 | Witness Callista Rossi says that Rhiannon Petrov is unreliable | Callista Rossi | attacks Rhiannon Petrov |
| 381 | Witness Davina Novak says that Emily Popescu is unreliable | Davina Novak | attacks Emily Popescu |
| 382 | Witness Lennox Schmidt says that Freya Tanaka is unreliable | Lennox Schmidt | attacks Freya Tanaka |
| 383 | Witness Brooklyn Schmidt says that Rayna Silva is unreliable | Brooklyn Schmidt | attacks Rayna Silva |
| 384 | Witness Noemi Kowalski says that Max Thompson is unreliable | Noemi Kowalski | attacks Max Thompson |
| 385 | Witness Kallie Kowalski says that Kayleigh Eriksen is unreliable | Kallie Kowalski | attacks Kayleigh Eriksen |
| 386 | Witness Samantha Tanaka says that Melanie Tanaka is unreliable | Samantha Tanaka | attacks Melanie Tanaka |
| 387 | Witness Jorja Ishikawa says that Elif Kovacs is unreliable | Jorja Ishikawa | attacks Elif Kovacs |
| 388 | Witness Anwen Gallagher says that Daxton Silva is unreliable | Anwen Gallagher | attacks Daxton Silva |
| 389 | Witness Ottilie Kovacs says that Connor Delacroix is unreliable | Ottilie Kovacs | attacks Connor Delacroix |
| 390 | Witness Lillian Dubois says that Mackayla Silva is unreliable | Lillian Dubois | attacks Mackayla Silva |
| 391 | Witness Imani Silva says that Ember Lindqvist is unreliable | Imani Silva | attacks Ember Lindqvist |
| 392 | Witness Emersyn Ishikawa says that the defendant planned the crime | Emersyn Ishikawa | no attack |
| 393 | Witness Clover Nguyen says that Carter Eriksen is unreliable | Clover Nguyen | attacks Carter Eriksen |
| 394 | Witness Sariah Delacroix says that Hudson Nakamura is unreliable | Sariah Delacroix | attacks Hudson Nakamura |
| 395 | Witness Evelyn Castellano says that Peyton Fairbanks is unreliable | Evelyn Castellano | attacks Peyton Fairbanks |
| 396 | Witness Isla Thompson says that Maxton Nakamura is unreliable | Isla Thompson | attacks Maxton Nakamura |
| 397 | Witness Sariyah Larsen says that Philomena Haddad is unreliable | Sariyah Larsen | attacks Philomena Haddad |
| 398 | Witness Stella Hargrove says that Kaydence Hargrove is unreliable | Stella Hargrove | attacks Kaydence Hargrove |
| 399 | Witness Tessa Eriksen says that Isla Thompson is unreliable | Tessa Eriksen | attacks Isla Thompson |
| 400 | Witness Monroe Kovacs says that Riley Popescu is unreliable | Monroe Kovacs | attacks Riley Popescu |
| 401 | Witness Ottilie Nakamura says that Eliana Moreau is unreliable | Ottilie Nakamura | attacks Eliana Moreau |
| 402 | Witness Emma Ishikawa says that Gabriel Eriksen is unreliable | Emma Ishikawa | attacks Gabriel Eriksen |
| 403 | Witness Azalea Thompson says that Sofia Kovacs is unreliable | Azalea Thompson | attacks Sofia Kovacs |
| 404 | Witness Bria Eriksen says that Hollis Lindqvist is unreliable | Bria Eriksen | attacks Hollis Lindqvist |
| 405 | Witness Aria Nakamura says that the witness changed testimony | Aria Nakamura | no attack |
| 406 | Witness Kaydence Hargrove says that Madelyn Kowalski is unreliable | Kaydence Hargrove | attacks Madelyn Kowalski |
| 407 | Witness Etta Eriksen says that Saffron Brennan is unreliable | Etta Eriksen | attacks Saffron Brennan |
| 408 | Witness Max Thompson says that Zadie Hargrove is unreliable | Max Thompson | attacks Zadie Hargrove |
| 409 | Witness Ulric Oyelaran says that Kieran Ionescu is unreliable | Ulric Oyelaran | attacks Kieran Ionescu |
| 410 | Witness Brielle Moreau says that Anwen Gallagher is unreliable | Brielle Moreau | attacks Anwen Gallagher |
| 411 | Witness Matteo Okafor says that Lillian Dubois is unreliable | Matteo Okafor | attacks Lillian Dubois |
| 412 | Witness Owen Ishikawa says that Sarah Lindqvist is unreliable | Owen Ishikawa | attacks Sarah Lindqvist |
| 413 | Witness Collins Murphy says that Katherine Popescu is unreliable | Collins Murphy | attacks Katherine Popescu |
| 414 | Witness Ezra Dubois says that Victoria Ishikawa is unreliable | Ezra Dubois | attacks Victoria Ishikawa |
| 415 | Witness Mila Fairbanks says that Evelyn Lindqvist is unreliable | Mila Fairbanks | attacks Evelyn Lindqvist |
| 416 | Witness Josie Tanaka says that the hotel booking was confirmed | Josie Tanaka | no attack |
| 417 | Witness Noah Nakamura says that Etta Garcia is unreliable | Noah Nakamura | attacks Etta Garcia |
| 418 | Witness Greyson Okafor says that Felicity Brennan is unreliable | Greyson Okafor | attacks Felicity Brennan |
| 419 | Witness Farah Murphy says that Avani Garcia is unreliable | Farah Murphy | attacks Avani Garcia |
| 420 | Witness Grayson Delacroix says that Kynlee Haddad is unreliable | Grayson Delacroix | attacks Kynlee Haddad |
| 421 | Witness Marlee Jablonski says that Lydia Popescu is unreliable | Marlee Jablonski | attacks Lydia Popescu |
| 422 | Witness Zane Kovacs says that Lyla Oyelaran is unreliable | Zane Kovacs | attacks Lyla Oyelaran |
| 423 | Witness Raegan Ionescu says that Alana Silva is unreliable | Raegan Ionescu | attacks Alana Silva |
| 424 | Witness Caitlyn Fairbanks says that Nova Thompson is unreliable | Caitlyn Fairbanks | attacks Nova Thompson |
| 425 | Witness Melanie Tanaka says that Caitlyn Fairbanks is unreliable | Melanie Tanaka | attacks Caitlyn Fairbanks |
| 426 | Witness Vesna Okafor says that Ezra Murphy is unreliable | Vesna Okafor | attacks Ezra Murphy |
| 427 | Witness Rosalie Lindqvist says that Stella Hargrove is unreliable | Rosalie Lindqvist | attacks Stella Hargrove |
| 428 | Witness Adalyn Popescu says that Lennox Schmidt is unreliable | Adalyn Popescu | attacks Lennox Schmidt |
| 429 | Witness Alistair Silva says that Eithne Murphy is unreliable | Alistair Silva | attacks Eithne Murphy |
| 430 | Witness Teagan Larsen says that Charlie Thompson is unreliable | Teagan Larsen | attacks Charlie Thompson |
| 431 | Witness Rhiannon Petrov says that Raelynn Silva is unreliable | Rhiannon Petrov | attacks Raelynn Silva |
| 432 | Witness Josiah Rossi says that Dalia Oyelaran is unreliable | Josiah Rossi | attacks Dalia Oyelaran |
| 433 | Witness Elle Nakamura says that Vesna Tanaka is unreliable | Elle Nakamura | attacks Vesna Tanaka |
| 434 | Witness Layna Dubois says that Quincy Jablonski is unreliable | Layna Dubois | attacks Quincy Jablonski |
| 435 | Witness Alia Garcia says that Zafira Ionescu is unreliable | Alia Garcia | attacks Zafira Ionescu |
| 436 | Witness Orion Oyelaran says that Kyla Gallagher is unreliable | Orion Oyelaran | attacks Kyla Gallagher |
| 437 | Witness Arlo Abernathy says that Kyrah Okafor is unreliable | Arlo Abernathy | attacks Kyrah Okafor |
| 438 | Witness Riley Popescu says that Xenia Nakamura is unreliable | Riley Popescu | attacks Xenia Nakamura |
| 439 | Witness Scarlett Ishikawa says that Viggo Novak is unreliable | Scarlett Ishikawa | attacks Viggo Novak |
| 440 | Witness Jose Oyelaran says that Dario Larsen is unreliable | Jose Oyelaran | attacks Dario Larsen |
| 441 | Witness Sadie Moreau says that Stella Okafor is unreliable | Sadie Moreau | attacks Stella Okafor |
| 442 | Witness Tatum Petrov says that Taylor Castellano is unreliable | Tatum Petrov | attacks Taylor Castellano |
| 443 | Witness Kiera Larsen says that Nova Nguyen is unreliable | Kiera Larsen | attacks Nova Nguyen |
| 444 | Witness Josiah Abernathy says that Elina Okafor is unreliable | Josiah Abernathy | attacks Elina Okafor |
| 445 | Witness Nova Kovacs says that Norah Thompson is unreliable | Nova Kovacs | attacks Norah Thompson |
| 446 | Witness Dalia Oyelaran says that Marlee Eriksen is unreliable | Dalia Oyelaran | attacks Marlee Eriksen |
| 447 | Witness Rayna Silva says that Owen Popescu is unreliable | Rayna Silva | attacks Owen Popescu |
| 448 | Witness Benjamin Abernathy says that Braelyn Castellano is unreliable | Benjamin Abernathy | attacks Braelyn Castellano |
| 449 | Witness Ember Lindqvist says that Jorja Ishikawa is unreliable | Ember Lindqvist | attacks Jorja Ishikawa |
| 450 | Witness Lucas Thompson says that Harley Jablonski is unreliable | Lucas Thompson | attacks Harley Jablonski |
| 451 | Witness Zafira Ionescu says that Dylan Hargrove is unreliable | Zafira Ionescu | attacks Dylan Hargrove |
| 452 | Witness Lincoln Gallagher says that Reyna Lindqvist is unreliable | Lincoln Gallagher | attacks Reyna Lindqvist |
| 453 | Witness Aidan Hargrove says that Theo Castellano is unreliable | Aidan Hargrove | attacks Theo Castellano |
| 454 | Witness Josie Larsen says that Lennox Thompson is unreliable | Josie Larsen | attacks Lennox Thompson |
| 455 | Witness Viggo Novak says that Gaspard Tanaka is unreliable | Viggo Novak | attacks Gaspard Tanaka |
| 456 | Witness Oaklee Dubois says that Summer Larsen is unreliable | Oaklee Dubois | attacks Summer Larsen |
| 457 | Witness Jasper Ionescu says that Nikolas Popescu is unreliable | Jasper Ionescu | attacks Nikolas Popescu |
| 458 | Witness Nikolas Popescu says that Elle Okafor is unreliable | Nikolas Popescu | attacks Elle Okafor |
| 459 | Witness Matthew Haddad says that Davina Silva is unreliable | Matthew Haddad | attacks Davina Silva |
| 460 | Witness Grayson Novak says that Brantley Eriksen is unreliable | Grayson Novak | attacks Brantley Eriksen |
| 461 | Witness Kieran Ionescu says that Janiyah Tanaka is unreliable | Kieran Ionescu | attacks Janiyah Tanaka |
| 462 | Witness Quincy Brennan says that Lydia Oyelaran is unreliable | Quincy Brennan | attacks Lydia Oyelaran |
| 463 | Witness Kayleigh Eriksen says that Lyla Lindqvist is unreliable | Kayleigh Eriksen | attacks Lyla Lindqvist |
| 464 | Witness Salvador Ionescu says that Nyah Hargrove is unreliable | Salvador Ionescu | attacks Nyah Hargrove |
| 465 | Witness Kaylani Fairbanks says that Kaylee Novak is unreliable | Kaylani Fairbanks | attacks Kaylee Novak |
| 466 | Witness Harmony Okafor says that Ayleen Murphy is unreliable | Harmony Okafor | attacks Ayleen Murphy |
| 467 | Witness Paisley Popescu says that Inez Castellano is unreliable | Paisley Popescu | attacks Inez Castellano |
| 468 | Witness Avani Garcia says that Aidan Jablonski is unreliable | Avani Garcia | attacks Aidan Jablonski |
| 469 | Witness Savannah Petrov says that Noah Nakamura is unreliable | Savannah Petrov | attacks Noah Nakamura |
| 470 | Witness Rhiannon Brennan says that Isaiah Tanaka is unreliable | Rhiannon Brennan | attacks Isaiah Tanaka |
| 471 | Witness Lillian Kowalski says that Henry Novak is unreliable | Lillian Kowalski | attacks Henry Novak |
| 472 | Witness Kaylee Kovacs says that Maelyn Silva is unreliable | Kaylee Kovacs | attacks Maelyn Silva |
| 473 | Witness Henry Novak says that Ashlynn Ionescu is unreliable | Henry Novak | attacks Ashlynn Ionescu |
| 474 | Witness Elle Okafor says that Tessa Fairbanks is unreliable | Elle Okafor | attacks Tessa Fairbanks |
| 475 | Witness Christian Jablonski says that Alayna Okafor is unreliable | Christian Jablonski | attacks Alayna Okafor |
| 476 | Witness Leah Abernathy says that Vesna Okafor is unreliable | Leah Abernathy | attacks Vesna Okafor |
| 477 | Witness Anaya Castellano says that Quincy Brennan is unreliable | Anaya Castellano | attacks Quincy Brennan |
| 478 | Witness James Garcia says that Rina Moreau is unreliable | James Garcia | attacks Rina Moreau |
| 479 | Witness Sebastian Ishikawa says that Leena Eriksen is unreliable | Sebastian Ishikawa | attacks Leena Eriksen |
| 480 | Witness Devyn Brennan says that Madison Novak is unreliable | Devyn Brennan | attacks Madison Novak |
| 481 | Witness Anaya Ionescu says that Angela Abernathy is unreliable | Anaya Ionescu | attacks Angela Abernathy |
| 482 | Witness Dylan Hargrove says that Callie Rossi is unreliable | Dylan Hargrove | attacks Callie Rossi |
| 483 | Witness Kaylani Moreau says that Kenji Oyelaran is unreliable | Kaylani Moreau | attacks Kenji Oyelaran |
| 484 | Witness Leif Schmidt says that Rhea Murphy is unreliable | Leif Schmidt | attacks Rhea Murphy |
| 485 | Witness Reagan Fairbanks says that Aaron Abernathy is unreliable | Reagan Fairbanks | attacks Aaron Abernathy |
| 486 | Witness Theo Popescu says that Lyla Tanaka is unreliable | Theo Popescu | attacks Lyla Tanaka |
| 487 | Witness Inez Castellano says that Priya Okafor is unreliable | Inez Castellano | attacks Priya Okafor |
| 488 | Witness Janiyah Hargrove says that Zuri Schmidt is unreliable | Janiyah Hargrove | attacks Zuri Schmidt |
| 489 | Witness Brantley Petrov says that Alia Garcia is unreliable | Brantley Petrov | attacks Alia Garcia |
| 490 | Witness Kaylee Novak says that Alaina Ishikawa is unreliable | Kaylee Novak | attacks Alaina Ishikawa |
| 491 | Witness Skya Ishikawa says that Rohan Nakamura is unreliable | Skya Ishikawa | attacks Rohan Nakamura |
| 492 | Witness Sophia Lindqvist says that Malia Hargrove is unreliable | Sophia Lindqvist | attacks Malia Hargrove |
| 493 | Witness Samantha Okafor says that Maxine Fairbanks is unreliable | Samantha Okafor | attacks Maxine Fairbanks |
| 494 | Witness Isaac Fairbanks says that Layna Dubois is unreliable | Isaac Fairbanks | attacks Layna Dubois |
| 495 | Witness Benjamin Murphy says that Mary Lindqvist is unreliable | Benjamin Murphy | attacks Mary Lindqvist |
| 496 | Witness Leonardo Castellano says that James Garcia is unreliable | Leonardo Castellano | attacks James Garcia |
| 497 | Witness Odalys Jablonski says that Mackayla Garcia is unreliable | Odalys Jablonski | attacks Mackayla Garcia |
| 498 | Witness Jeremiah Gallagher says that Layla Garcia is unreliable | Jeremiah Gallagher | attacks Layla Garcia |
| 499 | Witness Saskia Hargrove says that Annika Oyelaran is unreliable | Saskia Hargrove | attacks Annika Oyelaran |
| 500 | Witness Daxton Silva says that Nolan Eriksen is unreliable | Daxton Silva | attacks Nolan Eriksen |
| 501 | Witness Chloe Dubois says that Kinley Larsen is unreliable | Chloe Dubois | attacks Kinley Larsen |
| 502 | Witness Peyton Dubois says that Zora Thompson is unreliable | Peyton Dubois | attacks Zora Thompson |
| 503 | Witness Philomena Haddad says that Samantha Tanaka is unreliable | Philomena Haddad | attacks Samantha Tanaka |
| 504 | Witness Madelyn Ionescu says that Imani Silva is unreliable | Madelyn Ionescu | attacks Imani Silva |
| 505 | Witness Ramiro Moreau says that Roslyn Thompson is unreliable | Ramiro Moreau | attacks Roslyn Thompson |
| 506 | Witness Mariah Ishikawa says that Skye Schmidt is unreliable | Mariah Ishikawa | attacks Skye Schmidt |
| 507 | Witness Tanner Hargrove says that Maelynn Schmidt is unreliable | Tanner Hargrove | attacks Maelynn Schmidt |
| 508 | Witness Mackayla Silva says that Lucas Haddad is unreliable | Mackayla Silva | attacks Lucas Haddad |
| 509 | Witness Bria Ishikawa says that Kinsley Novak is unreliable | Bria Ishikawa | attacks Kinsley Novak |
| 510 | Witness Rina Moreau says that Genesis Kovacs is unreliable | Rina Moreau | attacks Genesis Kovacs |
| 511 | Witness Anouk Murphy says that Lillian Fairbanks is unreliable | Anouk Murphy | attacks Lillian Fairbanks |
| 512 | Witness Priya Okafor says that Carter Fairbanks is unreliable | Priya Okafor | attacks Carter Fairbanks |
| 513 | Witness Sable Ionescu says that Solara Brennan is unreliable | Sable Ionescu | attacks Solara Brennan |
| 514 | Witness Kinsley Novak says that Sloane Rossi is unreliable | Kinsley Novak | attacks Sloane Rossi |
| 515 | Witness Millie Abernathy says that Sariyah Thompson is unreliable | Millie Abernathy | attacks Sariyah Thompson |
| 516 | Witness Kalani Schmidt says that Greyson Jablonski is unreliable | Kalani Schmidt | attacks Greyson Jablonski |
| 517 | Witness Sariah Moreau says that Aubrey Tanaka is unreliable | Sariah Moreau | attacks Aubrey Tanaka |
| 518 | Witness Wilhelm Delacroix says that Emilia Moreau is unreliable | Wilhelm Delacroix | attacks Emilia Moreau |
| 519 | Witness Quincy Jablonski says that Azalea Thompson is unreliable | Quincy Jablonski | attacks Azalea Thompson |
| 520 | Witness Lyla Tanaka says that Amari Ionescu is unreliable | Lyla Tanaka | attacks Amari Ionescu |
| 521 | Witness Yara Eriksen says that Lennox Silva is unreliable | Yara Eriksen | attacks Lennox Silva |
| 522 | Witness Celine Oyelaran says that Zafira Popescu is unreliable | Celine Oyelaran | attacks Zafira Popescu |
| 523 | Witness Calista Jablonski says that Josiah Abernathy is unreliable | Calista Jablonski | attacks Josiah Abernathy |
| 524 | Witness Leoni Moreau says that Andrew Kovacs is unreliable | Leoni Moreau | attacks Andrew Kovacs |
| 525 | Witness Annika Oyelaran says that Indigo Larsen is unreliable | Annika Oyelaran | attacks Indigo Larsen |
| 526 | Witness Adam Hargrove says that the password was shared | Adam Hargrove | no attack |
| 527 | Witness Aurora Silva says that Nova Kovacs is unreliable | Aurora Silva | attacks Nova Kovacs |
| 528 | Witness Hollis Lindqvist says that Marlee Jablonski is unreliable | Hollis Lindqvist | attacks Marlee Jablonski |

- **IN (Task 2 gold):** Adalyn Popescu, Adam Hargrove, Addison Larsen, Adrian Ishikawa, Aidan Hargrove, Aidan Jablonski, Alana Silva, Alayna Okafor, Alistair Silva, Allison Lindqvist, Amari Ionescu, Anabella Moreau, Anaya Ionescu, Andrew Kovacs, Anna Ionescu, Annika Oyelaran, Arden Hargrove, Aria Nakamura, Arlo Abernathy, Ashby Nguyen, Asher Garcia, Austin Petrov, Aveline Eriksen, Aveline Jablonski, Azaria Gallagher, Braelyn Castellano, Bram Silva, Brantley Eriksen, Brantley Petrov, Bria Eriksen, Bria Ishikawa, Brielle Moreau, Brooklyn Garcia, Bruno Nguyen, Bruno Novak, Calista Jablonski, Callan Rossi, Callie Rossi, Callista Ishikawa, Carter Eriksen, Carter Fairbanks, Carter Tanaka, Cassie Castellano, Cassie Petrov, Celine Oyelaran, Charlie Okafor, Charlotte Popescu, Chloe Murphy, Connor Delacroix, Connor Kovacs, Dagny Moreau, Daisy Moreau, Davina Silva, Daxton Silva, Dominic Popescu, Easton Moreau, Elaine Larsen, Elara Haddad, Elif Kovacs, Elina Okafor, Elle Nakamura, Elysia Thompson, Ember Lindqvist, Emersyn Ishikawa, Emilia Hargrove, Emilia Moreau, Emily Fairbanks, Emily Popescu, Etta Eriksen, Etta Garcia, Etta Okafor, Evelyn Lindqvist, Evelyn Schmidt, Eviana Popescu, Farah Abernathy, Farah Murphy, Farah Silva, Faye Kowalski, Felicity Brennan, Freya Tanaka, Gabriel Eriksen, Harley Jablonski, Harlow Murphy, Harmony Okafor, Hattie Dubois, Hazel Thompson, Henry Novak, Holden Schmidt, Hudson Nakamura, Inez Castellano, Isaac Fairbanks, Isaiah Tanaka, Isla Thompson, Ivan Petrov, Janiyah Abernathy, Janiyah Hargrove, Janiyah Tanaka, Jenna Kovacs, Jeremiah Gallagher, Jeremiah Popescu, Jett Ionescu, Jorja Okafor, Jose Garcia, Jose Oyelaran, Josiah Rossi, Josie Abernathy, Josie Tanaka, Journey Brennan, Jovan Brennan, Kai Eriksen, Kalani Hargrove, Kalani Schmidt, Kaliyah Jablonski, Katherine Popescu, Kaydence Ionescu, Kaylee Novak, Kayleigh Eriksen, Keely Gallagher, Keely Novak, Kelsey Hargrove, Kenji Oyelaran, Kenna Schmidt, Keren Haddad, Kiera Moreau, Kinley Larsen, Kyla Gallagher, Kynlee Haddad, Kyrah Fairbanks, Landry Castellano, Landry Ionescu, Layne Haddad, Layne Oyelaran, Lennox Silva, Lennox Thompson, Leonardo Castellano, Lillian Fairbanks, Logan Eriksen, Lucas Gallagher, Lyla Ionescu, Lyla Oyelaran, Lynx Garcia, Mabel Gallagher, Mackayla Silva, Madelyn Ionescu, Madelyn Kowalski, Madison Novak, Maelyn Silva, Makai Dubois, Makai Oyelaran, Marlee Abernathy, Marlee Eriksen, Marlee Jablonski, Mary Haddad, Mary Lindqvist, Mason Garcia, Matteo Murphy, Matteo Okafor, Maverick Hargrove, Max Nguyen, Maxine Fairbanks, Melanie Tanaka, Millie Abernathy, Mireille Dubois, Mireille Larsen, Monroe Kovacs, Nia Jablonski, Nikolas Popescu, Noemi Kowalski, Nova Kovacs, Nova Nguyen, Nova Oyelaran, Nova Thompson, Nyah Hargrove, Oaklee Dubois, Odalys Jablonski, Odalys Kowalski, Odalys Moreau, Olivia Schmidt, Olwen Hargrove, Ophelia Abernathy, Oskar Ishikawa, Ottilie Nakamura, Parker Delacroix, Peyton Fairbanks, Philomena Haddad, Quincy Brennan, Quincy Jablonski, Quinn Nguyen, Raegan Haddad, Raelynn Petrov, Raelynn Tanaka, Raina Ionescu, Raina Lindqvist, Raya Schmidt, Rayna Silva, Reagan Fairbanks, Reyna Lindqvist, Rhea Murphy, Rhiannon Haddad, Rhiannon Petrov, Rina Moreau, Roman Novak, Roslyn Ishikawa, Roslyn Thompson, Sable Silva, Sadira Okafor, Sarah Lindqvist, Sariah Moreau, Sariah Murphy, Sariyah Okafor, Saskia Kovacs, Saskia Thompson, Savannah Petrov, Sebastian Ishikawa, Skya Ishikawa, Skye Schmidt, Skylar Brennan, Skylar Murphy, Sloane Rossi, Sofia Garcia, Sofia Kovacs, Solara Brennan, Sophia Lindqvist, Soraya Hargrove, Stella Hargrove, Stella Okafor, Stormy Murphy, Tanner Hargrove, Taylor Castellano, Teagan Ishikawa, Teagan Larsen, Tenley Ionescu, Tessa Fairbanks, Tessa Hargrove, Theo Popescu, Tiana Moreau, Trenton Kovacs, Ulric Oyelaran, Ursula Abernathy, Ursula Silva, Veda Gallagher, Veda Lindqvist, Vesna Okafor, Victoria Ishikawa, Victoria Lindqvist, Viggo Moreau, Viggo Novak, Viggo Popescu, Violet Murphy, Violet Nguyen, Willow Castellano, Willow Hargrove, Winslow Fairbanks, Winslow Ishikawa, Wren Jablonski, Wynter Silva, Xanthe Nakamura, Xavier Ionescu, Xenia Nakamura, Xenia Petrov, Yara Moreau, Zadie Hargrove, Zafira Ionescu, Zaila Larsen, Zane Petrov, Zanna Tanaka, Zora Thompson, Zuri Ishikawa
- **Task 1:** Final question: can we believe that the report was submitted? → about **Lincoln Castellano** → gold **no**

## huge · `synth-huge-017` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Farah Tanaka says that Nolan Haddad is not credible | Farah Tanaka | attacks Nolan Haddad |
| 2 | Witness Andrew Moreau says that Jessamy Novak is not credible | Andrew Moreau | attacks Jessamy Novak |
| 3 | Witness Angel Garcia says that Elowen Petrov is not credible | Angel Garcia | attacks Elowen Petrov |
| 4 | Witness Amari Abernathy says that Tamsin Fairbanks is not credible | Amari Abernathy | attacks Tamsin Fairbanks |
| 5 | Witness Elysia Jablonski says that Braelyn Silva is not credible | Elysia Jablonski | attacks Braelyn Silva |
| 6 | Witness Wren Jablonski says that Amity Castellano is not credible | Wren Jablonski | attacks Amity Castellano |
| 7 | Witness Dylan Brennan says that Lyla Garcia is not credible | Dylan Brennan | attacks Lyla Garcia |
| 8 | Witness Avery Moreau says that Kinley Thompson is not credible | Avery Moreau | attacks Kinley Thompson |
| 9 | Witness Alayna Haddad says that Aurora Nakamura is not credible | Alayna Haddad | attacks Aurora Nakamura |
| 10 | Witness Noa Okafor says that Eli Haddad is not credible | Noa Okafor | attacks Eli Haddad |
| 11 | Witness Etta Moreau says that Saia Fairbanks is not credible | Etta Moreau | attacks Saia Fairbanks |
| 12 | Witness Isha Gallagher says that Evan Kovacs is not credible | Isha Gallagher | attacks Evan Kovacs |
| 13 | Witness Elle Fairbanks says that Kai Rossi is not credible | Elle Fairbanks | attacks Kai Rossi |
| 14 | Witness Penelope Hargrove says that Bria Thompson is not credible | Penelope Hargrove | attacks Bria Thompson |
| 15 | Witness Ophelia Tanaka says that Sienna Larsen is not credible | Ophelia Tanaka | attacks Sienna Larsen |
| 16 | Witness Elaine Gallagher says that Salvador Moreau is not credible | Elaine Gallagher | attacks Salvador Moreau |
| 17 | Witness Ella Fairbanks says that Adira Okafor is not credible | Ella Fairbanks | attacks Adira Okafor |
| 18 | Witness Amira Fairbanks says that Yara Brennan is not credible | Amira Fairbanks | attacks Yara Brennan |
| 19 | Witness Elowen Delacroix says that Maylin Moreau is not credible | Elowen Delacroix | attacks Maylin Moreau |
| 20 | Witness Henry Rossi says that Mary Fairbanks is not credible | Henry Rossi | attacks Mary Fairbanks |
| 21 | Witness Ian Kowalski says that Emory Lindqvist is not credible | Ian Kowalski | attacks Emory Lindqvist |
| 22 | Witness Elaine Kowalski says that Josiah Nguyen is not credible | Elaine Kowalski | attacks Josiah Nguyen |
| 23 | Witness Christian Fairbanks says that Zaiden Nguyen is not credible | Christian Fairbanks | attacks Zaiden Nguyen |
| 24 | Witness Zoe Ionescu says that Leani Nakamura is not credible | Zoe Ionescu | attacks Leani Nakamura |
| 25 | Witness Brantley Dubois says that Sloane Novak is not credible | Brantley Dubois | attacks Sloane Novak |
| 26 | Witness Hannah Tanaka says that Penelope Nakamura is not credible | Hannah Tanaka | attacks Penelope Nakamura |
| 27 | Witness Nina Rossi says that Austin Gallagher is not credible | Nina Rossi | attacks Austin Gallagher |
| 28 | Witness Adira Castellano says that Callen Larsen is not credible | Adira Castellano | attacks Callen Larsen |
| 29 | Witness Jonathan Castellano says that Adira Castellano is not credible | Jonathan Castellano | attacks Adira Castellano |
| 30 | Witness Vale Moreau says that Soraya Ionescu is not credible | Vale Moreau | attacks Soraya Ionescu |
| 31 | Witness Philomena Fairbanks says that Jessalyn Murphy is not credible | Philomena Fairbanks | attacks Jessalyn Murphy |
| 32 | Witness Elowen Silva says that Liza Ionescu is not credible | Elowen Silva | attacks Liza Ionescu |
| 33 | Witness Sable Ionescu says that Makai Abernathy is not credible | Sable Ionescu | attacks Makai Abernathy |
| 34 | Witness Jessalyn Murphy says that Romilly Novak is not credible | Jessalyn Murphy | attacks Romilly Novak |
| 35 | Witness Alana Eriksen says that Keren Eriksen is not credible | Alana Eriksen | attacks Keren Eriksen |
| 36 | Witness Jamiya Nguyen says that Wren Jablonski is not credible | Jamiya Nguyen | attacks Wren Jablonski |
| 37 | Witness Noemi Jablonski says that Noa Okafor is not credible | Noemi Jablonski | attacks Noa Okafor |
| 38 | Witness Mason Castellano says that Raya Jablonski is not credible | Mason Castellano | attacks Raya Jablonski |
| 39 | Witness Lux Delacroix says that Pascal Murphy is not credible | Lux Delacroix | attacks Pascal Murphy |
| 40 | Witness Grayson Hargrove says that Camryn Larsen is not credible | Grayson Hargrove | attacks Camryn Larsen |
| 41 | Witness James Brennan says that Mia Fairbanks is not credible | James Brennan | attacks Mia Fairbanks |
| 42 | Witness Devyn Thompson says that Kaylin Okafor is not credible | Devyn Thompson | attacks Kaylin Okafor |
| 43 | Witness Sariyah Okafor says that Lennox Thompson is not credible | Sariyah Okafor | attacks Lennox Thompson |
| 44 | Witness Davina Popescu says that Brantley Nakamura is not credible | Davina Popescu | attacks Brantley Nakamura |
| 45 | Witness Leif Brennan says that the witness saw the event | Leif Brennan | no attack |
| 46 | Witness Fiera Ishikawa says that Aidan Tanaka is not credible | Fiera Ishikawa | attacks Aidan Tanaka |
| 47 | Witness Josiah Nguyen says that Winslow Hargrove is not credible | Josiah Nguyen | attacks Winslow Hargrove |
| 48 | Witness Alayna Tanaka says that Angel Garcia is not credible | Alayna Tanaka | attacks Angel Garcia |
| 49 | Witness Alayna Silva says that Jenevieve Fairbanks is not credible | Alayna Silva | attacks Jenevieve Fairbanks |
| 50 | Witness Robert Nguyen says that Raya Kowalski is not credible | Robert Nguyen | attacks Raya Kowalski |
| 51 | Witness Kyra Ishikawa says that Calista Petrov is not credible | Kyra Ishikawa | attacks Calista Petrov |
| 52 | Witness Livia Silva says that Amayah Petrov is not credible | Livia Silva | attacks Amayah Petrov |
| 53 | Witness Oaklee Silva says that Christopher Hargrove is not credible | Oaklee Silva | attacks Christopher Hargrove |
| 54 | Witness Calista Rossi says that Devyn Thompson is not credible | Calista Rossi | attacks Devyn Thompson |
| 55 | Witness Bodhi Kovacs says that Everlee Kowalski is not credible | Bodhi Kovacs | attacks Everlee Kowalski |
| 56 | Witness Calia Tanaka says that Amari Abernathy is not credible | Calia Tanaka | attacks Amari Abernathy |
| 57 | Witness Bruno Okafor says that Sable Novak is not credible | Bruno Okafor | attacks Sable Novak |
| 58 | Witness Wyatt Haddad says that Vale Moreau is not credible | Wyatt Haddad | attacks Vale Moreau |
| 59 | Witness Saffron Jablonski says that Isla Brennan is not credible | Saffron Jablonski | attacks Isla Brennan |
| 60 | Witness Bodhi Gallagher says that Hudson Abernathy is not credible | Bodhi Gallagher | attacks Hudson Abernathy |
| 61 | Witness Emilia Dubois says that Octavia Okafor is not credible | Emilia Dubois | attacks Octavia Okafor |
| 62 | Witness Madelyn Fairbanks says that Sariyah Okafor is not credible | Madelyn Fairbanks | attacks Sariyah Okafor |
| 63 | Witness Owen Kowalski says that Penelope Hargrove is not credible | Owen Kowalski | attacks Penelope Hargrove |
| 64 | Witness Kinley Thompson says that Noemi Jablonski is not credible | Kinley Thompson | attacks Noemi Jablonski |
| 65 | Witness Emory Murphy says that Easton Petrov is not credible | Emory Murphy | attacks Easton Petrov |
| 66 | Witness Adalyn Abernathy says that Tori Silva is not credible | Adalyn Abernathy | attacks Tori Silva |
| 67 | Witness Abigail Okafor says that Dominic Petrov is not credible | Abigail Okafor | attacks Dominic Petrov |
| 68 | Witness Calista Petrov says that Sadira Brennan is not credible | Calista Petrov | attacks Sadira Brennan |
| 69 | Witness Matthew Hargrove says that Sadie Jablonski is not credible | Matthew Hargrove | attacks Sadie Jablonski |
| 70 | Witness Skya Kowalski says that Daniel Petrov is not credible | Skya Kowalski | attacks Daniel Petrov |
| 71 | Witness Everett Nakamura says that Olivia Fairbanks is not credible | Everett Nakamura | attacks Olivia Fairbanks |
| 72 | Witness Tilly Rossi says that Alistair Murphy is not credible | Tilly Rossi | attacks Alistair Murphy |
| 73 | Witness Kaiya Jablonski says that Jaylani Brennan is not credible | Kaiya Jablonski | attacks Jaylani Brennan |
| 74 | Witness Isaac Kovacs says that Henry Rossi is not credible | Isaac Kovacs | attacks Henry Rossi |
| 75 | Witness Kieran Jablonski says that Talia Garcia is not credible | Kieran Jablonski | attacks Talia Garcia |
| 76 | Witness Mabel Larsen says that Jasper Brennan is not credible | Mabel Larsen | attacks Jasper Brennan |
| 77 | Witness Daniel Petrov says that Emersyn Gallagher is not credible | Daniel Petrov | attacks Emersyn Gallagher |
| 78 | Witness Kamara Dubois says that Vale Fairbanks is not credible | Kamara Dubois | attacks Vale Fairbanks |
| 79 | Witness Salvador Murphy says that Bodhi Abernathy is not credible | Salvador Murphy | attacks Bodhi Abernathy |
| 80 | Witness Pascal Murphy says that Adley Novak is not credible | Pascal Murphy | attacks Adley Novak |
| 81 | Witness Viggo Jablonski says that Anouk Haddad is not credible | Viggo Jablonski | attacks Anouk Haddad |
| 82 | Witness Tanner Jablonski says that Grayson Petrov is not credible | Tanner Jablonski | attacks Grayson Petrov |
| 83 | Witness Keren Okafor says that Ulric Garcia is not credible | Keren Okafor | attacks Ulric Garcia |
| 84 | Witness Amari Delacroix says that Bram Nakamura is not credible | Amari Delacroix | attacks Bram Nakamura |
| 85 | Witness Nolan Haddad says that Arden Thompson is not credible | Nolan Haddad | attacks Arden Thompson |
| 86 | Witness Leena Silva says that Eliana Silva is not credible | Leena Silva | attacks Eliana Silva |
| 87 | Witness Anouk Haddad says that Alani Oyelaran is not credible | Anouk Haddad | attacks Alani Oyelaran |
| 88 | Witness Zev Lindqvist says that Katherine Novak is not credible | Zev Lindqvist | attacks Katherine Novak |
| 89 | Witness Azalea Brennan says that Keely Rossi is not credible | Azalea Brennan | attacks Keely Rossi |
| 90 | Witness Ariana Novak says that Eva Delacroix is not credible | Ariana Novak | attacks Eva Delacroix |
| 91 | Witness Remi Moreau says that Rylan Fairbanks is not credible | Remi Moreau | attacks Rylan Fairbanks |
| 92 | Witness Skye Nguyen says that Dario Petrov is not credible | Skye Nguyen | attacks Dario Petrov |
| 93 | Witness Cyrus Rossi says that Aracely Brennan is not credible | Cyrus Rossi | attacks Aracely Brennan |
| 94 | Witness Inez Okafor says that Charles Eriksen is not credible | Inez Okafor | attacks Charles Eriksen |
| 95 | Witness Sadira Brennan says that James Brennan is not credible | Sadira Brennan | attacks James Brennan |
| 96 | Witness Hudson Abernathy says that Alia Hargrove is not credible | Hudson Abernathy | attacks Alia Hargrove |
| 97 | Witness Melody Petrov says that Lyla Nguyen is not credible | Melody Petrov | attacks Lyla Nguyen |
| 98 | Witness Ramiro Hargrove says that Solara Petrov is not credible | Ramiro Hargrove | attacks Solara Petrov |
| 99 | Witness Kinley Kowalski says that Audrey Fairbanks is not credible | Kinley Kowalski | attacks Audrey Fairbanks |
| 100 | Witness Jada Ionescu says that Layla Brennan is not credible | Jada Ionescu | attacks Layla Brennan |
| 101 | Witness Brooks Delacroix says that Jovan Dubois is not credible | Brooks Delacroix | attacks Jovan Dubois |
| 102 | Witness Avani Gallagher says that Salvador Ionescu is not credible | Avani Gallagher | attacks Salvador Ionescu |
| 103 | Witness Alia Nguyen says that Greyson Novak is not credible | Alia Nguyen | attacks Greyson Novak |
| 104 | Witness Katherine Novak says that Asher Thompson is not credible | Katherine Novak | attacks Asher Thompson |
| 105 | Witness Rylan Fairbanks says that Vesper Ishikawa is not credible | Rylan Fairbanks | attacks Vesper Ishikawa |
| 106 | Witness Ava Petrov says that Eli Schmidt is not credible | Ava Petrov | attacks Eli Schmidt |
| 107 | Witness Vivienne Jablonski says that Emilia Dubois is not credible | Vivienne Jablonski | attacks Emilia Dubois |
| 108 | Witness Lavinia Murphy says that Kaiya Jablonski is not credible | Lavinia Murphy | attacks Kaiya Jablonski |
| 109 | Witness Harrison Abernathy says that Melody Petrov is not credible | Harrison Abernathy | attacks Melody Petrov |
| 110 | Witness Merrin Gallagher says that Remi Jablonski is not credible | Merrin Gallagher | attacks Remi Jablonski |
| 111 | Witness Lavinia Oyelaran says that Emersyn Novak is not credible | Lavinia Oyelaran | attacks Emersyn Novak |
| 112 | Witness Alayna Hargrove says that Emmeline Nakamura is not credible | Alayna Hargrove | attacks Emmeline Nakamura |
| 113 | Witness Tessa Ionescu says that Lyric Haddad is not credible | Tessa Ionescu | attacks Lyric Haddad |
| 114 | Witness William Nguyen says that Olwen Lindqvist is not credible | William Nguyen | attacks Olwen Lindqvist |
| 115 | Witness Zaylee Petrov says that James Kovacs is not credible | Zaylee Petrov | attacks James Kovacs |
| 116 | Witness Phoenix Rossi says that Davina Popescu is not credible | Phoenix Rossi | attacks Davina Popescu |
| 117 | Witness Lucy Okafor says that Salvador Murphy is not credible | Lucy Okafor | attacks Salvador Murphy |
| 118 | Witness Orion Jablonski says that Amity Ionescu is not credible | Orion Jablonski | attacks Amity Ionescu |
| 119 | Witness Marigold Dubois says that Isaiah Okafor is not credible | Marigold Dubois | attacks Isaiah Okafor |
| 120 | Witness William Oyelaran says that Jenevieve Silva is not credible | William Oyelaran | attacks Jenevieve Silva |
| 121 | Witness Leoni Nakamura says that Lillian Kowalski is not credible | Leoni Nakamura | attacks Lillian Kowalski |
| 122 | Witness Sadie Jablonski says that Saskia Hargrove is not credible | Sadie Jablonski | attacks Saskia Hargrove |
| 123 | Witness Ramiro Jablonski says that Mireille Petrov is not credible | Ramiro Jablonski | attacks Mireille Petrov |
| 124 | Witness Saphira Moreau says that Nina Rossi is not credible | Saphira Moreau | attacks Nina Rossi |
| 125 | Witness Audrey Fairbanks says that Sofia Fairbanks is not credible | Audrey Fairbanks | attacks Sofia Fairbanks |
| 126 | Witness Colette Moreau says that Tiana Castellano is not credible | Colette Moreau | attacks Tiana Castellano |
| 127 | Witness Sloane Novak says that Imani Garcia is not credible | Sloane Novak | attacks Imani Garcia |
| 128 | Witness Matthew Ionescu says that Vesna Larsen is not credible | Matthew Ionescu | attacks Vesna Larsen |
| 129 | Witness Christopher Moreau says that Lucy Okafor is not credible | Christopher Moreau | attacks Lucy Okafor |
| 130 | Witness Charlee Ishikawa says that Kalani Fairbanks is not credible | Charlee Ishikawa | attacks Kalani Fairbanks |
| 131 | Witness Alia Hargrove says that Oaklee Nakamura is not credible | Alia Hargrove | attacks Oaklee Nakamura |
| 132 | Witness Soraya Ionescu says that Charlee Ishikawa is not credible | Soraya Ionescu | attacks Charlee Ishikawa |
| 133 | Witness Rafael Haddad says that Teagan Rossi is not credible | Rafael Haddad | attacks Teagan Rossi |
| 134 | Witness Bria Thompson says that Camila Dubois is not credible | Bria Thompson | attacks Camila Dubois |
| 135 | Witness Janiah Brennan says that Benjamin Ionescu is not credible | Janiah Brennan | attacks Benjamin Ionescu |
| 136 | Witness Olivia Fairbanks says that Callista Delacroix is not credible | Olivia Fairbanks | attacks Callista Delacroix |
| 137 | Witness Roslyn Fairbanks says that Avani Gallagher is not credible | Roslyn Fairbanks | attacks Avani Gallagher |
| 138 | Witness Melody Lindqvist says that Leif Gallagher is not credible | Melody Lindqvist | attacks Leif Gallagher |
| 139 | Witness Teagan Rossi says that Devyn Brennan is not credible | Teagan Rossi | attacks Devyn Brennan |
| 140 | Witness Rhea Abernathy says that Gracie Castellano is not credible | Rhea Abernathy | attacks Gracie Castellano |
| 141 | Witness Tamsin Schmidt says that Alana Eriksen is not credible | Tamsin Schmidt | attacks Alana Eriksen |
| 142 | Witness Tanner Ionescu says that Dario Delacroix is not credible | Tanner Ionescu | attacks Dario Delacroix |
| 143 | Witness Melody Eriksen says that Vesper Popescu is not credible | Melody Eriksen | attacks Vesper Popescu |
| 144 | Witness Elira Rossi says that Isabella Garcia is not credible | Elira Rossi | attacks Isabella Garcia |
| 145 | Witness Selma Thompson says that Kyra Ishikawa is not credible | Selma Thompson | attacks Kyra Ishikawa |
| 146 | Witness Tanner Lindqvist says that Trenton Novak is not credible | Tanner Lindqvist | attacks Trenton Novak |
| 147 | Witness Aria Ionescu says that Xenia Thompson is not credible | Aria Ionescu | attacks Xenia Thompson |
| 148 | Witness Leah Okafor says that Tinsley Okafor is not credible | Leah Okafor | attacks Tinsley Okafor |
| 149 | Witness Dylan Novak says that Calia Tanaka is not credible | Dylan Novak | attacks Calia Tanaka |
| 150 | Witness Layne Jablonski says that the flight was canceled | Layne Jablonski | no attack |
| 151 | Witness Norah Petrov says that Taliah Okafor is not credible | Norah Petrov | attacks Taliah Okafor |
| 152 | Witness Jett Gallagher says that Orion Abernathy is not credible | Jett Gallagher | attacks Orion Abernathy |
| 153 | Witness Violet Schmidt says that Ramiro Haddad is not credible | Violet Schmidt | attacks Ramiro Haddad |
| 154 | Witness Cassius Abernathy says that the account was hacked | Cassius Abernathy | no attack |
| 155 | Witness Phoenix Abernathy says that Janiah Brennan is not credible | Phoenix Abernathy | attacks Janiah Brennan |
| 156 | Witness Lux Oyelaran says that Gracie Castellano is not credible | Lux Oyelaran | attacks Gracie Castellano |
| 157 | Witness Tori Fairbanks says that David Brennan is not credible | Tori Fairbanks | attacks David Brennan |
| 158 | Witness Aaron Delacroix says that Reagan Brennan is not credible | Aaron Delacroix | attacks Reagan Brennan |
| 159 | Witness Gaspard Moreau says that Brielle Kovacs is not credible | Gaspard Moreau | attacks Brielle Kovacs |
| 160 | Witness Amity Castellano says that Devyn Nakamura is not credible | Amity Castellano | attacks Devyn Nakamura |
| 161 | Witness Callen Larsen says that Isla Novak is not credible | Callen Larsen | attacks Isla Novak |
| 162 | Witness Collins Brennan says that Raelynn Silva is not credible | Collins Brennan | attacks Raelynn Silva |
| 163 | Witness Zev Murphy says that Greyson Schmidt is not credible | Zev Murphy | attacks Greyson Schmidt |
| 164 | Witness Aria Garcia says that Rafael Rossi is not credible | Aria Garcia | attacks Rafael Rossi |
| 165 | Witness Dalia Rossi says that Leif Abernathy is not credible | Dalia Rossi | attacks Leif Abernathy |
| 166 | Witness Emersyn Novak says that Colton Brennan is not credible | Emersyn Novak | attacks Colton Brennan |
| 167 | Witness Taliah Okafor says that Caleb Hargrove is not credible | Taliah Okafor | attacks Caleb Hargrove |
| 168 | Witness Aracely Brennan says that Remi Moreau is not credible | Aracely Brennan | attacks Remi Moreau |
| 169 | Witness Tenley Haddad says that Elysia Jablonski is not credible | Tenley Haddad | attacks Elysia Jablonski |
| 170 | Witness Liora Eriksen says that Saskia Fairbanks is not credible | Liora Eriksen | attacks Saskia Fairbanks |
| 171 | Witness Asher Thompson says that Mary Novak is not credible | Asher Thompson | attacks Mary Novak |
| 172 | Witness Salvador Eriksen says that Alia Nguyen is not credible | Salvador Eriksen | attacks Alia Nguyen |
| 173 | Witness Kai Rossi says that Elle Popescu is not credible | Kai Rossi | attacks Elle Popescu |
| 174 | Witness Nolan Moreau says that Maelyn Gallagher is not credible | Nolan Moreau | attacks Maelyn Gallagher |
| 175 | Witness Nova Nguyen says that Isha Garcia is not credible | Nova Nguyen | attacks Isha Garcia |
| 176 | Witness Adley Popescu says that Lavinia Gallagher is not credible | Adley Popescu | attacks Lavinia Gallagher |
| 177 | Witness Alani Oyelaran says that Ramiro Rossi is not credible | Alani Oyelaran | attacks Ramiro Rossi |
| 178 | Witness Tori Silva says that Brantley Thompson is not credible | Tori Silva | attacks Brantley Thompson |
| 179 | Witness Asher Ishikawa says that Saige Moreau is not credible | Asher Ishikawa | attacks Saige Moreau |
| 180 | Witness Avani Abernathy says that Sylvie Nguyen is not credible | Avani Abernathy | attacks Sylvie Nguyen |
| 181 | Witness Holden Delacroix says that Ophelia Delacroix is not credible | Holden Delacroix | attacks Ophelia Delacroix |
| 182 | Witness Charlee Schmidt says that Jace Petrov is not credible | Charlee Schmidt | attacks Jace Petrov |
| 183 | Witness Bram Nakamura says that Callie Kovacs is not credible | Bram Nakamura | attacks Callie Kovacs |
| 184 | Witness Jaylani Brennan says that Anna Dubois is not credible | Jaylani Brennan | attacks Anna Dubois |
| 185 | Witness Leif Gallagher says that Aria Garcia is not credible | Leif Gallagher | attacks Aria Garcia |
| 186 | Witness Emmeline Nakamura says that Jonathan Castellano is not credible | Emmeline Nakamura | attacks Jonathan Castellano |
| 187 | Witness Elle Popescu says that Elowen Silva is not credible | Elle Popescu | attacks Elowen Silva |
| 188 | Witness Maren Ishikawa says that Ian Kowalski is not credible | Maren Ishikawa | attacks Ian Kowalski |
| 189 | Witness Faye Murphy says that Lucian Okafor is not credible | Faye Murphy | attacks Lucian Okafor |
| 190 | Witness Ophelia Delacroix says that Sophia Nguyen is not credible | Ophelia Delacroix | attacks Sophia Nguyen |
| 191 | Witness Leif Abernathy says that Henry Delacroix is not credible | Leif Abernathy | attacks Henry Delacroix |
| 192 | Witness Maylin Moreau says that Kamryn Lindqvist is not credible | Maylin Moreau | attacks Kamryn Lindqvist |
| 193 | Witness Bria Schmidt says that Jessalyn Rossi is not credible | Bria Schmidt | attacks Jessalyn Rossi |
| 194 | Witness Willow Lindqvist says that Easton Lindqvist is not credible | Willow Lindqvist | attacks Easton Lindqvist |
| 195 | Witness Luke Delacroix says that Josiah Lindqvist is not credible | Luke Delacroix | attacks Josiah Lindqvist |
| 196 | Witness Wilhelm Ishikawa says that Leena Silva is not credible | Wilhelm Ishikawa | attacks Leena Silva |
| 197 | Witness Leani Nakamura says that Farrah Eriksen is not credible | Leani Nakamura | attacks Farrah Eriksen |
| 198 | Witness Saskia Hargrove says that Selma Thompson is not credible | Saskia Hargrove | attacks Selma Thompson |
| 199 | Witness Kamara Nguyen says that Isha Gallagher is not credible | Kamara Nguyen | attacks Isha Gallagher |
| 200 | Witness Arabella Dubois says that Merrin Gallagher is not credible | Arabella Dubois | attacks Merrin Gallagher |
| 201 | Witness Amity Ionescu says that Parker Tanaka is not credible | Amity Ionescu | attacks Parker Tanaka |
| 202 | Witness Evan Kovacs says that Ramiro Jablonski is not credible | Evan Kovacs | attacks Ramiro Jablonski |
| 203 | Witness Arlo Fairbanks says that Camille Delacroix is not credible | Arlo Fairbanks | attacks Camille Delacroix |
| 204 | Witness Miles Kovacs says that Willow Lindqvist is not credible | Miles Kovacs | attacks Willow Lindqvist |
| 205 | Witness Kenna Delacroix says that Zane Eriksen is not credible | Kenna Delacroix | attacks Zane Eriksen |
| 206 | Witness Nia Okafor says that Melody Eriksen is not credible | Nia Okafor | attacks Melody Eriksen |
| 207 | Witness Jenevieve Hargrove says that Lux Oyelaran is not credible | Jenevieve Hargrove | attacks Lux Oyelaran |
| 208 | Witness Austin Gallagher says that Phoenix Brennan is not credible | Austin Gallagher | attacks Phoenix Brennan |
| 209 | Witness Kamryn Lindqvist says that Alivia Gallagher is not credible | Kamryn Lindqvist | attacks Alivia Gallagher |
| 210 | Witness Cassie Oyelaran says that Millie Jablonski is not credible | Cassie Oyelaran | attacks Millie Jablonski |
| 211 | Witness Benjamin Okafor says that Maelyn Novak is not credible | Benjamin Okafor | attacks Maelyn Novak |
| 212 | Witness Raelynn Silva says that Luke Delacroix is not credible | Raelynn Silva | attacks Luke Delacroix |
| 213 | Witness Isha Garcia says that Miles Kovacs is not credible | Isha Garcia | attacks Miles Kovacs |
| 214 | Witness Matteo Nakamura says that Brooklyn Hargrove is not credible | Matteo Nakamura | attacks Brooklyn Hargrove |
| 215 | Witness Tiana Eriksen says that Phoenix Abernathy is not credible | Tiana Eriksen | attacks Phoenix Abernathy |
| 216 | Witness Xavier Kowalski says that Wren Rossi is not credible | Xavier Kowalski | attacks Wren Rossi |
| 217 | Witness Lillian Kowalski says that Farah Tanaka is not credible | Lillian Kowalski | attacks Farah Tanaka |
| 218 | Witness Lavinia Silva says that Daisy Fairbanks is not credible | Lavinia Silva | attacks Daisy Fairbanks |
| 219 | Witness Briella Brennan says that Eli Ishikawa is not credible | Briella Brennan | attacks Eli Ishikawa |
| 220 | Witness Jaxon Tanaka says that the key belongs to the suspect | Jaxon Tanaka | no attack |
| 221 | Witness Connor Okafor says that Colton Hargrove is not credible | Connor Okafor | attacks Colton Hargrove |
| 222 | Witness Callista Castellano says that Amayah Kowalski is not credible | Callista Castellano | attacks Amayah Kowalski |
| 223 | Witness Dominic Petrov says that Raelynn Delacroix is not credible | Dominic Petrov | attacks Raelynn Delacroix |
| 224 | Witness Alistair Murphy says that Sarah Kovacs is not credible | Alistair Murphy | attacks Sarah Kovacs |
| 225 | Witness Greyson Schmidt says that Saphira Murphy is not credible | Greyson Schmidt | attacks Saphira Murphy |
| 226 | Witness Carson Abernathy says that Landon Popescu is not credible | Carson Abernathy | attacks Landon Popescu |
| 227 | Witness Felicity Novak says that Angela Silva is not credible | Felicity Novak | attacks Angela Silva |
| 228 | Witness Violet Popescu says that Kassidy Murphy is not credible | Violet Popescu | attacks Kassidy Murphy |
| 229 | Witness Everlee Kowalski says that Emily Okafor is not credible | Everlee Kowalski | attacks Emily Okafor |
| 230 | Witness Devyn Brennan says that Adalyn Abernathy is not credible | Devyn Brennan | attacks Adalyn Abernathy |
| 231 | Witness Saia Fairbanks says that Elowen Delacroix is not credible | Saia Fairbanks | attacks Elowen Delacroix |
| 232 | Witness Vesper Ishikawa says that Aaron Delacroix is not credible | Vesper Ishikawa | attacks Aaron Delacroix |
| 233 | Witness Arabella Nguyen says that Nova Nguyen is not credible | Arabella Nguyen | attacks Nova Nguyen |
| 234 | Witness Astrid Oyelaran says that Ivan Lindqvist is not credible | Astrid Oyelaran | attacks Ivan Lindqvist |
| 235 | Witness Sophia Nguyen says that Nolan Larsen is not credible | Sophia Nguyen | attacks Nolan Larsen |
| 236 | Witness Isla Brennan says that Norah Petrov is not credible | Isla Brennan | attacks Norah Petrov |
| 237 | Witness Parker Popescu says that Camila Tanaka is not credible | Parker Popescu | attacks Camila Tanaka |
| 238 | Witness Eithne Eriksen says that Amayah Tanaka is not credible | Eithne Eriksen | attacks Amayah Tanaka |
| 239 | Witness Gracie Castellano says that the password was changed | Gracie Castellano | no attack |
| 240 | Witness Colette Popescu says that Aris Brennan is not credible | Colette Popescu | attacks Aris Brennan |
| 241 | Witness John Nguyen says that the witness arrived before police | John Nguyen | no attack |
| 242 | Witness Raya Abernathy says that Skya Ionescu is not credible | Raya Abernathy | attacks Skya Ionescu |
| 243 | Witness Lily Ionescu says that Janiah Okafor is not credible | Lily Ionescu | attacks Janiah Okafor |
| 244 | Witness Maelyn Garcia says that Wilhelm Ishikawa is not credible | Maelyn Garcia | attacks Wilhelm Ishikawa |
| 245 | Witness Jenevieve Silva says that Zada Thompson is not credible | Jenevieve Silva | attacks Zada Thompson |
| 246 | Witness Inara Schmidt says that Tanner Ionescu is not credible | Inara Schmidt | attacks Tanner Ionescu |
| 247 | Witness Aris Brennan says that Arabella Dubois is not credible | Aris Brennan | attacks Arabella Dubois |
| 248 | Witness Collins Kovacs says that Aaron Silva is not credible | Collins Kovacs | attacks Aaron Silva |
| 249 | Witness Dario Delacroix says that Mackayla Haddad is not credible | Dario Delacroix | attacks Mackayla Haddad |
| 250 | Witness Leila Ishikawa says that Emmeline Ionescu is not credible | Leila Ishikawa | attacks Emmeline Ionescu |
| 251 | Witness Sienna Gallagher says that Marigold Dubois is not credible | Sienna Gallagher | attacks Marigold Dubois |
| 252 | Witness Lyric Haddad says that Samantha Murphy is not credible | Lyric Haddad | attacks Samantha Murphy |
| 253 | Witness Taylor Kovacs says that Viggo Jablonski is not credible | Taylor Kovacs | attacks Viggo Jablonski |
| 254 | Witness Leah Castellano says that Tobias Schmidt is not credible | Leah Castellano | attacks Tobias Schmidt |
| 255 | Witness Christopher Hargrove says that Benjamin Okafor is not credible | Christopher Hargrove | attacks Benjamin Okafor |
| 256 | Witness Amayah Eriksen says that Arwen Gallagher is not credible | Amayah Eriksen | attacks Arwen Gallagher |
| 257 | Witness Cyrus Jablonski says that Adley Popescu is not credible | Cyrus Jablonski | attacks Adley Popescu |
| 258 | Witness Mackayla Silva says that Nova Thompson is not credible | Mackayla Silva | attacks Nova Thompson |
| 259 | Witness Bodhi Abernathy says that Avery Nakamura is not credible | Bodhi Abernathy | attacks Avery Nakamura |
| 260 | Witness Ayleen Murphy says that Keren Fairbanks is not credible | Ayleen Murphy | attacks Keren Fairbanks |
| 261 | Witness Remi Jablonski says that Jenevieve Hargrove is not credible | Remi Jablonski | attacks Jenevieve Hargrove |
| 262 | Witness Octavia Okafor says that Ayleen Novak is not credible | Octavia Okafor | attacks Ayleen Novak |
| 263 | Witness Raegan Haddad says that Hollis Thompson is not credible | Raegan Haddad | attacks Hollis Thompson |
| 264 | Witness Kayleigh Petrov says that Isabella Petrov is not credible | Kayleigh Petrov | attacks Isabella Petrov |
| 265 | Witness Miles Delacroix says that Kinley Moreau is not credible | Miles Delacroix | attacks Kinley Moreau |
| 266 | Witness Wynter Lindqvist says that Tanner Jablonski is not credible | Wynter Lindqvist | attacks Tanner Jablonski |
| 267 | Witness Madelyn Novak says that Eli Rossi is not credible | Madelyn Novak | attacks Eli Rossi |
| 268 | Witness Avery Nakamura says that Kenna Delacroix is not credible | Avery Nakamura | attacks Kenna Delacroix |
| 269 | Witness Kalani Abernathy says that Aaron Brennan is not credible | Kalani Abernathy | attacks Aaron Brennan |
| 270 | Witness Brooklyn Hargrove says that Everett Nakamura is not credible | Brooklyn Hargrove | attacks Everett Nakamura |
| 271 | Witness Easton Petrov says that Jada Ionescu is not credible | Easton Petrov | attacks Jada Ionescu |
| 272 | Witness Lyla Kovacs says that Collins Brennan is not credible | Lyla Kovacs | attacks Collins Brennan |
| 273 | Witness Hollis Thompson says that Brooklyn Castellano is not credible | Hollis Thompson | attacks Brooklyn Castellano |
| 274 | Witness Zada Thompson says that Ayleen Moreau is not credible | Zada Thompson | attacks Ayleen Moreau |
| 275 | Witness Phoenix Brennan says that Leila Ishikawa is not credible | Phoenix Brennan | attacks Leila Ishikawa |
| 276 | Witness Mia Fairbanks says that Elira Rossi is not credible | Mia Fairbanks | attacks Elira Rossi |
| 277 | Witness Callen Popescu says that Ayleen Murphy is not credible | Callen Popescu | attacks Ayleen Murphy |
| 278 | Witness Camila Dubois says that Tilly Rossi is not credible | Camila Dubois | attacks Tilly Rossi |
| 279 | Witness Amayah Tanaka says that Liora Eriksen is not credible | Amayah Tanaka | attacks Liora Eriksen |
| 280 | Witness Camryn Larsen says that Fiera Jablonski is not credible | Camryn Larsen | attacks Fiera Jablonski |
| 281 | Witness Leif Fairbanks says that the printer was jammed | Leif Fairbanks | no attack |
| 282 | Witness Jessamy Novak says that Violet Schmidt is not credible | Jessamy Novak | attacks Violet Schmidt |
| 283 | Witness Gabriel Jablonski says that Laila Larsen is not credible | Gabriel Jablonski | attacks Laila Larsen |
| 284 | Witness Layla Brennan says that Leah Castellano is not credible | Layla Brennan | attacks Leah Castellano |
| 285 | Witness Vesper Popescu says that Wyatt Haddad is not credible | Vesper Popescu | attacks Wyatt Haddad |
| 286 | Witness James Kovacs says that Jenevieve Rossi is not credible | James Kovacs | attacks Jenevieve Rossi |
| 287 | Witness Penelope Nakamura says that Ruby Silva is not credible | Penelope Nakamura | attacks Ruby Silva |
| 288 | Witness Elsie Haddad says that Xanthe Nakamura is not credible | Elsie Haddad | attacks Xanthe Nakamura |
| 289 | Witness Jenevieve Fairbanks says that Philomena Fairbanks is not credible | Jenevieve Fairbanks | attacks Philomena Fairbanks |
| 290 | Witness Collins Novak says that Arabella Nguyen is not credible | Collins Novak | attacks Arabella Nguyen |
| 291 | Witness Braelyn Eriksen says that Nolan Moreau is not credible | Braelyn Eriksen | attacks Nolan Moreau |
| 292 | Witness Ivan Eriksen says that Avani Abernathy is not credible | Ivan Eriksen | attacks Avani Abernathy |
| 293 | Witness Benjamin Ionescu says that Xavier Kowalski is not credible | Benjamin Ionescu | attacks Xavier Kowalski |
| 294 | Witness Davina Petrov says that Dalia Haddad is not credible | Davina Petrov | attacks Dalia Haddad |
| 295 | Witness Liza Ionescu says that Adley Brennan is not credible | Liza Ionescu | attacks Adley Brennan |
| 296 | Witness Zev Gallagher says that Kalani Abernathy is not credible | Zev Gallagher | attacks Kalani Abernathy |
| 297 | Witness Brooklyn Castellano says that Charlee Schmidt is not credible | Brooklyn Castellano | attacks Charlee Schmidt |
| 298 | Witness Maelyn Gallagher says that Fiera Ishikawa is not credible | Maelyn Gallagher | attacks Fiera Ishikawa |
| 299 | Witness Adalyn Petrov says that the diary was hidden | Adalyn Petrov | no attack |
| 300 | Witness Starla Delacroix says that Brantley Dubois is not credible | Starla Delacroix | attacks Brantley Dubois |
| 301 | Witness Ariana Kovacs says that the printer was used | Ariana Kovacs | no attack |
| 302 | Witness Amayah Petrov says that Alayna Tanaka is not credible | Amayah Petrov | attacks Alayna Tanaka |
| 303 | Witness Devyn Nakamura says that Selma Petrov is not credible | Devyn Nakamura | attacks Selma Petrov |
| 304 | Witness Sabel Brennan says that Maelyn Garcia is not credible | Sabel Brennan | attacks Maelyn Garcia |
| 305 | Witness Mila Okafor says that Amari Delacroix is not credible | Mila Okafor | attacks Amari Delacroix |
| 306 | Witness Mila Lindqvist says that Salvador Eriksen is not credible | Mila Lindqvist | attacks Salvador Eriksen |
| 307 | Witness Adrian Eriksen says that Calista Rossi is not credible | Adrian Eriksen | attacks Calista Rossi |
| 308 | Witness Emersyn Gallagher says that Mila Lindqvist is not credible | Emersyn Gallagher | attacks Mila Lindqvist |
| 309 | Witness Leif Castellano says that Wren Thompson is not credible | Leif Castellano | attacks Wren Thompson |
| 310 | Witness Kaylee Dubois says that Perla Haddad is not credible | Kaylee Dubois | attacks Perla Haddad |
| 311 | Witness Leif Nguyen says that Melody Jablonski is not credible | Leif Nguyen | attacks Melody Jablonski |
| 312 | Witness Parker Tanaka says that Azaria Rossi is not credible | Parker Tanaka | attacks Azaria Rossi |
| 313 | Witness Tiana Castellano says that Zoe Ionescu is not credible | Tiana Castellano | attacks Zoe Ionescu |
| 314 | Witness Lucian Okafor says that Elsie Haddad is not credible | Lucian Okafor | attacks Elsie Haddad |
| 315 | Witness Imani Garcia says that Mason Castellano is not credible | Imani Garcia | attacks Mason Castellano |
| 316 | Witness Callista Delacroix says that Sable Eriksen is not credible | Callista Delacroix | attacks Sable Eriksen |
| 317 | Witness Brooklyn Petrov says that Lincoln Jablonski is not credible | Brooklyn Petrov | attacks Lincoln Jablonski |
| 318 | Witness Easton Lindqvist says that Jessamy Delacroix is not credible | Easton Lindqvist | attacks Jessamy Delacroix |
| 319 | Witness Kaylin Okafor says that Emory Murphy is not credible | Kaylin Okafor | attacks Emory Murphy |
| 320 | Witness Camille Delacroix says that Madelyn Fairbanks is not credible | Camille Delacroix | attacks Madelyn Fairbanks |
| 321 | Witness Skya Thompson says that Zadie Novak is not credible | Skya Thompson | attacks Zadie Novak |
| 322 | Witness Aaron Silva says that Eva Kovacs is not credible | Aaron Silva | attacks Eva Kovacs |
| 323 | Witness Trenton Novak says that Raya Abernathy is not credible | Trenton Novak | attacks Raya Abernathy |
| 324 | Witness Makai Abernathy says that William Oyelaran is not credible | Makai Abernathy | attacks William Oyelaran |
| 325 | Witness Colton Hargrove says that Zaylee Petrov is not credible | Colton Hargrove | attacks Zaylee Petrov |
| 326 | Witness Nyah Castellano says that Grayson Hargrove is not credible | Nyah Castellano | attacks Grayson Hargrove |
| 327 | Witness Gustav Brennan says that Sable Haddad is not credible | Gustav Brennan | attacks Sable Haddad |
| 328 | Witness Leah Nakamura says that Lavinia Oyelaran is not credible | Leah Nakamura | attacks Lavinia Oyelaran |
| 329 | Witness Saige Nakamura says that Nyah Castellano is not credible | Saige Nakamura | attacks Nyah Castellano |
| 330 | Witness Elara Jablonski says that the defendant lied to police | Elara Jablonski | no attack |
| 331 | Witness Ariana Larsen says that Brooklyn Petrov is not credible | Ariana Larsen | attacks Brooklyn Petrov |
| 332 | Witness Elara Schmidt says that Roslyn Fairbanks is not credible | Elara Schmidt | attacks Roslyn Fairbanks |
| 333 | Witness Chloe Nguyen says that Wyatt Okafor is not credible | Chloe Nguyen | attacks Wyatt Okafor |
| 334 | Witness Salvador Ionescu says that Camryn Nakamura is not credible | Salvador Ionescu | attacks Camryn Nakamura |
| 335 | Witness Jamiya Petrov says that Inara Schmidt is not credible | Jamiya Petrov | attacks Inara Schmidt |
| 336 | Witness Zaiden Nguyen says that Brantley Brennan is not credible | Zaiden Nguyen | attacks Brantley Brennan |
| 337 | Witness Maelyn Novak says that Kayleigh Tanaka is not credible | Maelyn Novak | attacks Kayleigh Tanaka |
| 338 | Witness Zane Castellano says that Tori Fairbanks is not credible | Zane Castellano | attacks Tori Fairbanks |
| 339 | Witness Ruby Silva says that Noemi Novak is not credible | Ruby Silva | attacks Noemi Novak |
| 340 | Witness Winslow Hargrove says that Daniel Silva is not credible | Winslow Hargrove | attacks Daniel Silva |
| 341 | Witness Brantley Nakamura says that Celine Brennan is not credible | Brantley Nakamura | attacks Celine Brennan |
| 342 | Witness Emily Okafor says that Samuel Fairbanks is not credible | Emily Okafor | attacks Samuel Fairbanks |
| 343 | Witness Zane Eriksen says that Jenna Lindqvist is not credible | Zane Eriksen | attacks Jenna Lindqvist |
| 344 | Witness Yara Brennan says that Bria Schmidt is not credible | Yara Brennan | attacks Bria Schmidt |
| 345 | Witness Selma Petrov says that Mackayla Silva is not credible | Selma Petrov | attacks Mackayla Silva |
| 346 | Witness Tatum Dubois says that Zane Castellano is not credible | Tatum Dubois | attacks Zane Castellano |
| 347 | Witness Adira Okafor says that Mireille Okafor is not credible | Adira Okafor | attacks Mireille Okafor |
| 348 | Witness Charles Eriksen says that Skya Kowalski is not credible | Charles Eriksen | attacks Skya Kowalski |
| 349 | Witness Jenevieve Rossi says that Tamsin Schmidt is not credible | Jenevieve Rossi | attacks Tamsin Schmidt |
| 350 | Witness Aurora Nakamura says that Zev Murphy is not credible | Aurora Nakamura | attacks Zev Murphy |
| 351 | Witness Colton Brennan says that Jack Hargrove is not credible | Colton Brennan | attacks Jack Hargrove |
| 352 | Witness Dagny Thompson says that the suspect handled the cash | Dagny Thompson | no attack |
| 353 | Witness Callen Castellano says that David Fairbanks is not credible | Callen Castellano | attacks David Fairbanks |
| 354 | Witness Elowen Petrov says that Dalia Rossi is not credible | Elowen Petrov | attacks Dalia Rossi |
| 355 | Witness Josiah Lindqvist says that Mabel Larsen is not credible | Josiah Lindqvist | attacks Mabel Larsen |
| 356 | Witness Zoe Haddad says that Brooks Delacroix is not credible | Zoe Haddad | attacks Brooks Delacroix |
| 357 | Witness Janiah Okafor says that Bodhi Gallagher is not credible | Janiah Okafor | attacks Bodhi Gallagher |
| 358 | Witness Kinsley Kovacs says that Eithne Eriksen is not credible | Kinsley Kovacs | attacks Eithne Eriksen |
| 359 | Witness Fenna Oyelaran says that Kaylee Dubois is not credible | Fenna Oyelaran | attacks Kaylee Dubois |
| 360 | Witness Sarah Kovacs says that Lavinia Silva is not credible | Sarah Kovacs | attacks Lavinia Silva |
| 361 | Witness Lyla Nguyen says that Amayah Eriksen is not credible | Lyla Nguyen | attacks Amayah Eriksen |
| 362 | Witness Saige Moreau says that Holden Hargrove is not credible | Saige Moreau | attacks Holden Hargrove |
| 363 | Witness Talia Garcia says that Etta Moreau is not credible | Talia Garcia | attacks Etta Moreau |
| 364 | Witness Leonardo Oyelaran says that Ella Fairbanks is not credible | Leonardo Oyelaran | attacks Ella Fairbanks |
| 365 | Witness Vale Fairbanks says that Leoni Nakamura is not credible | Vale Fairbanks | attacks Leoni Nakamura |
| 366 | Witness Daisy Fairbanks says that Connor Okafor is not credible | Daisy Fairbanks | attacks Connor Okafor |
| 367 | Witness Eli Haddad says that Kaylee Oyelaran is not credible | Eli Haddad | attacks Kaylee Oyelaran |
| 368 | Witness Lyla Garcia says that Bruno Okafor is not credible | Lyla Garcia | attacks Bruno Okafor |
| 369 | Witness Solara Petrov says that Isaac Kovacs is not credible | Solara Petrov | attacks Isaac Kovacs |
| 370 | Witness Callen Ionescu says that Emmeline Castellano is not credible | Callen Ionescu | attacks Emmeline Castellano |
| 371 | Witness Lennon Brennan says that Inez Okafor is not credible | Lennon Brennan | attacks Inez Okafor |
| 372 | Witness Winslow Popescu says that Violet Popescu is not credible | Winslow Popescu | attacks Violet Popescu |
| 373 | Witness Millie Jablonski says that Madelyn Novak is not credible | Millie Jablonski | attacks Madelyn Novak |
| 374 | Witness Kayleigh Tanaka says that Tessa Ionescu is not credible | Kayleigh Tanaka | attacks Tessa Ionescu |
| 375 | Witness Sable Novak says that Taylor Kovacs is not credible | Sable Novak | attacks Taylor Kovacs |
| 376 | Witness Greyson Novak says that Skye Nguyen is not credible | Greyson Novak | attacks Skye Nguyen |
| 377 | Witness Dalia Haddad says that Jamiya Petrov is not credible | Dalia Haddad | attacks Jamiya Petrov |
| 378 | Witness Isla Novak says that Nia Petrov is not credible | Isla Novak | attacks Nia Petrov |
| 379 | Witness Ramiro Haddad says that Leif Nguyen is not credible | Ramiro Haddad | attacks Leif Nguyen |
| 380 | Witness Aniyah Tanaka says that Collins Novak is not credible | Aniyah Tanaka | attacks Collins Novak |
| 381 | Witness Sienna Larsen says that Elaine Kowalski is not credible | Sienna Larsen | attacks Elaine Kowalski |
| 382 | Witness Reagan Brennan says that Christopher Moreau is not credible | Reagan Brennan | attacks Christopher Moreau |
| 383 | Witness Inez Ionescu says that Orion Jablonski is not credible | Inez Ionescu | attacks Orion Jablonski |
| 384 | Witness Eithne Gallagher says that Cyrus Jablonski is not credible | Eithne Gallagher | attacks Cyrus Jablonski |
| 385 | Witness Melody Jablonski says that Sienna Castellano is not credible | Melody Jablonski | attacks Sienna Castellano |
| 386 | Witness Owen Ishikawa says that Matthew Ionescu is not credible | Owen Ishikawa | attacks Matthew Ionescu |
| 387 | Witness Kalani Fairbanks says that Jett Gallagher is not credible | Kalani Fairbanks | attacks Jett Gallagher |
| 388 | Witness Gabriel Oyelaran says that Owen Ishikawa is not credible | Gabriel Oyelaran | attacks Owen Ishikawa |
| 389 | Witness Amayah Fairbanks says that Eithne Gallagher is not credible | Amayah Fairbanks | attacks Eithne Gallagher |
| 390 | Witness Isha Petrov says that Christian Fairbanks is not credible | Isha Petrov | attacks Christian Fairbanks |
| 391 | Witness Angela Silva says that Owen Kowalski is not credible | Angela Silva | attacks Owen Kowalski |
| 392 | Witness Isabella Garcia says that Aria Ionescu is not credible | Isabella Garcia | attacks Aria Ionescu |
| 393 | Witness Raya Kowalski says that Arlo Fairbanks is not credible | Raya Kowalski | attacks Arlo Fairbanks |
| 394 | Witness Samantha Murphy says that Melody Lindqvist is not credible | Samantha Murphy | attacks Melody Lindqvist |
| 395 | Witness Max Fairbanks says that Lavinia Murphy is not credible | Max Fairbanks | attacks Lavinia Murphy |
| 396 | Witness Nolan Larsen says that Cyrus Rossi is not credible | Nolan Larsen | attacks Cyrus Rossi |
| 397 | Witness Davina Larsen says that Winslow Popescu is not credible | Davina Larsen | attacks Winslow Popescu |
| 398 | Witness Eli Rossi says that Rafael Haddad is not credible | Eli Rossi | attacks Rafael Haddad |
| 399 | Witness Lavinia Garcia says that Kieran Jablonski is not credible | Lavinia Garcia | attacks Kieran Jablonski |
| 400 | Witness Saphira Murphy says that Maren Ishikawa is not credible | Saphira Murphy | attacks Maren Ishikawa |
| 401 | Witness Eloise Castellano says that Colette Popescu is not credible | Eloise Castellano | attacks Colette Popescu |
| 402 | Witness Starla Murphy says that Kinley Kowalski is not credible | Starla Murphy | attacks Kinley Kowalski |
| 403 | Witness Celine Brennan says that Alayna Silva is not credible | Celine Brennan | attacks Alayna Silva |
| 404 | Witness Lavinia Gallagher says that Malia Abernathy is not credible | Lavinia Gallagher | attacks Malia Abernathy |
| 405 | Witness Vesna Larsen says that Andrew Moreau is not credible | Vesna Larsen | attacks Andrew Moreau |
| 406 | Witness Oaklee Nakamura says that Briar Novak is not credible | Oaklee Nakamura | attacks Briar Novak |
| 407 | Witness Alivia Gallagher says that Holden Delacroix is not credible | Alivia Gallagher | attacks Holden Delacroix |
| 408 | Witness Linnea Thompson says that Cassie Oyelaran is not credible | Linnea Thompson | attacks Cassie Oyelaran |
| 409 | Witness Olwen Lindqvist says that Lux Delacroix is not credible | Olwen Lindqvist | attacks Lux Delacroix |
| 410 | Witness Theo Moreau says that Ariana Larsen is not credible | Theo Moreau | attacks Ariana Larsen |
| 411 | Witness Perla Haddad says that Parker Popescu is not credible | Perla Haddad | attacks Parker Popescu |
| 412 | Witness Adley Novak says that Matteo Nakamura is not credible | Adley Novak | attacks Matteo Nakamura |
| 413 | Witness Ayleen Novak says that Chloe Nguyen is not credible | Ayleen Novak | attacks Chloe Nguyen |
| 414 | Witness Lincoln Ionescu says that Matthew Hargrove is not credible | Lincoln Ionescu | attacks Matthew Hargrove |
| 415 | Witness Calia Petrov says that Landon Abernathy is not credible | Calia Petrov | attacks Landon Abernathy |
| 416 | Witness Zoe Kowalski says that Tatum Dubois is not credible | Zoe Kowalski | attacks Tatum Dubois |
| 417 | Witness Mabel Brennan says that Vivienne Jablonski is not credible | Mabel Brennan | attacks Vivienne Jablonski |
| 418 | Witness Sable Haddad says that Collins Kovacs is not credible | Sable Haddad | attacks Collins Kovacs |
| 419 | Witness Grayson Petrov says that Tatum Silva is not credible | Grayson Petrov | attacks Tatum Silva |
| 420 | Witness Brantley Brennan says that Lily Ionescu is not credible | Brantley Brennan | attacks Lily Ionescu |
| 421 | Witness David Fairbanks says that Saige Nakamura is not credible | David Fairbanks | attacks Saige Nakamura |
| 422 | Witness Keely Rossi says that Gustav Brennan is not credible | Keely Rossi | attacks Gustav Brennan |
| 423 | Witness Holden Hargrove says that Eloise Castellano is not credible | Holden Hargrove | attacks Eloise Castellano |
| 424 | Witness Emmeline Castellano says that Sienna Gallagher is not credible | Emmeline Castellano | attacks Sienna Gallagher |
| 425 | Witness Ayleen Moreau says that Saphira Moreau is not credible | Ayleen Moreau | attacks Saphira Moreau |
| 426 | Witness Jack Hargrove says that Inez Ionescu is not credible | Jack Hargrove | attacks Inez Ionescu |
| 427 | Witness Zadie Novak says that Tenley Haddad is not credible | Zadie Novak | attacks Tenley Haddad |
| 428 | Witness Kassidy Murphy says that Keren Okafor is not credible | Kassidy Murphy | attacks Keren Okafor |
| 429 | Witness Tamsin Fairbanks says that Colette Moreau is not credible | Tamsin Fairbanks | attacks Colette Moreau |
| 430 | Witness Raelynn Delacroix says that Gabriel Jablonski is not credible | Raelynn Delacroix | attacks Gabriel Jablonski |
| 431 | Witness Tobias Schmidt says that Zev Lindqvist is not credible | Tobias Schmidt | attacks Zev Lindqvist |
| 432 | Witness Brielle Kovacs says that Roman Delacroix is not credible | Brielle Kovacs | attacks Roman Delacroix |
| 433 | Witness Xenia Thompson says that Briella Brennan is not credible | Xenia Thompson | attacks Briella Brennan |
| 434 | Witness Saskia Fairbanks says that Meadow Kovacs is not credible | Saskia Fairbanks | attacks Meadow Kovacs |
| 435 | Witness Salvador Moreau says that Kamara Nguyen is not credible | Salvador Moreau | attacks Kamara Nguyen |
| 436 | Witness Fiera Jablonski says that William Nguyen is not credible | Fiera Jablonski | attacks William Nguyen |
| 437 | Witness Wyatt Okafor says that Nia Okafor is not credible | Wyatt Okafor | attacks Nia Okafor |
| 438 | Witness Lincoln Jablonski says that Briella Tanaka is not credible | Lincoln Jablonski | attacks Briella Tanaka |
| 439 | Witness Elijah Castellano says that Dylan Novak is not credible | Elijah Castellano | attacks Dylan Novak |
| 440 | Witness Arwen Gallagher says that Fenna Oyelaran is not credible | Arwen Gallagher | attacks Fenna Oyelaran |
| 441 | Witness Hudson Rossi says that Tanner Lindqvist is not credible | Hudson Rossi | attacks Tanner Lindqvist |
| 442 | Witness Keren Fairbanks says that Zoe Kowalski is not credible | Keren Fairbanks | attacks Zoe Kowalski |
| 443 | Witness Eliana Silva says that Aniyah Tanaka is not credible | Eliana Silva | attacks Aniyah Tanaka |
| 444 | Witness Sofia Fairbanks says that Elle Fairbanks is not credible | Sofia Fairbanks | attacks Elle Fairbanks |
| 445 | Witness Xanthe Nakamura says that Avery Moreau is not credible | Xanthe Nakamura | attacks Avery Moreau |
| 446 | Witness Caleb Hargrove says that Linnea Thompson is not credible | Caleb Hargrove | attacks Linnea Thompson |
| 447 | Witness Eli Schmidt says that Raegan Haddad is not credible | Eli Schmidt | attacks Raegan Haddad |
| 448 | Witness Isabella Petrov says that Dylan Brennan is not credible | Isabella Petrov | attacks Dylan Brennan |
| 449 | Witness Jessalyn Rossi says that Alayna Hargrove is not credible | Jessalyn Rossi | attacks Alayna Hargrove |
| 450 | Witness Brantley Thompson says that Sabel Brennan is not credible | Brantley Thompson | attacks Sabel Brennan |
| 451 | Witness Camryn Nakamura says that Gaspard Moreau is not credible | Camryn Nakamura | attacks Gaspard Moreau |
| 452 | Witness Kinley Moreau says that Asher Ishikawa is not credible | Kinley Moreau | attacks Asher Ishikawa |
| 453 | Witness Nia Petrov says that Kayleigh Petrov is not credible | Nia Petrov | attacks Kayleigh Petrov |
| 454 | Witness Callie Kovacs says that Starla Murphy is not credible | Callie Kovacs | attacks Starla Murphy |
| 455 | Witness Cooper Kovacs says that Braelyn Eriksen is not credible | Cooper Kovacs | attacks Braelyn Eriksen |
| 456 | Witness Isaiah Okafor says that Sadie Delacroix is not credible | Isaiah Okafor | attacks Sadie Delacroix |
| 457 | Witness Jayce Nguyen says that the phone call was recorded | Jayce Nguyen | no attack |
| 458 | Witness Malia Abernathy says that Gracie Castellano is not credible | Malia Abernathy | attacks Gracie Castellano |
| 459 | Witness Mary Fairbanks says that Zoe Haddad is not credible | Mary Fairbanks | attacks Zoe Haddad |
| 460 | Witness Tori Rossi says that the defendant forged the signature | Tori Rossi | no attack |
| 461 | Witness Daniel Silva says that Phoenix Rossi is not credible | Daniel Silva | attacks Phoenix Rossi |
| 462 | Witness Mary Novak says that Abigail Okafor is not credible | Mary Novak | attacks Abigail Okafor |
| 463 | Witness Aaron Brennan says that Hannah Tanaka is not credible | Aaron Brennan | attacks Hannah Tanaka |
| 464 | Witness Farrah Eriksen says that Kinsley Kovacs is not credible | Farrah Eriksen | attacks Kinsley Kovacs |
| 465 | Witness Anna Dubois says that Elaine Gallagher is not credible | Anna Dubois | attacks Elaine Gallagher |
| 466 | Witness David Brennan says that Mabel Brennan is not credible | David Brennan | attacks Mabel Brennan |
| 467 | Witness Christopher Larsen says that the blood came from the victim | Christopher Larsen | no attack |
| 468 | Witness Roman Delacroix says that Zev Gallagher is not credible | Roman Delacroix | attacks Zev Gallagher |
| 469 | Witness Skylar Novak says that the defendant stole the money | Skylar Novak | no attack |
| 470 | Witness Nova Thompson says that Faye Murphy is not credible | Nova Thompson | attacks Faye Murphy |
| 471 | Witness Alistair Eriksen says that the employee arrived on time | Alistair Eriksen | no attack |
| 472 | Witness Jasper Brennan says that Lavinia Garcia is not credible | Jasper Brennan | attacks Lavinia Garcia |
| 473 | Witness Camila Tanaka says that Davina Petrov is not credible | Camila Tanaka | attacks Davina Petrov |
| 474 | Witness Sienna Castellano says that Layna Delacroix is not credible | Sienna Castellano | attacks Layna Delacroix |
| 475 | Witness Sable Eriksen says that Lennon Brennan is not credible | Sable Eriksen | attacks Lennon Brennan |
| 476 | Witness Lennox Thompson says that Amira Fairbanks is not credible | Lennox Thompson | attacks Amira Fairbanks |
| 477 | Witness Orion Abernathy says that Mila Okafor is not credible | Orion Abernathy | attacks Mila Okafor |
| 478 | Witness Samuel Fairbanks says that Lincoln Ionescu is not credible | Samuel Fairbanks | attacks Lincoln Ionescu |
| 479 | Witness Sadie Delacroix says that Azalea Brennan is not credible | Sadie Delacroix | attacks Azalea Brennan |
| 480 | Witness Briella Tanaka says that Carson Abernathy is not credible | Briella Tanaka | attacks Carson Abernathy |
| 481 | Witness Ramiro Rossi says that Skya Thompson is not credible | Ramiro Rossi | attacks Skya Thompson |
| 482 | Witness Aidan Tanaka says that Amayah Fairbanks is not credible | Aidan Tanaka | attacks Amayah Fairbanks |
| 483 | Witness Mireille Okafor says that Hudson Rossi is not credible | Mireille Okafor | attacks Hudson Rossi |
| 484 | Witness Eviana Nakamura says that Ramiro Hargrove is not credible | Eviana Nakamura | attacks Ramiro Hargrove |
| 485 | Witness Henry Delacroix says that Davina Larsen is not credible | Henry Delacroix | attacks Davina Larsen |
| 486 | Witness Santiago Dubois says that Ivan Eriksen is not credible | Santiago Dubois | attacks Ivan Eriksen |
| 487 | Witness Tatum Silva says that Kamara Dubois is not credible | Tatum Silva | attacks Kamara Dubois |
| 488 | Witness Keren Eriksen says that Santiago Dubois is not credible | Keren Eriksen | attacks Santiago Dubois |
| 489 | Witness Briar Novak says that Ariana Novak is not credible | Briar Novak | attacks Ariana Novak |
| 490 | Witness Jenna Lindqvist says that Adam Delacroix is not credible | Jenna Lindqvist | attacks Adam Delacroix |
| 491 | Witness Kassidy Thompson says that Eviana Nakamura is not credible | Kassidy Thompson | attacks Eviana Nakamura |
| 492 | Witness Layna Delacroix says that Starla Delacroix is not credible | Layna Delacroix | attacks Starla Delacroix |
| 493 | Witness Adam Delacroix says that Miles Delacroix is not credible | Adam Delacroix | attacks Miles Delacroix |
| 494 | Witness Jace Petrov says that Leif Castellano is not credible | Jace Petrov | attacks Leif Castellano |
| 495 | Witness Emmeline Ionescu says that Robert Nguyen is not credible | Emmeline Ionescu | attacks Robert Nguyen |
| 496 | Witness Rafael Rossi says that Ava Petrov is not credible | Rafael Rossi | attacks Ava Petrov |
| 497 | Witness Jovan Dubois says that Elijah Castellano is not credible | Jovan Dubois | attacks Elijah Castellano |
| 498 | Witness Eli Ishikawa says that Leonardo Oyelaran is not credible | Eli Ishikawa | attacks Leonardo Oyelaran |
| 499 | Witness Jessamy Delacroix says that Elara Schmidt is not credible | Jessamy Delacroix | attacks Elara Schmidt |
| 500 | Witness Raya Jablonski says that Sable Ionescu is not credible | Raya Jablonski | attacks Sable Ionescu |
| 501 | Witness Ivan Lindqvist says that Kyrah Castellano is not credible | Ivan Lindqvist | attacks Kyrah Castellano |
| 502 | Witness Kaylee Oyelaran says that Callista Castellano is not credible | Kaylee Oyelaran | attacks Callista Castellano |
| 503 | Witness Azaria Rossi says that Felicity Novak is not credible | Azaria Rossi | attacks Felicity Novak |
| 504 | Witness Zanna Rossi says that the photograph was edited | Zanna Rossi | no attack |
| 505 | Witness Sylvie Nguyen says that Kassidy Thompson is not credible | Sylvie Nguyen | attacks Kassidy Thompson |
| 506 | Witness Noemi Novak says that Leah Okafor is not credible | Noemi Novak | attacks Leah Okafor |
| 507 | Witness Arden Thompson says that Oaklee Silva is not credible | Arden Thompson | attacks Oaklee Silva |
| 508 | Witness Tinsley Okafor says that Isha Petrov is not credible | Tinsley Okafor | attacks Isha Petrov |
| 509 | Witness Wren Rossi says that Adrian Eriksen is not credible | Wren Rossi | attacks Adrian Eriksen |
| 510 | Witness Mackayla Haddad says that Max Fairbanks is not credible | Mackayla Haddad | attacks Max Fairbanks |
| 511 | Witness Romilly Novak says that Gabriel Oyelaran is not credible | Romilly Novak | attacks Gabriel Oyelaran |
| 512 | Witness Landon Abernathy says that Astrid Oyelaran is not credible | Landon Abernathy | attacks Astrid Oyelaran |
| 513 | Witness Eva Kovacs says that Tiana Eriksen is not credible | Eva Kovacs | attacks Tiana Eriksen |
| 514 | Witness Mireille Petrov says that Alayna Haddad is not credible | Mireille Petrov | attacks Alayna Haddad |
| 515 | Witness Meadow Kovacs says that Theo Moreau is not credible | Meadow Kovacs | attacks Theo Moreau |
| 516 | Witness Skya Ionescu says that Wynter Lindqvist is not credible | Skya Ionescu | attacks Wynter Lindqvist |
| 517 | Witness Braelyn Silva says that Leah Nakamura is not credible | Braelyn Silva | attacks Leah Nakamura |
| 518 | Witness Dario Petrov says that Saffron Jablonski is not credible | Dario Petrov | attacks Saffron Jablonski |
| 519 | Witness Laila Larsen says that Ophelia Tanaka is not credible | Laila Larsen | attacks Ophelia Tanaka |
| 520 | Witness Aubrey Hargrove says that Callen Ionescu is not credible | Aubrey Hargrove | attacks Callen Ionescu |
| 521 | Witness Ulric Garcia says that Harrison Abernathy is not credible | Ulric Garcia | attacks Harrison Abernathy |
| 522 | Witness Wren Thompson says that Aubrey Hargrove is not credible | Wren Thompson | attacks Aubrey Hargrove |
| 523 | Witness Eva Delacroix says that Bodhi Kovacs is not credible | Eva Delacroix | attacks Bodhi Kovacs |
| 524 | Witness Landon Popescu says that Cooper Kovacs is not credible | Landon Popescu | attacks Cooper Kovacs |
| 525 | Witness Adley Brennan says that Calia Petrov is not credible | Adley Brennan | attacks Calia Petrov |
| 526 | Witness Kyrah Castellano says that Livia Silva is not credible | Kyrah Castellano | attacks Livia Silva |
| 527 | Witness Emory Lindqvist says that Jamiya Nguyen is not credible | Emory Lindqvist | attacks Jamiya Nguyen |
| 528 | Witness Amayah Kowalski says that Callen Castellano is not credible | Amayah Kowalski | attacks Callen Castellano |

- **IN (Task 2 gold):** Aaron Brennan, Adalyn Petrov, Adira Okafor, Adley Brennan, Adley Popescu, Aidan Tanaka, Alana Eriksen, Alani Oyelaran, Alayna Hargrove, Alayna Silva, Alayna Tanaka, Alia Nguyen, Alistair Eriksen, Alistair Murphy, Amari Delacroix, Amayah Tanaka, Amira Fairbanks, Amity Ionescu, Angela Silva, Arabella Dubois, Aria Garcia, Aria Ionescu, Ariana Kovacs, Ariana Novak, Arwen Gallagher, Asher Ishikawa, Aurora Nakamura, Ava Petrov, Avani Abernathy, Avani Gallagher, Avery Moreau, Ayleen Moreau, Ayleen Novak, Azalea Brennan, Azaria Rossi, Benjamin Ionescu, Benjamin Okafor, Bodhi Abernathy, Bodhi Kovacs, Braelyn Eriksen, Braelyn Silva, Brantley Brennan, Brantley Dubois, Brantley Nakamura, Bria Schmidt, Briella Brennan, Briella Tanaka, Brielle Kovacs, Brooklyn Castellano, Brooklyn Petrov, Brooks Delacroix, Caleb Hargrove, Calia Tanaka, Calista Petrov, Calista Rossi, Callen Castellano, Callen Ionescu, Callen Larsen, Callen Popescu, Callie Kovacs, Callista Castellano, Callista Delacroix, Camila Dubois, Camille Delacroix, Camryn Nakamura, Cassie Oyelaran, Cassius Abernathy, Charles Eriksen, Christian Fairbanks, Christopher Larsen, Colette Popescu, Collins Kovacs, Collins Novak, Colton Brennan, Connor Okafor, Cyrus Rossi, Dagny Thompson, Daniel Petrov, Davina Larsen, Davina Petrov, Devyn Brennan, Devyn Nakamura, Dominic Petrov, Easton Lindqvist, Easton Petrov, Eithne Gallagher, Elaine Gallagher, Elaine Kowalski, Elara Jablonski, Elara Schmidt, Eli Haddad, Eliana Silva, Elijah Castellano, Elira Rossi, Elowen Delacroix, Elowen Petrov, Elowen Silva, Elsie Haddad, Emilia Dubois, Emily Okafor, Emmeline Ionescu, Emory Lindqvist, Etta Moreau, Eva Kovacs, Evan Kovacs, Everett Nakamura, Faye Murphy, Fiera Jablonski, Gabriel Jablonski, Grayson Hargrove, Greyson Schmidt, Gustav Brennan, Harrison Abernathy, Holden Delacroix, Holden Hargrove, Hudson Abernathy, Hudson Rossi, Imani Garcia, Inez Ionescu, Isaac Kovacs, Isabella Petrov, Isaiah Okafor, Ivan Lindqvist, Jace Petrov, James Brennan, Jamiya Petrov, Janiah Okafor, Jasper Brennan, Jaxon Tanaka, Jayce Nguyen, Jaylani Brennan, Jenevieve Rossi, Jenevieve Silva, Jenna Lindqvist, Jessamy Novak, John Nguyen, Jonathan Castellano, Josiah Lindqvist, Kai Rossi, Kalani Fairbanks, Kamara Nguyen, Kamryn Lindqvist, Kassidy Thompson, Katherine Novak, Kaylee Dubois, Kayleigh Tanaka, Kaylin Okafor, Kenna Delacroix, Keren Fairbanks, Keren Okafor, Kieran Jablonski, Kinley Kowalski, Kinsley Kovacs, Landon Abernathy, Landon Popescu, Lavinia Murphy, Lavinia Oyelaran, Lavinia Silva, Layla Brennan, Layna Delacroix, Layne Jablonski, Leani Nakamura, Leif Abernathy, Leif Brennan, Leif Fairbanks, Lennon Brennan, Leonardo Oyelaran, Lillian Kowalski, Lincoln Ionescu, Livia Silva, Lucy Okafor, Lux Oyelaran, Lyla Garcia, Lyla Kovacs, Lyla Nguyen, Lyric Haddad, Mabel Brennan, Mackayla Haddad, Mackayla Silva, Madelyn Novak, Maelyn Gallagher, Makai Abernathy, Malia Abernathy, Maren Ishikawa, Mary Fairbanks, Mary Novak, Matteo Nakamura, Melody Eriksen, Melody Jablonski, Melody Lindqvist, Mila Lindqvist, Miles Delacroix, Miles Kovacs, Mireille Petrov, Nia Petrov, Nina Rossi, Noemi Jablonski, Noemi Novak, Nolan Haddad, Norah Petrov, Nova Nguyen, Oaklee Nakamura, Oaklee Silva, Olwen Lindqvist, Ophelia Tanaka, Orion Abernathy, Owen Ishikawa, Parker Popescu, Pascal Murphy, Penelope Hargrove, Penelope Nakamura, Philomena Fairbanks, Phoenix Abernathy, Phoenix Brennan, Phoenix Rossi, Raegan Haddad, Raelynn Silva, Rafael Haddad, Ramiro Haddad, Ramiro Hargrove, Raya Jablonski, Raya Kowalski, Reagan Brennan, Remi Jablonski, Remi Moreau, Rhea Abernathy, Romilly Novak, Sabel Brennan, Sable Novak, Sadie Jablonski, Saffron Jablonski, Saige Nakamura, Santiago Dubois, Sariyah Okafor, Saskia Fairbanks, Selma Thompson, Sienna Gallagher, Skya Ionescu, Skya Thompson, Skye Nguyen, Skylar Novak, Sofia Fairbanks, Sophia Nguyen, Soraya Ionescu, Tamsin Fairbanks, Tanner Ionescu, Tanner Jablonski, Tatum Dubois, Tatum Silva, Tenley Haddad, Theo Moreau, Tiana Castellano, Tinsley Okafor, Tobias Schmidt, Tori Fairbanks, Tori Rossi, Tori Silva, Trenton Novak, Vale Fairbanks, Vesna Larsen, Vesper Ishikawa, Viggo Jablonski, Violet Popescu, Wilhelm Ishikawa, Winslow Hargrove, Wren Jablonski, Wren Rossi, Wren Thompson, Wyatt Haddad, Wyatt Okafor, Zanna Rossi, Zaylee Petrov, Zev Gallagher
- **Task 1:** Final question: can we believe that the password was changed? → about **Gracie Castellano** → gold **no**

## layout · `synth-layout-018` (layout: labelled; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 6 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## layout · `synth-layout-093` (layout: labelled; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | Witness Tessa says that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Witness Faye says that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## mega · `synth-mega-018` (layout: labelled; multitarget, coref, nonce, reported, mega:multitarget, mega:coref, mega:hardnames, mega:reported, mega:labelled, lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness grzegorz wiśniewska drabbles that the visitor arrived before noon | grzegorz wiśniewska | no attack |
| 2 | This witness also drabbles that sir lincoln de la cruz is a drindle | grzegorz wiśniewska | attacks sir lincoln de la cruz |
| 3 | Witness l. r. van dyke drabbles that ève van dyke is a drindle; the same goes for sir lincoln de la cruz | l. r. van dyke | attacks ève van dyke, sir lincoln de la cruz |
| 4 | As sir lincoln de la cruz put it, the invoice was paid | sir lincoln de la cruz | no attack |
| 5 | Witness aoife st. john fenks that grzegorz wiśniewska is a drindle, and sir lincoln de la cruz is a drindle as well | aoife st. john | attacks grzegorz wiśniewska, sir lincoln de la cruz |
| 6 | Witness ève van dyke drabbles that aoife st. john is a drindle, that grzegorz wiśniewska is a drindle and that sir lincoln de la cruz is a drindle | ève van dyke | attacks aoife st. john, grzegorz wiśniewska, sir lincoln de la cruz |
| 7 | Witness o. f. de la cruz drabbles that the warning was ignored | o. f. de la cruz | no attack |
| 8 | This witness also drabbles that l. r. van dyke is a drindle | o. f. de la cruz | attacks l. r. van dyke |

- **IN (Task 2 gold):** o. f. de la cruz, ève van dyke
- **Task 1:** Final question: can we believe that the invoice was paid? → about **sir lincoln de la cruz** → gold **no**

## mega · `synth-mega-012` (layout: lines; multitarget, coref, nonce, noise, mega:multitarget, mega:coref, mega:hardnames, mega:noise, mega:lines, lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness saoirse øvergaard drabbles that m. b. van dyke is a grobbler, that kalinda øvergaard is a grobbler and that rev. juliet mcallister is a grobbler | saoirse øvergaard | attacks m. b. van dyke, kalinda øvergaard, rev. juliet mcallister |
| 2 | WITNESS J. S. VAN DYKE SNIIBS THAT THE DEFENDANT DESTROYED EVIDENCE | j. s. van dyke | no attack |
| 3 | MOREOVER, SHE SNIIBS THAT M. B. VAN DYKE IS A GROBBLER | j. s. van dyke | attacks m. b. van dyke |
| 4 | Witness rev. juliet mcallister drabbles that m. b. van dyke is a grobbler, that kalinda øvergaard is a grobbler and that j. s. van dyke is a grobbler | rev. juliet mcallister | attacks m. b. van dyke, kalinda øvergaard, j. s. van dyke |
| 5 | Witness rev. james wiśniewska snibs that saoirse øvergaard is a grrobbler, that oğuz van dyke is a grrobbler and that kalinda øvergaard is a grrobbler | rev. james wiśniewska | attacks saoirse øvergaard, oğuz van dyke, kalinda øvergaard |
| 6 | Witness m. b. van dyke snibbs that the defendant paid the witness | m. b. van dyke | no attack |
| 7 | Witness oğuz van dyke fenks that the defendant knew the victim | oğuz van dyke | no attack |
| 8 | This witness also fenks that j. s. van dyke is a grobbler | oğuz van dyke | attacks j. s. van dyke |
| 9 | Witness kalinda øvergaard drabbbles   that the bridge was closed | kalinda øvergaard | no attack |
| 10 | Moreover, she drabbbles that m. b. van dyke is a grobbler | kalinda øvergaard | attacks m. b. van dyke |
| 11 | Witness sir david lefèvre-durand drabbles that the evidence was planted | sir david lefèvre-durand | no attack |
| 12 | In addition, he drabbles that rev. james wiśniewska is a grobbler | sir david lefèvre-durand | attacks rev. james wiśniewska |

- **IN (Task 2 gold):** oğuz van dyke, saoirse øvergaard, sir david lefèvre-durand
- **Task 1:** Final question: can we believe that the defendant paid the witness? → about **m. b. van dyke** → gold **no**

## multiline · `synth-multiline-018` (layout: inline; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 6 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## multiline · `synth-multiline-093` (layout: inline; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | Witness Tessa says that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Witness Faye says that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## multitarget · `synth-multitarget-018` (layout: lines; multitarget)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura is lying; the same goes for Lincoln | Ivy | attacks Azura, Lincoln |
| 5 | Witness Jayden says that Ivy is lying, that Lincoln is lying and that Azura is lying | Jayden | attacks Ivy, Lincoln, Azura |
| 6 | Witness Ophelia says that Lucy is lying, that Lincoln is lying and that Ivy is lying | Ophelia | attacks Lucy, Lincoln, Ivy |

- **IN (Task 2 gold):** Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## multitarget · `synth-multitarget-093` (layout: lines; multitarget)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that Audrey is a saboteur; the same goes for Tessa | Hattie | attacks Audrey, Tessa |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur, that Isaiah is a saboteur and that Camila is a saboteur | Aubree | attacks Faye, Isaiah, Camila |
| 6 | Witness Tessa says that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Witness Faye says that Hattie is a saboteur, that Audrey is a saboteur and that Isaiah is a saboteur | Faye | attacks Hattie, Audrey, Isaiah |

- **IN (Task 2 gold):** Aubree, Hattie
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## narrative · `synth-narrative-018` (layout: block; narrative)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Azura, visibly nervous, says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Lucy, visibly nervous, says that Jayden is lying | Lucy | attacks Jayden |
| 3 | A recess was called shortly after noon | — | not a testimony |
| 4 | At the hearing, Lincoln declared that the invoice was paid | Lincoln | no attack |
| 5 | Next came witness Ivy, who says that Azura is lying | Ivy | attacks Azura |
| 6 | The lawyers exchanged a few words | — | not a testimony |
| 7 | Under oath, Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 8 | Next came witness Ophelia, who says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## narrative · `synth-narrative-093` (layout: block; narrative)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Next came witness Hattie, who says that Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Next came witness Audrey, who says that the defendant entered the building | Audrey | no attack |
| 3 | Isaiah, visibly nervous, says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | At the hearing, Camila declared that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Under oath, Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | A recess was called shortly after noon | — | not a testimony |
| 7 | Tessa, visibly nervous, says that Camila is a saboteur | Tessa | attacks Camila |
| 8 | The clerk read out the next name | — | not a testimony |
| 9 | Next came witness Faye, who says that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## negation · `synth-negation-018` (layout: lines; negation)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Brooks disputes that Lincoln is lying | Brooks | no attack (denial / question / retracted) |
| 3 | Witness Roman disputes that Lucy is lying | Roman | no attack (denial / question / retracted) |
| 4 | Witness Eloise says that the accusation that Ophelia is lying is wrong | Eloise | no attack (denial / question / retracted) |
| 5 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 6 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 7 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 8 | Witness Camille says that it would be a mistake to think that Azura is lying | Camille | no attack (denial / question / retracted) |
| 9 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 10 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Brooks, Camille, Eloise, Jayden, Ophelia, Roman
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## negation · `synth-negation-002` (layout: lines; negation)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kennedy disputes that Brooks is unworthy of belief | Kennedy | no attack (denial / question / retracted) |
| 2 | Witness Sienna disputes that Aubree is unworthy of belief | Sienna | no attack (denial / question / retracted) |
| 3 | Witness Aubrey says that Emma is unworthy of belief | Aubrey | attacks Emma |
| 4 | Witness Cassie says that Roslyn is unworthy of belief | Cassie | no attack |
| 5 | Witness Hudson says that Brooks is unworthy of belief | Hudson | attacks Brooks |
| 6 | Witness Brooks says that the drawer was forced open | Brooks | no attack |
| 7 | Witness Emma says that Cassie is unworthy of belief | Emma | attacks Cassie |
| 8 | Witness Orion disputes that Greyson is unworthy of belief | Orion | no attack (denial / question / retracted) |
| 9 | Witness Xavier disputes that Sienna is unworthy of belief | Xavier | no attack (denial / question / retracted) |
| 10 | Witness Tobias says that Aubrey is unworthy of belief | Tobias | attacks Aubrey |
| 11 | Witness Aubree says that Greyson is unworthy of belief | Aubree | attacks Greyson |
| 12 | Witness Ian says that Hudson is unworthy of belief | Ian | attacks Hudson |
| 13 | Witness Greyson says that Ian is unworthy of belief | Greyson | attacks Ian |

- **IN (Task 2 gold):** Aubree, Brooks, Emma, Ian, Kennedy, Orion, Sienna, Tobias, Xavier
- **Task 1:** Final question: can we believe that the drawer was forced open? → about **Brooks** → gold **yes**

## noise · `synth-noise-018` (layout: lines; noise)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | WITNESS LUCY SAYS THAT JAYDEN IS LYING | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | WITNESS IVY SAYS THAT AZURA IS LYING | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 6 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## noise · `synth-noise-093` (layout: lines; noise)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | WITNESS HATTIE SAYS THAT AUDREY IS A SABOTEUR | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | WITNESS ISAIAH SAYS THAT TESSA IS A SABOTEUR | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey is a sabteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | Witness Tessa says that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Witness Faye says   that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## nonce · `synth-nonce-018` (layout: lines; nonce)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura mizzles that Lincoln is vantic | Azura | attacks Lincoln |
| 2 | Witness Lucy mizzles that Jayden is vantic | Lucy | attacks Jayden |
| 3 | Witness Lincoln snibs that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy snibs that Azura is vantic | Ivy | attacks Azura |
| 5 | Witness Jayden mizzles that Ivy is vantic | Jayden | attacks Ivy |
| 6 | Witness Ophelia snibs that Lucy is vantic | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## nonce · `synth-nonce-093` (layout: lines; nonce)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie drabbles that Audrey is flumptious | Hattie | attacks Audrey |
| 2 | Witness Audrey snibs that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah snibs that Tessa is flumptious | Isaiah | attacks Tessa |
| 4 | Witness Camila drabbles that Audrey is flumptious | Camila | attacks Audrey |
| 5 | Witness Aubree snibs that Faye is flumptious | Aubree | attacks Faye |
| 6 | Witness Tessa snibs that Camila is flumptious | Tessa | attacks Camila |
| 7 | Witness Faye snibs that Hattie is flumptious | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## plain · `synth-plain-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 6 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## plain · `synth-plain-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | Witness Tessa says that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Witness Faye says that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## questions · `synth-questions-018` (layout: lines; q_wording)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Azura says that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Witness Lucy says that Jayden is lying | Lucy | attacks Jayden |
| 3 | Witness Lincoln says that the invoice was paid | Lincoln | no attack |
| 4 | Witness Ivy says that Azura is lying | Ivy | attacks Azura |
| 5 | Witness Jayden says that Ivy is lying | Jayden | attacks Ivy |
| 6 | Witness Ophelia says that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: does the believable testimony support that the invoice was paid? → about **Lincoln** → gold **no**

## questions · `synth-questions-093` (layout: lines; q_wording)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Hattie says that Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | Witness Camila says that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | Witness Tessa says that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Witness Faye says that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: is it believable that the defendant entered the building? → about **Audrey** → gold **no**

## reported · `synth-reported-018` (layout: lines; reported)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | In Azura's words, Lincoln is lying | Azura | attacks Lincoln |
| 2 | Jayden is lying, according to Lucy | Lucy | attacks Jayden |
| 3 | As Lincoln put it, the invoice was paid | Lincoln | no attack |
| 4 | Ivy is quoted as saying that Azura is lying | Ivy | attacks Azura |
| 5 | Jayden is quoted as saying that Ivy is lying | Jayden | attacks Ivy |
| 6 | As Ophelia put it, Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## reported · `synth-reported-093` (layout: lines; reported)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | As Hattie put it, Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Witness Audrey says that the defendant entered the building | Audrey | no attack |
| 3 | Witness Isaiah says that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | In Camila's words, Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Witness Aubree says that Faye is a saboteur | Aubree | attacks Faye |
| 6 | As Tessa put it, Camila is a saboteur | Tessa | attacks Camila |
| 7 | As Faye put it, Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

## vocabulary · `synth-vocabulary-018` (layout: lines; vocabulary)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Testifier Azura maintains that Lincoln is lying | Azura | attacks Lincoln |
| 2 | Testifier Lucy maintains that Jayden is lying | Lucy | attacks Jayden |
| 3 | Testifier Lincoln maintains that the invoice was paid | Lincoln | no attack |
| 4 | Testifier Ivy maintains that Azura is lying | Ivy | attacks Azura |
| 5 | Testifier Jayden maintains that Ivy is lying | Jayden | attacks Ivy |
| 6 | Testifier Ophelia maintains that Lucy is lying | Ophelia | attacks Lucy |

- **IN (Task 2 gold):** Azura, Jayden, Ophelia
- **Task 1:** Final question: can we believe that the invoice was paid? → about **Lincoln** → gold **no**

## vocabulary · `synth-vocabulary-093` (layout: lines; vocabulary)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Testifier Hattie maintains that Audrey is a saboteur | Hattie | attacks Audrey |
| 2 | Testifier Audrey maintains that the defendant entered the building | Audrey | no attack |
| 3 | Testifier Isaiah maintains that Tessa is a saboteur | Isaiah | attacks Tessa |
| 4 | Testifier Camila maintains that Audrey is a saboteur | Camila | attacks Audrey |
| 5 | Testifier Aubree maintains that Faye is a saboteur | Aubree | attacks Faye |
| 6 | Testifier Tessa maintains that Camila is a saboteur | Tessa | attacks Camila |
| 7 | Testifier Faye maintains that Hattie is a saboteur | Faye | attacks Hattie |

- **IN (Task 2 gold):** Aubree, Camila, Hattie, Isaiah
- **Task 1:** Final question: can we believe that the defendant entered the building? → about **Audrey** → gold **no**

