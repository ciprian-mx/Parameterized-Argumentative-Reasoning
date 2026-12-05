# Stress suite: puzzles to check by hand

The 2 smallest puzzles of every axis. Each sentence carries its gold label;
IN = believed by the grounded solver. Read the sentence, decide yourself, compare.

## alien · `stress-alien-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Nikvossha vorps that the suspect unlocked the door | Nikvossha | no attack |
| 2 | Witness Quixfen glimmers that Nikvossha is blorfish | Quixfen | attacks Nikvossha |
| 3 | Witness Brygar trindles that Quixfen is blorfish | Brygar | attacks Quixfen |
| 4 | Witness Garbry glimmers that Brygar is blorfish | Garbry | attacks Brygar |
| 5 | Witness Nikgar trindles that Garbry is blorfish | Nikgar | attacks Garbry |
| 6 | Witness Kaenik trindles that Nikgar is blorfish | Kaenik | attacks Nikgar |

- **IN (Task 2 gold):** Garbry, Kaenik, Quixfen
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Nikvossha** → gold **no**

## alien · `stress-alien-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Quixvosdro plimbs that the flight was canceled | Quixvosdro | no attack |
| 2 | Witness Fenturnik glimmers that Quixvosdro is a glimmerkin | Fenturnik | attacks Quixvosdro |
| 3 | Witness Quixzorbla trindles that Fenturnik is a glimmerkin | Quixzorbla | attacks Fenturnik |
| 4 | Witness Moxulmtal glimmers that Quixzorbla is a glimmerkin | Moxulmtal | attacks Quixzorbla |
| 5 | Witness Ulmturfen trindles that Quixvosdro is a glimmerkin | Ulmturfen | attacks Quixvosdro |
| 6 | Witness Talturlio skrees that Ulmturfen is a glimmerkin | Talturlio | attacks Ulmturfen |
| 7 | Witness Nikulmdro zorks that Talturlio is a glimmerkin | Nikulmdro | attacks Talturlio |

- **IN (Task 2 gold):** Fenturnik, Moxulmtal, Nikulmdro, Ulmturfen
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Quixvosdro** → gold **no**

## combo · `stress-combo-012` (layout: rule_after; lowercase, combo:nonce, combo:hardnames, combo:layout)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness zoë ionescu vorps that dr. stella popescu is a zibbler | zoë ionescu | attacks dr. stella popescu |
| 2 | Witness nuño müller skrees that ayşe popescu is a zibbler | nuño müller | attacks ayşe popescu |
| 3 | Witness dr. stella popescu skrees that maría josé müller is a zibbler | dr. stella popescu | attacks maría josé müller |
| 4 | Witness maría josé müller glimmers that thảo dąbrowski is a zibbler | maría josé müller | attacks thảo dąbrowski |
| 5 | Witness zoë nguyễn plimbs that thảo dąbrowski is a zibbler | zoë nguyễn | attacks thảo dąbrowski |
| 6 | Witness björn ó briain vorps that thảo dąbrowski is a zibbler | björn ó briain | attacks thảo dąbrowski |
| 7 | Witness thảo dąbrowski plimbs that the flight was canceled | thảo dąbrowski | no attack |
| 8 | Witness ayşe popescu glimmers that thảo dąbrowski is a zibbler | ayşe popescu | attacks thảo dąbrowski |

- **IN (Task 2 gold):** björn ó briain, maría josé müller, nuño müller, zoë ionescu, zoë nguyễn
- **Task 1:** Final question: can we believe that the flight was canceled? → about **thảo dąbrowski** → gold **no**

## combo · `stress-combo-018` (layout: paragraph; combo:nonce, combo:coref, combo:multiline)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara skrees that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that the sensor detected motion | Trenton | no attack |
| 3 | He also says that Kamara is trevulous | Trenton | attacks Kamara |
| 4 | Witness Soraya says that the lights were left on | Soraya | no attack |
| 5 | They also say that Trenton is trevulous | Soraya | attacks Trenton |
| 6 | Witness Cooper says that the phone battery is dead | Cooper | no attack |
| 7 | He also says that Soraya is trevulous | Cooper | attacks Soraya |
| 8 | Witness Rowan says that the defendant threatened the victim | Rowan | no attack |
| 9 | The same witness also says that Cooper is trevulous | Rowan | attacks Cooper |
| 10 | Witness Ian says that the defendant deleted the files | Ian | no attack |
| 11 | They also say that Rowan is trevulous | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## content · `stress-content-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is not telling the truth | Trenton | attacks Kamara |
| 3 | Witness Soraya says that everything Trenton said is untrue | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya's testimony is false | Cooper | attacks Soraya |
| 5 | Witness Rowan says that everything Cooper said is untrue | Rowan | attacks Cooper |
| 6 | Witness Ian says that everything Rowan said is untrue | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## content · `stress-content-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian says that Amity is not telling the truth | Lucian | attacks Amity |
| 3 | Witness Alessia says that Lucian's testimony is false | Alessia | attacks Lucian |
| 4 | Witness Elysia says that everything Alessia said is untrue | Elysia | attacks Alessia |
| 5 | Witness Charlotte says that Amity lied | Charlotte | attacks Amity |
| 6 | Witness Lincoln says that Charlotte's testimony is false | Lincoln | attacks Charlotte |
| 7 | Witness Leo says that everything Lincoln said is untrue | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## coref · `stress-coref-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that the statement was misunderstood | Trenton | no attack |
| 3 | They also say that Kamara is lying | Trenton | attacks Kamara |
| 4 | Witness Soraya says that the will was changed | Soraya | no attack |
| 5 | He also says that Trenton is lying | Soraya | attacks Trenton |
| 6 | Witness Cooper says that the defendant is guilty | Cooper | no attack |
| 7 | She also says that Soraya is lying | Cooper | attacks Soraya |
| 8 | Witness Rowan says that the medicine caused the death | Rowan | no attack |
| 9 | He also says that Cooper is lying | Rowan | attacks Cooper |
| 10 | Witness Ian says that the glass was broken from inside | Ian | no attack |
| 11 | She also says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## coref · `stress-coref-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian says that Amity is a saboteur | Lucian | attacks Amity |
| 3 | Witness Alessia says that the glass was broken from inside | Alessia | no attack |
| 4 | She also says that Lucian is a saboteur | Alessia | attacks Lucian |
| 5 | Witness Elysia says that the water is safe to drink | Elysia | no attack |
| 6 | He also says that Alessia is a saboteur | Elysia | attacks Alessia |
| 7 | Witness Charlotte says that the apology was sincere | Charlotte | no attack |
| 8 | She also says that Amity is a saboteur | Charlotte | attacks Amity |
| 9 | Witness Lincoln says that the defendant was at the scene | Lincoln | no attack |
| 10 | They also say that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 11 | Witness Leo says that the visitor arrived before noon | Leo | no attack |
| 12 | The same witness also says that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## cycles · `stress-cycles-012` (layout: lines; self_attack)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Calia says that Stella is fabricating | Calia | attacks Stella |
| 2 | Witness Nestor says that Nestor is fabricating | Nestor | attacks Nestor |
| 3 | Witness Kaliyah says that Joshua is fabricating | Kaliyah | attacks Joshua |
| 4 | Witness Stella says that Tahlia is fabricating | Stella | attacks Tahlia |
| 5 | Witness Tahlia says that Anthony is fabricating | Tahlia | attacks Anthony |
| 6 | Witness Nikolas says that Anthony is fabricating | Nikolas | attacks Anthony |
| 7 | Witness Marigold says that Anthony is fabricating | Marigold | attacks Anthony |
| 8 | Witness Anthony says that the flight was canceled | Anthony | no attack |
| 9 | Witness Joshua says that Anthony is fabricating | Joshua | attacks Anthony |

- **IN (Task 2 gold):** Calia, Kaliyah, Marigold, Nikolas, Tahlia
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Anthony** → gold **no**

## cycles · `stress-cycles-018` (layout: lines; cycle_3)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is lying | Soraya | attacks Trenton |
| 4 | Witness Jolene says that Ignatius is lying | Jolene | attacks Ignatius |
| 5 | Witness Cooper says that Soraya is lying | Cooper | attacks Soraya |
| 6 | Witness Rowan says that Cooper is lying | Rowan | attacks Cooper |
| 7 | Witness Ignatius says that Florin is lying | Ignatius | attacks Florin |
| 8 | Witness Florin says that Jolene is lying, and so is Trenton | Florin | attacks Jolene, Trenton |
| 9 | Witness Ian says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## decoys · `stress-decoys-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is lying | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya is lying | Cooper | attacks Soraya |
| 5 | Witness Hester asks whether Kamara is lying | Hester | no attack (denial / question / retracted) |
| 6 | Witness Rowan says that Cooper is lying | Rowan | attacks Cooper |
| 7 | Witness Gideon used to think that Ian was lying, but no longer does | Gideon | no attack (denial / question / retracted) |
| 8 | Witness Dorian used to think that Cooper was lying, but no longer does | Dorian | no attack (denial / question / retracted) |
| 9 | Witness Jolene used to think that Gideon was lying, but no longer does | Jolene | no attack (denial / question / retracted) |
| 10 | Witness Ian says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Dorian, Gideon, Hester, Ian, Jolene, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## decoys · `stress-decoys-012` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Ambrose says that if Nikolas is fabricating, the case collapses | Ambrose | no attack (denial / question / retracted) |
| 2 | Witness Florin used to think that Calia was fabricating, but no longer does | Florin | no attack (denial / question / retracted) |
| 3 | Witness Calia says that Stella is fabricating | Calia | attacks Stella |
| 4 | Witness Kaliyah says that Joshua is fabricating | Kaliyah | attacks Joshua |
| 5 | Witness Stella says that Tahlia is fabricating | Stella | attacks Tahlia |
| 6 | Witness Tahlia says that Anthony is fabricating | Tahlia | attacks Anthony |
| 7 | Witness Radu used to think that Marigold was fabricating, but no longer does | Radu | no attack (denial / question / retracted) |
| 8 | Witness Nikolas says that Anthony is fabricating | Nikolas | attacks Anthony |
| 9 | Witness Marigold says that Anthony is fabricating | Marigold | attacks Anthony |
| 10 | Witness Anthony says that the flight was canceled | Anthony | no attack |
| 11 | Witness Joshua says that Anthony is fabricating | Joshua | attacks Anthony |

- **IN (Task 2 gold):** Ambrose, Calia, Florin, Kaliyah, Marigold, Nikolas, Radu, Tahlia
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Anthony** → gold **no**

## hardnames · `stress-hardnames-018` (layout: lines; lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness k. p. müller says that the suspect unlocked the door | k. p. müller | no attack |
| 2 | Witness ayşe ó briain says that k. p. müller is lying | ayşe ó briain | attacks k. p. müller |
| 3 | Witness ion-andrei ó briain says that ayşe ó briain is lying | ion-andrei ó briain | attacks ayşe ó briain |
| 4 | Witness c. h. ó briain says that ion-andrei ó briain is lying | c. h. ó briain | attacks ion-andrei ó briain |
| 5 | Witness ion-andrei van der berg says that c. h. ó briain is lying | ion-andrei van der berg | attacks c. h. ó briain |
| 6 | Witness i. l. ó briain says that ion-andrei van der berg is lying | i. l. ó briain | attacks ion-andrei van der berg |

- **IN (Task 2 gold):** ayşe ó briain, c. h. ó briain, i. l. ó briain
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **k. p. müller** → gold **no**

## hardnames · `stress-hardnames-093` (layout: lines; lowercase)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness søren dąbrowski says that the flight was canceled | søren dąbrowski | no attack |
| 2 | Witness ion-andrei o'neil says that søren dąbrowski is a saboteur | ion-andrei o'neil | attacks søren dąbrowski |
| 3 | Witness ayşe van der berg says that ion-andrei o'neil is a saboteur | ayşe van der berg | attacks ion-andrei o'neil |
| 4 | Witness łukasz nguyễn says that ayşe van der berg is a saboteur | łukasz nguyễn | attacks ayşe van der berg |
| 5 | Witness renée o'neil says that søren dąbrowski is a saboteur | renée o'neil | attacks søren dąbrowski |
| 6 | Witness renée ionescu says that renée o'neil is a saboteur | renée ionescu | attacks renée o'neil |
| 7 | Witness siobhán müller says that renée ionescu is a saboteur | siobhán müller | attacks renée ionescu |

- **IN (Task 2 gold):** ion-andrei o'neil, renée o'neil, siobhán müller, łukasz nguyễn
- **Task 1:** Final question: can we believe that the flight was canceled? → about **søren dąbrowski** → gold **no**

## huge · `stress-huge-015` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Arabelle Smith says that Bruno Garcia is a deceiver | Arabelle Smith | attacks Bruno Garcia |
| 2 | Witness Kaiya O'Neil says that Summer Smith is a deceiver | Kaiya O'Neil | attacks Summer Smith |
| 3 | Witness Millie Smith says that the contract is valid | Millie Smith | no attack |
| 4 | Witness Jessamy Ionescu says that Briella Garcia is a deceiver | Jessamy Ionescu | attacks Briella Garcia |
| 5 | Witness Aviana Ionescu says that Landon O'Neil is a deceiver | Aviana Ionescu | attacks Landon O'Neil |
| 6 | Witness Mia Smith says that Sienna Ionescu is a deceiver | Mia Smith | attacks Sienna Ionescu |
| 7 | Witness Lily Smith says that Adira Ionescu is a deceiver | Lily Smith | attacks Adira Ionescu |
| 8 | Witness Isaiah Ionescu says that Isaac Garcia is a deceiver | Isaiah Ionescu | attacks Isaac Garcia |
| 9 | Witness Colton Ionescu says that Kieran Smith is a deceiver | Colton Ionescu | attacks Kieran Smith |
| 10 | Witness Bria Smith says that Avani Smith is a deceiver | Bria Smith | attacks Avani Smith |
| 11 | Witness Addison O'Neil says that Skya Ionescu is a deceiver | Addison O'Neil | attacks Skya Ionescu |
| 12 | Witness Tilly Ionescu says that Rhiannon Smith is a deceiver | Tilly Ionescu | attacks Rhiannon Smith |
| 13 | Witness Emmeline Ionescu says that Kinsley Ionescu is a deceiver | Emmeline Ionescu | attacks Kinsley Ionescu |
| 14 | Witness Kallie O'Neil says that Brooks Smith is a deceiver | Kallie O'Neil | attacks Brooks Smith |
| 15 | Witness Jaylani Smith says that Jessamy Ionescu is a deceiver | Jaylani Smith | attacks Jessamy Ionescu |
| 16 | Witness Briella Garcia says that Liza Garcia is a deceiver | Briella Garcia | attacks Liza Garcia |
| 17 | Witness Raina Ionescu says that Wren O'Neil is a deceiver | Raina Ionescu | attacks Wren O'Neil |
| 18 | Witness Colette Garcia says that Serenity O'Neil is a deceiver | Colette Garcia | attacks Serenity O'Neil |
| 19 | Witness Kyrah Garcia says that Sarah Smith is a deceiver | Kyrah Garcia | attacks Sarah Smith |
| 20 | Witness Zanna Garcia says that Amari O'Neil is a deceiver | Zanna Garcia | attacks Amari O'Neil |
| 21 | Witness Jada Smith says that Reyna O'Neil is a deceiver | Jada Smith | attacks Reyna O'Neil |
| 22 | Witness Laila Ionescu says that Beckham O'Neil is a deceiver | Laila Ionescu | attacks Beckham O'Neil |
| 23 | Witness Layne Smith says that Trenton Ionescu is a deceiver | Layne Smith | attacks Trenton Ionescu |
| 24 | Witness Quincy Ionescu says that Dalia Smith is a deceiver | Quincy Ionescu | attacks Dalia Smith |
| 25 | Witness Emmeline Garcia says that Leila Garcia is a deceiver | Emmeline Garcia | attacks Leila Garcia |
| 26 | Witness Sienna Ionescu says that Christopher O'Neil is a deceiver | Sienna Ionescu | attacks Christopher O'Neil |
| 27 | Witness Mia Garcia says that Annabelle O'Neil is a deceiver | Mia Garcia | attacks Annabelle O'Neil |
| 28 | Witness Liza Garcia says that Cooper Ionescu is a deceiver | Liza Garcia | attacks Cooper Ionescu |
| 29 | Witness Charlie Ionescu says that the patient has a fever | Charlie Ionescu | no attack |
| 30 | Witness Charlotte Smith says that Eloise O'Neil is a deceiver | Charlotte Smith | attacks Eloise O'Neil |
| 31 | Witness Amity O'Neil says that Alana Smith is a deceiver | Amity O'Neil | attacks Alana Smith |
| 32 | Witness Violet Ionescu says that Sawyer Garcia is a deceiver | Violet Ionescu | attacks Sawyer Garcia |
| 33 | Witness Grayson Garcia says that Harrison Garcia is a deceiver | Grayson Garcia | attacks Harrison Garcia |
| 34 | Witness Luke Ionescu says that Suri Smith is a deceiver | Luke Ionescu | attacks Suri Smith |
| 35 | Witness Callie O'Neil says that Mackenzie Smith is a deceiver | Callie O'Neil | attacks Mackenzie Smith |
| 36 | Witness Sloane O'Neil says that Kassidy O'Neil is a deceiver | Sloane O'Neil | attacks Kassidy O'Neil |
| 37 | Witness Amity Ionescu says that Alistair Smith is a deceiver | Amity Ionescu | attacks Alistair Smith |
| 38 | Witness Wyatt Smith says that Lyric Ionescu is a deceiver | Wyatt Smith | attacks Lyric Ionescu |
| 39 | Witness Layna Ionescu says that Calia Smith is a deceiver | Layna Ionescu | attacks Calia Smith |
| 40 | Witness Easton Garcia says that Saffron O'Neil is a deceiver | Easton Garcia | attacks Saffron O'Neil |
| 41 | Witness Janiah O'Neil says that Keren O'Neil is a deceiver | Janiah O'Neil | attacks Keren O'Neil |
| 42 | Witness Wynter Smith says that Juniper O'Neil is a deceiver | Wynter Smith | attacks Juniper O'Neil |
| 43 | Witness Elsie Ionescu says that Corinna Garcia is a deceiver | Elsie Ionescu | attacks Corinna Garcia |
| 44 | Witness Olivia O'Neil says that Joshua O'Neil is a deceiver | Olivia O'Neil | attacks Joshua O'Neil |
| 45 | Witness Rhiannon Garcia says that Rosalie Garcia is a deceiver | Rhiannon Garcia | attacks Rosalie Garcia |
| 46 | Witness Lizbeth Ionescu says that Zaylee Smith is a deceiver | Lizbeth Ionescu | attacks Zaylee Smith |
| 47 | Witness Charles O'Neil says that Charlee Smith is a deceiver | Charles O'Neil | attacks Charlee Smith |
| 48 | Witness Isaiah Smith says that Jackson O'Neil is a deceiver | Isaiah Smith | attacks Jackson O'Neil |
| 49 | Witness Eva Smith says that Joseph Smith is a deceiver | Eva Smith | attacks Joseph Smith |
| 50 | Witness Arden Smith says that the email was read | Arden Smith | no attack |
| 51 | Witness Callie Ionescu says that Harper Garcia is a deceiver | Callie Ionescu | attacks Harper Garcia |
| 52 | Witness Harley Garcia says that the suspect owns the vehicle | Harley Garcia | no attack |
| 53 | Witness Nora Garcia says that Amelia O'Neil is a deceiver | Nora Garcia | attacks Amelia O'Neil |
| 54 | Witness Jaylani Ionescu says that Eviana Smith is a deceiver | Jaylani Ionescu | attacks Eviana Smith |
| 55 | Witness Keely O'Neil says that Odalys Smith is a deceiver | Keely O'Neil | attacks Odalys Smith |
| 56 | Witness Zaylee Smith says that Charles Ionescu is a deceiver | Zaylee Smith | attacks Charles Ionescu |
| 57 | Witness Leila O'Neil says that Kayleigh O'Neil is a deceiver | Leila O'Neil | attacks Kayleigh O'Neil |
| 58 | Witness Theo O'Neil says that Arlo Garcia is a deceiver | Theo O'Neil | attacks Arlo Garcia |
| 59 | Witness Kennedy Ionescu says that Reagan Smith is a deceiver | Kennedy Ionescu | attacks Reagan Smith |
| 60 | Witness Millie O'Neil says that Skya Smith is a deceiver | Millie O'Neil | attacks Skya Smith |
| 61 | Witness Serenity Garcia says that Layla Smith is a deceiver | Serenity Garcia | attacks Layla Smith |
| 62 | Witness Monroe Garcia says that Solara Ionescu is a deceiver | Monroe Garcia | attacks Solara Ionescu |
| 63 | Witness Raelynn Garcia says that Micah Ionescu is a deceiver | Raelynn Garcia | attacks Micah Ionescu |
| 64 | Witness Lyric Ionescu says that Isla Garcia is a deceiver | Lyric Ionescu | attacks Isla Garcia |
| 65 | Witness Alia Ionescu says that Kaiya O'Neil is a deceiver | Alia Ionescu | attacks Kaiya O'Neil |
| 66 | Witness Reyna O'Neil says that Lydia Garcia is a deceiver | Reyna O'Neil | attacks Lydia Garcia |
| 67 | Witness Nathan Garcia says that Nyah O'Neil is a deceiver | Nathan Garcia | attacks Nyah O'Neil |
| 68 | Witness Xanthe Smith says that Aviana Ionescu is a deceiver | Xanthe Smith | attacks Aviana Ionescu |
| 69 | Witness Amari Ionescu says that Eliana Ionescu is a deceiver | Amari Ionescu | attacks Eliana Ionescu |
| 70 | Witness Liza O'Neil says that Zane Ionescu is a deceiver | Liza O'Neil | attacks Zane Ionescu |
| 71 | Witness Bruno Garcia says that Anwen Smith is a deceiver | Bruno Garcia | attacks Anwen Smith |
| 72 | Witness Beckham O'Neil says that Jordan Smith is a deceiver | Beckham O'Neil | attacks Jordan Smith |
| 73 | Witness Devyn Garcia says that Ivy Ionescu is a deceiver | Devyn Garcia | attacks Ivy Ionescu |
| 74 | Witness Lincoln Garcia says that Tessa Smith is a deceiver | Lincoln Garcia | attacks Tessa Smith |
| 75 | Witness Skya Smith says that Nathan Ionescu is a deceiver | Skya Smith | attacks Nathan Ionescu |
| 76 | Witness Riley Smith says that Zada Ionescu is a deceiver | Riley Smith | attacks Zada Ionescu |
| 77 | Witness Aria O'Neil says that Nathan Garcia is a deceiver | Aria O'Neil | attacks Nathan Garcia |
| 78 | Witness Indigo Garcia says that Yara Smith is a deceiver | Indigo Garcia | attacks Yara Smith |
| 79 | Witness Kendra Smith says that Layna Ionescu is a deceiver | Kendra Smith | attacks Layna Ionescu |
| 80 | Witness Brooklyn Smith says that Annika Ionescu is a deceiver | Brooklyn Smith | attacks Annika Ionescu |
| 81 | Witness Landry Garcia says that Jaxon O'Neil is a deceiver | Landry Garcia | attacks Jaxon O'Neil |
| 82 | Witness Tessa O'Neil says that Theo O'Neil is a deceiver | Tessa O'Neil | attacks Theo O'Neil |
| 83 | Witness Millie Ionescu says that Arabelle Smith is a deceiver | Millie Ionescu | attacks Arabelle Smith |
| 84 | Witness Trenton Ionescu says that Mateo Garcia is a deceiver | Trenton Ionescu | attacks Mateo Garcia |
| 85 | Witness Roman Ionescu says that Arabelle Ionescu is a deceiver | Roman Ionescu | attacks Arabelle Ionescu |
| 86 | Witness Nathan O'Neil says that Mira Ionescu is a deceiver | Nathan O'Neil | attacks Mira Ionescu |
| 87 | Witness Jenna Ionescu says that Ashby Garcia is a deceiver | Jenna Ionescu | attacks Ashby Garcia |
| 88 | Witness Sorrel Garcia says that Amelia Garcia is a deceiver | Sorrel Garcia | attacks Amelia Garcia |
| 89 | Witness Carter Smith says that Kyla O'Neil is a deceiver | Carter Smith | attacks Kyla O'Neil |
| 90 | Witness Solara O'Neil says that Meadow Garcia is a deceiver | Solara O'Neil | attacks Meadow Garcia |
| 91 | Witness Leani Smith says that Benjamin Ionescu is a deceiver | Leani Smith | attacks Benjamin Ionescu |
| 92 | Witness Alayna O'Neil says that Maverick Smith is a deceiver | Alayna O'Neil | attacks Maverick Smith |
| 93 | Witness Ethan O'Neil says that Grace Smith is a deceiver | Ethan O'Neil | attacks Grace Smith |
| 94 | Witness Ryan Ionescu says that Zanna Smith is a deceiver | Ryan Ionescu | attacks Zanna Smith |
| 95 | Witness Gabriel Ionescu says that Jayce Garcia is a deceiver | Gabriel Ionescu | attacks Jayce Garcia |
| 96 | Witness Inez Ionescu says that Indigo Garcia is a deceiver | Inez Ionescu | attacks Indigo Garcia |
| 97 | Witness Ashby Garcia says that Saige Garcia is a deceiver | Ashby Garcia | attacks Saige Garcia |
| 98 | Witness Charles Ionescu says that Jack Ionescu is a deceiver | Charles Ionescu | attacks Jack Ionescu |
| 99 | Witness Josephine O'Neil says that Xavier Ionescu is a deceiver | Josephine O'Neil | attacks Xavier Ionescu |
| 100 | Witness Dylan O'Neil says that Zana Ionescu is a deceiver | Dylan O'Neil | attacks Zana Ionescu |
| 101 | Witness Lainey Garcia says that Anaya O'Neil is a deceiver | Lainey Garcia | attacks Anaya O'Neil |
| 102 | Witness Sadie Garcia says that Gabriel Ionescu is a deceiver | Sadie Garcia | attacks Gabriel Ionescu |
| 103 | Witness Rosalie Garcia says that Noemi Ionescu is a deceiver | Rosalie Garcia | attacks Noemi Ionescu |
| 104 | Witness Adira Garcia says that Kenna Ionescu is a deceiver | Adira Garcia | attacks Kenna Ionescu |
| 105 | Witness Lillian Smith says that Sarah O'Neil is a deceiver | Lillian Smith | attacks Sarah O'Neil |
| 106 | Witness Grace Smith says that Laila O'Neil is a deceiver | Grace Smith | attacks Laila O'Neil |
| 107 | Witness Rhea Smith says that Octavia Smith is a deceiver | Rhea Smith | attacks Octavia Smith |
| 108 | Witness Kallie Smith says that Hudson O'Neil is a deceiver | Kallie Smith | attacks Hudson O'Neil |
| 109 | Witness Tahlia O'Neil says that Mila Smith is a deceiver | Tahlia O'Neil | attacks Mila Smith |
| 110 | Witness Noah Smith says that Oaklee Smith is a deceiver | Noah Smith | attacks Oaklee Smith |
| 111 | Witness Briella O'Neil says that Jada Smith is a deceiver | Briella O'Neil | attacks Jada Smith |
| 112 | Witness Philomena O'Neil says that Easton Garcia is a deceiver | Philomena O'Neil | attacks Easton Garcia |
| 113 | Witness Sylvie Smith says that Adley Smith is a deceiver | Sylvie Smith | attacks Adley Smith |
| 114 | Witness Teagan O'Neil says that Nathan O'Neil is a deceiver | Teagan O'Neil | attacks Nathan O'Neil |
| 115 | Witness Adley Smith says that Bria Garcia is a deceiver | Adley Smith | attacks Bria Garcia |
| 116 | Witness Brooklyn Ionescu says that Leonardo Smith is a deceiver | Brooklyn Ionescu | attacks Leonardo Smith |
| 117 | Witness Noa Garcia says that Gianna Garcia is a deceiver | Noa Garcia | attacks Gianna Garcia |
| 118 | Witness Collins Ionescu says that Tessa Garcia is a deceiver | Collins Ionescu | attacks Tessa Garcia |
| 119 | Witness Connor Ionescu says that Rhett Garcia is a deceiver | Connor Ionescu | attacks Rhett Garcia |
| 120 | Witness Elle O'Neil says that the defendant left before midnight | Elle O'Neil | no attack |
| 121 | Witness Sorrel Smith says that Teagan O'Neil is a deceiver | Sorrel Smith | attacks Teagan O'Neil |
| 122 | Witness Jaxson Ionescu says that Anabella Ionescu is a deceiver | Jaxson Ionescu | attacks Anabella Ionescu |
| 123 | Witness Lillian Ionescu says that Meadow O'Neil is a deceiver | Lillian Ionescu | attacks Meadow O'Neil |
| 124 | Witness Ethan Garcia says that Kailani Garcia is a deceiver | Ethan Garcia | attacks Kailani Garcia |
| 125 | Witness Xavier Ionescu says that Brooklyn Ionescu is a deceiver | Xavier Ionescu | attacks Brooklyn Ionescu |
| 126 | Witness Marigold Smith says that Zoe Ionescu is a deceiver | Marigold Smith | attacks Zoe Ionescu |
| 127 | Witness Kyson Smith says that Ryan Garcia is a deceiver | Kyson Smith | attacks Ryan Garcia |
| 128 | Witness Skya Ionescu says that Camryn O'Neil is a deceiver | Skya Ionescu | attacks Camryn O'Neil |
| 129 | Witness Malia O'Neil says that Maxton Ionescu is a deceiver | Malia O'Neil | attacks Maxton Ionescu |
| 130 | Witness Noa Ionescu says that Janiyah Garcia is a deceiver | Noa Ionescu | attacks Janiyah Garcia |
| 131 | Witness Charles Smith says that Kaliyah Ionescu is a deceiver | Charles Smith | attacks Kaliyah Ionescu |
| 132 | Witness Sofia O'Neil says that Tahlia O'Neil is a deceiver | Sofia O'Neil | attacks Tahlia O'Neil |
| 133 | Witness Rosalie O'Neil says that Hudson Garcia is a deceiver | Rosalie O'Neil | attacks Hudson Garcia |
| 134 | Witness Jessamy Smith says that Amira Garcia is a deceiver | Jessamy Smith | attacks Amira Garcia |
| 135 | Witness Harper O'Neil says that Kyrah Garcia is a deceiver | Harper O'Neil | attacks Kyrah Garcia |
| 136 | Witness Jack O'Neil says that Kendra Smith is a deceiver | Jack O'Neil | attacks Kendra Smith |
| 137 | Witness Solara Ionescu says that Jessalyn Ionescu is a deceiver | Solara Ionescu | attacks Jessalyn Ionescu |
| 138 | Witness Aaron Smith says that Leonardo Garcia is a deceiver | Aaron Smith | attacks Leonardo Garcia |
| 139 | Witness Azalea O'Neil says that Jessamy Smith is a deceiver | Azalea O'Neil | attacks Jessamy Smith |
| 140 | Witness Mila O'Neil says that Zada Smith is a deceiver | Mila O'Neil | attacks Zada Smith |
| 141 | Witness Brooks Smith says that Ivan Garcia is a deceiver | Brooks Smith | attacks Ivan Garcia |
| 142 | Witness Davina O'Neil says that Adira Garcia is a deceiver | Davina O'Neil | attacks Adira Garcia |
| 143 | Witness Mallory Garcia says that Wren Smith is a deceiver | Mallory Garcia | attacks Wren Smith |
| 144 | Witness Mila Smith says that Nia Smith is a deceiver | Mila Smith | attacks Nia Smith |
| 145 | Witness Anwen Smith says that Vale Smith is a deceiver | Anwen Smith | attacks Vale Smith |
| 146 | Witness Brielle Smith says that Avani O'Neil is a deceiver | Brielle Smith | attacks Avani O'Neil |
| 147 | Witness Lennon O'Neil says that Tinsley O'Neil is a deceiver | Lennon O'Neil | attacks Tinsley O'Neil |
| 148 | Witness Isla Garcia says that Isaiah Ionescu is a deceiver | Isla Garcia | attacks Isaiah Ionescu |
| 149 | Witness Sable O'Neil says that Arabella Ionescu is a deceiver | Sable O'Neil | attacks Arabella Ionescu |
| 150 | Witness Aracely O'Neil says that Taylor Ionescu is a deceiver | Aracely O'Neil | attacks Taylor Ionescu |
| 151 | Witness Daisy Garcia says that Elira Smith is a deceiver | Daisy Garcia | attacks Elira Smith |
| 152 | Witness Taylor Ionescu says that Carter Smith is a deceiver | Taylor Ionescu | attacks Carter Smith |
| 153 | Witness Juniper O'Neil says that Harmony Ionescu is a deceiver | Juniper O'Neil | attacks Harmony Ionescu |
| 154 | Witness Oaklee Smith says that Nora Garcia is a deceiver | Oaklee Smith | attacks Nora Garcia |
| 155 | Witness Mackayla O'Neil says that Mackayla Ionescu is a deceiver | Mackayla O'Neil | attacks Mackayla Ionescu |
| 156 | Witness Amira Ionescu says that Felicity Smith is a deceiver | Amira Ionescu | attacks Felicity Smith |
| 157 | Witness Tatum Smith says that Quincy Ionescu is a deceiver | Tatum Smith | attacks Quincy Ionescu |
| 158 | Witness Nathan Ionescu says that Zana O'Neil is a deceiver | Nathan Ionescu | attacks Zana O'Neil |
| 159 | Witness Linnea Ionescu says that Mackayla O'Neil is a deceiver | Linnea Ionescu | attacks Mackayla O'Neil |
| 160 | Witness Charlie O'Neil says that Jayce Garcia is a deceiver | Charlie O'Neil | attacks Jayce Garcia |
| 161 | Witness Calista O'Neil says that Beckham Garcia is a deceiver | Calista O'Neil | attacks Beckham Garcia |
| 162 | Witness Kyla O'Neil says that Joshua Garcia is a deceiver | Kyla O'Neil | attacks Joshua Garcia |
| 163 | Witness Lux Ionescu says that Eloise Smith is a deceiver | Lux Ionescu | attacks Eloise Smith |
| 164 | Witness Isaac Smith says that Amity O'Neil is a deceiver | Isaac Smith | attacks Amity O'Neil |
| 165 | Witness Christopher O'Neil says that Rowan O'Neil is a deceiver | Christopher O'Neil | attacks Rowan O'Neil |
| 166 | Witness Adira Ionescu says that Quincy Garcia is a deceiver | Adira Ionescu | attacks Quincy Garcia |
| 167 | Witness Nolan O'Neil says that Liora Ionescu is a deceiver | Nolan O'Neil | attacks Liora Ionescu |
| 168 | Witness Kendra O'Neil says that Isaac Smith is a deceiver | Kendra O'Neil | attacks Isaac Smith |
| 169 | Witness Amira Garcia says that Isla O'Neil is a deceiver | Amira Garcia | attacks Isla O'Neil |
| 170 | Witness Olivia Garcia says that Briella O'Neil is a deceiver | Olivia Garcia | attacks Briella O'Neil |
| 171 | Witness Melody Smith says that Kassidy Smith is a deceiver | Melody Smith | attacks Kassidy Smith |
| 172 | Witness Summer Garcia says that Charlotte Smith is a deceiver | Summer Garcia | attacks Charlotte Smith |
| 173 | Witness Keren O'Neil says that Zaila O'Neil is a deceiver | Keren O'Neil | attacks Zaila O'Neil |
| 174 | Witness Zada O'Neil says that Maelynn Smith is a deceiver | Zada O'Neil | attacks Maelynn Smith |
| 175 | Witness Annika Ionescu says that Alessia Garcia is a deceiver | Annika Ionescu | attacks Alessia Garcia |
| 176 | Witness Harrison Garcia says that Calista O'Neil is a deceiver | Harrison Garcia | attacks Calista O'Neil |
| 177 | Witness Lian Garcia says that Lillian Smith is a deceiver | Lian Garcia | attacks Lillian Smith |
| 178 | Witness Camila Ionescu says that Raegan Ionescu is a deceiver | Camila Ionescu | attacks Raegan Ionescu |
| 179 | Witness Katherine Garcia says that Kallie Smith is a deceiver | Katherine Garcia | attacks Kallie Smith |
| 180 | Witness Avani O'Neil says that Nikolas Garcia is a deceiver | Avani O'Neil | attacks Nikolas Garcia |
| 181 | Witness Roslyn Smith says that Mariah Garcia is a deceiver | Roslyn Smith | attacks Mariah Garcia |
| 182 | Witness Madelyn Garcia says that Zinnia Smith is a deceiver | Madelyn Garcia | attacks Zinnia Smith |
| 183 | Witness Talia O'Neil says that Sorrel Garcia is a deceiver | Talia O'Neil | attacks Sorrel Garcia |
| 184 | Witness Perla Smith says that Kennedy Ionescu is a deceiver | Perla Smith | attacks Kennedy Ionescu |
| 185 | Witness Lyric Smith says that Lorelei Ionescu is a deceiver | Lyric Smith | attacks Lorelei Ionescu |
| 186 | Witness Anabella Ionescu says that Savannah Smith is a deceiver | Anabella Ionescu | attacks Savannah Smith |
| 187 | Witness Kenna Ionescu says that Lachlan Smith is a deceiver | Kenna Ionescu | attacks Lachlan Smith |
| 188 | Witness Orion O'Neil says that Sadira O'Neil is a deceiver | Orion O'Neil | attacks Sadira O'Neil |
| 189 | Witness Elsie Smith says that Sloane Smith is a deceiver | Elsie Smith | attacks Sloane Smith |
| 190 | Witness Jovan Smith says that Melina Smith is a deceiver | Jovan Smith | attacks Melina Smith |
| 191 | Witness Zana O'Neil says that Jaxon Smith is a deceiver | Zana O'Neil | attacks Jaxon Smith |
| 192 | Witness Lorelei Ionescu says that Santiago Smith is a deceiver | Lorelei Ionescu | attacks Santiago Smith |
| 193 | Witness Holden O'Neil says that Jayce Garcia is a deceiver | Holden O'Neil | attacks Jayce Garcia |
| 194 | Witness Victoria O'Neil says that Nolan O'Neil is a deceiver | Victoria O'Neil | attacks Nolan O'Neil |
| 195 | Witness Stella Ionescu says that Alia Ionescu is a deceiver | Stella Ionescu | attacks Alia Ionescu |
| 196 | Witness Madison Smith says that Lizbeth Ionescu is a deceiver | Madison Smith | attacks Lizbeth Ionescu |
| 197 | Witness Madelyn Smith says that Bria Smith is a deceiver | Madelyn Smith | attacks Bria Smith |
| 198 | Witness Arabelle O'Neil says that Layla Garcia is a deceiver | Arabelle O'Neil | attacks Layla Garcia |
| 199 | Witness Rhett Garcia says that Kelsey Smith is a deceiver | Rhett Garcia | attacks Kelsey Smith |
| 200 | Witness Aris Ionescu says that Vivienne Smith is a deceiver | Aris Ionescu | attacks Vivienne Smith |
| 201 | Witness Angel Garcia says that Ayleen O'Neil is a deceiver | Angel Garcia | attacks Ayleen O'Neil |
| 202 | Witness Anwen O'Neil says that Madison Smith is a deceiver | Anwen O'Neil | attacks Madison Smith |
| 203 | Witness Anthony Smith says that Philomena O'Neil is a deceiver | Anthony Smith | attacks Philomena O'Neil |
| 204 | Witness Dalia Smith says that Holly Ionescu is a deceiver | Dalia Smith | attacks Holly Ionescu |
| 205 | Witness Nikolas Garcia says that Noa Ionescu is a deceiver | Nikolas Garcia | attacks Noa Ionescu |
| 206 | Witness Holly Ionescu says that Tinsley Garcia is a deceiver | Holly Ionescu | attacks Tinsley Garcia |
| 207 | Witness Maxine Garcia says that Sorrel Smith is a deceiver | Maxine Garcia | attacks Sorrel Smith |
| 208 | Witness Benjamin O'Neil says that Paisley Ionescu is a deceiver | Benjamin O'Neil | attacks Paisley Ionescu |
| 209 | Witness Melina Smith says that Liam Garcia is a deceiver | Melina Smith | attacks Liam Garcia |
| 210 | Witness Sarah O'Neil says that Emmeline Garcia is a deceiver | Sarah O'Neil | attacks Emmeline Garcia |
| 211 | Witness Brielle Ionescu says that Dalia O'Neil is a deceiver | Brielle Ionescu | attacks Dalia O'Neil |
| 212 | Witness Lucian Garcia says that Maylin Ionescu is a deceiver | Lucian Garcia | attacks Maylin Ionescu |
| 213 | Witness Vale Smith says that Naomi O'Neil is a deceiver | Vale Smith | attacks Naomi O'Neil |
| 214 | Witness Maverick Smith says that Alice Garcia is a deceiver | Maverick Smith | attacks Alice Garcia |
| 215 | Witness Corinna Garcia says that Jovie O'Neil is a deceiver | Corinna Garcia | attacks Jovie O'Neil |
| 216 | Witness Zana Ionescu says that Grace Ionescu is a deceiver | Zana Ionescu | attacks Grace Ionescu |
| 217 | Witness Quincy Garcia says that Elowen O'Neil is a deceiver | Quincy Garcia | attacks Elowen O'Neil |
| 218 | Witness Mackayla Ionescu says that Charles Smith is a deceiver | Mackayla Ionescu | attacks Charles Smith |
| 219 | Witness Amari O'Neil says that Colton O'Neil is a deceiver | Amari O'Neil | attacks Colton O'Neil |
| 220 | Witness Parker Smith says that Mallory Garcia is a deceiver | Parker Smith | attacks Mallory Garcia |
| 221 | Witness Layne O'Neil says that Penelope Garcia is a deceiver | Layne O'Neil | attacks Penelope Garcia |
| 222 | Witness Lorelei O'Neil says that Sylvie Smith is a deceiver | Lorelei O'Neil | attacks Sylvie Smith |
| 223 | Witness Mariah Garcia says that Ryan Ionescu is a deceiver | Mariah Garcia | attacks Ryan Ionescu |
| 224 | Witness Jovie O'Neil says that Zaiden Ionescu is a deceiver | Jovie O'Neil | attacks Zaiden Ionescu |
| 225 | Witness Noemi Garcia says that Saffron Ionescu is a deceiver | Noemi Garcia | attacks Saffron Ionescu |
| 226 | Witness Kenna O'Neil says that Mackenzie Ionescu is a deceiver | Kenna O'Neil | attacks Mackenzie Ionescu |
| 227 | Witness Alana Smith says that Anaya Garcia is a deceiver | Alana Smith | attacks Anaya Garcia |
| 228 | Witness Kaliyah Ionescu says that Briar Smith is a deceiver | Kaliyah Ionescu | attacks Briar Smith |
| 229 | Witness Dalia O'Neil says that Leah O'Neil is a deceiver | Dalia O'Neil | attacks Leah O'Neil |
| 230 | Witness Colton O'Neil says that Angel Garcia is a deceiver | Colton O'Neil | attacks Angel Garcia |
| 231 | Witness Zuna Smith says that Maxton Garcia is a deceiver | Zuna Smith | attacks Maxton Garcia |
| 232 | Witness Yara Smith says that Sadie Garcia is a deceiver | Yara Smith | attacks Sadie Garcia |
| 233 | Witness Saige Garcia says that Ayla Ionescu is a deceiver | Saige Garcia | attacks Ayla Ionescu |
| 234 | Witness Lian Smith says that Daxton O'Neil is a deceiver | Lian Smith | attacks Daxton O'Neil |
| 235 | Witness Robert Garcia says that Alexander O'Neil is a deceiver | Robert Garcia | attacks Alexander O'Neil |
| 236 | Witness Saffron Ionescu says that Lian Ionescu is a deceiver | Saffron Ionescu | attacks Lian Ionescu |
| 237 | Witness Jaxon Smith says that Liza Smith is a deceiver | Jaxon Smith | attacks Liza Smith |
| 238 | Witness Alani Smith says that Perla Smith is a deceiver | Alani Smith | attacks Perla Smith |
| 239 | Witness Penelope O'Neil says that Eva Smith is a deceiver | Penelope O'Neil | attacks Eva Smith |
| 240 | Witness Miles Garcia says that Amity Ionescu is a deceiver | Miles Garcia | attacks Amity Ionescu |
| 241 | Witness Maelynn Smith says that Anthony Smith is a deceiver | Maelynn Smith | attacks Anthony Smith |
| 242 | Witness Ivan Garcia says that Charles O'Neil is a deceiver | Ivan Garcia | attacks Charles O'Neil |
| 243 | Witness Zane Ionescu says that Kallie Garcia is a deceiver | Zane Ionescu | attacks Kallie Garcia |
| 244 | Witness Liora Smith says that Marigold Smith is a deceiver | Liora Smith | attacks Marigold Smith |
| 245 | Witness Josiah Garcia says that Elsie O'Neil is a deceiver | Josiah Garcia | attacks Elsie O'Neil |
| 246 | Witness Kennedy O'Neil says that Calia O'Neil is a deceiver | Kennedy O'Neil | attacks Calia O'Neil |
| 247 | Witness Liam Garcia says that Samuel Smith is a deceiver | Liam Garcia | attacks Samuel Smith |
| 248 | Witness Jayden Smith says that Maelyn Garcia is a deceiver | Jayden Smith | attacks Maelyn Garcia |
| 249 | Witness Serenity O'Neil says that Josiah Garcia is a deceiver | Serenity O'Neil | attacks Josiah Garcia |
| 250 | Witness Christopher Ionescu says that Tatum Smith is a deceiver | Christopher Ionescu | attacks Tatum Smith |
| 251 | Witness Jada O'Neil says that Wynter Smith is a deceiver | Jada O'Neil | attacks Wynter Smith |
| 252 | Witness Azura O'Neil says that Maxine O'Neil is a deceiver | Azura O'Neil | attacks Maxine O'Neil |
| 253 | Witness Jose O'Neil says that Malia O'Neil is a deceiver | Jose O'Neil | attacks Malia O'Neil |
| 254 | Witness Zaiden Ionescu says that Inez Ionescu is a deceiver | Zaiden Ionescu | attacks Inez Ionescu |
| 255 | Witness Amelia Garcia says that Raina Ionescu is a deceiver | Amelia Garcia | attacks Raina Ionescu |
| 256 | Witness Charlotte O'Neil says that Etta Smith is a deceiver | Charlotte O'Neil | attacks Etta Smith |
| 257 | Witness Eliana Smith says that Amira Ionescu is a deceiver | Eliana Smith | attacks Amira Ionescu |
| 258 | Witness Cooper Ionescu says that Ember Garcia is a deceiver | Cooper Ionescu | attacks Ember Garcia |
| 259 | Witness Jordan Ionescu says that Kallie O'Neil is a deceiver | Jordan Ionescu | attacks Kallie O'Neil |
| 260 | Witness Zinnia Smith says that Santiago O'Neil is a deceiver | Zinnia Smith | attacks Santiago O'Neil |
| 261 | Witness Suri Smith says that Daisy O'Neil is a deceiver | Suri Smith | attacks Daisy O'Neil |
| 262 | Witness Calliope O'Neil says that Anwen O'Neil is a deceiver | Calliope O'Neil | attacks Anwen O'Neil |
| 263 | Witness Julian Ionescu says that Talia O'Neil is a deceiver | Julian Ionescu | attacks Talia O'Neil |
| 264 | Witness Elowen O'Neil says that Victoria O'Neil is a deceiver | Elowen O'Neil | attacks Victoria O'Neil |
| 265 | Witness Samuel Smith says that Allison O'Neil is a deceiver | Samuel Smith | attacks Allison O'Neil |
| 266 | Witness Kassidy Smith says that Ethan Garcia is a deceiver | Kassidy Smith | attacks Ethan Garcia |
| 267 | Witness Alessia Ionescu says that Elijah Garcia is a deceiver | Alessia Ionescu | attacks Elijah Garcia |
| 268 | Witness Eloise O'Neil says that Skye Garcia is a deceiver | Eloise O'Neil | attacks Skye Garcia |
| 269 | Witness Joseph Smith says that Juliet Smith is a deceiver | Joseph Smith | attacks Juliet Smith |
| 270 | Witness Joshua Garcia says that Brinley Ionescu is a deceiver | Joshua Garcia | attacks Brinley Ionescu |
| 271 | Witness Lavinia Garcia says that Sadira Ionescu is a deceiver | Lavinia Garcia | attacks Sadira Ionescu |
| 272 | Witness Zada Ionescu says that Jada O'Neil is a deceiver | Zada Ionescu | attacks Jada O'Neil |
| 273 | Witness Charlee Smith says that Callie Ionescu is a deceiver | Charlee Smith | attacks Callie Ionescu |
| 274 | Witness Briar Smith says that Zuri Ionescu is a deceiver | Briar Smith | attacks Zuri Ionescu |
| 275 | Witness Alistair Smith says that Lavinia Garcia is a deceiver | Alistair Smith | attacks Lavinia Garcia |
| 276 | Witness Anaya O'Neil says that Mira Smith is a deceiver | Anaya O'Neil | attacks Mira Smith |
| 277 | Witness Alessia Garcia says that Lux Garcia is a deceiver | Alessia Garcia | attacks Lux Garcia |
| 278 | Witness Soraya O'Neil says that Kenna O'Neil is a deceiver | Soraya O'Neil | attacks Kenna O'Neil |
| 279 | Witness Reagan Smith says that Serenity Garcia is a deceiver | Reagan Smith | attacks Serenity Garcia |
| 280 | Witness Liora Ionescu says that Kinsley Garcia is a deceiver | Liora Ionescu | attacks Kinsley Garcia |
| 281 | Witness Eliana Ionescu says that Octavia Ionescu is a deceiver | Eliana Ionescu | attacks Octavia Ionescu |
| 282 | Witness Eithne Ionescu says that Eli Smith is a deceiver | Eithne Ionescu | attacks Eli Smith |
| 283 | Witness Noemi Ionescu says that Robert Garcia is a deceiver | Noemi Ionescu | attacks Robert Garcia |
| 284 | Witness Madelyn Ionescu says that Lennon Garcia is a deceiver | Madelyn Ionescu | attacks Lennon Garcia |
| 285 | Witness Jenna O'Neil says that Makai Garcia is a deceiver | Jenna O'Neil | attacks Makai Garcia |
| 286 | Witness Jayce Garcia says that the defendant knew the victim | Jayce Garcia | no attack |
| 287 | Witness Tiana Smith says that Colton Ionescu is a deceiver | Tiana Smith | attacks Colton Ionescu |
| 288 | Witness Grace Ionescu says that Olivia O'Neil is a deceiver | Grace Ionescu | attacks Olivia O'Neil |
| 289 | Witness Felicity O'Neil says that Layne O'Neil is a deceiver | Felicity O'Neil | attacks Layne O'Neil |
| 290 | Witness Salvador Smith says that Anthony Ionescu is a deceiver | Salvador Smith | attacks Anthony Ionescu |
| 291 | Witness Lian Ionescu says that Jovan Smith is a deceiver | Lian Ionescu | attacks Jovan Smith |
| 292 | Witness Quinn Smith says that Rosalie O'Neil is a deceiver | Quinn Smith | attacks Rosalie O'Neil |
| 293 | Witness Leah Smith says that Meadow Smith is a deceiver | Leah Smith | attacks Meadow Smith |
| 294 | Witness Saffron O'Neil says that Ashby O'Neil is a deceiver | Saffron O'Neil | attacks Ashby O'Neil |
| 295 | Witness Odalys Smith says that Camila Ionescu is a deceiver | Odalys Smith | attacks Camila Ionescu |
| 296 | Witness Matthew O'Neil says that Juniper Garcia is a deceiver | Matthew O'Neil | attacks Juniper Garcia |
| 297 | Witness Kelsey Smith says that Parker Smith is a deceiver | Kelsey Smith | attacks Parker Smith |
| 298 | Witness Zoe Ionescu says that Hudson Smith is a deceiver | Zoe Ionescu | attacks Hudson Smith |
| 299 | Witness Kieran Smith says that Brantley Ionescu is a deceiver | Kieran Smith | attacks Brantley Ionescu |
| 300 | Witness Layla Smith says that Lillian Ionescu is a deceiver | Layla Smith | attacks Lillian Ionescu |
| 301 | Witness Mira Smith says that Arabelle O'Neil is a deceiver | Mira Smith | attacks Arabelle O'Neil |
| 302 | Witness Mira Ionescu says that Liam O'Neil is a deceiver | Mira Ionescu | attacks Liam O'Neil |
| 303 | Witness Marigold Garcia says that Melanie Ionescu is a deceiver | Marigold Garcia | attacks Melanie Ionescu |
| 304 | Witness Lavinia Smith says that Grayson Garcia is a deceiver | Lavinia Smith | attacks Grayson Garcia |
| 305 | Witness Elira Smith says that Ember Ionescu is a deceiver | Elira Smith | attacks Ember Ionescu |
| 306 | Witness Hudson Garcia says that Orion O'Neil is a deceiver | Hudson Garcia | attacks Orion O'Neil |
| 307 | Witness Layla Garcia says that Calliope Ionescu is a deceiver | Layla Garcia | attacks Calliope Ionescu |
| 308 | Witness Sophia O'Neil says that Jaxson Ionescu is a deceiver | Sophia O'Neil | attacks Jaxson Ionescu |
| 309 | Witness Sarah Smith says that Mila O'Neil is a deceiver | Sarah Smith | attacks Mila O'Neil |
| 310 | Witness Paisley Ionescu says that Kiera Garcia is a deceiver | Paisley Ionescu | attacks Kiera Garcia |
| 311 | Witness Nikolas Smith says that Jeremiah Smith is a deceiver | Nikolas Smith | attacks Jeremiah Smith |
| 312 | Witness Rhett Smith says that the diary was hidden | Rhett Smith | no attack |
| 313 | Witness Audrey Ionescu says that Sophia O'Neil is a deceiver | Audrey Ionescu | attacks Sophia O'Neil |
| 314 | Witness Beckham Garcia says that Saffron Smith is a deceiver | Beckham Garcia | attacks Saffron Smith |
| 315 | Witness Ariana Garcia says that Aris Ionescu is a deceiver | Ariana Garcia | attacks Aris Ionescu |
| 316 | Witness Sawyer Garcia says that Jose O'Neil is a deceiver | Sawyer Garcia | attacks Jose O'Neil |
| 317 | Witness Norah Ionescu says that Sable O'Neil is a deceiver | Norah Ionescu | attacks Sable O'Neil |
| 318 | Witness Hudson Smith says that Lyric Smith is a deceiver | Hudson Smith | attacks Lyric Smith |
| 319 | Witness Eliana O'Neil says that Layla O'Neil is a deceiver | Eliana O'Neil | attacks Layla O'Neil |
| 320 | Witness Nia Smith says that Christopher Ionescu is a deceiver | Nia Smith | attacks Christopher Ionescu |
| 321 | Witness Brantley Ionescu says that Emersyn Ionescu is a deceiver | Brantley Ionescu | attacks Emersyn Ionescu |
| 322 | Witness Micah Ionescu says that Nikolas Smith is a deceiver | Micah Ionescu | attacks Nikolas Smith |
| 323 | Witness Tanner O'Neil says that Evan O'Neil is a deceiver | Tanner O'Neil | attacks Evan O'Neil |
| 324 | Witness Imani Ionescu says that Lennon O'Neil is a deceiver | Imani Ionescu | attacks Lennon O'Neil |
| 325 | Witness Jaylani O'Neil says that Elina Smith is a deceiver | Jaylani O'Neil | attacks Elina Smith |
| 326 | Witness Isla O'Neil says that Xanthe Smith is a deceiver | Isla O'Neil | attacks Xanthe Smith |
| 327 | Witness Wren Smith says that Jordan Ionescu is a deceiver | Wren Smith | attacks Jordan Ionescu |
| 328 | Witness Gianna Garcia says that Lainey Garcia is a deceiver | Gianna Garcia | attacks Lainey Garcia |
| 329 | Witness Kai O'Neil says that Greyson Smith is a deceiver | Kai O'Neil | attacks Greyson Smith |
| 330 | Witness Raina O'Neil says that Greer Garcia is a deceiver | Raina O'Neil | attacks Greer Garcia |
| 331 | Witness Bria O'Neil says that Lian Garcia is a deceiver | Bria O'Neil | attacks Lian Garcia |
| 332 | Witness Bria Garcia says that Zaria Ionescu is a deceiver | Bria Garcia | attacks Zaria Ionescu |
| 333 | Witness Charlotte Garcia says that David Garcia is a deceiver | Charlotte Garcia | attacks David Garcia |
| 334 | Witness Melina O'Neil says that Harper O'Neil is a deceiver | Melina O'Neil | attacks Harper O'Neil |
| 335 | Witness Kallie Garcia says that Lily Smith is a deceiver | Kallie Garcia | attacks Lily Smith |
| 336 | Witness Mackenzie Smith says that Madelyn Garcia is a deceiver | Mackenzie Smith | attacks Madelyn Garcia |
| 337 | Witness Landon O'Neil says that Ace O'Neil is a deceiver | Landon O'Neil | attacks Ace O'Neil |
| 338 | Witness Juliet Ionescu says that Caleb O'Neil is a deceiver | Juliet Ionescu | attacks Caleb O'Neil |
| 339 | Witness Christian O'Neil says that Christian Smith is a deceiver | Christian O'Neil | attacks Christian Smith |
| 340 | Witness Tinsley O'Neil says that Layne Smith is a deceiver | Tinsley O'Neil | attacks Layne Smith |
| 341 | Witness Annika Smith says that Linnea Ionescu is a deceiver | Annika Smith | attacks Linnea Ionescu |
| 342 | Witness Emersyn Ionescu says that Alani O'Neil is a deceiver | Emersyn Ionescu | attacks Alani O'Neil |
| 343 | Witness Arabelle Ionescu says that Laila Ionescu is a deceiver | Arabelle Ionescu | attacks Laila Ionescu |
| 344 | Witness Ember Garcia says that Salvador Ionescu is a deceiver | Ember Garcia | attacks Salvador Ionescu |
| 345 | Witness Jonathan Ionescu says that Zaylee O'Neil is a deceiver | Jonathan Ionescu | attacks Zaylee O'Neil |
| 346 | Witness Leonardo Garcia says that Victoria Smith is a deceiver | Leonardo Garcia | attacks Victoria Smith |
| 347 | Witness Bella Garcia says that Elsie Ionescu is a deceiver | Bella Garcia | attacks Elsie Ionescu |
| 348 | Witness Zaria Ionescu says that Keely O'Neil is a deceiver | Zaria Ionescu | attacks Keely O'Neil |
| 349 | Witness Juniper Garcia says that Kennedy O'Neil is a deceiver | Juniper Garcia | attacks Kennedy O'Neil |
| 350 | Witness Scarlett Smith says that Kendra O'Neil is a deceiver | Scarlett Smith | attacks Kendra O'Neil |
| 351 | Witness Zadie Garcia says that Soraya O'Neil is a deceiver | Zadie Garcia | attacks Soraya O'Neil |
| 352 | Witness Zaila O'Neil says that Violet Ionescu is a deceiver | Zaila O'Neil | attacks Violet Ionescu |
| 353 | Witness Greer Garcia says that Sofia O'Neil is a deceiver | Greer Garcia | attacks Sofia O'Neil |
| 354 | Witness Amelia O'Neil says that Alayna O'Neil is a deceiver | Amelia O'Neil | attacks Alayna O'Neil |
| 355 | Witness Ivy Ionescu says that Reagan Ionescu is a deceiver | Ivy Ionescu | attacks Reagan Ionescu |
| 356 | Witness Jaxon O'Neil says that Davina O'Neil is a deceiver | Jaxon O'Neil | attacks Davina O'Neil |
| 357 | Witness Adrian Ionescu says that Katherine Garcia is a deceiver | Adrian Ionescu | attacks Katherine Garcia |
| 358 | Witness Lachlan Smith says that Noemi Garcia is a deceiver | Lachlan Smith | attacks Noemi Garcia |
| 359 | Witness Leila Garcia says that Leoni Ionescu is a deceiver | Leila Garcia | attacks Leoni Ionescu |
| 360 | Witness Maylin Ionescu says that Brielle Ionescu is a deceiver | Maylin Ionescu | attacks Brielle Ionescu |
| 361 | Witness Jorja Smith says that Jaylani Smith is a deceiver | Jorja Smith | attacks Jaylani Smith |
| 362 | Witness Janiah Garcia says that Wyatt Smith is a deceiver | Janiah Garcia | attacks Wyatt Smith |
| 363 | Witness Kailani Garcia says that Scarlett Smith is a deceiver | Kailani Garcia | attacks Scarlett Smith |
| 364 | Witness Hannah Ionescu says that the defendant possessed the key | Hannah Ionescu | no attack |
| 365 | Witness Daxton O'Neil says that Maxine Garcia is a deceiver | Daxton O'Neil | attacks Maxine Garcia |
| 366 | Witness Henry Smith says that Jaylani Ionescu is a deceiver | Henry Smith | attacks Jaylani Ionescu |
| 367 | Witness Tilly Smith says that Rhiannon Garcia is a deceiver | Tilly Smith | attacks Rhiannon Garcia |
| 368 | Witness Harper Garcia says that Azura O'Neil is a deceiver | Harper Garcia | attacks Azura O'Neil |
| 369 | Witness Alaina O'Neil says that Kai O'Neil is a deceiver | Alaina O'Neil | attacks Kai O'Neil |
| 370 | Witness Jessalyn Ionescu says that Mia Smith is a deceiver | Jessalyn Ionescu | attacks Mia Smith |
| 371 | Witness Kinsley Ionescu says that Liora Smith is a deceiver | Kinsley Ionescu | attacks Liora Smith |
| 372 | Witness Jack Ionescu says that Kyla Ionescu is a deceiver | Jack Ionescu | attacks Kyla Ionescu |
| 373 | Witness Meadow O'Neil says that Azalea O'Neil is a deceiver | Meadow O'Neil | attacks Azalea O'Neil |
| 374 | Witness Greyson Garcia says that Landry Garcia is a deceiver | Greyson Garcia | attacks Landry Garcia |
| 375 | Witness Annabelle O'Neil says that Daisy Garcia is a deceiver | Annabelle O'Neil | attacks Daisy Garcia |
| 376 | Witness Liam O'Neil says that Penelope O'Neil is a deceiver | Liam O'Neil | attacks Penelope O'Neil |
| 377 | Witness Samantha Garcia says that the account was hacked | Samantha Garcia | no attack |
| 378 | Witness Laila O'Neil says that Violet Garcia is a deceiver | Laila O'Neil | attacks Violet Garcia |
| 379 | Witness Braelyn Ionescu says that Anwen Garcia is a deceiver | Braelyn Ionescu | attacks Anwen Garcia |
| 380 | Witness Alice Garcia says that Summer Garcia is a deceiver | Alice Garcia | attacks Summer Garcia |
| 381 | Witness Selah Smith says that Charlie O'Neil is a deceiver | Selah Smith | attacks Charlie O'Neil |
| 382 | Witness Leonardo Smith says that Raina O'Neil is a deceiver | Leonardo Smith | attacks Raina O'Neil |
| 383 | Witness Raegan Ionescu says that Norah Ionescu is a deceiver | Raegan Ionescu | attacks Norah Ionescu |
| 384 | Witness Lucas O'Neil says that Jenna O'Neil is a deceiver | Lucas O'Neil | attacks Jenna O'Neil |
| 385 | Witness Avani Smith says that Lucian Garcia is a deceiver | Avani Smith | attacks Lucian Garcia |
| 386 | Witness Layna Smith says that Brielle Smith is a deceiver | Layna Smith | attacks Brielle Smith |
| 387 | Witness Octavia Smith says that Lincoln Garcia is a deceiver | Octavia Smith | attacks Lincoln Garcia |
| 388 | Witness Kinsley Garcia says that Leani Smith is a deceiver | Kinsley Garcia | attacks Leani Smith |
| 389 | Witness Leoni Ionescu says that Jaylani O'Neil is a deceiver | Leoni Ionescu | attacks Jaylani O'Neil |
| 390 | Witness Skye Garcia says that Sloane O'Neil is a deceiver | Skye Garcia | attacks Sloane O'Neil |
| 391 | Witness Janiyah Garcia says that Keren Smith is a deceiver | Janiyah Garcia | attacks Keren Smith |
| 392 | Witness Cassie Ionescu says that Renata Smith is a deceiver | Cassie Ionescu | attacks Renata Smith |
| 393 | Witness Saffron Garcia says that Raelynn Smith is a deceiver | Saffron Garcia | attacks Raelynn Smith |
| 394 | Witness Sadira O'Neil says that Holden Smith is a deceiver | Sadira O'Neil | attacks Holden Smith |
| 395 | Witness Lynx Smith says that Zadie O'Neil is a deceiver | Lynx Smith | attacks Zadie O'Neil |
| 396 | Witness Rina Garcia says that Tessa O'Neil is a deceiver | Rina Garcia | attacks Tessa O'Neil |
| 397 | Witness Lux Garcia says that Zuna Smith is a deceiver | Lux Garcia | attacks Zuna Smith |
| 398 | Witness Nyah O'Neil says that Luke Ionescu is a deceiver | Nyah O'Neil | attacks Luke Ionescu |
| 399 | Witness Ayla Ionescu says that Jayce Garcia is a deceiver | Ayla Ionescu | attacks Jayce Garcia |
| 400 | Witness Aris Garcia says that Eliana Smith is a deceiver | Aris Garcia | attacks Eliana Smith |
| 401 | Witness Ryan Garcia says that Audrey Ionescu is a deceiver | Ryan Garcia | attacks Audrey Ionescu |
| 402 | Witness Tessa Garcia says that Leila O'Neil is a deceiver | Tessa Garcia | attacks Leila O'Neil |
| 403 | Witness Daisy O'Neil says that Zada O'Neil is a deceiver | Daisy O'Neil | attacks Zada O'Neil |
| 404 | Witness Kyla Ionescu says that Janiah O'Neil is a deceiver | Kyla Ionescu | attacks Janiah O'Neil |
| 405 | Witness Evelyn O'Neil says that the lights were left on | Evelyn O'Neil | no attack |
| 406 | Witness Elina Smith says that Jack O'Neil is a deceiver | Elina Smith | attacks Jack O'Neil |
| 407 | Witness Ayleen O'Neil says that Melina O'Neil is a deceiver | Ayleen O'Neil | attacks Melina O'Neil |
| 408 | Witness Makai Garcia says that Tilly Ionescu is a deceiver | Makai Garcia | attacks Tilly Ionescu |
| 409 | Witness Santiago Ionescu says that Leah Smith is a deceiver | Santiago Ionescu | attacks Leah Smith |
| 410 | Witness Calia O'Neil says that Caitlyn Garcia is a deceiver | Calia O'Neil | attacks Caitlyn Garcia |
| 411 | Witness Ace O'Neil says that Juliet Ionescu is a deceiver | Ace O'Neil | attacks Juliet Ionescu |
| 412 | Witness Ace Smith says that the promise was broken | Ace Smith | no attack |
| 413 | Witness Zadie O'Neil says that Callie O'Neil is a deceiver | Zadie O'Neil | attacks Callie O'Neil |
| 414 | Witness Meadow Garcia says that Julian Ionescu is a deceiver | Meadow Garcia | attacks Julian Ionescu |
| 415 | Witness Christian Smith says that Imani Ionescu is a deceiver | Christian Smith | attacks Imani Ionescu |
| 416 | Witness Camryn O'Neil says that Colette Smith is a deceiver | Camryn O'Neil | attacks Colette Smith |
| 417 | Witness Wren O'Neil says that Ethan O'Neil is a deceiver | Wren O'Neil | attacks Ethan O'Neil |
| 418 | Witness Jordan Smith says that Madelyn Smith is a deceiver | Jordan Smith | attacks Madelyn Smith |
| 419 | Witness Elsie O'Neil says that Miles Garcia is a deceiver | Elsie O'Neil | attacks Miles Garcia |
| 420 | Witness Sloane Smith says that Millie O'Neil is a deceiver | Sloane Smith | attacks Millie O'Neil |
| 421 | Witness Melanie Ionescu says that Briella Ionescu is a deceiver | Melanie Ionescu | attacks Briella Ionescu |
| 422 | Witness Elijah Garcia says that Rina Garcia is a deceiver | Elijah Garcia | attacks Rina Garcia |
| 423 | Witness Tilly O'Neil says that Zalia Ionescu is a deceiver | Tilly O'Neil | attacks Zalia Ionescu |
| 424 | Witness Zalia Ionescu says that Adrian Ionescu is a deceiver | Zalia Ionescu | attacks Adrian Ionescu |
| 425 | Witness Isaac Garcia says that Mia Garcia is a deceiver | Isaac Garcia | attacks Mia Garcia |
| 426 | Witness Alivia Garcia says that Leonardo O'Neil is a deceiver | Alivia Garcia | attacks Leonardo O'Neil |
| 427 | Witness Emma Ionescu says that Millie Ionescu is a deceiver | Emma Ionescu | attacks Millie Ionescu |
| 428 | Witness Zaylee O'Neil says that Ariana Garcia is a deceiver | Zaylee O'Neil | attacks Ariana Garcia |
| 429 | Witness Tessa Smith says that Charlotte Garcia is a deceiver | Tessa Smith | attacks Charlotte Garcia |
| 430 | Witness Briella Ionescu says that Alani Smith is a deceiver | Briella Ionescu | attacks Alani Smith |
| 431 | Witness Summer Smith says that Eliana O'Neil is a deceiver | Summer Smith | attacks Eliana O'Neil |
| 432 | Witness Violet Garcia says that Quinn Smith is a deceiver | Violet Garcia | attacks Quinn Smith |
| 433 | Witness Meadow Smith says that Tanner O'Neil is a deceiver | Meadow Smith | attacks Tanner O'Neil |
| 434 | Witness Joshua O'Neil says that Evelyn Garcia is a deceiver | Joshua O'Neil | attacks Evelyn Garcia |
| 435 | Witness Hudson O'Neil says that Madelyn Ionescu is a deceiver | Hudson O'Neil | attacks Madelyn Ionescu |
| 436 | Witness Caleb O'Neil says that Amari Ionescu is a deceiver | Caleb O'Neil | attacks Amari Ionescu |
| 437 | Witness Kamryn O'Neil says that Samuel Garcia is a deceiver | Kamryn O'Neil | attacks Samuel Garcia |
| 438 | Witness Rowan O'Neil says that Maeve Garcia is a deceiver | Rowan O'Neil | attacks Maeve Garcia |
| 439 | Witness Victoria Smith says that Christian O'Neil is a deceiver | Victoria Smith | attacks Christian O'Neil |
| 440 | Witness Jada Garcia says that Allison Ionescu is a deceiver | Jada Garcia | attacks Allison Ionescu |
| 441 | Witness Leena Smith says that Holden O'Neil is a deceiver | Leena Smith | attacks Holden O'Neil |
| 442 | Witness Dominic Smith says that Jorja Smith is a deceiver | Dominic Smith | attacks Jorja Smith |
| 443 | Witness Lucy Garcia says that Jonathan Ionescu is a deceiver | Lucy Garcia | attacks Jonathan Ionescu |
| 444 | Witness Anwen Garcia says that Riley Smith is a deceiver | Anwen Garcia | attacks Riley Smith |
| 445 | Witness Juliet Smith says that Josephine O'Neil is a deceiver | Juliet Smith | attacks Josephine O'Neil |
| 446 | Witness Benjamin Ionescu says that Marigold Garcia is a deceiver | Benjamin Ionescu | attacks Marigold Garcia |
| 447 | Witness Vivienne Smith says that Noa Garcia is a deceiver | Vivienne Smith | attacks Noa Garcia |
| 448 | Witness David Garcia says that Olivia Ionescu is a deceiver | David Garcia | attacks Olivia Ionescu |
| 449 | Witness Zuri Ionescu says that Jayden Smith is a deceiver | Zuri Ionescu | attacks Jayden Smith |
| 450 | Witness Lennon Garcia says that Owen Smith is a deceiver | Lennon Garcia | attacks Owen Smith |
| 451 | Witness Tinsley Garcia says that Collins Ionescu is a deceiver | Tinsley Garcia | attacks Collins Ionescu |
| 452 | Witness Colette Smith says that Dominic Smith is a deceiver | Colette Smith | attacks Dominic Smith |
| 453 | Witness Rhiannon Smith says that Santiago Ionescu is a deceiver | Rhiannon Smith | attacks Santiago Ionescu |
| 454 | Witness Savannah Smith says that Lachlan Ionescu is a deceiver | Savannah Smith | attacks Lachlan Ionescu |
| 455 | Witness Camryn Garcia says that Salvador Smith is a deceiver | Camryn Garcia | attacks Salvador Smith |
| 456 | Witness Samuel Garcia says that Lynx Smith is a deceiver | Samuel Garcia | attacks Lynx Smith |
| 457 | Witness Delilah Garcia says that Rhea Smith is a deceiver | Delilah Garcia | attacks Rhea Smith |
| 458 | Witness Kiera Garcia says that Jenna Ionescu is a deceiver | Kiera Garcia | attacks Jenna Ionescu |
| 459 | Witness Naomi O'Neil says that Delilah Garcia is a deceiver | Naomi O'Neil | attacks Delilah Garcia |
| 460 | Witness Holden Smith says that Connor Ionescu is a deceiver | Holden Smith | attacks Connor Ionescu |
| 461 | Witness Perla Ionescu says that Cassie Ionescu is a deceiver | Perla Ionescu | attacks Cassie Ionescu |
| 462 | Witness Maelyn Garcia says that Camryn Garcia is a deceiver | Maelyn Garcia | attacks Camryn Garcia |
| 463 | Witness Salvador Ionescu says that Angela O'Neil is a deceiver | Salvador Ionescu | attacks Angela O'Neil |
| 464 | Witness Evelyn Garcia says that Emily Garcia is a deceiver | Evelyn Garcia | attacks Emily Garcia |
| 465 | Witness Allison O'Neil says that Lux Ionescu is a deceiver | Allison O'Neil | attacks Lux Ionescu |
| 466 | Witness Kayleigh O'Neil says that Aaron Smith is a deceiver | Kayleigh O'Neil | attacks Aaron Smith |
| 467 | Witness Renata Smith says that Elsie Smith is a deceiver | Renata Smith | attacks Elsie Smith |
| 468 | Witness Livia Ionescu says that Lucy Garcia is a deceiver | Livia Ionescu | attacks Lucy Garcia |
| 469 | Witness Alani O'Neil says that Braelyn Ionescu is a deceiver | Alani O'Neil | attacks Braelyn Ionescu |
| 470 | Witness Zada Smith says that Eithne Ionescu is a deceiver | Zada Smith | attacks Eithne Ionescu |
| 471 | Witness Lydia Garcia says that Emmeline Ionescu is a deceiver | Lydia Garcia | attacks Emmeline Ionescu |
| 472 | Witness Greyson Smith says that Brooklyn Smith is a deceiver | Greyson Smith | attacks Brooklyn Smith |
| 473 | Witness Santiago O'Neil says that Janiah Garcia is a deceiver | Santiago O'Neil | attacks Janiah Garcia |
| 474 | Witness Sophia Smith says that Bria O'Neil is a deceiver | Sophia Smith | attacks Bria O'Neil |
| 475 | Witness Eli Smith says that Arden Ionescu is a deceiver | Eli Smith | attacks Arden Ionescu |
| 476 | Witness Maeve Garcia says that Calliope O'Neil is a deceiver | Maeve Garcia | attacks Calliope O'Neil |
| 477 | Witness Calliope Ionescu says that Sophia Smith is a deceiver | Calliope Ionescu | attacks Sophia Smith |
| 478 | Witness Allison Ionescu says that Annika Smith is a deceiver | Allison Ionescu | attacks Annika Smith |
| 479 | Witness Zanna Smith says that Monroe Garcia is a deceiver | Zanna Smith | attacks Monroe Garcia |
| 480 | Witness Eviana Smith says that Roslyn Smith is a deceiver | Eviana Smith | attacks Roslyn Smith |
| 481 | Witness Emily Garcia says that Lavinia Smith is a deceiver | Emily Garcia | attacks Lavinia Smith |
| 482 | Witness Mackenzie Ionescu says that Isaiah Smith is a deceiver | Mackenzie Ionescu | attacks Isaiah Smith |
| 483 | Witness Alexander O'Neil says that Lian Smith is a deceiver | Alexander O'Neil | attacks Lian Smith |
| 484 | Witness Harmony Ionescu says that Charlotte O'Neil is a deceiver | Harmony Ionescu | attacks Charlotte O'Neil |
| 485 | Witness Kassidy O'Neil says that Dylan O'Neil is a deceiver | Kassidy O'Neil | attacks Dylan O'Neil |
| 486 | Witness Brinley Ionescu says that Aris Garcia is a deceiver | Brinley Ionescu | attacks Aris Garcia |
| 487 | Witness Santiago Smith says that Lorelei O'Neil is a deceiver | Santiago Smith | attacks Lorelei O'Neil |
| 488 | Witness Octavia Ionescu says that Taylor Garcia is a deceiver | Octavia Ionescu | attacks Taylor Garcia |
| 489 | Witness Arlo Garcia says that Tenley O'Neil is a deceiver | Arlo Garcia | attacks Tenley O'Neil |
| 490 | Witness Saffron Smith says that Zanna Garcia is a deceiver | Saffron Smith | attacks Zanna Garcia |
| 491 | Witness Mateo Garcia says that Jessamy Garcia is a deceiver | Mateo Garcia | attacks Jessamy Garcia |
| 492 | Witness Sadira Ionescu says that Perla Ionescu is a deceiver | Sadira Ionescu | attacks Perla Ionescu |
| 493 | Witness Liza Smith says that Yara Ionescu is a deceiver | Liza Smith | attacks Yara Ionescu |
| 494 | Witness Anaya Garcia says that Tiana Smith is a deceiver | Anaya Garcia | attacks Tiana Smith |
| 495 | Witness Reagan O'Neil says that Addison O'Neil is a deceiver | Reagan O'Neil | attacks Addison O'Neil |
| 496 | Witness Jessamy Garcia says that Tilly O'Neil is a deceiver | Jessamy Garcia | attacks Tilly O'Neil |
| 497 | Witness Penelope Garcia says that Stella Ionescu is a deceiver | Penelope Garcia | attacks Stella Ionescu |
| 498 | Witness Yara Ionescu says that Livia Ionescu is a deceiver | Yara Ionescu | attacks Livia Ionescu |
| 499 | Witness Owen Smith says that Bella Garcia is a deceiver | Owen Smith | attacks Bella Garcia |
| 500 | Witness Maxton Garcia says that Solara O'Neil is a deceiver | Maxton Garcia | attacks Solara O'Neil |
| 501 | Witness Lynx O'Neil says that Roman Ionescu is a deceiver | Lynx O'Neil | attacks Roman Ionescu |
| 502 | Witness Keren Smith says that Melody Smith is a deceiver | Keren Smith | attacks Melody Smith |
| 503 | Witness Raelynn Smith says that Aracely O'Neil is a deceiver | Raelynn Smith | attacks Aracely O'Neil |
| 504 | Witness Reagan Ionescu says that Alivia Garcia is a deceiver | Reagan Ionescu | attacks Alivia Garcia |
| 505 | Witness Lachlan Ionescu says that Colette Garcia is a deceiver | Lachlan Ionescu | attacks Colette Garcia |
| 506 | Witness Caitlyn Garcia says that Benjamin O'Neil is a deceiver | Caitlyn Garcia | attacks Benjamin O'Neil |
| 507 | Witness Ember Ionescu says that Olivia Garcia is a deceiver | Ember Ionescu | attacks Olivia Garcia |
| 508 | Witness Angela O'Neil says that Talia Garcia is a deceiver | Angela O'Neil | attacks Talia Garcia |
| 509 | Witness Taylor Garcia says that Alessia Ionescu is a deceiver | Taylor Garcia | attacks Alessia Ionescu |
| 510 | Witness Evan O'Neil says that Zadie Garcia is a deceiver | Evan O'Neil | attacks Zadie Garcia |
| 511 | Witness Leo O'Neil says that Lynx O'Neil is a deceiver | Leo O'Neil | attacks Lynx O'Neil |
| 512 | Witness Calia Smith says that Leo O'Neil is a deceiver | Calia Smith | attacks Leo O'Neil |
| 513 | Witness Arabella Ionescu says that Layna Smith is a deceiver | Arabella Ionescu | attacks Layna Smith |
| 514 | Witness Emilia O'Neil says that Kyson Smith is a deceiver | Emilia O'Neil | attacks Kyson Smith |
| 515 | Witness Melanie Smith says that the invoice was paid | Melanie Smith | no attack |
| 516 | Witness Maxton Ionescu says that Noah Smith is a deceiver | Maxton Ionescu | attacks Noah Smith |
| 517 | Witness Etta Smith says that Greyson Garcia is a deceiver | Etta Smith | attacks Greyson Garcia |
| 518 | Witness Maxine O'Neil says that Kamryn O'Neil is a deceiver | Maxine O'Neil | attacks Kamryn O'Neil |
| 519 | Witness Jackson O'Neil says that Tilly Smith is a deceiver | Jackson O'Neil | attacks Tilly Smith |
| 520 | Witness Leah O'Neil says that Devyn Garcia is a deceiver | Leah O'Neil | attacks Devyn Garcia |
| 521 | Witness Layla O'Neil says that Saffron Garcia is a deceiver | Layla O'Neil | attacks Saffron Garcia |
| 522 | Witness Olivia Ionescu says that Selah Smith is a deceiver | Olivia Ionescu | attacks Selah Smith |
| 523 | Witness Anthony Ionescu says that Aria O'Neil is a deceiver | Anthony Ionescu | attacks Aria O'Neil |
| 524 | Witness Ashby O'Neil says that Liza O'Neil is a deceiver | Ashby O'Neil | attacks Liza O'Neil |
| 525 | Witness Arden Ionescu says that Alaina O'Neil is a deceiver | Arden Ionescu | attacks Alaina O'Neil |
| 526 | Witness Alistair Garcia says that Reagan O'Neil is a deceiver | Alistair Garcia | attacks Reagan O'Neil |
| 527 | Witness Talia Garcia says that Lucas O'Neil is a deceiver | Talia Garcia | attacks Lucas O'Neil |
| 528 | Witness Jeremiah Smith says that Henry Smith is a deceiver | Jeremiah Smith | attacks Henry Smith |
| 529 | Witness Eloise Smith says that Alistair Garcia is a deceiver | Eloise Smith | attacks Alistair Garcia |
| 530 | Witness Connor O'Neil says that Emma Ionescu is a deceiver | Connor O'Neil | attacks Emma Ionescu |
| 531 | Witness Felicity Smith says that Leena Smith is a deceiver | Felicity Smith | attacks Leena Smith |
| 532 | Witness Leonardo O'Neil says that Jada Garcia is a deceiver | Leonardo O'Neil | attacks Jada Garcia |
| 533 | Witness Tenley O'Neil says that Matthew O'Neil is a deceiver | Tenley O'Neil | attacks Matthew O'Neil |

- **IN (Task 2 gold):** Ace O'Neil, Ace Smith, Addison O'Neil, Adley Smith, Alani O'Neil, Alessia Garcia, Alexander O'Neil, Alia Ionescu, Alistair Garcia, Allison Ionescu, Amari O'Neil, Amelia O'Neil, Amity Ionescu, Amity O'Neil, Anabella Ionescu, Anaya Garcia, Anaya O'Neil, Angel Garcia, Annabelle O'Neil, Anthony Smith, Anwen Garcia, Anwen O'Neil, Arabelle Ionescu, Arabelle O'Neil, Arden Ionescu, Arden Smith, Aria O'Neil, Ariana Garcia, Arlo Garcia, Ashby O'Neil, Avani O'Neil, Avani Smith, Aviana Ionescu, Azura O'Neil, Beckham O'Neil, Bella Garcia, Brantley Ionescu, Bria O'Neil, Briella Garcia, Briella Ionescu, Brinley Ionescu, Brooklyn Smith, Brooks Smith, Bruno Garcia, Caitlyn Garcia, Caleb O'Neil, Calia Smith, Calista O'Neil, Callie Ionescu, Callie O'Neil, Calliope Ionescu, Camryn O'Neil, Charles Ionescu, Charles O'Neil, Charlie Ionescu, Christian O'Neil, Christopher O'Neil, Colton Ionescu, Connor Ionescu, Connor O'Neil, Cooper Ionescu, Corinna Garcia, Dalia O'Neil, Dalia Smith, David Garcia, Davina O'Neil, Daxton O'Neil, Delilah Garcia, Devyn Garcia, Dominic Smith, Dylan O'Neil, Easton Garcia, Eithne Ionescu, Eliana Ionescu, Eliana Smith, Elijah Garcia, Elina Smith, Elira Smith, Elle O'Neil, Eloise O'Neil, Elsie O'Neil, Emilia O'Neil, Emily Garcia, Emmeline Garcia, Ethan O'Neil, Etta Smith, Eva Smith, Evan O'Neil, Evelyn O'Neil, Eviana Smith, Felicity O'Neil, Felicity Smith, Gianna Garcia, Grace Ionescu, Grayson Garcia, Greer Garcia, Hannah Ionescu, Harley Garcia, Harmony Ionescu, Henry Smith, Holden O'Neil, Hudson Garcia, Hudson O'Neil, Hudson Smith, Imani Ionescu, Indigo Garcia, Isaac Garcia, Isla Garcia, Isla O'Neil, Jackson O'Neil, Jada Smith, Jaylani Smith, Jenna Ionescu, Jenna O'Neil, Jessamy Garcia, Jessamy Smith, Jonathan Ionescu, Jordan Ionescu, Jose O'Neil, Joshua O'Neil, Julian Ionescu, Juliet Smith, Kai O'Neil, Kailani Garcia, Kaliyah Ionescu, Kamryn O'Neil, Kassidy Smith, Katherine Garcia, Kayleigh O'Neil, Kelsey Smith, Kendra O'Neil, Kendra Smith, Kenna Ionescu, Kennedy O'Neil, Keren O'Neil, Keren Smith, Kinsley Ionescu, Kyla Ionescu, Kyla O'Neil, Kyrah Garcia, Lachlan Ionescu, Laila O'Neil, Landry Garcia, Lavinia Garcia, Layla O'Neil, Layla Smith, Layna Smith, Leani Smith, Lennon Garcia, Leonardo Garcia, Leonardo O'Neil, Leonardo Smith, Leoni Ionescu, Liam O'Neil, Lian Ionescu, Lillian Smith, Lily Smith, Linnea Ionescu, Liora Ionescu, Livia Ionescu, Liza Smith, Lizbeth Ionescu, Lorelei Ionescu, Lorelei O'Neil, Lux Ionescu, Lydia Garcia, Lynx O'Neil, Lynx Smith, Mackayla Ionescu, Mackenzie Ionescu, Madelyn Garcia, Madelyn Smith, Maelyn Garcia, Maeve Garcia, Mallory Garcia, Mariah Garcia, Marigold Garcia, Marigold Smith, Matthew O'Neil, Maverick Smith, Maxton Ionescu, Maylin Ionescu, Meadow O'Neil, Meadow Smith, Melanie Smith, Melina O'Neil, Melina Smith, Mia Smith, Mila O'Neil, Millie Ionescu, Millie Smith, Nathan O'Neil, Nia Smith, Nikolas Smith, Noa Ionescu, Noemi Garcia, Noemi Ionescu, Nyah O'Neil, Oaklee Smith, Octavia Smith, Odalys Smith, Olivia Garcia, Paisley Ionescu, Penelope Garcia, Perla Ionescu, Perla Smith, Quincy Garcia, Quinn Smith, Raegan Ionescu, Raelynn Garcia, Raelynn Smith, Raina Ionescu, Reagan Ionescu, Reagan Smith, Renata Smith, Rhett Smith, Rhiannon Garcia, Ryan Garcia, Sable O'Neil, Sadie Garcia, Sadira O'Neil, Saffron Smith, Saige Garcia, Salvador Ionescu, Salvador Smith, Samantha Garcia, Samuel Smith, Santiago Ionescu, Santiago O'Neil, Selah Smith, Serenity O'Neil, Skya Smith, Sloane O'Neil, Sloane Smith, Solara Ionescu, Solara O'Neil, Sophia O'Neil, Soraya O'Neil, Sorrel Garcia, Sorrel Smith, Summer Garcia, Summer Smith, Suri Smith, Tahlia O'Neil, Talia Garcia, Tatum Smith, Taylor Garcia, Taylor Ionescu, Tessa Garcia, Tessa O'Neil, Tessa Smith, Tilly Ionescu, Tinsley Garcia, Tinsley O'Neil, Trenton Ionescu, Vale Smith, Victoria O'Neil, Violet Ionescu, Vivienne Smith, Wyatt Smith, Wynter Smith, Xavier Ionescu, Zada Ionescu, Zada O'Neil, Zaiden Ionescu, Zalia Ionescu, Zana O'Neil, Zane Ionescu, Zanna Smith, Zaria Ionescu, Zuna Smith, Zuri Ionescu
- **Task 1:** Final question: can we believe that the defendant knew the victim? → about **Jayce Garcia** → gold **no**

## huge · `stress-huge-019` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Emily Ionescu says that Mariah O'Neil is an impostor | Emily Ionescu | attacks Mariah O'Neil |
| 2 | Witness Charlotte Smith says that Sorrel O'Neil is an impostor | Charlotte Smith | attacks Sorrel O'Neil |
| 3 | Witness Maelyn Garcia says that Noa Smith is an impostor | Maelyn Garcia | attacks Noa Smith |
| 4 | Witness Shiloh Garcia says that Cassie Ionescu is an impostor | Shiloh Garcia | attacks Cassie Ionescu |
| 5 | Witness Kamara Ionescu says that Maelyn Smith is an impostor | Kamara Ionescu | attacks Maelyn Smith |
| 6 | Witness Raegan Garcia says that Maverick Smith is an impostor | Raegan Garcia | attacks Maverick Smith |
| 7 | Witness Zadie Ionescu says that Juliet Garcia is an impostor | Zadie Ionescu | attacks Juliet Garcia |
| 8 | Witness Aracely Smith says that Charlee Ionescu is an impostor | Aracely Smith | attacks Charlee Ionescu |
| 9 | Witness Zaria Garcia says that Wren Smith is an impostor | Zaria Garcia | attacks Wren Smith |
| 10 | Witness David Ionescu says that Kyra O'Neil is an impostor | David Ionescu | attacks Kyra O'Neil |
| 11 | Witness Amari Ionescu says that Linnea Garcia is an impostor | Amari Ionescu | attacks Linnea Garcia |
| 12 | Witness Imani Ionescu says that Jayden Ionescu is an impostor | Imani Ionescu | attacks Jayden Ionescu |
| 13 | Witness Everett Ionescu says that Rhiannon O'Neil is an impostor | Everett Ionescu | attacks Rhiannon O'Neil |
| 14 | Witness Arwen O'Neil says that Oakley Ionescu is an impostor | Arwen O'Neil | attacks Oakley Ionescu |
| 15 | Witness Arabella Ionescu says that Aveline O'Neil is an impostor | Arabella Ionescu | attacks Aveline O'Neil |
| 16 | Witness Eithne Ionescu says that Aniyah Garcia is an impostor | Eithne Ionescu | attacks Aniyah Garcia |
| 17 | Witness Lydia O'Neil says that Sarah O'Neil is an impostor | Lydia O'Neil | attacks Sarah O'Neil |
| 18 | Witness Elaine Ionescu says that Brooklyn Smith is an impostor | Elaine Ionescu | attacks Brooklyn Smith |
| 19 | Witness Dalia Smith says that Oaklee Ionescu is an impostor | Dalia Smith | attacks Oaklee Ionescu |
| 20 | Witness Lachlan Garcia says that Melanie O'Neil is an impostor | Lachlan Garcia | attacks Melanie O'Neil |
| 21 | Witness Tatum Ionescu says that Alessia Ionescu is an impostor | Tatum Ionescu | attacks Alessia Ionescu |
| 22 | Witness Perla O'Neil says that Harrison Ionescu is an impostor | Perla O'Neil | attacks Harrison Ionescu |
| 23 | Witness Lydia Garcia says that Jolene Garcia is an impostor | Lydia Garcia | attacks Jolene Garcia |
| 24 | Witness Aviana Garcia says that Madison Ionescu is an impostor | Aviana Garcia | attacks Madison Ionescu |
| 25 | Witness Karina O'Neil says that Livia Garcia is an impostor | Karina O'Neil | attacks Livia Garcia |
| 26 | Witness Asher Smith says that Elsie O'Neil is an impostor | Asher Smith | attacks Elsie O'Neil |
| 27 | Witness Mackayla Garcia says that Indigo Smith is an impostor | Mackayla Garcia | attacks Indigo Smith |
| 28 | Witness Janiyah Smith says that Aris Ionescu is an impostor | Janiyah Smith | attacks Aris Ionescu |
| 29 | Witness Aris Ionescu says that Elara Smith is an impostor | Aris Ionescu | attacks Elara Smith |
| 30 | Witness Lucy O'Neil says that Abigail Ionescu is an impostor | Lucy O'Neil | attacks Abigail Ionescu |
| 31 | Witness Ryan Ionescu says that Yara Smith is an impostor | Ryan Ionescu | attacks Yara Smith |
| 32 | Witness Azaria O'Neil says that Mason Smith is an impostor | Azaria O'Neil | attacks Mason Smith |
| 33 | Witness Melina Smith says that Mira Ionescu is an impostor | Melina Smith | attacks Mira Ionescu |
| 34 | Witness Sienna Garcia says that Tinsley Garcia is an impostor | Sienna Garcia | attacks Tinsley Garcia |
| 35 | Witness Selah O'Neil says that Claire Garcia is an impostor | Selah O'Neil | attacks Claire Garcia |
| 36 | Witness Chloe Ionescu says that Dylan Garcia is an impostor | Chloe Ionescu | attacks Dylan Garcia |
| 37 | Witness Olivia Garcia says that Elina Smith is an impostor | Olivia Garcia | attacks Elina Smith |
| 38 | Witness Adam O'Neil says that Sorrel Garcia is an impostor | Adam O'Neil | attacks Sorrel Garcia |
| 39 | Witness Felicity Ionescu says that Madelyn O'Neil is an impostor | Felicity Ionescu | attacks Madelyn O'Neil |
| 40 | Witness Kendra O'Neil says that Leo Smith is an impostor | Kendra O'Neil | attacks Leo Smith |
| 41 | Witness Zaiden Ionescu says that Melina Smith is an impostor | Zaiden Ionescu | attacks Melina Smith |
| 42 | Witness Micah Garcia says that Aracely Smith is an impostor | Micah Garcia | attacks Aracely Smith |
| 43 | Witness Jessamy Ionescu says that Camila Smith is an impostor | Jessamy Ionescu | attacks Camila Smith |
| 44 | Witness Jovie Garcia says that Owen Ionescu is an impostor | Jovie Garcia | attacks Owen Ionescu |
| 45 | Witness Nina Ionescu says that Alaina O'Neil is an impostor | Nina Ionescu | attacks Alaina O'Neil |
| 46 | Witness Kailani O'Neil says that Kaylin O'Neil is an impostor | Kailani O'Neil | attacks Kaylin O'Neil |
| 47 | Witness Devyn Ionescu says that Isla Garcia is an impostor | Devyn Ionescu | attacks Isla Garcia |
| 48 | Witness Charlee O'Neil says that Aracely Garcia is an impostor | Charlee O'Neil | attacks Aracely Garcia |
| 49 | Witness Nyah Garcia says that Collins Smith is an impostor | Nyah Garcia | attacks Collins Smith |
| 50 | Witness Noah Garcia says that Maelynn Ionescu is an impostor | Noah Garcia | attacks Maelynn Ionescu |
| 51 | Witness Kaylani Smith says that Maxine Garcia is an impostor | Kaylani Smith | attacks Maxine Garcia |
| 52 | Witness Noah Smith says that Malia O'Neil is an impostor | Noah Smith | attacks Malia O'Neil |
| 53 | Witness Adley Smith says that Sable Smith is an impostor | Adley Smith | attacks Sable Smith |
| 54 | Witness Nathan O'Neil says that Emory O'Neil is an impostor | Nathan O'Neil | attacks Emory O'Neil |
| 55 | Witness Calliope Garcia says that Devyn Ionescu is an impostor | Calliope Garcia | attacks Devyn Ionescu |
| 56 | Witness Ramiro O'Neil says that Saige Smith is an impostor | Ramiro O'Neil | attacks Saige Smith |
| 57 | Witness Thomas Smith says that Penelope Ionescu is an impostor | Thomas Smith | attacks Penelope Ionescu |
| 58 | Witness Melanie O'Neil says that Shiloh O'Neil is an impostor | Melanie O'Neil | attacks Shiloh O'Neil |
| 59 | Witness Joshua Smith says that Allison Ionescu is an impostor | Joshua Smith | attacks Allison Ionescu |
| 60 | Witness Lavinia Garcia says that Layla Garcia is an impostor | Lavinia Garcia | attacks Layla Garcia |
| 61 | Witness Ayla Ionescu says that Olivia Garcia is an impostor | Ayla Ionescu | attacks Olivia Garcia |
| 62 | Witness Ember O'Neil says that Nikolas Smith is an impostor | Ember O'Neil | attacks Nikolas Smith |
| 63 | Witness Devyn Smith says that Daniel O'Neil is an impostor | Devyn Smith | attacks Daniel O'Neil |
| 64 | Witness Alaina Garcia says that Aaron Smith is an impostor | Alaina Garcia | attacks Aaron Smith |
| 65 | Witness Quinn Smith says that Jenevieve Ionescu is an impostor | Quinn Smith | attacks Jenevieve Ionescu |
| 66 | Witness Levi Ionescu says that Bruno Garcia is an impostor | Levi Ionescu | attacks Bruno Garcia |
| 67 | Witness Theo Smith says that Sariah O'Neil is an impostor | Theo Smith | attacks Sariah O'Neil |
| 68 | Witness Maverick Smith says that Kaylani Smith is an impostor | Maverick Smith | attacks Kaylani Smith |
| 69 | Witness Liam Garcia says that Jaxson Garcia is an impostor | Liam Garcia | attacks Jaxson Garcia |
| 70 | Witness Sariah O'Neil says that Kyson Smith is an impostor | Sariah O'Neil | attacks Kyson Smith |
| 71 | Witness Skya Smith says that Trenton Ionescu is an impostor | Skya Smith | attacks Trenton Ionescu |
| 72 | Witness Austin Ionescu says that Serenity Garcia is an impostor | Austin Ionescu | attacks Serenity Garcia |
| 73 | Witness Kaylin O'Neil says that Quincy Ionescu is an impostor | Kaylin O'Neil | attacks Quincy Ionescu |
| 74 | Witness Kenna Ionescu says that Davina O'Neil is an impostor | Kenna Ionescu | attacks Davina O'Neil |
| 75 | Witness Bella Ionescu says that Arabella Ionescu is an impostor | Bella Ionescu | attacks Arabella Ionescu |
| 76 | Witness Liana Garcia says that Alana Smith is an impostor | Liana Garcia | attacks Alana Smith |
| 77 | Witness Liza Smith says that Azaria O'Neil is an impostor | Liza Smith | attacks Azaria O'Neil |
| 78 | Witness Aviana Ionescu says that Sadie Smith is an impostor | Aviana Ionescu | attacks Sadie Smith |
| 79 | Witness Bria O'Neil says that Saige O'Neil is an impostor | Bria O'Neil | attacks Saige O'Neil |
| 80 | Witness Stormy Garcia says that Kamryn Smith is an impostor | Stormy Garcia | attacks Kamryn Smith |
| 81 | Witness Elsie Garcia says that Zalia Garcia is an impostor | Elsie Garcia | attacks Zalia Garcia |
| 82 | Witness Aniyah Ionescu says that Zadie Ionescu is an impostor | Aniyah Ionescu | attacks Zadie Ionescu |
| 83 | Witness Luke Smith says that Camryn Garcia is an impostor | Luke Smith | attacks Camryn Garcia |
| 84 | Witness Jolene Garcia says that Annabelle O'Neil is an impostor | Jolene Garcia | attacks Annabelle O'Neil |
| 85 | Witness Nora Ionescu says that Raegan Garcia is an impostor | Nora Ionescu | attacks Raegan Garcia |
| 86 | Witness Delilah Smith says that Elsie Garcia is an impostor | Delilah Smith | attacks Elsie Garcia |
| 87 | Witness Salvador Ionescu says that Lydia Garcia is an impostor | Salvador Ionescu | attacks Lydia Garcia |
| 88 | Witness Laila Smith says that Lillian Ionescu is an impostor | Laila Smith | attacks Lillian Ionescu |
| 89 | Witness Ezra Garcia says that Ramiro O'Neil is an impostor | Ezra Garcia | attacks Ramiro O'Neil |
| 90 | Witness Kaiya Smith says that Anwen Smith is an impostor | Kaiya Smith | attacks Anwen Smith |
| 91 | Witness Aubree Garcia says that Kenna Ionescu is an impostor | Aubree Garcia | attacks Kenna Ionescu |
| 92 | Witness Eloise Ionescu says that Winslow Garcia is an impostor | Eloise Ionescu | attacks Winslow Garcia |
| 93 | Witness Melina Garcia says that the gift was returned | Melina Garcia | no attack |
| 94 | Witness Summer O'Neil says that Josiah Smith is an impostor | Summer O'Neil | attacks Josiah Smith |
| 95 | Witness Kelsey Garcia says that Alayna Garcia is an impostor | Kelsey Garcia | attacks Alayna Garcia |
| 96 | Witness Autumn Ionescu says that Kamara O'Neil is an impostor | Autumn Ionescu | attacks Kamara O'Neil |
| 97 | Witness Karina Smith says that Liam Garcia is an impostor | Karina Smith | attacks Liam Garcia |
| 98 | Witness Teagan Garcia says that Isabella Smith is an impostor | Teagan Garcia | attacks Isabella Smith |
| 99 | Witness Caitlyn Garcia says that Taylor O'Neil is an impostor | Caitlyn Garcia | attacks Taylor O'Neil |
| 100 | Witness Skye Garcia says that Asher Smith is an impostor | Skye Garcia | attacks Asher Smith |
| 101 | Witness Etta Garcia says that Daniel Ionescu is an impostor | Etta Garcia | attacks Daniel Ionescu |
| 102 | Witness Elara Ionescu says that Andrew Garcia is an impostor | Elara Ionescu | attacks Andrew Garcia |
| 103 | Witness Kallie Ionescu says that Ramiro Garcia is an impostor | Kallie Ionescu | attacks Ramiro Garcia |
| 104 | Witness Owen Garcia says that Austin O'Neil is an impostor | Owen Garcia | attacks Austin O'Neil |
| 105 | Witness Alana Smith says that Mackayla Garcia is an impostor | Alana Smith | attacks Mackayla Garcia |
| 106 | Witness Dylan O'Neil says that Gracie O'Neil is an impostor | Dylan O'Neil | attacks Gracie O'Neil |
| 107 | Witness Daniel Ionescu says that Emily Garcia is an impostor | Daniel Ionescu | attacks Emily Garcia |
| 108 | Witness Raya O'Neil says that Arabelle O'Neil is an impostor | Raya O'Neil | attacks Arabelle O'Neil |
| 109 | Witness Charlee Ionescu says that Clover Smith is an impostor | Charlee Ionescu | attacks Clover Smith |
| 110 | Witness Mary O'Neil says that Kailani O'Neil is an impostor | Mary O'Neil | attacks Kailani O'Neil |
| 111 | Witness Julian Garcia says that Freya Garcia is an impostor | Julian Garcia | attacks Freya Garcia |
| 112 | Witness Emmeline Smith says that Sadie Garcia is an impostor | Emmeline Smith | attacks Sadie Garcia |
| 113 | Witness Ellie Ionescu says that Lincoln Garcia is an impostor | Ellie Ionescu | attacks Lincoln Garcia |
| 114 | Witness Davina Smith says that Elijah Garcia is an impostor | Davina Smith | attacks Elijah Garcia |
| 115 | Witness Lucy Ionescu says that Salvador Garcia is an impostor | Lucy Ionescu | attacks Salvador Garcia |
| 116 | Witness Imani Smith says that Bruno Smith is an impostor | Imani Smith | attacks Bruno Smith |
| 117 | Witness Aveline Garcia says that Freya Ionescu is an impostor | Aveline Garcia | attacks Freya Ionescu |
| 118 | Witness Elara Smith says that Owen Garcia is an impostor | Elara Smith | attacks Owen Garcia |
| 119 | Witness Romilly Garcia says that Zuna Smith is an impostor | Romilly Garcia | attacks Zuna Smith |
| 120 | Witness Josiah O'Neil says that Zalia Smith is an impostor | Josiah O'Neil | attacks Zalia Smith |
| 121 | Witness Daisy Garcia says that Serenity O'Neil is an impostor | Daisy Garcia | attacks Serenity O'Neil |
| 122 | Witness Andrew Garcia says that Lennox Smith is an impostor | Andrew Garcia | attacks Lennox Smith |
| 123 | Witness Madison Ionescu says that Anna Ionescu is an impostor | Madison Ionescu | attacks Anna Ionescu |
| 124 | Witness Caitlyn Smith says that Colette Smith is an impostor | Caitlyn Smith | attacks Colette Smith |
| 125 | Witness Parker O'Neil says that Devyn O'Neil is an impostor | Parker O'Neil | attacks Devyn O'Neil |
| 126 | Witness Layna O'Neil says that Jaylani O'Neil is an impostor | Layna O'Neil | attacks Jaylani O'Neil |
| 127 | Witness Jayce Ionescu says that Briar O'Neil is an impostor | Jayce Ionescu | attacks Briar O'Neil |
| 128 | Witness Landry O'Neil says that Etta Garcia is an impostor | Landry O'Neil | attacks Etta Garcia |
| 129 | Witness Elira Ionescu says that Jordan Smith is an impostor | Elira Ionescu | attacks Jordan Smith |
| 130 | Witness Sable Smith says that Rosalie Garcia is an impostor | Sable Smith | attacks Rosalie Garcia |
| 131 | Witness Sable Garcia says that Eviana Ionescu is an impostor | Sable Garcia | attacks Eviana Ionescu |
| 132 | Witness Tinsley Ionescu says that Kaiya Smith is an impostor | Tinsley Ionescu | attacks Kaiya Smith |
| 133 | Witness Lachlan Ionescu says that Wyatt Smith is an impostor | Lachlan Ionescu | attacks Wyatt Smith |
| 134 | Witness Zane Garcia says that Liza Garcia is an impostor | Zane Garcia | attacks Liza Garcia |
| 135 | Witness Lily Smith says that Everett Garcia is an impostor | Lily Smith | attacks Everett Garcia |
| 136 | Witness Victoria Smith says that Dalia Smith is an impostor | Victoria Smith | attacks Dalia Smith |
| 137 | Witness Laila Ionescu says that Nina O'Neil is an impostor | Laila Ionescu | attacks Nina O'Neil |
| 138 | Witness Sadie Smith says that Kailani Ionescu is an impostor | Sadie Smith | attacks Kailani Ionescu |
| 139 | Witness Brinley Garcia says that Hattie Ionescu is an impostor | Brinley Garcia | attacks Hattie Ionescu |
| 140 | Witness Roman Garcia says that Layne Ionescu is an impostor | Roman Garcia | attacks Layne Ionescu |
| 141 | Witness Wren Garcia says that Noah Smith is an impostor | Wren Garcia | attacks Noah Smith |
| 142 | Witness Max Garcia says that Addison Smith is an impostor | Max Garcia | attacks Addison Smith |
| 143 | Witness Trenton Ionescu says that Tanner Smith is an impostor | Trenton Ionescu | attacks Tanner Smith |
| 144 | Witness Livia Garcia says that Samuel O'Neil is an impostor | Livia Garcia | attacks Samuel O'Neil |
| 145 | Witness Briar O'Neil says that Lennox O'Neil is an impostor | Briar O'Neil | attacks Lennox O'Neil |
| 146 | Witness Jenna Smith says that Sadira O'Neil is an impostor | Jenna Smith | attacks Sadira O'Neil |
| 147 | Witness Linnea Garcia says that Skye Garcia is an impostor | Linnea Garcia | attacks Skye Garcia |
| 148 | Witness Holly Ionescu says that Riley O'Neil is an impostor | Holly Ionescu | attacks Riley O'Neil |
| 149 | Witness Mira Garcia says that Kaydence Ionescu is an impostor | Mira Garcia | attacks Kaydence Ionescu |
| 150 | Witness Lennox Smith says that Jovie O'Neil is an impostor | Lennox Smith | attacks Jovie O'Neil |
| 151 | Witness Zana Ionescu says that Ryan Ionescu is an impostor | Zana Ionescu | attacks Ryan Ionescu |
| 152 | Witness Ava O'Neil says that Odalys Ionescu is an impostor | Ava O'Neil | attacks Odalys Ionescu |
| 153 | Witness Yara Ionescu says that Miles Garcia is an impostor | Yara Ionescu | attacks Miles Garcia |
| 154 | Witness Tahlia Smith says that the vaccine was stored correctly | Tahlia Smith | no attack |
| 155 | Witness Mila Smith says that Karina O'Neil is an impostor | Mila Smith | attacks Karina O'Neil |
| 156 | Witness Serenity O'Neil says that Nina Ionescu is an impostor | Serenity O'Neil | attacks Nina Ionescu |
| 157 | Witness Genesis Ionescu says that Kyla Garcia is an impostor | Genesis Ionescu | attacks Kyla Garcia |
| 158 | Witness Freya Garcia says that Cassius O'Neil is an impostor | Freya Garcia | attacks Cassius O'Neil |
| 159 | Witness Zaria Smith says that Tahlia Ionescu is an impostor | Zaria Smith | attacks Tahlia Ionescu |
| 160 | Witness Annabelle O'Neil says that Vale Ionescu is an impostor | Annabelle O'Neil | attacks Vale Ionescu |
| 161 | Witness Jonathan O'Neil says that Carson Garcia is an impostor | Jonathan O'Neil | attacks Carson Garcia |
| 162 | Witness Hannah O'Neil says that Juniper Garcia is an impostor | Hannah O'Neil | attacks Juniper Garcia |
| 163 | Witness Aubrey Garcia says that Calliope Garcia is an impostor | Aubrey Garcia | attacks Calliope Garcia |
| 164 | Witness Daniel O'Neil says that Juliet Ionescu is an impostor | Daniel O'Neil | attacks Juliet Ionescu |
| 165 | Witness Melanie Smith says that Jonathan O'Neil is an impostor | Melanie Smith | attacks Jonathan O'Neil |
| 166 | Witness Samuel O'Neil says that Daisy Smith is an impostor | Samuel O'Neil | attacks Daisy Smith |
| 167 | Witness Renata O'Neil says that Reyna Smith is an impostor | Renata O'Neil | attacks Reyna Smith |
| 168 | Witness Allison Ionescu says that Stormy Garcia is an impostor | Allison Ionescu | attacks Stormy Garcia |
| 169 | Witness Isabella Smith says that Ember O'Neil is an impostor | Isabella Smith | attacks Ember O'Neil |
| 170 | Witness Dylan Garcia says that Charlee O'Neil is an impostor | Dylan Garcia | attacks Charlee O'Neil |
| 171 | Witness Josiah Smith says that Ace O'Neil is an impostor | Josiah Smith | attacks Ace O'Neil |
| 172 | Witness Maylin Garcia says that Hunter Ionescu is an impostor | Maylin Garcia | attacks Hunter Ionescu |
| 173 | Witness Shiloh Smith says that Jovan O'Neil is an impostor | Shiloh Smith | attacks Jovan O'Neil |
| 174 | Witness Winslow Garcia says that Hannah Garcia is an impostor | Winslow Garcia | attacks Hannah Garcia |
| 175 | Witness Jace O'Neil says that Joshua Smith is an impostor | Jace O'Neil | attacks Joshua Smith |
| 176 | Witness Zalia Smith says that Elara Ionescu is an impostor | Zalia Smith | attacks Elara Ionescu |
| 177 | Witness Ashlynn Garcia says that Charlie Garcia is an impostor | Ashlynn Garcia | attacks Charlie Garcia |
| 178 | Witness Emory O'Neil says that Perla O'Neil is an impostor | Emory O'Neil | attacks Perla O'Neil |
| 179 | Witness Ramiro Garcia says that Josephine Garcia is an impostor | Ramiro Garcia | attacks Josephine Garcia |
| 180 | Witness Christopher Smith says that Lennox Garcia is an impostor | Christopher Smith | attacks Lennox Garcia |
| 181 | Witness Linnea O'Neil says that Anwen O'Neil is an impostor | Linnea O'Neil | attacks Anwen O'Neil |
| 182 | Witness Owen Ionescu says that Ellie Ionescu is an impostor | Owen Ionescu | attacks Ellie Ionescu |
| 183 | Witness Arlo Garcia says that Julian Garcia is an impostor | Arlo Garcia | attacks Julian Garcia |
| 184 | Witness Alessia Smith says that Lydia Ionescu is an impostor | Alessia Smith | attacks Lydia Ionescu |
| 185 | Witness Yara Smith says that Lucas O'Neil is an impostor | Yara Smith | attacks Lucas O'Neil |
| 186 | Witness Lynx Ionescu says that Liza Smith is an impostor | Lynx Ionescu | attacks Liza Smith |
| 187 | Witness Alayna O'Neil says that the defendant destroyed evidence | Alayna O'Neil | no attack |
| 188 | Witness Brantley Ionescu says that Andrew Ionescu is an impostor | Brantley Ionescu | attacks Andrew Ionescu |
| 189 | Witness Landry Smith says that Oakley Smith is an impostor | Landry Smith | attacks Oakley Smith |
| 190 | Witness Harper Garcia says that Jackson Ionescu is an impostor | Harper Garcia | attacks Jackson Ionescu |
| 191 | Witness Raelynn Ionescu says that Tessa O'Neil is an impostor | Raelynn Ionescu | attacks Tessa O'Neil |
| 192 | Witness Maxine O'Neil says that Zane Garcia is an impostor | Maxine O'Neil | attacks Zane Garcia |
| 193 | Witness Lincoln Garcia says that Janiyah Smith is an impostor | Lincoln Garcia | attacks Janiyah Smith |
| 194 | Witness Quincy Smith says that Maxton O'Neil is an impostor | Quincy Smith | attacks Maxton O'Neil |
| 195 | Witness Camila Garcia says that Maxine O'Neil is an impostor | Camila Garcia | attacks Maxine O'Neil |
| 196 | Witness Austin Smith says that Alaina Garcia is an impostor | Austin Smith | attacks Alaina Garcia |
| 197 | Witness Jaxon O'Neil says that Anwen Ionescu is an impostor | Jaxon O'Neil | attacks Anwen Ionescu |
| 198 | Witness Nolan Smith says that Kamryn O'Neil is an impostor | Nolan Smith | attacks Kamryn O'Neil |
| 199 | Witness Austin O'Neil says that Makai Smith is an impostor | Austin O'Neil | attacks Makai Smith |
| 200 | Witness Lavinia O'Neil says that Saphira Smith is an impostor | Lavinia O'Neil | attacks Saphira Smith |
| 201 | Witness Cassius Smith says that Ryan Garcia is an impostor | Cassius Smith | attacks Ryan Garcia |
| 202 | Witness Miles Garcia says that Mila Smith is an impostor | Miles Garcia | attacks Mila Smith |
| 203 | Witness Salvador Garcia says that John Smith is an impostor | Salvador Garcia | attacks John Smith |
| 204 | Witness Aaron Smith says that Lydia O'Neil is an impostor | Aaron Smith | attacks Lydia O'Neil |
| 205 | Witness Noah O'Neil says that Kendra O'Neil is an impostor | Noah O'Neil | attacks Kendra O'Neil |
| 206 | Witness Mira Ionescu says that Corinna Smith is an impostor | Mira Ionescu | attacks Corinna Smith |
| 207 | Witness Jovie O'Neil says that Nora Garcia is an impostor | Jovie O'Neil | attacks Nora Garcia |
| 208 | Witness Vale Ionescu says that Colette O'Neil is an impostor | Vale Ionescu | attacks Colette O'Neil |
| 209 | Witness Emmeline Garcia says that Octavia Smith is an impostor | Emmeline Garcia | attacks Octavia Smith |
| 210 | Witness Kyson Smith says that Ian Ionescu is an impostor | Kyson Smith | attacks Ian Ionescu |
| 211 | Witness Josephine Garcia says that Micah Ionescu is an impostor | Josephine Garcia | attacks Micah Ionescu |
| 212 | Witness Ivan O'Neil says that Kayleigh O'Neil is an impostor | Ivan O'Neil | attacks Kayleigh O'Neil |
| 213 | Witness Carson Garcia says that Kenna Garcia is an impostor | Carson Garcia | attacks Kenna Garcia |
| 214 | Witness Sadie Garcia says that Alessia Smith is an impostor | Sadie Garcia | attacks Alessia Smith |
| 215 | Witness Hunter Ionescu says that Lavinia O'Neil is an impostor | Hunter Ionescu | attacks Lavinia O'Neil |
| 216 | Witness Jaylani O'Neil says that Adam Ionescu is an impostor | Jaylani O'Neil | attacks Adam Ionescu |
| 217 | Witness Callie Garcia says that the patient has a fever | Callie Garcia | no attack |
| 218 | Witness Oakley Ionescu says that Nathan Smith is an impostor | Oakley Ionescu | attacks Nathan Smith |
| 219 | Witness Zinnia Ionescu says that Jada Smith is an impostor | Zinnia Ionescu | attacks Jada Smith |
| 220 | Witness Callie Smith says that Luke Smith is an impostor | Callie Smith | attacks Luke Smith |
| 221 | Witness Eviana Ionescu says that Kai O'Neil is an impostor | Eviana Ionescu | attacks Kai O'Neil |
| 222 | Witness Rhiannon O'Neil says that Shiloh Garcia is an impostor | Rhiannon O'Neil | attacks Shiloh Garcia |
| 223 | Witness Aracely Garcia says that Ayleen O'Neil is an impostor | Aracely Garcia | attacks Ayleen O'Neil |
| 224 | Witness Monroe Smith says that Fiera Ionescu is an impostor | Monroe Smith | attacks Fiera Ionescu |
| 225 | Witness Jayden Ionescu says that Lucy O'Neil is an impostor | Jayden Ionescu | attacks Lucy O'Neil |
| 226 | Witness Malia O'Neil says that Sienna Garcia is an impostor | Malia O'Neil | attacks Sienna Garcia |
| 227 | Witness Anwen Smith says that Raelynn Ionescu is an impostor | Anwen Smith | attacks Raelynn Ionescu |
| 228 | Witness Amira O'Neil says that the bridge is closed | Amira O'Neil | no attack |
| 229 | Witness Juliet Ionescu says that Wren Garcia is an impostor | Juliet Ionescu | attacks Wren Garcia |
| 230 | Witness Skylar Ionescu says that Mabel Ionescu is an impostor | Skylar Ionescu | attacks Mabel Ionescu |
| 231 | Witness Genesis Smith says that Tatum O'Neil is an impostor | Genesis Smith | attacks Tatum O'Neil |
| 232 | Witness Ophelia O'Neil says that Starla Garcia is an impostor | Ophelia O'Neil | attacks Starla Garcia |
| 233 | Witness Vale O'Neil says that Inez O'Neil is an impostor | Vale O'Neil | attacks Inez O'Neil |
| 234 | Witness Janiyah Garcia says that Arwen O'Neil is an impostor | Janiyah Garcia | attacks Arwen O'Neil |
| 235 | Witness Joseph Ionescu says that Ashlynn Garcia is an impostor | Joseph Ionescu | attacks Ashlynn Garcia |
| 236 | Witness Addison Smith says that Mackayla Smith is an impostor | Addison Smith | attacks Mackayla Smith |
| 237 | Witness Layla Garcia says that Brielle Garcia is an impostor | Layla Garcia | attacks Brielle Garcia |
| 238 | Witness Mary Garcia says that Teagan Garcia is an impostor | Mary Garcia | attacks Teagan Garcia |
| 239 | Witness Kinsley Ionescu says that Olivia O'Neil is an impostor | Kinsley Ionescu | attacks Olivia O'Neil |
| 240 | Witness Mia Ionescu says that Wyatt Ionescu is an impostor | Mia Ionescu | attacks Wyatt Ionescu |
| 241 | Witness Mabel Ionescu says that Willow Smith is an impostor | Mabel Ionescu | attacks Willow Smith |
| 242 | Witness Marlee Smith says that Grayson Ionescu is an impostor | Marlee Smith | attacks Grayson Ionescu |
| 243 | Witness Roman Smith says that Adley Smith is an impostor | Roman Smith | attacks Adley Smith |
| 244 | Witness Aniyah Smith says that Arabelle Smith is an impostor | Aniyah Smith | attacks Arabelle Smith |
| 245 | Witness Elina Smith says that Zada Ionescu is an impostor | Elina Smith | attacks Zada Ionescu |
| 246 | Witness Vivienne Ionescu says that Alayna Ionescu is an impostor | Vivienne Ionescu | attacks Alayna Ionescu |
| 247 | Witness Henry Smith says that Santiago Ionescu is an impostor | Henry Smith | attacks Santiago Ionescu |
| 248 | Witness Layne Ionescu says that Arlo Garcia is an impostor | Layne Ionescu | attacks Arlo Garcia |
| 249 | Witness Lennox Garcia says that Daisy Garcia is an impostor | Lennox Garcia | attacks Daisy Garcia |
| 250 | Witness Alessia Ionescu says that Lyla Garcia is an impostor | Alessia Ionescu | attacks Lyla Garcia |
| 251 | Witness Alexander O'Neil says that Emmeline Smith is an impostor | Alexander O'Neil | attacks Emmeline Smith |
| 252 | Witness Zaniyah Smith says that Imani Ionescu is an impostor | Zaniyah Smith | attacks Imani Ionescu |
| 253 | Witness Zane O'Neil says that Summer O'Neil is an impostor | Zane O'Neil | attacks Summer O'Neil |
| 254 | Witness John Smith says that Kallie Ionescu is an impostor | John Smith | attacks Kallie Ionescu |
| 255 | Witness Sloane Garcia says that Aveline Garcia is an impostor | Sloane Garcia | attacks Aveline Garcia |
| 256 | Witness Lennox O'Neil says that Mateo O'Neil is an impostor | Lennox O'Neil | attacks Mateo O'Neil |
| 257 | Witness Isla Garcia says that Linnea O'Neil is an impostor | Isla Garcia | attacks Linnea O'Neil |
| 258 | Witness Davina O'Neil says that Tatum Ionescu is an impostor | Davina O'Neil | attacks Tatum Ionescu |
| 259 | Witness Tessa O'Neil says that Briar Ionescu is an impostor | Tessa O'Neil | attacks Briar Ionescu |
| 260 | Witness Victoria O'Neil says that Ezra Ionescu is an impostor | Victoria O'Neil | attacks Ezra Ionescu |
| 261 | Witness Lynx Garcia says that Delilah O'Neil is an impostor | Lynx Garcia | attacks Delilah O'Neil |
| 262 | Witness Raegan O'Neil says that Camila Garcia is an impostor | Raegan O'Neil | attacks Camila Garcia |
| 263 | Witness Jolene Smith says that Jorja Garcia is an impostor | Jolene Smith | attacks Jorja Garcia |
| 264 | Witness Mariah Garcia says that Ezra Garcia is an impostor | Mariah Garcia | attacks Ezra Garcia |
| 265 | Witness Veda Garcia says that Tanner Garcia is an impostor | Veda Garcia | attacks Tanner Garcia |
| 266 | Witness Oaklee Ionescu says that Josiah O'Neil is an impostor | Oaklee Ionescu | attacks Josiah O'Neil |
| 267 | Witness Delilah O'Neil says that Mabel O'Neil is an impostor | Delilah O'Neil | attacks Mabel O'Neil |
| 268 | Witness Rhea Garcia says that Callie Smith is an impostor | Rhea Garcia | attacks Callie Smith |
| 269 | Witness Bruno Smith says that Ayleen Smith is an impostor | Bruno Smith | attacks Ayleen Smith |
| 270 | Witness Evelyn Smith says that Nyah Garcia is an impostor | Evelyn Smith | attacks Nyah Garcia |
| 271 | Witness Grace Smith says that Lily Smith is an impostor | Grace Smith | attacks Lily Smith |
| 272 | Witness Nathan Smith says that Ace Smith is an impostor | Nathan Smith | attacks Ace Smith |
| 273 | Witness Indigo Smith says that Everlee O'Neil is an impostor | Indigo Smith | attacks Everlee O'Neil |
| 274 | Witness Kaylee O'Neil says that Ivy Garcia is an impostor | Kaylee O'Neil | attacks Ivy Garcia |
| 275 | Witness Zada Garcia says that Connor Garcia is an impostor | Zada Garcia | attacks Connor Garcia |
| 276 | Witness Jayce Smith says that Bella Ionescu is an impostor | Jayce Smith | attacks Bella Ionescu |
| 277 | Witness Ayleen Smith says that Sloane Garcia is an impostor | Ayleen Smith | attacks Sloane Garcia |
| 278 | Witness Lucian Garcia says that Karina Smith is an impostor | Lucian Garcia | attacks Karina Smith |
| 279 | Witness Taylor Ionescu says that Eliana Smith is an impostor | Taylor Ionescu | attacks Eliana Smith |
| 280 | Witness Maren Garcia says that Emilia O'Neil is an impostor | Maren Garcia | attacks Emilia O'Neil |
| 281 | Witness Sariah Smith says that Lux Garcia is an impostor | Sariah Smith | attacks Lux Garcia |
| 282 | Witness Inez O'Neil says that Kaliyah Smith is an impostor | Inez O'Neil | attacks Kaliyah Smith |
| 283 | Witness Sariyah Smith says that Zaila Garcia is an impostor | Sariyah Smith | attacks Zaila Garcia |
| 284 | Witness Cassius O'Neil says that Solara Ionescu is an impostor | Cassius O'Neil | attacks Solara Ionescu |
| 285 | Witness Tahlia Ionescu says that Laila Smith is an impostor | Tahlia Ionescu | attacks Laila Smith |
| 286 | Witness Wren O'Neil says that Aidan Ionescu is an impostor | Wren O'Neil | attacks Aidan Ionescu |
| 287 | Witness Elsie O'Neil says that Zaniyah Smith is an impostor | Elsie O'Neil | attacks Zaniyah Smith |
| 288 | Witness Mateo O'Neil says that Imani Garcia is an impostor | Mateo O'Neil | attacks Imani Garcia |
| 289 | Witness Adam Ionescu says that Roman Garcia is an impostor | Adam Ionescu | attacks Roman Garcia |
| 290 | Witness Freya Ionescu says that Samuel Garcia is an impostor | Freya Ionescu | attacks Samuel Garcia |
| 291 | Witness Sadira Ionescu says that Lachlan Garcia is an impostor | Sadira Ionescu | attacks Lachlan Garcia |
| 292 | Witness Ezra Ionescu says that Emory Ionescu is an impostor | Ezra Ionescu | attacks Emory Ionescu |
| 293 | Witness Ayla Smith says that Devyn Smith is an impostor | Ayla Smith | attacks Devyn Smith |
| 294 | Witness Brielle Garcia says that Rayna Garcia is an impostor | Brielle Garcia | attacks Rayna Garcia |
| 295 | Witness Eviana O'Neil says that Tiana Ionescu is an impostor | Eviana O'Neil | attacks Tiana Ionescu |
| 296 | Witness Mila Ionescu says that Mariah Garcia is an impostor | Mila Ionescu | attacks Mariah Garcia |
| 297 | Witness Fiera O'Neil says that Chloe Ionescu is an impostor | Fiera O'Neil | attacks Chloe Ionescu |
| 298 | Witness Zada O'Neil says that Zaiden Ionescu is an impostor | Zada O'Neil | attacks Zaiden Ionescu |
| 299 | Witness Ruby O'Neil says that Ayla Smith is an impostor | Ruby O'Neil | attacks Ayla Smith |
| 300 | Witness Lucy Smith says that Theo O'Neil is an impostor | Lucy Smith | attacks Theo O'Neil |
| 301 | Witness Liam Ionescu says that Xanthe O'Neil is an impostor | Liam Ionescu | attacks Xanthe O'Neil |
| 302 | Witness Aidan Ionescu says that Liana Garcia is an impostor | Aidan Ionescu | attacks Liana Garcia |
| 303 | Witness Oakley Smith says that Wren O'Neil is an impostor | Oakley Smith | attacks Wren O'Neil |
| 304 | Witness Addison Ionescu says that Jace O'Neil is an impostor | Addison Ionescu | attacks Jace O'Neil |
| 305 | Witness Everett Garcia says that Vale O'Neil is an impostor | Everett Garcia | attacks Vale O'Neil |
| 306 | Witness Sophia Smith says that Riley Garcia is an impostor | Sophia Smith | attacks Riley Garcia |
| 307 | Witness Abigail Ionescu says that Janiah O'Neil is an impostor | Abigail Ionescu | attacks Janiah O'Neil |
| 308 | Witness Colette Smith says that Shiloh Smith is an impostor | Colette Smith | attacks Shiloh Smith |
| 309 | Witness Briar Ionescu says that Jessamy Ionescu is an impostor | Briar Ionescu | attacks Jessamy Ionescu |
| 310 | Witness Penelope Ionescu says that Joseph Smith is an impostor | Penelope Ionescu | attacks Joseph Smith |
| 311 | Witness Anwen O'Neil says that Noah O'Neil is an impostor | Anwen O'Neil | attacks Noah O'Neil |
| 312 | Witness Jack Ionescu says that Christopher Smith is an impostor | Jack Ionescu | attacks Christopher Smith |
| 313 | Witness Callan Garcia says that Brinley Garcia is an impostor | Callan Garcia | attacks Brinley Garcia |
| 314 | Witness Janiah Ionescu says that Davina Smith is an impostor | Janiah Ionescu | attacks Davina Smith |
| 315 | Witness Tanner Garcia says that Ivan Garcia is an impostor | Tanner Garcia | attacks Ivan Garcia |
| 316 | Witness Emilia O'Neil says that Landry O'Neil is an impostor | Emilia O'Neil | attacks Landry O'Neil |
| 317 | Witness Alayna Ionescu says that Romilly Garcia is an impostor | Alayna Ionescu | attacks Romilly Garcia |
| 318 | Witness Gracie O'Neil says that Olivia Smith is an impostor | Gracie O'Neil | attacks Olivia Smith |
| 319 | Witness Elijah Garcia says that Salvador Ionescu is an impostor | Elijah Garcia | attacks Salvador Ionescu |
| 320 | Witness Jaxson Garcia says that Octavia Ionescu is an impostor | Jaxson Garcia | attacks Octavia Ionescu |
| 321 | Witness Rosalie Garcia says that Holly O'Neil is an impostor | Rosalie Garcia | attacks Holly O'Neil |
| 322 | Witness Andrew Ionescu says that Kaylin Ionescu is an impostor | Andrew Ionescu | attacks Kaylin Ionescu |
| 323 | Witness Ariana Garcia says that Lucy Ionescu is an impostor | Ariana Garcia | attacks Lucy Ionescu |
| 324 | Witness Zinnia O'Neil says that Lynx Ionescu is an impostor | Zinnia O'Neil | attacks Lynx Ionescu |
| 325 | Witness Lennon Garcia says that Liam Ionescu is an impostor | Lennon Garcia | attacks Liam Ionescu |
| 326 | Witness Arabelle O'Neil says that Mira Garcia is an impostor | Arabelle O'Neil | attacks Mira Garcia |
| 327 | Witness Hannah Smith says that the conversation was overheard | Hannah Smith | no attack |
| 328 | Witness Zada Ionescu says that Maylin O'Neil is an impostor | Zada Ionescu | attacks Maylin O'Neil |
| 329 | Witness Kamara O'Neil says that Kelsey Garcia is an impostor | Kamara O'Neil | attacks Kelsey Garcia |
| 330 | Witness Emily Garcia says that Collins Ionescu is an impostor | Emily Garcia | attacks Collins Ionescu |
| 331 | Witness Octavia Smith says that Eva Garcia is an impostor | Octavia Smith | attacks Eva Garcia |
| 332 | Witness Autumn Smith says that Lennox Ionescu is an impostor | Autumn Smith | attacks Lennox Ionescu |
| 333 | Witness Makai Smith says that Maylin Smith is an impostor | Makai Smith | attacks Maylin Smith |
| 334 | Witness Lennox Ionescu says that Aviana Garcia is an impostor | Lennox Ionescu | attacks Aviana Garcia |
| 335 | Witness Alayna Garcia says that Maelyn Garcia is an impostor | Alayna Garcia | attacks Maelyn Garcia |
| 336 | Witness Leoni Ionescu says that Zinnia Ionescu is an impostor | Leoni Ionescu | attacks Zinnia Ionescu |
| 337 | Witness Alistair Ionescu says that Adrian Ionescu is an impostor | Alistair Ionescu | attacks Adrian Ionescu |
| 338 | Witness Vesper Smith says that Leoni Ionescu is an impostor | Vesper Smith | attacks Leoni Ionescu |
| 339 | Witness Elina Ionescu says that Zaria Smith is an impostor | Elina Ionescu | attacks Zaria Smith |
| 340 | Witness Tatum O'Neil says that the message was deleted | Tatum O'Neil | no attack |
| 341 | Witness Maylin O'Neil says that Joseph Ionescu is an impostor | Maylin O'Neil | attacks Joseph Ionescu |
| 342 | Witness Beckham O'Neil says that Jayce Smith is an impostor | Beckham O'Neil | attacks Jayce Smith |
| 343 | Witness Benjamin Smith says that Ariana Ionescu is an impostor | Benjamin Smith | attacks Ariana Ionescu |
| 344 | Witness Mackayla Smith says that Kai Smith is an impostor | Mackayla Smith | attacks Kai Smith |
| 345 | Witness Aveline O'Neil says that Phoenix O'Neil is an impostor | Aveline O'Neil | attacks Phoenix O'Neil |
| 346 | Witness Stella O'Neil says that Charlotte Smith is an impostor | Stella O'Neil | attacks Charlotte Smith |
| 347 | Witness Lydia Ionescu says that Cassius Smith is an impostor | Lydia Ionescu | attacks Cassius Smith |
| 348 | Witness Hattie Ionescu says that Brantley Ionescu is an impostor | Hattie Ionescu | attacks Brantley Ionescu |
| 349 | Witness Jackson Ionescu says that Caitlyn Garcia is an impostor | Jackson Ionescu | attacks Caitlyn Garcia |
| 350 | Witness Soraya Smith says that Evelyn Smith is an impostor | Soraya Smith | attacks Evelyn Smith |
| 351 | Witness Maylin Smith says that Lynx Garcia is an impostor | Maylin Smith | attacks Lynx Garcia |
| 352 | Witness Arabelle Smith says that Zada Garcia is an impostor | Arabelle Smith | attacks Zada Garcia |
| 353 | Witness Camila Smith says that Ruby O'Neil is an impostor | Camila Smith | attacks Ruby O'Neil |
| 354 | Witness Zuna Smith says that Austin Smith is an impostor | Zuna Smith | attacks Austin Smith |
| 355 | Witness Jenevieve Ionescu says that Anna O'Neil is an impostor | Jenevieve Ionescu | attacks Anna O'Neil |
| 356 | Witness Aidan O'Neil says that Emersyn Garcia is an impostor | Aidan O'Neil | attacks Emersyn Garcia |
| 357 | Witness David Garcia says that Melina O'Neil is an impostor | David Garcia | attacks Melina O'Neil |
| 358 | Witness Briella O'Neil says that Tinsley Ionescu is an impostor | Briella O'Neil | attacks Tinsley Ionescu |
| 359 | Witness Ace O'Neil says that Reyna Ionescu is an impostor | Ace O'Neil | attacks Reyna Ionescu |
| 360 | Witness Xanthe O'Neil says that Jayce Ionescu is an impostor | Xanthe O'Neil | attacks Jayce Ionescu |
| 361 | Witness Landry Ionescu says that Ellie Garcia is an impostor | Landry Ionescu | attacks Ellie Garcia |
| 362 | Witness Madelyn O'Neil says that Kai Ionescu is an impostor | Madelyn O'Neil | attacks Kai Ionescu |
| 363 | Witness Yara Garcia says that Caitlyn Smith is an impostor | Yara Garcia | attacks Caitlyn Smith |
| 364 | Witness Avani Smith says that Ian Garcia is an impostor | Avani Smith | attacks Ian Garcia |
| 365 | Witness Micah Smith says that Tatum O'Neil is an impostor | Micah Smith | attacks Tatum O'Neil |
| 366 | Witness Angela Garcia says that Ayla Garcia is an impostor | Angela Garcia | attacks Ayla Garcia |
| 367 | Witness Ashby Garcia says that David Garcia is an impostor | Ashby Garcia | attacks David Garcia |
| 368 | Witness Juniper Garcia says that Sariyah Smith is an impostor | Juniper Garcia | attacks Sariyah Smith |
| 369 | Witness Grayson Ionescu says that Genesis Garcia is an impostor | Grayson Ionescu | attacks Genesis Garcia |
| 370 | Witness Sariah Garcia says that Stella O'Neil is an impostor | Sariah Garcia | attacks Stella O'Neil |
| 371 | Witness Astrid Smith says that Aniyah Ionescu is an impostor | Astrid Smith | attacks Aniyah Ionescu |
| 372 | Witness Mason Smith says that Quincy O'Neil is an impostor | Mason Smith | attacks Quincy O'Neil |
| 373 | Witness Anna Ionescu says that Yara Garcia is an impostor | Anna Ionescu | attacks Yara Garcia |
| 374 | Witness Lux Garcia says that Everett Ionescu is an impostor | Lux Garcia | attacks Everett Ionescu |
| 375 | Witness Bruno Garcia says that Taylor Ionescu is an impostor | Bruno Garcia | attacks Taylor Ionescu |
| 376 | Witness Easton Smith says that Alexander O'Neil is an impostor | Easton Smith | attacks Alexander O'Neil |
| 377 | Witness Ethan Garcia says that the blood came from the victim | Ethan Garcia | no attack |
| 378 | Witness Hudson Smith says that Vesper Smith is an impostor | Hudson Smith | attacks Vesper Smith |
| 379 | Witness Zaila Garcia says that Veda O'Neil is an impostor | Zaila Garcia | attacks Veda O'Neil |
| 380 | Witness Sarah O'Neil says that Zada O'Neil is an impostor | Sarah O'Neil | attacks Zada O'Neil |
| 381 | Witness Clover Smith says that Zafira Garcia is an impostor | Clover Smith | attacks Zafira Garcia |
| 382 | Witness Madison O'Neil says that Angela Garcia is an impostor | Madison O'Neil | attacks Angela Garcia |
| 383 | Witness Noa Smith says that Genesis Smith is an impostor | Noa Smith | attacks Genesis Smith |
| 384 | Witness Anna O'Neil says that Janiyah Garcia is an impostor | Anna O'Neil | attacks Janiyah Garcia |
| 385 | Witness Ellie Garcia says that Holly Ionescu is an impostor | Ellie Garcia | attacks Holly Ionescu |
| 386 | Witness Nina O'Neil says that Addison Ionescu is an impostor | Nina O'Neil | attacks Addison Ionescu |
| 387 | Witness Ariana Ionescu says that Soraya Smith is an impostor | Ariana Ionescu | attacks Soraya Smith |
| 388 | Witness Colette O'Neil says that Eloise Ionescu is an impostor | Colette O'Neil | attacks Eloise Ionescu |
| 389 | Witness Riley O'Neil says that David Ionescu is an impostor | Riley O'Neil | attacks David Ionescu |
| 390 | Witness Sadira O'Neil says that Kaliyah Ionescu is an impostor | Sadira O'Neil | attacks Kaliyah Ionescu |
| 391 | Witness Jaylani Ionescu says that Elle Ionescu is an impostor | Jaylani Ionescu | attacks Elle Ionescu |
| 392 | Witness Jada Smith says that Maxine Smith is an impostor | Jada Smith | attacks Maxine Smith |
| 393 | Witness Winslow Smith says that Victoria O'Neil is an impostor | Winslow Smith | attacks Victoria O'Neil |
| 394 | Witness Emilia Garcia says that Emily Ionescu is an impostor | Emilia Garcia | attacks Emily Ionescu |
| 395 | Witness Collins Smith says that Elira Ionescu is an impostor | Collins Smith | attacks Elira Ionescu |
| 396 | Witness Maxton O'Neil says that Jaxon O'Neil is an impostor | Maxton O'Neil | attacks Jaxon O'Neil |
| 397 | Witness Alaina O'Neil says that Ariana Garcia is an impostor | Alaina O'Neil | attacks Ariana Garcia |
| 398 | Witness Vesper Ionescu says that Mila Ionescu is an impostor | Vesper Ionescu | attacks Mila Ionescu |
| 399 | Witness Lucian Smith says that Sadira Ionescu is an impostor | Lucian Smith | attacks Sadira Ionescu |
| 400 | Witness Eva Garcia says that Sable Garcia is an impostor | Eva Garcia | attacks Sable Garcia |
| 401 | Witness Saige O'Neil says that Naomi Smith is an impostor | Saige O'Neil | attacks Naomi Smith |
| 402 | Witness Elle Ionescu says that Autumn Ionescu is an impostor | Elle Ionescu | attacks Autumn Ionescu |
| 403 | Witness Mariah O'Neil says that Emmeline Garcia is an impostor | Mariah O'Neil | attacks Emmeline Garcia |
| 404 | Witness Aniyah Garcia says that Mason Garcia is an impostor | Aniyah Garcia | attacks Mason Garcia |
| 405 | Witness Theo O'Neil says that Skya Smith is an impostor | Theo O'Neil | attacks Skya Smith |
| 406 | Witness Fiera Ionescu says that Alistair Ionescu is an impostor | Fiera Ionescu | attacks Alistair Ionescu |
| 407 | Witness Ace Ionescu says that the door is locked | Ace Ionescu | no attack |
| 408 | Witness Summer Smith says that Elina Ionescu is an impostor | Summer Smith | attacks Elina Ionescu |
| 409 | Witness Octavia Ionescu says that Raya O'Neil is an impostor | Octavia Ionescu | attacks Raya O'Neil |
| 410 | Witness Reyna Ionescu says that Lennon Garcia is an impostor | Reyna Ionescu | attacks Lennon Garcia |
| 411 | Witness Amira Ionescu says that Harper O'Neil is an impostor | Amira Ionescu | attacks Harper O'Neil |
| 412 | Witness Nikolas Smith says that Fiera Garcia is an impostor | Nikolas Smith | attacks Fiera Garcia |
| 413 | Witness Samuel Garcia says that Theo Smith is an impostor | Samuel Garcia | attacks Theo Smith |
| 414 | Witness Ivy Garcia says that Mary O'Neil is an impostor | Ivy Garcia | attacks Mary O'Neil |
| 415 | Witness Nora Garcia says that Callan Garcia is an impostor | Nora Garcia | attacks Callan Garcia |
| 416 | Witness Jorja Garcia says that Nathan O'Neil is an impostor | Jorja Garcia | attacks Nathan O'Neil |
| 417 | Witness Ayla Garcia says that Delilah Smith is an impostor | Ayla Garcia | attacks Delilah Smith |
| 418 | Witness Daisy Smith says that Lainey Ionescu is an impostor | Daisy Smith | attacks Lainey Ionescu |
| 419 | Witness Janiah O'Neil says that Veda Garcia is an impostor | Janiah O'Neil | attacks Veda Garcia |
| 420 | Witness Liza Garcia says that Sadira Smith is an impostor | Liza Garcia | attacks Sadira Smith |
| 421 | Witness Collins Ionescu says that Ayla Ionescu is an impostor | Collins Ionescu | attacks Ayla Ionescu |
| 422 | Witness Kamryn Ionescu says that Lavinia Garcia is an impostor | Kamryn Ionescu | attacks Lavinia Garcia |
| 423 | Witness Emersyn O'Neil says that Skylar Garcia is an impostor | Emersyn O'Neil | attacks Skylar Garcia |
| 424 | Witness Brooklyn Smith says that Benjamin Smith is an impostor | Brooklyn Smith | attacks Benjamin Smith |
| 425 | Witness Harrison Ionescu says that Lucian Garcia is an impostor | Harrison Ionescu | attacks Lucian Garcia |
| 426 | Witness Sadira Smith says that Nolan Smith is an impostor | Sadira Smith | attacks Nolan Smith |
| 427 | Witness Riley Garcia says that Jolene Smith is an impostor | Riley Garcia | attacks Jolene Smith |
| 428 | Witness Saphira Smith says that Adam O'Neil is an impostor | Saphira Smith | attacks Adam O'Neil |
| 429 | Witness Zalia Garcia says that Ryan Smith is an impostor | Zalia Garcia | attacks Ryan Smith |
| 430 | Witness Zafira Garcia says that Bria O'Neil is an impostor | Zafira Garcia | attacks Bria O'Neil |
| 431 | Witness Wren Smith says that Lucian Smith is an impostor | Wren Smith | attacks Lucian Smith |
| 432 | Witness Emory Ionescu says that Aidan O'Neil is an impostor | Emory Ionescu | attacks Aidan O'Neil |
| 433 | Witness Melina O'Neil says that Ava O'Neil is an impostor | Melina O'Neil | attacks Ava O'Neil |
| 434 | Witness Kamryn Smith says that Davina Ionescu is an impostor | Kamryn Smith | attacks Davina Ionescu |
| 435 | Witness Micah Ionescu says that Marlee Smith is an impostor | Micah Ionescu | attacks Marlee Smith |
| 436 | Witness Everlee O'Neil says that Maylin Garcia is an impostor | Everlee O'Neil | attacks Maylin Garcia |
| 437 | Witness Davina Ionescu says that Lainey Smith is an impostor | Davina Ionescu | attacks Lainey Smith |
| 438 | Witness Willow Smith says that Maren Garcia is an impostor | Willow Smith | attacks Maren Garcia |
| 439 | Witness Tiana Ionescu says that Kamara Ionescu is an impostor | Tiana Ionescu | attacks Kamara Ionescu |
| 440 | Witness Bruno Ionescu says that Aniyah Smith is an impostor | Bruno Ionescu | attacks Aniyah Smith |
| 441 | Witness Isabella Ionescu says that Kamryn Ionescu is an impostor | Isabella Ionescu | attacks Kamryn Ionescu |
| 442 | Witness Emily O'Neil says that Aviana Ionescu is an impostor | Emily O'Neil | attacks Aviana Ionescu |
| 443 | Witness Ivan Garcia says that Isabella Ionescu is an impostor | Ivan Garcia | attacks Isabella Ionescu |
| 444 | Witness Kailani Ionescu says that Nora Ionescu is an impostor | Kailani Ionescu | attacks Nora Ionescu |
| 445 | Witness Holden Ionescu says that Emily O'Neil is an impostor | Holden Ionescu | attacks Emily O'Neil |
| 446 | Witness Kaydence Ionescu says that Beckham O'Neil is an impostor | Kaydence Ionescu | attacks Beckham O'Neil |
| 447 | Witness Starla Garcia says that Victoria Smith is an impostor | Starla Garcia | attacks Victoria Smith |
| 448 | Witness Tanner Smith says that Ashby Garcia is an impostor | Tanner Smith | attacks Ashby Garcia |
| 449 | Witness Genesis Garcia says that Noah Garcia is an impostor | Genesis Garcia | attacks Noah Garcia |
| 450 | Witness Solara Ionescu says that Henry Smith is an impostor | Solara Ionescu | attacks Henry Smith |
| 451 | Witness Ace Smith says that Amari Ionescu is an impostor | Ace Smith | attacks Amari Ionescu |
| 452 | Witness Tinsley Garcia says that Summer Smith is an impostor | Tinsley Garcia | attacks Summer Smith |
| 453 | Witness Claire Garcia says that Quincy Smith is an impostor | Claire Garcia | attacks Quincy Smith |
| 454 | Witness Lainey Smith says that Lucy Smith is an impostor | Lainey Smith | attacks Lucy Smith |
| 455 | Witness Kaylin Ionescu says that Micah Smith is an impostor | Kaylin Ionescu | attacks Micah Smith |
| 456 | Witness Ryan O'Neil says that Jamiya Garcia is an impostor | Ryan O'Neil | attacks Jamiya Garcia |
| 457 | Witness Rayna Garcia says that Hannah O'Neil is an impostor | Rayna Garcia | attacks Hannah O'Neil |
| 458 | Witness Lainey Ionescu says that Ophelia O'Neil is an impostor | Lainey Ionescu | attacks Ophelia O'Neil |
| 459 | Witness Wyatt Ionescu says that Harper Garcia is an impostor | Wyatt Ionescu | attacks Harper Garcia |
| 460 | Witness Quincy O'Neil says that Fiera O'Neil is an impostor | Quincy O'Neil | attacks Fiera O'Neil |
| 461 | Witness Kaliyah Ionescu says that Janiah Ionescu is an impostor | Kaliyah Ionescu | attacks Janiah Ionescu |
| 462 | Witness Lyla Garcia says that Sariah Garcia is an impostor | Lyla Garcia | attacks Sariah Garcia |
| 463 | Witness Emersyn Garcia says that Bruno Ionescu is an impostor | Emersyn Garcia | attacks Bruno Ionescu |
| 464 | Witness Kyla O'Neil says that Easton Smith is an impostor | Kyla O'Neil | attacks Easton Smith |
| 465 | Witness Devyn O'Neil says that Briella O'Neil is an impostor | Devyn O'Neil | attacks Briella O'Neil |
| 466 | Witness Gianna O'Neil says that Wren Ionescu is an impostor | Gianna O'Neil | attacks Wren Ionescu |
| 467 | Witness Olivia O'Neil says that Quinn Smith is an impostor | Olivia O'Neil | attacks Quinn Smith |
| 468 | Witness Wren Ionescu says that Lachlan Ionescu is an impostor | Wren Ionescu | attacks Lachlan Ionescu |
| 469 | Witness Ayleen O'Neil says that Mary Garcia is an impostor | Ayleen O'Neil | attacks Mary Garcia |
| 470 | Witness Camryn Garcia says that Yara Ionescu is an impostor | Camryn Garcia | attacks Yara Ionescu |
| 471 | Witness Shiloh O'Neil says that Thomas Smith is an impostor | Shiloh O'Neil | attacks Thomas Smith |
| 472 | Witness Juliet Garcia says that Micah Garcia is an impostor | Juliet Garcia | attacks Micah Garcia |
| 473 | Witness Aurora Garcia says that Autumn Smith is an impostor | Aurora Garcia | attacks Autumn Smith |
| 474 | Witness Leo Smith says that Zaria Garcia is an impostor | Leo Smith | attacks Zaria Garcia |
| 475 | Witness Maelyn Smith says that Rhea Garcia is an impostor | Maelyn Smith | attacks Rhea Garcia |
| 476 | Witness Skylar Garcia says that Astrid Smith is an impostor | Skylar Garcia | attacks Astrid Smith |
| 477 | Witness Eliana Smith says that Emilia Garcia is an impostor | Eliana Smith | attacks Emilia Garcia |
| 478 | Witness Maelynn Ionescu says that Landry Smith is an impostor | Maelynn Ionescu | attacks Landry Smith |
| 479 | Witness Joseph Smith says that Madison O'Neil is an impostor | Joseph Smith | attacks Madison O'Neil |
| 480 | Witness Ashby Smith says that Vesper Ionescu is an impostor | Ashby Smith | attacks Vesper Ionescu |
| 481 | Witness Ashlynn O'Neil says that Jenna Smith is an impostor | Ashlynn O'Neil | attacks Jenna Smith |
| 482 | Witness Quincy Ionescu says that Landry Ionescu is an impostor | Quincy Ionescu | attacks Landry Ionescu |
| 483 | Witness Kamryn O'Neil says that Hudson Smith is an impostor | Kamryn O'Neil | attacks Hudson Smith |
| 484 | Witness Harper O'Neil says that Eithne Ionescu is an impostor | Harper O'Neil | attacks Eithne Ionescu |
| 485 | Witness Charlie Ionescu says that Laila Ionescu is an impostor | Charlie Ionescu | attacks Laila Ionescu |
| 486 | Witness Ian Ionescu says that Aurora Garcia is an impostor | Ian Ionescu | attacks Aurora Garcia |
| 487 | Witness Olivia Smith says that Monroe Smith is an impostor | Olivia Smith | attacks Monroe Smith |
| 488 | Witness Kai O'Neil says that Max Garcia is an impostor | Kai O'Neil | attacks Max Garcia |
| 489 | Witness Kaliyah Smith says that Melanie Smith is an impostor | Kaliyah Smith | attacks Melanie Smith |
| 490 | Witness Kai Smith says that Layna O'Neil is an impostor | Kai Smith | attacks Layna O'Neil |
| 491 | Witness Ryan Garcia says that Isaiah Ionescu is an impostor | Ryan Garcia | attacks Isaiah Ionescu |
| 492 | Witness Ian Garcia says that Selah O'Neil is an impostor | Ian Garcia | attacks Selah O'Neil |
| 493 | Witness Mabel O'Neil says that Aubrey Garcia is an impostor | Mabel O'Neil | attacks Aubrey Garcia |
| 494 | Witness Reyna Smith says that Avani Smith is an impostor | Reyna Smith | attacks Avani Smith |
| 495 | Witness Veda O'Neil says that Parker O'Neil is an impostor | Veda O'Neil | attacks Parker O'Neil |
| 496 | Witness Anwen Ionescu says that Ashlynn O'Neil is an impostor | Anwen Ionescu | attacks Ashlynn O'Neil |
| 497 | Witness Odalys Ionescu says that Kyla O'Neil is an impostor | Odalys Ionescu | attacks Kyla O'Neil |
| 498 | Witness Kayleigh O'Neil says that Charlie Ionescu is an impostor | Kayleigh O'Neil | attacks Charlie Ionescu |
| 499 | Witness Hannah Garcia says that Elaine Ionescu is an impostor | Hannah Garcia | attacks Elaine Ionescu |
| 500 | Witness Kyrah Garcia says that Winslow Smith is an impostor | Kyrah Garcia | attacks Winslow Smith |
| 501 | Witness Kai Ionescu says that Sariah Smith is an impostor | Kai Ionescu | attacks Sariah Smith |
| 502 | Witness Holly O'Neil says that Zinnia O'Neil is an impostor | Holly O'Neil | attacks Zinnia O'Neil |
| 503 | Witness Taylor O'Neil says that Genesis Ionescu is an impostor | Taylor O'Neil | attacks Genesis Ionescu |
| 504 | Witness Phoenix O'Neil says that Raegan O'Neil is an impostor | Phoenix O'Neil | attacks Raegan O'Neil |
| 505 | Witness Kyla Garcia says that Levi Ionescu is an impostor | Kyla Garcia | attacks Levi Ionescu |
| 506 | Witness Santiago Ionescu says that Emersyn O'Neil is an impostor | Santiago Ionescu | attacks Emersyn O'Neil |
| 507 | Witness Fiera Garcia says that Renata O'Neil is an impostor | Fiera Garcia | attacks Renata O'Neil |
| 508 | Witness Ryan Smith says that Sophia Smith is an impostor | Ryan Smith | attacks Sophia Smith |
| 509 | Witness Naomi Smith says that Kyrah Garcia is an impostor | Naomi Smith | attacks Kyrah Garcia |
| 510 | Witness Isaiah Ionescu says that Roman Smith is an impostor | Isaiah Ionescu | attacks Roman Smith |
| 511 | Witness Serenity Garcia says that Kaylee O'Neil is an impostor | Serenity Garcia | attacks Kaylee O'Neil |
| 512 | Witness Kyra O'Neil says that Vivienne Ionescu is an impostor | Kyra O'Neil | attacks Vivienne Ionescu |
| 513 | Witness Imani Garcia says that Mia Ionescu is an impostor | Imani Garcia | attacks Mia Ionescu |
| 514 | Witness Adrian Ionescu says that Skylar Ionescu is an impostor | Adrian Ionescu | attacks Skylar Ionescu |
| 515 | Witness Jovan O'Neil says that Aubree Garcia is an impostor | Jovan O'Neil | attacks Aubree Garcia |
| 516 | Witness Corinna Smith says that Grace Smith is an impostor | Corinna Smith | attacks Grace Smith |
| 517 | Witness Lucas O'Neil says that Ryan O'Neil is an impostor | Lucas O'Neil | attacks Ryan O'Neil |
| 518 | Witness Maxine Garcia says that Gianna O'Neil is an impostor | Maxine Garcia | attacks Gianna O'Neil |
| 519 | Witness Charlie Garcia says that Jack Ionescu is an impostor | Charlie Garcia | attacks Jack Ionescu |
| 520 | Witness Jordan Smith says that Imani Smith is an impostor | Jordan Smith | attacks Imani Smith |
| 521 | Witness Cassie Ionescu says that Jovie Garcia is an impostor | Cassie Ionescu | attacks Jovie Garcia |
| 522 | Witness Saige Smith says that Kinsley Ionescu is an impostor | Saige Smith | attacks Kinsley Ionescu |
| 523 | Witness Connor Garcia says that Ivan O'Neil is an impostor | Connor Garcia | attacks Ivan O'Neil |
| 524 | Witness Kenna Garcia says that Dylan O'Neil is an impostor | Kenna Garcia | attacks Dylan O'Neil |
| 525 | Witness Wyatt Smith says that Brooklyn Garcia is an impostor | Wyatt Smith | attacks Brooklyn Garcia |
| 526 | Witness Maxine Smith says that Amira Ionescu is an impostor | Maxine Smith | attacks Amira Ionescu |
| 527 | Witness Sorrel Garcia says that Felicity Ionescu is an impostor | Sorrel Garcia | attacks Felicity Ionescu |
| 528 | Witness Callista Garcia says that the defendant knew the password | Callista Garcia | no attack |
| 529 | Witness Lillian Ionescu says that Zane O'Neil is an impostor | Lillian Ionescu | attacks Zane O'Neil |
| 530 | Witness Mason Garcia says that Eviana O'Neil is an impostor | Mason Garcia | attacks Eviana O'Neil |
| 531 | Witness Jamiya Garcia says that Austin Ionescu is an impostor | Jamiya Garcia | attacks Austin Ionescu |
| 532 | Witness Sorrel O'Neil says that Holden Ionescu is an impostor | Sorrel O'Neil | attacks Holden Ionescu |
| 533 | Witness Brooklyn Garcia says that Jaylani Ionescu is an impostor | Brooklyn Garcia | attacks Jaylani Ionescu |

- **IN (Task 2 gold):** Aaron Smith, Abigail Ionescu, Ace Ionescu, Ace O'Neil, Ace Smith, Adam O'Neil, Addison Ionescu, Addison Smith, Adrian Ionescu, Aidan Ionescu, Aidan O'Neil, Alana Smith, Alayna O'Neil, Alexander O'Neil, Amira Ionescu, Amira O'Neil, Aniyah Ionescu, Anwen Ionescu, Anwen O'Neil, Arabelle Smith, Aracely Smith, Ariana Garcia, Ariana Ionescu, Aris Ionescu, Arlo Garcia, Ashby Smith, Asher Smith, Aurora Garcia, Austin Ionescu, Austin Smith, Autumn Ionescu, Ava O'Neil, Aveline O'Neil, Ayla Garcia, Ayla Smith, Ayleen O'Neil, Azaria O'Neil, Beckham O'Neil, Bella Ionescu, Brantley Ionescu, Bria O'Neil, Briar Ionescu, Briar O'Neil, Briella O'Neil, Brinley Garcia, Brooklyn Smith, Bruno Ionescu, Bruno Smith, Caitlyn Garcia, Callie Garcia, Callie Smith, Calliope Garcia, Callista Garcia, Camila Smith, Camryn Garcia, Carson Garcia, Cassie Ionescu, Charlee O'Neil, Charlie Garcia, Chloe Ionescu, Christopher Smith, Claire Garcia, Clover Smith, Colette Smith, Collins Ionescu, Collins Smith, Connor Garcia, Daisy Garcia, Dalia Smith, Daniel Ionescu, Daniel O'Neil, David Garcia, David Ionescu, Davina Ionescu, Davina Smith, Dylan O'Neil, Eithne Ionescu, Elara Ionescu, Elina Ionescu, Eloise Ionescu, Elsie Garcia, Ember O'Neil, Emilia Garcia, Emily O'Neil, Emory O'Neil, Ethan Garcia, Evelyn Smith, Everett Garcia, Ezra Garcia, Ezra Ionescu, Felicity Ionescu, Fiera Garcia, Fiera Ionescu, Freya Garcia, Freya Ionescu, Genesis Garcia, Genesis Ionescu, Genesis Smith, Grace Smith, Hannah Garcia, Hannah Smith, Harper Garcia, Harrison Ionescu, Holly Ionescu, Holly O'Neil, Hudson Smith, Ian Garcia, Indigo Smith, Inez O'Neil, Isla Garcia, Ivan Garcia, Jada Smith, Janiyah Garcia, Jaxson Garcia, Jayden Ionescu, Jaylani Ionescu, Jaylani O'Neil, Jenevieve Ionescu, Jenna Smith, Jolene Garcia, Jordan Smith, Jorja Garcia, Joseph Ionescu, Josephine Garcia, Joshua Smith, Josiah O'Neil, Jovan O'Neil, Juliet Garcia, Juniper Garcia, Kai Ionescu, Kai O'Neil, Kai Smith, Kaiya Smith, Kaliyah Ionescu, Kallie Ionescu, Kamryn Ionescu, Karina O'Neil, Karina Smith, Kaylee O'Neil, Kayleigh O'Neil, Kaylin Ionescu, Kaylin O'Neil, Kelsey Garcia, Kendra O'Neil, Kenna Ionescu, Kyla O'Neil, Kyson Smith, Lachlan Garcia, Laila Ionescu, Lainey Ionescu, Landry Ionescu, Landry O'Neil, Lavinia O'Neil, Layla Garcia, Lennon Garcia, Lennox Ionescu, Lennox Smith, Leoni Ionescu, Levi Ionescu, Lillian Ionescu, Lincoln Garcia, Linnea Garcia, Liza Garcia, Lucian Smith, Lucy Smith, Lux Garcia, Lydia Ionescu, Lyla Garcia, Lynx Garcia, Lynx Ionescu, Mabel Ionescu, Mabel O'Neil, Madison Ionescu, Madison O'Neil, Maelyn Garcia, Maelyn Smith, Maelynn Ionescu, Makai Smith, Malia O'Neil, Maren Garcia, Mariah O'Neil, Marlee Smith, Mary O'Neil, Mason Garcia, Mateo O'Neil, Maverick Smith, Maxine Garcia, Maxine O'Neil, Maxton O'Neil, Maylin Garcia, Melanie Smith, Melina Garcia, Mia Ionescu, Mila Ionescu, Miles Garcia, Mira Garcia, Mira Ionescu, Naomi Smith, Nina Ionescu, Nolan Smith, Nora Garcia, Nora Ionescu, Oakley Ionescu, Oakley Smith, Octavia Smith, Olivia Garcia, Olivia O'Neil, Olivia Smith, Owen Garcia, Owen Ionescu, Parker O'Neil, Penelope Ionescu, Quincy O'Neil, Raegan O'Neil, Raelynn Ionescu, Raya O'Neil, Rayna Garcia, Reyna Smith, Rhiannon O'Neil, Riley Garcia, Roman Garcia, Roman Smith, Romilly Garcia, Ryan Garcia, Ryan O'Neil, Ryan Smith, Sable Garcia, Sable Smith, Sadie Garcia, Sadie Smith, Saige Smith, Salvador Garcia, Salvador Ionescu, Samuel O'Neil, Santiago Ionescu, Sarah O'Neil, Shiloh O'Neil, Skya Smith, Skylar Garcia, Sloane Garcia, Solara Ionescu, Sorrel O'Neil, Starla Garcia, Stella O'Neil, Stormy Garcia, Summer O'Neil, Tahlia Ionescu, Tahlia Smith, Tanner Smith, Tatum Ionescu, Taylor Ionescu, Teagan Garcia, Theo Smith, Tiana Ionescu, Tinsley Garcia, Vale Ionescu, Veda Garcia, Vivienne Ionescu, Winslow Smith, Wren Garcia, Wren Ionescu, Wyatt Smith, Xanthe O'Neil, Yara Garcia, Yara Smith, Zada Ionescu, Zaiden Ionescu, Zaila Garcia, Zana Ionescu, Zaniyah Smith, Zaria Garcia
- **Task 1:** Final question: can we believe that the message was deleted? → about **Tatum O'Neil** → gold **no**

## layout · `stress-layout-018` (layout: no_colon; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is lying | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya is lying | Cooper | attacks Soraya |
| 5 | Witness Rowan says that Cooper is lying | Rowan | attacks Cooper |
| 6 | Witness Ian says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## layout · `stress-layout-093` (layout: numbered; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian says that Amity is a saboteur | Lucian | attacks Amity |
| 3 | Witness Alessia says that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | Witness Elysia says that Alessia is a saboteur | Elysia | attacks Alessia |
| 5 | Witness Charlotte says that Amity is a saboteur | Charlotte | attacks Amity |
| 6 | Witness Lincoln says that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 7 | Witness Leo says that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## mega · `stress-mega-018` (layout: lines; mixedcase, mega:multitarget, mega:coref, mega:hardnames, mega:noise, mega:lines)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | WITNESS PROF. KAMARA DĄBROWSKI PLIMBS THAT THE SUSPECT UNLOCKED THE DOOR | Prof. Kamara Dąbrowski | no attack |
| 2 | Witness Nuño O'Neil vorps that the witness was brbied | Nuño O'Neil | no attack |
| 3 | The same witness also glmimers that Prof. Kamara Dąbrowski is a glimmerkin | Nuño O'Neil | attacks Prof. Kamara Dąbrowski |
| 4 | Witness Zoë Müller glimmers that the suspcet fled the city | Zoë Müller | no attack |
| 5 | THEY ALSO SAY THAT NUÑO O'NEIL IS A GLIMMERKIN AND THAT PROF. KAMARA DĄBROWSKI IS A GLIMMERKIN TOO | Zoë Müller | attacks Nuño O'Neil, Prof. Kamara Dąbrowski |
| 6 | Witness Björn O'Neil glimmers that the meeting was canceled | Björn O'Neil | no attack |
| 7 | SHE ALSO ZORKS THAT ZOË MÜLLER IS A GLIMMERKIN, AND SO IS PROF. KAMARA DĄBROWSKI | Björn O'Neil | attacks Zoë Müller, Prof. Kamara Dąbrowski |
| 8 | Witness   Mrs. Rowan van der Berg zorks  that  the suspect knew the code | Mrs. Rowan van der Berg | no attack |
| 9 | They also say that Björn O'Neil is a glimmerikn | Mrs. Rowan van der Berg | attacks Björn O'Neil |
| 10 | Witness Mrs. Ian Dąbrowski zokrs that the signal came from the basement | Mrs. Ian Dąbrowski | no attack |
| 11 | He also skrees  that  Mrs. Rowan van der Berg is a glimmerkin, and so is Zoë Müller | Mrs. Ian Dąbrowski | attacks Mrs. Rowan van der Berg, Zoë Müller |

- **IN (Task 2 gold):** Björn O'Neil, Mrs. Ian Dąbrowski, Nuño O'Neil
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Prof. Kamara Dąbrowski** → gold **no**

## mega · `stress-mega-002` (layout: multi; mixedcase, mega:multitarget, mega:negation, mega:hardnames, mega:reported, mega:multi)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | According to Đorđe Ionescu, Ayşe van der Berg is trevulous | Đorđe Ionescu | attacks Ayşe van der Berg |
| 2 | Witness Ayşe Nguyễn denies that Mrs. Sawyer Ó Briain is trevulous | Ayşe Nguyễn | no attack (denial / question / retracted) |
| 3 | Ayşe van der Berg's claim: Łukasz Dąbrowski is trevulous | Ayşe van der Berg | attacks Łukasz Dąbrowski |
| 4 | "Mrs. Sawyer Ó Briain is trevulous," said L. K. Ó Briain | L. K. Ó Briain | attacks Mrs. Sawyer Ó Briain |
| 5 | L. K. van der Berg's claim: Đorđe Ionescu is trevulous and that Łukasz Dąbrowski is trevulous too | L. K. van der Berg | attacks Đorđe Ionescu, Łukasz Dąbrowski |
| 6 | It is claimed by Ștefan Ionescu that it is false that Mrs. Wren O'Neil is trevulous | Ștefan Ionescu | no attack (denial / question / retracted) |
| 7 | Prof. Caitlyn Popescu stated: "L. K. van der Berg is trevulous and that Łukasz Dąbrowski is trevulous too" | Prof. Caitlyn Popescu | attacks L. K. van der Berg, Łukasz Dąbrowski |
| 8 | It was Mrs. Wren O'Neil who said that L. K. Ó Briain is trevulous and that Søren Ó Briain is trevulous too | Mrs. Wren O'Neil | attacks L. K. Ó Briain, Søren Ó Briain |
| 9 | It is claimed by Łukasz Dąbrowski that the witness was threatened | Łukasz Dąbrowski | no attack |
| 10 | Søren Ó Briain's claim: Cassie is trevulous | Søren Ó Briain | no attack |
| 11 | "Søren Ó Briain is trevulous," said Mrs. Sawyer Ó Briain | Mrs. Sawyer Ó Briain | attacks Søren Ó Briain |
| 12 | According to M. W. Nguyễn, it is not true that Ayşe Nguyễn is trevulous | M. W. Nguyễn | no attack (denial / question / retracted) |

- **IN (Task 2 gold):** Ayşe Nguyễn, M. W. Nguyễn, Mrs. Sawyer Ó Briain, Mrs. Wren O'Neil, Prof. Caitlyn Popescu, Đorđe Ionescu, Ștefan Ionescu
- **Task 1:** Final question: can we believe that the witness was threatened? → about **Łukasz Dąbrowski** → gold **no**

## multiline · `stress-multiline-018` (layout: paragraph; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is lying | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya is lying | Cooper | attacks Soraya |
| 5 | Witness Rowan says that Cooper is lying | Rowan | attacks Cooper |
| 6 | Witness Ian says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## multiline · `stress-multiline-093` (layout: paragraph; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian says that Amity is a saboteur | Lucian | attacks Amity |
| 3 | Witness Alessia says that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | Witness Elysia says that Alessia is a saboteur | Elysia | attacks Alessia |
| 5 | Witness Charlotte says that Amity is a saboteur | Charlotte | attacks Amity |
| 6 | Witness Lincoln says that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 7 | Witness Leo says that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## multitarget · `stress-multitarget-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is lying | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya is lying and that Kamara is lying too | Cooper | attacks Soraya, Kamara |
| 5 | Witness Rowan says that Cooper is lying and that Kamara is lying too | Rowan | attacks Cooper, Kamara |
| 6 | Witness Ian says that Rowan is lying and that Trenton is lying too | Ian | attacks Rowan, Trenton |

- **IN (Task 2 gold):** Cooper, Ian
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## multitarget · `stress-multitarget-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian says that Amity is a saboteur | Lucian | attacks Amity |
| 3 | Witness Alessia says that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | Witness Elysia says that Alessia is a saboteur | Elysia | attacks Alessia |
| 5 | Witness Charlotte says that Amity is a saboteur and that Lucian is a saboteur too | Charlotte | attacks Amity, Lucian |
| 6 | Witness Lincoln says that Charlotte is a saboteur, and so is Alessia | Lincoln | attacks Charlotte, Alessia |
| 7 | Witness Leo says that Lincoln is a saboteur and that Charlotte is a saboteur too | Leo | attacks Lincoln, Charlotte |

- **IN (Task 2 gold):** Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## narrative · `stress-narrative-018` (layout: paragraph; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Later, witness Kamara insisted that the suspect unlocked the door | Kamara | no attack |
| 2 | Several reporters were waiting outside | — | not a testimony |
| 3 | When asked, Trenton replied that Kamara is lying | Trenton | attacks Kamara |
| 4 | Witness Soraya told the court that Trenton is lying | Soraya | attacks Trenton |
| 5 | When asked, Cooper replied that Soraya is lying | Cooper | attacks Soraya |
| 6 | Witness Rowan, who arrived late, testified that Cooper is lying | Rowan | attacks Cooper |
| 7 | When asked, Ian replied that Rowan is lying | Ian | attacks Rowan |
| 8 | A phone rang somewhere in the room | — | not a testimony |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## narrative · `stress-narrative-093` (layout: paragraph; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity, who arrived late, testified that the flight was canceled | Amity | no attack |
| 2 | When asked, Lucian replied that Amity is a saboteur | Lucian | attacks Amity |
| 3 | When asked, Alessia replied that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | It was raining heavily that evening | — | not a testimony |
| 5 | Witness Elysia told the court that Alessia is a saboteur | Elysia | attacks Alessia |
| 6 | Nobody objected to this | — | not a testimony |
| 7 | Witness Charlotte, who arrived late, testified that Amity is a saboteur | Charlotte | attacks Amity |
| 8 | Witness Lincoln, who arrived late, testified that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 9 | When asked, Leo replied that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## negation · `stress-negation-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Ignatius says that it is not true that Elysia is a saboteur | Ignatius | no attack (denial / question / retracted) |
| 2 | Witness Amity says that the flight was canceled | Amity | no attack |
| 3 | Witness Lucian says that Amity is a saboteur | Lucian | attacks Amity |
| 4 | Witness Florin rejects the claim that Amity is a saboteur | Florin | no attack (denial / question / retracted) |
| 5 | Witness Alessia says that Lucian is a saboteur | Alessia | attacks Lucian |
| 6 | Witness Elysia says that Alessia is a saboteur | Elysia | attacks Alessia |
| 7 | Witness Cosmin says that it is false that Alessia is a saboteur | Cosmin | no attack (denial / question / retracted) |
| 8 | Witness Charlotte says that Amity is a saboteur | Charlotte | attacks Amity |
| 9 | Witness Lincoln says that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 10 | Witness Leo says that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Cosmin, Elysia, Florin, Ignatius, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## negation · `stress-negation-002` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Maxine says that Caleb is unworthy of belief | Maxine | attacks Caleb |
| 2 | Witness Caleb says that Mariah is unworthy of belief | Caleb | attacks Mariah |
| 3 | Witness Ignatius says that it is false that Florin is unworthy of belief | Ignatius | no attack (denial / question / retracted) |
| 4 | Witness Ambrose says that it is false that Mariah is unworthy of belief | Ambrose | no attack (denial / question / retracted) |
| 5 | Witness Florin denies that Mariah is unworthy of belief | Florin | no attack (denial / question / retracted) |
| 6 | Witness Lincoln says that Sawyer is unworthy of belief | Lincoln | attacks Sawyer |
| 7 | Witness Liora says that Maxine is unworthy of belief | Liora | attacks Maxine |
| 8 | Witness Caitlyn says that Liora is unworthy of belief | Caitlyn | attacks Liora |
| 9 | Witness Wren says that Lincoln is unworthy of belief | Wren | attacks Lincoln |
| 10 | Witness Mariah says that the witness was threatened | Mariah | no attack |
| 11 | Witness Avani says that Cassie is unworthy of belief | Avani | no attack |
| 12 | Witness Sawyer says that Avani is unworthy of belief | Sawyer | attacks Avani |

- **IN (Task 2 gold):** Ambrose, Caitlyn, Florin, Ignatius, Mariah, Maxine, Sawyer, Wren
- **Task 1:** Final question: can we believe that the witness was threatened? → about **Mariah** → gold **yes**

## noise · `stress-noise-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is liyng | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya is liyng | Cooper | attacks Soraya |
| 5 | Witness Rowan says that Cooper is lying | Rowan | attacks Cooper |
| 6 | Witness Ian says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## noise · `stress-noise-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the filght was canceled | Amity | no attack |
| 2 | WITNESS LUCIAN SAYS THAT AMITY IS A SABOTEUR | Lucian | attacks Amity |
| 3 | Witness Alessia says that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | Witness Elysia says that Alessia is a saboteur | Elysia | attacks Alessia |
| 5 | Witness Charlotte says that Amity is a saboteur | Charlotte | attacks Amity |
| 6 | Witness Lincoln says that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 7 | Witness Leo says that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## nonce · `stress-nonce-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara trindles that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton glimmers that Kamara is trevulous | Trenton | attacks Kamara |
| 3 | Witness Soraya plimbs that Trenton is trevulous | Soraya | attacks Trenton |
| 4 | Witness Cooper glimmers that Soraya is trevulous | Cooper | attacks Soraya |
| 5 | Witness Rowan skrees that Cooper is trevulous | Rowan | attacks Cooper |
| 6 | Witness Ian trindles that Rowan is trevulous | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## nonce · `stress-nonce-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity zorks that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian vorps that Amity is trevulous | Lucian | attacks Amity |
| 3 | Witness Alessia plimbs that Lucian is trevulous | Alessia | attacks Lucian |
| 4 | Witness Elysia plimbs that Alessia is trevulous | Elysia | attacks Alessia |
| 5 | Witness Charlotte vorps that Amity is trevulous | Charlotte | attacks Amity |
| 6 | Witness Lincoln zorks that Charlotte is trevulous | Lincoln | attacks Charlotte |
| 7 | Witness Leo skrees that Lincoln is trevulous | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## questions · `stress-questions-018` (layout: lines; q_wording)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Kamara says that the suspect unlocked the door | Kamara | no attack |
| 2 | Witness Trenton says that Kamara is lying | Trenton | attacks Kamara |
| 3 | Witness Soraya says that Trenton is lying | Soraya | attacks Trenton |
| 4 | Witness Cooper says that Soraya is lying | Cooper | attacks Soraya |
| 5 | Witness Rowan says that Cooper is lying | Rowan | attacks Cooper |
| 6 | Witness Ian says that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: based on the believable testimony, is it the case that the suspect unlocked the door? → about **Kamara** → gold **no**

## questions · `stress-questions-093` (layout: lines; q_wording)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Witness Amity says that the flight was canceled | Amity | no attack |
| 2 | Witness Lucian says that Amity is a saboteur | Lucian | attacks Amity |
| 3 | Witness Alessia says that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | Witness Elysia says that Alessia is a saboteur | Elysia | attacks Alessia |
| 5 | Witness Charlotte says that Amity is a saboteur | Charlotte | attacks Amity |
| 6 | Witness Lincoln says that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 7 | Witness Leo says that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: should we accept that the flight was canceled? → about **Amity** → gold **no**

## reported · `stress-reported-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | It is claimed by Kamara that the suspect unlocked the door | Kamara | no attack |
| 2 | According to Trenton, Kamara is lying | Trenton | attacks Kamara |
| 3 | It was Soraya who said that Trenton is lying | Soraya | attacks Trenton |
| 4 | According to Cooper, Soraya is lying | Cooper | attacks Soraya |
| 5 | "Cooper is lying," said Rowan | Rowan | attacks Cooper |
| 6 | According to Ian, Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## reported · `stress-reported-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | It is claimed by Amity that the flight was canceled | Amity | no attack |
| 2 | Lucian stated: "Amity is a saboteur" | Lucian | attacks Amity |
| 3 | "Lucian is a saboteur," said Alessia | Alessia | attacks Lucian |
| 4 | Elysia stated: "Alessia is a saboteur" | Elysia | attacks Alessia |
| 5 | "Amity is a saboteur," said Charlotte | Charlotte | attacks Amity |
| 6 | Lincoln's claim: Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 7 | Leo stated: "Lincoln is a saboteur" | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

## vocabulary · `stress-vocabulary-018` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Informant Kamara claims that the suspect unlocked the door | Kamara | no attack |
| 2 | Informant Trenton claims that Kamara is lying | Trenton | attacks Kamara |
| 3 | Informant Soraya claims that Trenton is lying | Soraya | attacks Trenton |
| 4 | Informant Cooper claims that Soraya is lying | Cooper | attacks Soraya |
| 5 | Informant Rowan claims that Cooper is lying | Rowan | attacks Cooper |
| 6 | Informant Ian claims that Rowan is lying | Ian | attacks Rowan |

- **IN (Task 2 gold):** Cooper, Ian, Trenton
- **Task 1:** Final question: can we believe that the suspect unlocked the door? → about **Kamara** → gold **no**

## vocabulary · `stress-vocabulary-093` (layout: lines; -)

| # | Sentence | Speaker | Gold label |
|---|---|---|---|
| 1 | Agent Amity reports that the flight was canceled | Amity | no attack |
| 2 | Agent Lucian reports that Amity is a saboteur | Lucian | attacks Amity |
| 3 | Agent Alessia reports that Lucian is a saboteur | Alessia | attacks Lucian |
| 4 | Agent Elysia reports that Alessia is a saboteur | Elysia | attacks Alessia |
| 5 | Agent Charlotte reports that Amity is a saboteur | Charlotte | attacks Amity |
| 6 | Agent Lincoln reports that Charlotte is a saboteur | Lincoln | attacks Charlotte |
| 7 | Agent Leo reports that Lincoln is a saboteur | Leo | attacks Lincoln |

- **IN (Task 2 gold):** Charlotte, Elysia, Leo, Lucian
- **Task 1:** Final question: can we believe that the flight was canceled? → about **Amity** → gold **no**

