# KI-typische Schreibmuster und wie man sie vermeidet

## Herkunft und Geltung

Grundlage ist die Seite „Wikipedia:Signs of AI writing" der englischen Wikipedia (Kürzel WP:AISIGNS), ergänzt um die deutsche Seite „Wikipedia:Anzeichen für KI-generierte Inhalte". Beide wurden am 30.11.2026 über die Websuche ausgewertet. Der Volltext der englischen Projektseite ließ sich an diesem Tag nicht direkt abrufen; die Kategorien unten folgen ihrer Gliederung, wie sie die Suche und Sekundärberichte wiedergeben. Die Seiten ändern sich laufend, deshalb lohnt gelegentlich ein neuer Abgleich.

Die englische Liste nennt englische Wörter und Wendungen. Die deutschen Entsprechungen in diesem Dokument sind eine Übertragung für diese Arbeit und stehen so nicht in der Wikipedia.

Zwei Einschränkungen macht die Wikipedia selbst. Die Muster sind Indizien und kein Beweis, denn Sprachmodelle haben sie von Menschen gelernt. Außerdem zählt sie fehlerfreie Grammatik, förmlichen oder akademischen Stil und einzelne Überleitungswörter ausdrücklich zu den untauglichen Anzeichen. Ein sachlicher, korrekter Text muss also nicht absichtlich holpriger werden.

Der Zweck hier ist Textqualität. Fast alle Muster haben denselben Fehler: Der Satz klingt nach Aussage, enthält aber keine. Wer das Muster streicht, muss die Aussage nachliefern oder merkt, dass es keine gab.

## Arbeitsweise

Beim Schreiben gilt die Kurzregel aus Abschnitt 7 der `SKILL.md`. Vor jedem Commit, der Fließtext ändert, läuft die Prüfung:

```bash
.agents/skills/akademisches-schreiben/scripts/ki-muster-check.py            # alle Kapitel
.agents/skills/akademisches-schreiben/scripts/ki-muster-check.py kapitel/kapitel5.tex
```

Das Skript zählt Treffer je Mustergruppe und zeigt die Zeilen. Ein Treffer ist ein Anlass zum Hinsehen. Entscheidend ist die Häufung: Ein „nicht nur, sondern auch" pro Kapitel fällt niemandem auf, eines pro Absatz schon.

## 1. Inhaltliche Muster

### 1.1 Bedeutung behaupten statt zeigen

Sprachmodelle erklären Gegenstände für wichtig, anstatt zu sagen, was sie tun. Wikipedia führt das als „undue emphasis on significance, legacy, and broader trends".

| Vermeiden | Besser |
|---|---|
| „spielt eine zentrale Rolle", „ist von entscheidender Bedeutung" | sagen, was ohne den Gegenstand nicht ginge |
| „stellt einen wichtigen Schritt dar", „markiert einen Wendepunkt" | den Unterschied vorher und nachher benennen |
| „unterstreicht die Relevanz von", „verdeutlicht die Bedeutung" | den Befund nennen und die Wertung dem Leser lassen |
| „in der sich wandelnden Landschaft der Softwareentwicklung" | streichen |

Beispiel. Vermeiden: „Der Verifier spielt eine zentrale Rolle für die Qualität der Pipeline." Besser: „Ohne den Verifier geht der Orchestrator zur nächsten Phase über, sobald er selbst die Phase für abgeschlossen hält."

### 1.2 Nachgeschobene Scheinanalyse

Im Englischen sind es Partizipien am Satzende („highlighting", „underscoring", „ensuring"). Im Deutschen übernimmt der angehängte Nebensatz diese Rolle.

| Vermeiden | Besser |
|---|---|
| „…, was die Bedeutung von X unterstreicht." | Punkt setzen. Wenn die Folgerung stimmt, als eigenen Satz mit Begründung schreiben |
| „…, wodurch die Nachvollziehbarkeit sichergestellt wird." | angeben, woran sich das prüfen lässt, oder „soll" verwenden |
| „… und trägt damit zu einer höheren Qualität bei." | messbare Folge nennen oder streichen |

### 1.3 Werbesprache

Wertende Adjektive ohne Maßstab gehören in Produkttexte.

Vermeiden: leistungsstark, nahtlos, robust, innovativ, wegweisend, bahnbrechend, umfassend, ganzheitlich, maßgeschneidert, modern, mächtig, elegant, reichhaltig, vielfältig.

Zulässig bleiben solche Wörter, wenn ein Maßstab dabeisteht („robust gegenüber fehlenden Lizenzfeldern, vgl. Tabelle …").

### 1.4 Vage Zuschreibungen und vage Verbindungen

| Vermeiden | Besser |
|---|---|
| „Studien zeigen", „Experten betonen", „in der Literatur wird häufig" | `\textcite{key}` mit dem, was die Quelle tatsächlich sagt |
| „gilt als etabliert", „wird zunehmend eingesetzt" | Beleg oder streichen |
| „steht in engem Zusammenhang mit", „ist eng verknüpft mit", „knüpft an … an" | die Art der Beziehung benennen: verwendet, ersetzt, widerspricht, setzt voraus |

Dieser Punkt deckt sich mit der Belegpflicht aus Abschnitt 1 der `SKILL.md`.

### 1.5 Formelhafte Schlüsse

Wikipedia nennt gliederungsartige Schlussabsätze über Herausforderungen und Zukunftsaussichten. Die deutsche Seite führt denselben Punkt.

Vermeiden: „Zusammenfassend lässt sich sagen", „Insgesamt zeigt sich", „Abschließend bleibt festzuhalten", „Trotz dieser Herausforderungen", „bietet vielversprechende Perspektiven", „bleibt abzuwarten".

Besser: Der letzte Satz eines Abschnitts nennt das Ergebnis oder die offene Frage selbst. Ein Absatz, der nur wiederholt, was davor stand, wird gestrichen.

### 1.6 Vorbehalte über die Quellenlage

Vermeiden: „Zu diesem Thema liegen nur begrenzte Informationen vor", „ist bislang nicht umfassend dokumentiert", „soweit bekannt", „nach aktuellem Kenntnisstand".

Besser: Entweder gibt es eine Quelle, dann wird sie zitiert, oder der Satz benennt konkret, was nicht geprüft wurde (wie in Abschnitt „Grenzen der Aussagekraft").

### 1.7 Erzählen, wie der Text entstand

Vermeiden: „Zunächst wurde betrachtet …, anschließend wurde analysiert …, schließlich wurde bewertet" als Ersatz für das Ergebnis. Ebenso Überschriften, die das Fazit des Abschnitts vorwegnehmen.

Der eine Eröffnungssatz je Kapitel („Dieses Kapitel beschreibt …") aus Abschnitt 3 der `SKILL.md` bleibt erlaubt. Er ist ein Wegweiser und steht genau einmal.

## 2. Sprachliche Muster

### 2.1 Überstrapazierte Wörter

Die englische Liste nennt unter anderem delve, tapestry, testament, pivotal, crucial, underscore, highlight, foster, enhance, landscape, interplay, intricate. Deutsche Texte aus Sprachmodellen zeigen diese Entsprechungen:

entscheidend, zentral, maßgeblich, wesentlich, vielschichtig, facettenreich, Zusammenspiel, Spannungsfeld, Landschaft, beleuchten, eintauchen, hervorheben, unterstreichen, fördern, gewährleisten, ermöglichen, darüber hinaus, zudem, nicht zuletzt, gleichermaßen.

Keines dieser Wörter ist verboten. Auffällig wird die Dichte. Faustregel: höchstens eines davon pro Absatz, und nur wenn ein konkreteres Wort fehlt.

### 2.2 Umschreibungen für „ist" und „hat"

| Vermeiden | Besser |
|---|---|
| „fungiert als", „dient als", „stellt … dar", „bildet" | „ist" |
| „verfügt über", „bietet", „weist … auf" | „hat" oder das konkrete Verb |

Beispiel. Vermeiden: „Die Spezifikation fungiert als zentrales Zwischenartefakt." Besser: „Die Spezifikation ist das Zwischenartefakt zwischen Analyse und Codeerzeugung."

### 2.3 Negative Parallelismen

Das Muster baut einen Gegensatz zu einer Position auf, die niemand vertreten hat.

Vermeiden: „nicht nur X, sondern auch Y", „nicht bloß X, sondern Y", „ist kein X, sondern Y", „Es geht nicht um X, es geht um Y", „weniger X als vielmehr Y".

Besser: Y direkt sagen. Der Gegensatz bleibt nur stehen, wenn X vorher im Text oder in einer zitierten Quelle wirklich behauptet wurde.

### 2.4 Dreierreihen

Sprachmodelle reihen bevorzugt drei Glieder („nachvollziehbar, überprüfbar und reproduzierbar"). Prüffrage: Trägt jedes Glied etwas Eigenes bei, und wird jedes später im Text eingelöst? Sonst das eine treffende Wort behalten. Echte Aufzählungen mit zwei, vier oder sieben Elementen bleiben, wie sie sind.

### 2.5 Synonymwechsel

Wechselnde Wörter für dieselbe Sache („Pipeline", „Workflow", „Prozesskette") lassen den Leser nach einem Unterschied suchen. Die Regel steht schon in Abschnitt 4 der `SKILL.md`: einmal gewählter Begriff bleibt.

### 2.6 Scheinspannen

Vermeiden: „von der Analyse bis zur Implementierung", wenn dazwischen keine Skala liegt und nur zwei Beispiele gemeint sind. Besser die Elemente aufzählen.

### 2.7 Füllformeln

Vermeiden: „Es ist wichtig zu beachten, dass", „Es sei darauf hingewiesen, dass", „Hierbei ist anzumerken", „Grundsätzlich lässt sich festhalten", „Im Rahmen von", „In diesem Zusammenhang".

Besser: Den Satz mit seinem Subjekt beginnen.

### 2.8 Gleichförmiger Satzbau

Dieser Abschnitt stammt aus der Rückmeldung eines Prüfwerkzeugs zur Zusammenfassung dieser Arbeit (Dezember 2026) und steht so nicht in der Wikipedia. Das Werkzeug liest den Text in Passagen von etwa 350 Wörtern und nannte vier Auffälligkeiten.

| Auffälligkeit | Gegenmittel |
|---|---|
| Alle Sätze sind ungefähr gleich lang | Auf einen langen, erklärenden Satz folgt ein kurzer, der die Aussage nennt |
| Mehrere Sätze beginnen mit demselben Wort („Der", „Die", „Im") | Anfänge wechseln: Subjekt, Ergebnis, Zeit- oder Ortsangabe |
| Jeder Satz hat einen Nebensatz | Einfache Hauptsätze dazwischensetzen |
| Die Passage fasst zusammen und argumentiert nicht | Eigene Zahlen, Befunde, Quellen und Folgerungen einsetzen |

Beispiel. Vermeiden: „Der erste Durchlauf erzeugte kein lauffähiges Binary, und der Verifier erkannte den Mangel nicht, weil seine Checkliste unvollständig war." Besser: „Der erste Durchlauf erzeugte Bibliothekscode und Tests, aber kein `main.go`. Bemerkt hat die Pipeline das nicht."

Die letzte Tabellenzeile betrifft vor allem Zusammenfassung, Einleitung und Fazit. Prüffrage: Würde der Absatz unverändert in eine andere Arbeit zum selben Thema passen? Dann fehlt das Eigene, also Messwerte aus Kapitel 5, die konkrete Ursache eines Befunds oder die Grenze der Aussage.

Das Skript prüft diesen Abschnitt nicht. Lautes Lesen hilft: Gleichförmiger Rhythmus fällt beim Hören auf.

## 3. Formale Muster

| Muster | Regel für diese Arbeit |
|---|---|
| Gedankenstriche (— und –) als Satzzeichen | vermeiden; Komma, Doppelpunkt, Klammer oder neuer Satz (vgl. Abschnitt 4 der `SKILL.md`) |
| Fettdruck im Fließtext | nur für Tabellenköpfe und definierte Begriffe bei der Ersteinführung, dort `\emph` |
| Listenpunkte mit fettem Stichwort und Doppelpunkt | als Fließtext oder Tabelle schreiben |
| Überschriften in englischer Großschreibung („Title Case") | deutsche Rechtschreibung, Überschrift benennt das Thema |
| Emojis und Symbole als Gliederung | nie |
| Typografische Anführungszeichen direkt im Quelltext | `\enquote{...}` |
| Markdown-Reste in LaTeX (`**fett**`, `## Titel`, Backticks) | entfernen |

Zu viele kurze Unterabschnitte, Trennlinien und Aufzählungen nennt die deutsche Wikipedia-Seite als eigenes Anzeichen. Ein Gedankengang, der sich in zwei Absätzen erzählen lässt, braucht keine Liste.

## 4. Reste aus dem Chat

Diese Stellen sind die eindeutigsten Anzeichen und dürfen nie im Text landen.

| Rest | Beispiele |
|---|---|
| Anrede und Dienstbereitschaft | „Gerne!", „Natürlich!", „Hier ist …", „Ich hoffe, das hilft", „Lassen Sie mich wissen" |
| Hinweis auf den Wissensstand | „Stand meines Wissens", „bis zu meinem letzten Update" |
| Platzhalter | „[Name einfügen]", „N.N.", „dd.mm.yyyy", „TODO" |
| technische Spuren | `utm_source=chatgpt.com`, `oaicite`, `turn0search0`, `contentReference` |
| erfundene Belege | Quelle, DOI oder URL, die sich nicht öffnen lässt |

Jede neue Quelle wird vor dem Zitieren geöffnet. DOI und URL müssen auflösen, und der zitierte Sachverhalt muss dort stehen.

## 5. Was kein Problem ist

Die Wikipedia führt eine Liste untauglicher Anzeichen. Für diese Arbeit folgt daraus: korrekte Grammatik, förmlicher Ton, Fachwörter und einzelne Überleitungen wie „jedoch" oder „daher" bleiben. Auch lange Sätze sind zulässig, solange jeder Teil etwas aussagt.

## Quellen

- Wikipedia: „Wikipedia:Signs of AI writing", https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Wikipedia: „Signs of AI writing" (Artikel über die Seite), https://en.wikipedia.org/wiki/Signs_of_AI_writing
- Wikipedia: „Wikipedia:Anzeichen für KI-generierte Inhalte", https://de.wikipedia.org/wiki/Wikipedia:Anzeichen_f%C3%BCr_KI-generierte_Inhalte
