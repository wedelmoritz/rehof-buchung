# Fachkonzept – Re:Hof-App (Quartier-Buchung, Hofladen & Verwaltung)

> **Status: Diskussionsgrundlage.** Dieses Dokument beschreibt den Stand des
> Prototyps, nicht beschlossene Regeln. Was davon gilt, entscheiden Genossenschaft,
> Buchungsdelegation und Betriebsleitung. Regeln wie Karma oder der
> Solidaritäts-Pool sind Vorschläge.

| | |
|---|---|
| **Dokument** | Fachkonzept der Re:Hof-App |
| **Stand** | Dezember 2026 – entspricht dem Implementierungsstand bis einschließlich ADR 0113 |
| **Geltungsbereich** | Alle fachlichen Funktionen der App: Buchung, Losverfahren, Tage-Konto, externe Gäste, Hofladen, Rechnungen, Verwaltung, Zugang und Datenschutz |
| **Zielgruppe** | Vorstand, Delegation, Betriebsleitung/Verwaltung, Entwicklung |

> **Hinweis:** Dieses Dokument beschreibt fachliche Regeln, **keine** Rechtsberatung.
> Steuer- und Rechtsthemen (Umsatzsteuer, Kassenrecht, DSGVO, Pflichttexte) sind vor
> dem Go-Live mit Steuer- bzw. Rechtsberatung zu klären (siehe § 17, § 23).

---

## Inhalt

**Teil A – Grundlagen**

1. [Einleitung](#1-einleitung)
2. [Überblick: Module, Akteure und Buchungsjahr](#2-überblick-module-akteure-und-buchungsjahr)

**Teil B – Stammdaten und Regeln**

3. [Mitglieder, Anteile & Tagekontingent](#3-mitglieder-anteile--tagekontingent)
4. [Unterkünfte & Äquivalenzklassen](#4-unterkünfte--äquivalenzklassen)
5. [Buchungsperiode & Lebenszyklus](#5-buchungsperiode--lebenszyklus)
6. [Buchungsregeln](#6-buchungsregeln)

**Teil C – Jahres-Vergabe**

7. [Wunschliste & Entzerrungsphase](#7-wunschliste--entzerrungsphase)
8. [Losverfahren](#8-losverfahren)
9. [Ausgleichsfaktor (Karma)](#9-ausgleichsfaktor-karma)
10. [Losungs-Workflow: Prüfung, Bestätigung, Nacharbeit](#10-losungs-workflow-prüfung-bestätigung-nacharbeit)

**Teil D – Buchen und Aufenthalt**

11. [Spontanbuchung](#11-spontanbuchung)
12. [Buchungen ändern, stornieren & tauschen](#12-buchungen-ändern-stornieren--tauschen)
13. [Tage teilen: Übertragung & Solidaritäts-Pool](#13-tage-teilen-übertragung--solidaritäts-pool)
14. [Sperrzeiten & Umbuchung](#14-sperrzeiten--umbuchung)
15. [Externe Gäste](#15-externe-gäste)

**Teil E – Hofladen und Finanzen**

16. [Hofladen & Dienstleistungen](#16-hofladen--dienstleistungen)
17. [Rechnungen, Zahlung & Steuer](#17-rechnungen-zahlung--steuer)

**Teil F – Gemeinschaft, Kommunikation und Betrieb**

18. [Gemeinschaft, Transparenz & Hilfe](#18-gemeinschaft-transparenz--hilfe)
19. [Benachrichtigungen & Kommunikation](#19-benachrichtigungen--kommunikation)
20. [Verwaltung & Betrieb](#20-verwaltung--betrieb)

**Teil G – Querschnitt**

21. [Zugang & Konten](#21-zugang--konten)
22. [Rollen & Rechte](#22-rollen--rechte)
23. [Recht & Datenschutz](#23-recht--datenschutz)

**Anhang**

- [A. Einstellbare Parameter](#anhang-a-einstellbare-parameter)
- [B. Zeitgesteuerte Abläufe](#anhang-b-zeitgesteuerte-abläufe)
- [C. Glossar](#anhang-c-glossar)
- [D. Offene Punkte & Klärungsbedarf](#anhang-d-offene-punkte--klärungsbedarf)

---

# Teil A – Grundlagen

## 1. Einleitung

### 1.1 Zweck

Dieses Dokument ist die **zentrale Beschreibung der fachlichen Regeln**, wie sie im
Prototyp der Re:Hof-App umgesetzt sind (Status siehe Hinweis oben): *was* gilt, *wie* die Funktionen aus Sicht der Nutzer:innen ablaufen und
*warum* – aus Sicht der Genossenschaft, nicht der Technik. Konkrete Werte
(Tagekontingent, Karma-Schritt, Fristen, Steuersätze …) stehen **hier**; andere
Dokumente verweisen darauf.

### 1.2 Abgrenzung zu anderen Dokumenten

| Dokument | Inhalt |
|---|---|
| **Fachkonzept** (dieses Dokument) | fachliche Regeln und Abläufe |
| [Architecture Decision Records](adr/README.md) | **technische** Entscheidungen und ihre Abwägungen; verweisen bei fachlichen Regeln hierher (`Fachkonzept § …`) |
| [`CLAUDE.md`](../CLAUDE.md) | Landkarte der Umsetzung im Code |
| Hilfeseite der App | Erklärung für Mitglieder in Alltagssprache; zeigt die im Backend eingestellten Werte |
| [`Losverfahren-Spezifikation.md`](../Losverfahren-Spezifikation.md) | ursprüngliche Entscheidungsvorlage für die Genossenschaft (historisch); verbindlich ist der hier beschriebene Stand |
| [`EXTERNE-GAESTE.md`](EXTERNE-GAESTE.md), [`HOFLADEN-KIOSK-KONZEPT.md`](HOFLADEN-KIOSK-KONZEPT.md) | vertiefende Konzepte zu einzelnen Modulen |

### 1.3 Leitprinzipien

1. **Fairness über die Jahre.** Begehrte Zeiten werden nicht nach „Wer zuerst
   klickt" vergeben, sondern per Los; wer leer ausgeht, wird beim nächsten Mal
   bessergestellt (§ 8, § 9).
2. **Ehrlichkeit lohnt sich.** Das Losverfahren ist *strategiesicher*: Taktieren
   bringt keinen Vorteil (§ 8.6).
3. **Nachvollziehbarkeit.** Jede Ziehung ist protokolliert, reproduzierbar und
   nachträglich überprüfbar (§ 8.7); Mitglieder erhalten zu jedem Ergebnis eine
   Begründung (§ 10).
4. **Regeln statt Einzelfallentscheidungen.** Alle Grenzwerte sind im Backend
   einstellbar (Anhang A); die App setzt sie einheitlich durch.
5. **Anzeige ist nicht Regel.** Hinweise, Ampeln und Richtwerte helfen bei der
   Entscheidung, sperren aber nichts. Verbindlich ist allein, was die App beim
   Speichern prüft. Diese Unterscheidung ist in jedem Abschnitt kenntlich gemacht.
6. **Positive Sprache.** Die Oberfläche spricht von „beliebt"/„sehr beliebt",
   nicht von „Konflikt" oder „umkämpft".
7. **Datensparsamkeit.** Nur erheben, was gebraucht wird; anonyme Auswertungen statt
   Namenslisten; automatische Löschfristen (§ 23).

### 1.4 Konventionen

- **Tag = Nacht.** Ein Tag des Kontingents entspricht einer Übernachtung.
- **Zeiträume** werden als *Anreise – Abreise* angegeben. Belegt sind die Nächte ab
  dem Anreisetag bis zur Nacht vor dem Abreisetag; am Abreisetag kann bereits die
  nächste Partei anreisen.
- **Standardwerte** stehen in Klammern, z. B. „Mindestnächte (3)". Sie sind im
  Backend änderbar; Anhang A listet alle Parameter.
- **„Verwaltung"** bezeichnet in diesem Dokument das Betriebsteam
  (Betriebsleitung, BL) mit seinen Rollen; **„Admin"** die technische
  Vollverwaltung (§ 22).

---

## 2. Überblick: Module, Akteure und Buchungsjahr

### 2.1 Fachliche Module

| Modul | Zweck | Wer nutzt es | Abschnitt |
|---|---|---|---|
| Mitglieder & Tage-Konto | Anteile, Tagekontingent, Status | Mitglieder, Verwaltung | § 3 |
| Unterkünfte | Quartiere, Gleichwertigkeit, Saison, Preise | Verwaltung | § 4 |
| Buchungsperiode & Regeln | Jahresablauf, Saison- und Buchungsregeln | Admin | § 5, § 6 |
| Wunschliste & Losverfahren | faire Vergabe der begehrten Zeiten des Folgejahres | Mitglieder, Admin | § 7 – § 10 |
| Spontanbuchung | freie Zeiten buchen („wer zuerst kommt") | Mitglieder | § 11 |
| Buchungsverwaltung | ändern, stornieren, Warteliste, Tausch | Mitglieder | § 12 |
| Tage teilen | Übertragung und Solidaritäts-Pool | Mitglieder | § 13 |
| Sperrzeiten | Reinigung/Reparatur, Umbuchung | Verwaltung | § 14 |
| Externe Gäste | öffentliche Buchung ohne Konto, mit Bezahlung | Gäste, Verwaltung | § 15 |
| Hofladen | Waren und Dienstleistungen, Vor-Ort-Terminal | Mitglieder, Hofladen-Gäste | § 16 |
| Rechnungen & Zahlung | Rechnung, Mahnung, Online-Zahlung, Kontoabgleich | alle Zahlenden, Verwaltung | § 17 |
| Gemeinschaft & Hilfe | Belegungsplan, Gemeinschaftsspiegel, Hilfe, Kontakt | alle Angemeldeten | § 18 |
| Benachrichtigungen | In-App, E-Mail, Push, Rundnachricht | alle | § 19 |
| Verwaltung & Betrieb | Dashboard, Listen, Exporte, Migration | Verwaltung, Admin | § 20 |
| Zugang, Rollen, Datenschutz | Konten, Anmeldung, Rechte, Löschfristen | alle | § 21 – § 23 |

### 2.2 Akteure

| Akteur | Beschreibung |
|---|---|
| **Mitglied** (aktiv) | Person mit Login und Mitglieds-Anteil; bucht, wünscht, kauft ein |
| **Tandem-Partner:in** | Mitglied, das sich einen Anteil mit anderen teilt (§ 3.1) |
| **Passives Mitglied** | darf sich anmelden und einkaufen, aber nicht neu buchen (§ 3.6) |
| **Hofladen-Gast** | Konto ohne Anteil, nur zum Einkaufen am Hofladen-Terminal (§ 16.5) |
| **Externer Gast** | Person ohne Konto; bucht öffentlich und verwaltet die Buchung per persönlichem Link (§ 15) |
| **Verwaltung** | Betriebsteam mit einer oder mehreren Verwaltungsrollen (§ 22) |
| **Admin** | technische Vollverwaltung (Stammdaten, Regeln, Losung) |
| **Reinigungsteam** | erhält Reinigungslisten per E-Mail; kein eigener Zugang |
| **Öffentlichkeit** | sieht Externen-Buchung, Impressum, Datenschutz, AGB |

### 2.3 Das Buchungsjahr im Überblick

Ein Buchungsjahr wird über **zwei Wege** vergeben:

1. **Jahres-Losung** (Herbst des Vorjahres): Mitglieder tragen Wünsche ein; die
   begehrten Zeiten werden fair ausgelost. Höchstens die **Hälfte** des
   Tagekontingents läuft über diesen Weg.
2. **Spontanbuchung** (ganzjährig ab Freigabe): Alles, was danach frei ist, wird
   nach dem Prinzip „wer zuerst bucht" vergeben.

```
Wünsche offen ──► Entzerrungsphase ──► Losung ──► Prüfung ──► Veröffentlichung ──► freie Buchung ──► Ende
  (§ 7)              (§ 7.8)            (§ 8)     (§ 10)        (§ 10)              (§ 11)
```

---

# Teil B – Stammdaten und Regeln

## 3. Mitglieder, Anteile & Tagekontingent

### 3.1 Begriffe

| Begriff | Bedeutung |
|---|---|
| **Mitglieds-Anteil** | Ein Genossenschaftsanteil mit einer Vielleben-eG-Nummer und einem **Jahres-Tagekontingent**. Art: **Voll-Mitglied** oder **Teil-Mitglied (Tandem)**. |
| **Mitglied (Nutzer-Konto)** | Die buchende Person: Login, Anzeigename, Profil- und Rechnungsdaten, Ausgleichsfaktor. Buchungen, Wünsche und Rechnungen hängen hier. |
| **Tage-Anteil** | Verknüpfung Mitglied ↔ Anteil mit einer festen Zahl an Tagen (ganze Tage, keine halben). |

- Ein Anteil kann von **mehreren** Mitgliedern geteilt werden (**Tandem/Trio**); die
  Tage-Anteile ergeben zusammen das Kontingent des Anteils.
- Ein Mitglied kann **mehreren** Anteilen angehören (z. B. zwei Tandems); sein
  Kontingent ist dann die **Summe** seiner Tage-Anteile. Einen Deckel für die Summe
  gibt es bewusst nicht.
- **Ohne Tage-Anteil kann niemand buchen.** Legt die Verwaltung ein buchendes
  Mitglied ohne Anteil an, entsteht automatisch ein eigener voller Anteil (50 Tage);
  die eG-Nummer wird nachgetragen.

### 3.2 Tagekontingent

- Ein **voller Anteil** umfasst **50 Tage pro Kalenderjahr**.
- Bei der Zuordnung eines neuen Kontos mitten im Jahr schlägt die App ein
  **anteiliges** Kontingent für den Rest des Jahres vor; die Verwaltung kann es
  anpassen.
- **Kein Übertrag ins Folgejahr.** Das Kontingent gilt je Kalenderjahr frisch.
- Eine Buchung wird **dem Jahr ihrer Anreise** zugerechnet (auch wenn sie über den
  Jahreswechsel reicht).
- Es zählen nur **bestätigte** Buchungen; vorläufige Los-Zuteilungen (§ 10) noch nicht.

### 3.3 Wunsch-Budget

Über die Jahres-Losung wird höchstens **die Hälfte des Tagekontingents, abgerundet**,
vergeben (50 → 25, 25 → 12). Das Wunsch-Budget wird immer aus dem Kontingent
abgeleitet und nicht separat gepflegt. Der Rest steht für die Spontanbuchung zur
Verfügung.

### 3.4 Wirksames Jahreskontingent

Das tatsächlich verfügbare Kontingent eines Jahres ergibt sich aus:

```
  Summe der eigenen Tage-Anteile
+ erhaltene Tage-Übertragungen            (§ 13.1)
− abgegebene Tage-Übertragungen           (§ 13.1)
+ Entnahmen aus dem Solidaritäts-Pool     (§ 13.2)
− Spenden in den Solidaritäts-Pool        (§ 13.2)
+ Ausgleichstage der Verwaltung           (§ 14.3)
− kurzfristig verwirkte Tage              (§ 12.4)
= wirksames Jahreskontingent
− bestätigte Buchungen des Jahres
= verbleibende Tage
```

Die verbleibenden Tage sind auf Übersicht, Buchungs- und Wunschseite jederzeit
sichtbar.

### 3.5 Zurechnung zu einem Anteil

Jede Buchung und jeder Wunsch wird einem **Mitglieds-Anteil** zugerechnet (bei nur
einem Anteil automatisch; bei mehreren wählt das Mitglied, sonst gilt der größte).
Das hat eine wichtige Folge:

- **Saison-Grenzen** (Parallel-Limit, Aufenthaltsdeckel, § 6.1) gelten **je Anteil** –
  Tandem-Partner teilen sich diese Grenzen.
- Das **Tagekontingent** und das **Wunsch-Budget** gelten dagegen **je Person**.
- Im **Losverfahren** ist jede Person eine eigene Los-Partei (§ 8.2).

### 3.6 Mitgliedsstatus

Der Status ist **datumsgesteuert** („passiv ab", „ausgeschieden ab"):

| Status | Anmeldung & Hofladen | Neue Buchungen / Wünsche / Losung | Bestehende Buchungen |
|---|---|---|---|
| **aktiv** | ja | ja | bleiben |
| **passiv** | ja | **nein** | bleiben; „Meine Buchungen" nur sichtbar, wenn welche bestehen |
| **ausgeschieden** | **nein** (Konto deaktiviert) | nein | müssen vorher gelöst sein |

- Ein täglicher Lauf vollzieht den Übergang zum Ausscheide-Datum (Konto aus).
- **Ausscheide-Ablauf:** erst „passiv ab", dann „ausgeschieden ab" setzen. Liegt das
  Ausscheide-Datum **vor** bestehenden Buchungen, muss das Löschen dieser Buchungen
  ausdrücklich freigegeben werden – sonst wird das Datum abgelehnt.
- Passive Mitglieder nehmen an der Losung **nicht** teil, auch wenn sie vorher
  Wünsche eingetragen haben. Sie dürfen Tage in den Solidaritäts-Pool **spenden**,
  aber nicht entnehmen, und können keine Tage empfangen.
- Die Verwaltung erhält eine Vorwarnung vor anstehenden Passivierungen/Ausscheiden
  (§ 19.2).

---

## 4. Unterkünfte & Äquivalenzklassen

### 4.1 Merkmale einer Unterkunft (Quartier)

| Merkmal | Bedeutung |
|---|---|
| Name, Beschreibung, Größe | Anzeige |
| **Personenrahmen** (min./max.) | für wie viele Personen die Unterkunft ausgelegt ist (§ 6.3) |
| **barrierearm/-frei** | Filter bei der Suche; wird bei Ausweich-Hinweisen berücksichtigt |
| **Gebäude** | organisatorische Gruppierung, z. B. „Stallgebäude"; Bänder im Belegungsplan |
| **Für Gruppen zuerst anbieten** | Gruppen (§ 6.3) sehen diese Unterkünfte oben – nur Reihenfolge, keine Sperre |
| **Reihenfolge im Belegungsplan** | an die gewohnte Reihenfolge angelehnt |
| **aktiv** | inaktive Unterkünfte sind nicht buchbar und nehmen nicht an der Losung teil |
| **Äquivalenzklasse** | Gruppe gleichwertiger Unterkünfte (§ 4.2) |
| **Saison** (optional) | jährlicher Buchbarkeitszeitraum (§ 4.3) |
| **Für externe Gäste buchbar**, Preise | § 4.4, § 15 |
| **Zielauslastung**, **in Auslastungsquote einbeziehen** | Kennzahlen (§ 4.5) |

### 4.2 Äquivalenzklassen

Eine **Äquivalenzklasse** fasst **gleichwertige** Unterkünfte zusammen. Die Losung
darf innerhalb einer Klasse auf eine gleichwertige Unterkunft **ausweichen**, bevor
ein Wunsch als verloren gilt (§ 8.4). Welche Unterkünfte gleichwertig sind, ist eine
**Wert-Entscheidung der Genossenschaft** und wird im Backend gepflegt – keine
Programmlogik. Auch die Beliebtheits-Anzeige beim Wünschen misst die Nachfrage je
Klasse (§ 7.5).

### 4.3 Quartier-Saison

Eine Unterkunft kann einen **jährlich wiederkehrenden Buchbarkeitszeitraum** haben
(z. B. 01.05.–30.09.; auch über den Jahreswechsel möglich). Leer = ganzjährig.

- Außerhalb ihrer Saison ist eine Unterkunft **für niemanden** buchbar – weder
  spontan noch per Wunsch noch extern.
- Ein Wunsch oder eine Buchung muss **vollständig** in der Saison liegen.
- In der Auswahl erscheinen nicht buchbare Unterkünfte **ausgegraut mit Grund**
  („Nur saisonal buchbar (01.05.–30.09.)") statt zu verschwinden.

### 4.4 Preise für externe Gäste

Für externe Gäste gilt ein **Basispreis pro Nacht** (brutto). Zusätzlich können
**saisonale Preise** hinterlegt werden (jährlich wiederkehrend, z. B. „Hochsaison").
Der Preis wird **Nacht für Nacht** bestimmt: fällt eine Nacht in einen
Saisonpreis-Zeitraum, gilt dieser, sonst der Basispreis. Mitglieder zahlen keine
Übernachtungspreise – sie verbrauchen Tage.

### 4.5 Auslastung

- **Auslastung** = gebuchte Unterkunfts-Nächte ÷ mögliche Unterkunfts-Nächte.
- Flächen wie Camping oder Gemeinschaftsräume können **aus der Quote
  herausgenommen** werden; buchbar bleiben sie.
- Optional je Unterkunft eine **Zielauslastung** in Prozent; die Verwaltung sieht
  dann eine Ampel: 🟢 ab Ziel · 🟡 bis 20 Prozentpunkte darunter · 🔴 darunter.

---

## 5. Buchungsperiode & Lebenszyklus

### 5.1 Grundsatz

- **Je Buchungsjahr genau eine Buchungsperiode.**
- Die Periode vereint die **Jahres-Losung** und den **frei buchbaren Zeitraum** des
  Jahres und steuert über ihren **Status**, was gerade möglich ist.
- Einschränkungen für einzelne Unterkünfte laufen nicht über eigene Perioden,
  sondern über die Quartier-Saison (§ 4.3).

### 5.2 Termine einer Periode

| Termin | Bedeutung |
|---|---|
| **Wünsche ab** | Beginn des Wunsch-Fensters |
| **Wünsche bis** | Frist zum Eintragen = Beginn der Entzerrungsphase. Leer = Losdatum − Entzerrungstage (7) |
| **Entzerrungsphase (Tage)** | optional abweichende Länge für diese Periode |
| **Losung am** | Zeitpunkt der automatischen Ziehung |
| **Buchbar ab / bis** | frei buchbarer Zeitraum; „ab" darf vor dem 1.1. des Jahres liegen |

### 5.3 Status und Lebenszyklus

| Status | Was ist möglich |
|---|---|
| **Entwurf** | nichts für Mitglieder sichtbar |
| **Wünsche offen** | Wünsche eintragen, ändern, umsortieren, löschen |
| **Entzerrungsphase** | Frist vorbei, Wünsche weiter **anpassbar** (§ 7.8) |
| **Zur Auslosung freigegeben** | Rückfallzustand nach einer zurückgenommenen Losung; erneut ziehbar |
| **Auslosung zur Prüfung** | Losung gelaufen, Ergebnis **vorläufig und unsichtbar** (§ 10) |
| **Auslosung bestätigt** | Ergebnis veröffentlicht |
| **Freie Bebuchbarkeit** | Spontanbuchung im Zeitraum möglich (§ 11) |
| **Beendet** | Zeitraum vorbei |
| **Unterbrochen** | manuelle Sperre; der Automatismus pausiert |

```mermaid
stateDiagram-v2
    [*] --> Entwurf
    Entwurf --> WuenscheOffen: „Wünsche ab" erreicht
    WuenscheOffen --> Entzerrungsphase: Frist zum Eintragen erreicht
    Entzerrungsphase --> Pruefung: „Losung am" erreicht → Ziehung
    Pruefung --> Bestaetigt: Admin bestätigt
    Pruefung --> ZurAuslosung: Admin nimmt zurück
    ZurAuslosung --> Pruefung: erneute Ziehung
    Bestaetigt --> FreieBuchung: „Buchbar ab" erreicht
    FreieBuchung --> Beendet: „Buchbar bis" erreicht
```

**Automatik:** Ein Hintergrundlauf (alle 15 Minuten) leitet den Status aus den Terminen
ab und schaltet **nur vorwärts** – nie zurück, nie über eine manuelle Sperre hinweg
und **nie automatisch aus „Auslosung zur Prüfung" heraus**: Die Veröffentlichung ist
immer eine bewusste Handlung (§ 10).

### 5.4 Losung und buchbarer Zeitraum sind entkoppelt

Die Losung ist **nicht** an den frei buchbaren Zeitraum gebunden: Sie vergibt das
Folgejahr im Voraus, **bevor** dessen Zeitraum auf „Freie Bebuchbarkeit" steht. Die
Spontanbuchung ist dagegen **nur** im Status „Freie Bebuchbarkeit" und nur innerhalb
von *Buchbar ab – bis* möglich.

---

## 6. Buchungsregeln

### 6.1 Saison-Regeln

Saison-Regeln gelten **jährlich wiederkehrend** (Tag/Monat ohne Jahr) und können je
Zeitraum **drei Grenzen** kombinieren (leer = keine Grenze):

| Regel | Bedeutung | Beispiel |
|---|---|---|
| **Mindestnächte** | kürzere Aufenthalte sind nicht buchbar; die strengste berührte Regel gilt | Juli/August: 7 |
| **Parallel-Limit** | höchstens so viele Wohneinheiten **gleichzeitig je Anteil** | Schulferien/Feiertage: 2 |
| **Aufenthaltsdeckel** | höchstens so viele **Einheiten-Nächte je Anteil** im Zeitraum | Sommerferien: 14 |

*Einheiten-Nächte:* Jede Buchung belegt eine Einheit; gezählt werden die Nächte im
Zeitraum. „Zwei Wochen in einer Einheit" (14) und „eine Woche in zwei Einheiten"
(7 + 7) erreichen beide den Deckel von 14.

### 6.2 Schulferien

Schulferien (z. B. Berlin) werden jährlich wiederkehrend gepflegt und **im Kalender
angezeigt**. Sind bei Schulferien Regelfelder gesetzt, wirken sie **wie eine
Saison-Regel**; ohne Regelfelder sind sie reine Anzeige.

### 6.3 Globale Buchungsrichtlinien

| Richtlinie | Regel |
|---|---|
| **Mindestnächte** (3) | gilt, wenn keine Saison-Regel Strengeres vorgibt |
| **Spontan-Vorausfrist** (7 Tage) | eine Spontanbuchung muss mindestens so viele Tage vor der Anreise erfolgen. 0 = keine Frist |
| **Lückenfüllung** (an) | Füllt eine Buchung eine freie Lücke **exakt** aus – die Nacht davor und die Nacht danach sind belegt oder nicht buchbar –, entfallen **Mindestnächte und Vorausfrist**. Parallel-Limit und Deckel gelten weiter. So lassen sich kurze Lücken immer füllen, auch kurzfristig. |
| **Personenzahl außerhalb des Rahmens** (erlaubt) | Eine Unterkunft darf für **mehr oder weniger** Personen gebucht werden, als sie ausgelegt ist – aber **nur, wenn keine passende Unterkunft mehr frei ist**. Wer eine barrierefreie Unterkunft bucht, wird dabei nur auf andere **barrierefreie** Unterkünfte verwiesen. Die Buchung wird deutlich als „kleiner als eure Gruppe" bzw. „größer als nötig" markiert. |
| **Gruppe ab** (6 Personen) | Gruppen bekommen die als „für Gruppen" markierten Unterkünfte zuerst angezeigt – nur Reihenfolge. |

### 6.4 Freischaltung (Schnittmenge)

Ein Zeitraum ist für Mitglieder nur buchbar, wenn **beide** Bedingungen erfüllt sind:

1. Er liegt im **frei buchbaren Zeitraum** einer Periode im Status „Freie
   Bebuchbarkeit", **und**
2. er liegt vollständig in der **Saison der Unterkunft**.

### 6.5 Richtwerte und Rücksichts-Hinweise (nur Anzeige)

Richtwerte sind **Orientierung, keine Sperre**. Sie erscheinen auf Übersicht,
Buchungs- und Wunschseite:

| Richtwert | Art | Standard |
|---|---|---|
| **Winter** (Oktober–März) | **Mindestwert**: so viele Tage sollten ins Winterhalbjahr fallen, damit sich die Nutzung übers Jahr verteilt | 20 Tage |
| **Wochenenden** | **Höchstwert**: so viele Wochenenden je Jahr gelten als fair; beim Annähern erscheint ein Hinweis. Ein Wochenende zählt einmal, auch wenn Freitag und Samstag gebucht sind. | 9 |

**Bezugsgröße** (für beide Werte umschaltbar): *pro vollem Anteil* (Standard; bei
Tandem/Trio anteilig nach Tagen) oder *pro Mitglied* (jede Person der volle Wert).

**Begehrte Zeiten** (Schulferien sowie Feiertage/Brückentage mit Parallel-Limit):
Beim Buchen und Wünschen erscheint ein sanfter **Rücksichts-Hinweis**.

**Selbstverpflichtung:** „Nur zur eigenen Nutzung / keine Weitergabe an Externe ohne
Mitglied vor Ort" ist technisch nicht prüfbar und steht als Richtschnur auf der
Hilfeseite.

### 6.6 Wo welche Regel greift

| Regel | Wunsch eintragen | Losung | Spontanbuchung | Buchung ändern | Externe Gäste |
|---|---|---|---|---|---|
| Quartier-Saison | ✔ | ✔ (sonst nicht teilnahmeberechtigt) | ✔ | ✔ | ✔ |
| Freischaltung der Periode | – | – (bewusst) | ✔ | ✔ (hinzukommende Nächte) | – (eigene Regeln, § 15) |
| Mindestnächte | ✔ | ✔ | ✔ (außer Lückenfüllung) | ✔ (außer Lückenfüllung) | wie intern oder eigener Wert |
| Aufenthaltsdeckel für eine einzelne Buchung | ✔ | ✔ | ✔ | – ¹ | – |
| Parallel-Limit / Deckel über mehrere Buchungen | – | ✔ (innerhalb der Ziehung) | ✔ | – ¹ | – |
| Spontan-Vorausfrist | – | – | ✔ (außer Lückenfüllung) | – | eigener Vorlauf |
| Tagekontingent | – (über-wünschen erlaubt) | Wunsch-Budget | ✔ | ✔ (nur Mehr-Nächte) | – |
| Personenrahmen | – | – | ✔ (Kopplung „nichts Passendes frei") | ✔ (Richtlinie) | nur Höchstzahl |

¹ Siehe Anhang D, Punkt 3.

---

# Teil C – Jahres-Vergabe

## 7. Wunschliste & Entzerrungsphase

### 7.1 Zweck

Über die Wunschliste melden Mitglieder **gleichzeitig** ihre Wünsche für das
Folgejahr an. Die Reihenfolge des Eintragens spielt **keine** Rolle – entschieden
wird später per Los (§ 8).

### 7.2 Wünsche eintragen

- **Wer:** aktive Mitglieder mit Tage-Anteil.
- **Wann:** im Status „Wünsche offen" und in der Entzerrungsphase.
- **Was:** ein Wunsch = **eine konkrete Unterkunft + ein Zeitraum**. Die
  Personenzahl wird erst nach der Losung angegeben (§ 10.5).
- **Verbindlich ab dem Eintragen.** Jeder eingetragene Wunsch nimmt an der Losung
  teil; ein separates „Einreichen" gibt es nicht.
- **Priorität** = Position in der eigenen Liste (1 = wichtigster Wunsch). Wünsche
  lassen sich umsortieren, ändern (Zeitraum/Unterkunft, die Priorität bleibt) und
  löschen.
- Eingabe per Kalender oder **„mit eigenen Worten"** (§ 11.6).

**Prüfungen beim Eintragen** (der Wunsch wird sonst abgelehnt):

1. Mitglied aktiv, Periode in einer Wunsch-Phase.
2. Gültiger Zeitraum; Unterkunft **durchgängig in ihrer Saison**.
3. **Mindestnächte** und Aufenthaltsdeckel für diesen einzelnen Wunsch (§ 6.1).
4. **Keine exakte Doppelung** (gleiche Unterkunft, exakt gleicher Zeitraum).
5. Optionale **Höchstzahl an Wünschen je Periode** (Standard 0 = unbegrenzt,
   damit Rückfall-Wünsche möglich bleiben).

**Nicht** geprüft werden beim Eintragen das Wunsch-Budget und das Parallel-Limit:
**Über-Wünschen ist ausdrücklich erlaubt** und sinnvoll (Rückfall-Wünsche). Die
Losung hört bei einer Partei auf zuzuteilen, sobald ihr Wunsch-Budget erreicht ist
(§ 8.4).

### 7.3 Überlappende eigene Wünsche

Überlappende Wünsche (auch für dieselbe Unterkunft) sind **erlaubt**; die App weist
darauf hin. Fachlich wichtig: Werden mehrere überlappende Wünsche zugeteilt, kann ein
Mitglied **mehrere Unterkünfte gleichzeitig** erhalten – sofern keine Saison-Regel
mit Parallel-Limit greift und das Wunsch-Budget reicht (siehe Anhang D, Punkt 1).

### 7.4 Wunsch-Übersicht

Die Wunschliste hat zwei Reiter: **„Meine Wünsche"** und **„Neue Wünsche
eintragen"**. Die Übersicht zeigt Anzahl, Tage, Wunsch-Budget und den eigenen
Ausgleichsfaktor sowie eine **Handlungsbedarf-Ampel**:

| Zustand | Ampel |
|---|---|
| noch kein Wunsch | ⚠️ Warnung |
| Wunsch-Tage unter bzw. deutlich über dem Budget | 🟡 Hinweis |
| eigene Wünsche überlappen sich | 🔴 bitte prüfen |

### 7.5 Entscheidungshilfen beim Eintragen (nur Anzeige)

Alle Hilfen sind **Anzeige** und greifen nicht in die Losung ein. Wer ihnen folgt und
in weniger gefragte Zeiten ausweicht, verbessert die Chancen für alle.

| Hilfe | Inhalt |
|---|---|
| **Beliebtheits-Ampel im Kalender** | Nachfrage **im Verhältnis zur Kapazität** der Äquivalenzklasse: **frei** (keine anderen Wünsche) · **etwas gefragt** (Nachfrage unter Kapazität) · **beliebt** (etwa gleich) · **sehr beliebt** (mehr als das 1,5-Fache) |
| **Kandidaten-Reihenfolge** | passende Unterkünfte mit **geringer Beliebtheit zuerst** („beste Chance zuerst") |
| **Entzerrungs-Barometer** | anonymer Gemeinschaftswert: Anteil aller Wünsche in sehr beliebten Zeiträumen (unter 20 % gut, unter 40 % mittel, sonst hoch) |
| **Nachfrage-Überblick** | anonyme Heatmap Unterkunft × Monat |
| **„Wo ist noch frei?"** | in gefragten Wochen die noch freien gleichwertigen Klassen |
| **Richtwerte & Rücksichts-Hinweis** | Winter/Wochenenden, begehrte Zeiten (§ 6.5) |

**Je eingetragenem Wunsch** (aufklappbar unter „Details & Aktionen"):

| Angabe | Inhalt |
|---|---|
| **Nachfrage** | Zahl anderer Mitglieder mit überlappendem Wunsch für dieselbe Unterkunft: keine · wenige (1–2) · beliebt (3–4) · sehr beliebt (5+) – ohne Prozentzahl |
| **Los-Chance** | qualitative Prognose (§ 8.8): **gut** · **offen** · **knapp**, mit Grund: „stark nachgefragt" oder – ohne Mitbewerber – „eigene Reihenfolge/Anzahl" |
| **Alternativen** | bei sehr beliebten Wünschen: ein leicht verschobener Zeitraum für dieselbe Unterkunft und/oder eine gleichwertige, weniger gefragte Unterkunft zur gleichen Zeit – anklickbar |
| **Wunsch-Nachbarn** | Mitglieder mit überlappendem Wunsch für **dieselbe** Unterkunft, für private Absprachen: Anzeigename immer; Telefon und E-Mail jeweils, sofern nicht im Profil verborgen (Standard: sichtbar). Die Absprache findet außerhalb der App statt. |

### 7.6 Frist und Erinnerung

- Die **Frist zum Eintragen** steht konkret auf der Übersicht (Chip) und auf der
  Wunschliste (Banner). Wer noch nichts eingetragen hat, sieht einen Warn-Chip.
- Die App erinnert **zweistufig** (7 und 2 Tage vor der Frist) automatisch **nur**
  die buchungsberechtigten Mitglieder, die **noch keinen Wunsch** eingetragen haben
  (In-App, Push, E-Mail). Jede Stufe wird je Periode genau einmal versendet.

### 7.7 Verwaltung

- **Wunsch-Export** (vor und nach der Entzerrung) für die Planung.
- **Wunsch nachtragen** für Mitglieder, die es vergessen haben (auch in der
  Entzerrungsphase); es gelten dieselben Prüfungen, der Eintrag wird mit dem
  Namen der Verwaltungsperson protokolliert.

### 7.8 Entzerrungsphase

Zwischen der Frist zum Eintragen und der Losung liegt die **Entzerrungsphase**
(Standard 7 Tage):

- Mitglieder sehen die Nachfrage und können ihre Wünsche **anpassen**, um
  begehrten Zeiten auszuweichen (z. B. Anreise einen Tag verschieben, gleichwertige
  weniger gefragte Unterkunft wählen). Neue Wünsche bleiben möglich.
- **24 Stunden vor der Losung friert die angezeigte Nachfrage/Prognose ein**;
  Änderungen zählen aber **bis zur Ziehung**. Kommuniziert werden zwei Marken:
  „Nachfrage sichtbar bis …" und „Änderungen möglich bis …".
- Es gibt bewusst **keine harte Sperre**: Da das Verfahren strategiesicher ist,
  verschafft spätes Ändern keinen Vorteil.

---

## 8. Losverfahren

### 8.1 Ziel und Grundidee

Das Losverfahren vergibt die Wünsche eines Buchungsjahres **fair, strategiesicher
und nachprüfbar**. Fachlich ist es eine **gewichtete Zufallsreihenfolge im
Runden-Prinzip** (gewichtete *Random Serial Dictatorship* mit Ausweich-Logik):

> Einmal wird eine zufällige Reihenfolge aller Parteien gezogen – Verlierer der
> Vorjahre haben dabei leicht bessere Chancen auf einen vorderen Platz. Dann wird
> **rundenweise** zugeteilt, wie beim Mannschaftswählen: In jeder Runde erhält jede
> Partei **höchstens eine** Zuteilung – ihren wichtigsten Wunsch, der noch erfüllbar
> ist. So kann niemand alle begehrten Termine auf einmal einsammeln.

### 8.2 Teilnahme und Eingaben

| Eingabe | Regel |
|---|---|
| **Los-Parteien** | jede **Person** (Mitglied), nicht der Anteil. Tandem-Partner losen einzeln. |
| **Wünsche** | alle eingetragenen Wünsche der Periode von **aktiven** Mitgliedern, deren Unterkunft **aktiv** und im ganzen Zeitraum **in Saison** ist. Wünsche passiver Mitglieder entfallen. |
| **Reihenfolge je Partei** | nach Priorität (bei Gleichstand nach Anreise) |
| **Gewicht** | der Ausgleichsfaktor (Karma) der Partei (§ 9) |
| **Wunsch-Budget** | je Partei die Hälfte ihres Kontingents (§ 3.3) |
| **Gleichwertigkeit** | Äquivalenzklassen der Unterkünfte (§ 4.2) |
| **Regeln** | Mindestnächte, Parallel-Limit und Aufenthaltsdeckel der Saison-Regeln, je Anteil (§ 6.1) |
| **Zufalls-Startwert (Seed)** | vorab festgelegt und per Prüfsumme veröffentlicht (§ 8.7) |

### 8.3 Schritt 1 – Reihenfolge ziehen

- Die Reihenfolge aller Parteien wird **einmal je Losung** gezogen und gilt für
  **alle Runden** unverändert.
- Die Ziehung ist **gewichtet**: Der Ausgleichsfaktor wirkt wie zusätzliche Lose.
  Für zwei Parteien A und B gilt: Die Wahrscheinlichkeit, dass A vor B gezogen wird,
  beträgt **Faktor A ÷ (Faktor A + Faktor B)**.

  | Faktor A | Faktor B | A vor B |
  |---|---|---|
  | 1,0 | 1,0 | 50,0 % |
  | 1,1 | 1,0 | 52,4 % |
  | 1,2 | 1,0 | 54,5 % |
  | 1,5 | 1,0 | 60,0 % |

- Die Ziehung ist über den Seed **reproduzierbar**: gleicher Seed und gleiche
  Eingaben ergeben exakt dasselbe Ergebnis.

### 8.4 Schritt 2 – Rundenweise Zuteilung

In jeder Runde wird die Reihenfolge von vorn nach hinten durchlaufen. Ist eine Partei
an der Reihe, prüft das Verfahren ihren **nächsten noch offenen Wunsch**:

1. **Wunsch-Budget überschritten?** Würde der Wunsch das Wunsch-Budget übersteigen →
   **übersprungen** (kein Verlust, kein Karma).
2. **Saison-Grenze verletzt?** Würde der Wunsch zusammen mit den in **dieser** Losung
   bereits zugeteilten Zeiträumen desselben Anteils Mindestnächte, Parallel-Limit
   oder Aufenthaltsdeckel verletzen → **übersprungen** (kein Verlust, kein Karma).
3. **Wunsch-Unterkunft frei?** → **Zuteilung**.
4. **Sonst: gleichwertige Unterkunft frei?** Die anderen Unterkünfte derselben
   Äquivalenzklasse werden in der Reihenfolge des Belegungsplans geprüft; die erste
   freie wird zugeteilt → **Zuteilung per Ausweichquartier**.
5. **Sonst:** In der ganzen Klasse ist im Zeitraum nichts mehr frei → **echter
   Verlust**.

Ein **Übersprung oder Verlust kostet die Partei nicht ihren Zug**: Das Verfahren
prüft **in derselben Runde** sofort ihren nächsten Wunsch – bis eine Zuteilung
gelingt oder die Liste erschöpft ist. Mit **einer** Zuteilung ist der Zug der Partei
in dieser Runde beendet.

Die Runden laufen, bis alle Wunschlisten abgearbeitet sind. Was danach frei ist,
fällt in die Spontanbuchung.

```mermaid
flowchart TD
    A[Partei ist an der Reihe:<br/>nächster offener Wunsch] --> B{Wunsch-Budget<br/>reicht?}
    B -- nein --> S1[Übersprung<br/>kein Verlust, kein Karma] --> A
    B -- ja --> C{Saison-Grenzen<br/>eingehalten?}
    C -- nein --> S2[Übersprung<br/>kein Verlust, kein Karma] --> A
    C -- ja --> D{Wunsch-Unterkunft<br/>frei?}
    D -- ja --> Z[Zuteilung<br/>Zug beendet]
    D -- nein --> E{Gleichwertige<br/>Unterkunft frei?}
    E -- ja --> Z2[Zuteilung per Ausweichquartier<br/>Zug beendet]
    E -- nein --> V[Echter Verlust] --> A
```

*Korrektheitshinweis:* Innerhalb einer Losung wird Belegung nur hinzugefügt, nie
freigegeben. Was im Moment der Prüfung nicht erfüllbar ist, wird es auch später nicht
mehr – Verluste und Übersprünge dürfen daher sofort entschieden werden.

### 8.5 Ergebnisarten

| Ergebnis | Bedeutung | Wirkung auf Karma | Erklärung an das Mitglied |
|---|---|---|---|
| **Zuteilung** | Wunsch-Unterkunft im Wunschzeitraum | Reset, falls umkämpft (§ 9) | „bekommen" |
| **Ausweichquartier** | gleichwertige Unterkunft im Wunschzeitraum; zählt als erfüllt | wie Zuteilung | „gleichwertiges Ausweichquartier – Wunsch war schon belegt" |
| **Echter Verlust** | ganze Klasse im Zeitraum belegt | + Schritt | „ganze gleichwertige Quartiersgruppe belegt" |
| **Budget-Übersprung** | Wunsch-Budget ausgeschöpft | keine | „Wunsch-Tagebudget erreicht – zählt nicht negativ" |
| **Regel-Übersprung** | Saison-Grenze erreicht | keine | „Saison-Regel – zählt nicht negativ" |

**Umkämpft** ist eine Zuteilung, wenn mindestens **eine andere Partei** einen Wunsch
für eine Unterkunft **derselben Äquivalenzklasse** in einem **überlappenden
Zeitraum** eingetragen hatte. Die Mitglieds-Nachricht spricht dann von „sehr beliebt
– das Los hat für dich entschieden".

### 8.6 Eigenschaften

**Strategiesicherheit – Tricksen lohnt sich nicht.** Die ehrliche Angabe der wahren
Wünsche ist für jede Partei *immer mindestens so gut* wie jeder Trick, egal was die
anderen tun. Der Grund: Die Wunschliste bestimmt nur, **was** man nimmt, wenn man an
der Reihe ist – nicht, **wann** man dran ist. Das entscheidet allein das Los (plus
Karma).

- *„Ich setze einen unrealistischen Premium-Wunsch nach vorn."* Bringt nichts: ist
  er weg, rückt der nächste Wunsch nach – und wird er doch zugeteilt, verbraucht er
  Wunsch-Budget.
- *„Ich verstecke meinen Lieblingswunsch hinter ‚sicheren' Wünschen."* Schadet: Ob
  man ihn bekommt, hängt nur davon ab, ob er frei ist, wenn man dran ist.
- Übersprünge wegen Budget oder Saison-Grenze bringen **kein** Karma – so lohnt auch
  absichtliches Über-Wünschen nicht.

Diese Eigenschaft ist automatisiert über alle möglichen Reihenfolgen getestet und
muss bei jeder Änderung erhalten bleiben.

**Weitere Eigenschaften**

- **Keine Verschwendung:** Ein Wunsch geht nur verloren, wenn in seiner ganzen
  Äquivalenzklasse nichts mehr frei ist.
- **Gleichbehandlung:** Parteien mit gleichem Faktor haben statistisch dieselbe
  Chance (§ 8.9).
- **Nachvollziehbarkeit:** Jede Losung erzeugt ein Ziehungsprotokoll (Reihenfolge,
  jede Zuteilung/jeder Verlust/Übersprung je Runde, neue Faktoren).

**Bewusste Grenzen**

- Die Losung betrachtet **nur die Wünsche dieser Ziehung**. Saison-Grenzen werden
  gegen die in dieser Losung zugeteilten Zeiträume geprüft, nicht gegen sonstige
  Buchungen.
- Wünsche haben keine Personenzahl; die Eignung der Unterkunft verantwortet das
  Mitglied beim Wünschen.

### 8.7 Verifizierbarkeit (Commit-Reveal)

Der Zufall ist **nicht manipulierbar**:

1. Sobald die Wünsche öffnen, legt das System einen kryptografisch sicheren Seed
   fest und **veröffentlicht nur dessen Prüfsumme** (SHA-256) auf der Wunschliste.
2. Die Ziehung verwendet **immer** genau diesen Seed.
3. Nach der Bestätigung wird der **Seed offengelegt** (Ergebnisseite).
4. Jede:r kann die Prüfsumme nachbilden und das Ergebnis mit dem offenen Verfahren
   nachrechnen. Die Verwaltung kann per Prüfbefehl bestätigen, dass Prüfsumme und
   Neuberechnung exakt zum gespeicherten Ergebnis passen und dass die Prüfsumme vor
   der Frist feststand.

Damit ist belegt, dass der Zufall **vor** den endgültigen Einträgen feststand und
niemand ihn zugunsten Einzelner wählen konnte.

### 8.8 Prognose der Gewinnchance

Während der Wunsch-Phasen schätzt die App je Wunsch die Chance, indem sie die **echte
Losung 200-mal mit Zufalls-Seeds** probeweise durchrechnet (inkl. Karma, Ausweichen,
Budget und Saison-Grenzen). Angezeigt wird nur ein Band: **gut** (ab 75 %),
**offen** (ab 40 %), **knapp** (darunter). Der echte Los-Seed wird dafür **nie**
verwendet. Die Prognose ist eine Orientierung, keine Zusage.

### 8.9 Fairness-Nachweis

Eine für alle Mitglieder einsehbare Seite belegt per **Monte-Carlo-Simulation**
(viele tausend Ziehungen), dass

- **gleich gestellte Mitglieder statistisch dieselbe Chance** haben
  (Chi-Quadrat-Anpassungstest, Wilson-Konfidenzintervalle), und
- das **Karma nachweisbar wirkt**.

Die Simulationsparameter stellt der Admin im Backend ein; das Ergebnis wird
gespeichert und angezeigt.

### 8.10 Beispiel

Unterkünfte: **A1, A2** (Klasse A), **B1** (Klasse B). Alle Wünsche passen ins Budget.

| Partei | Faktor | Wunsch 1 | Wunsch 2 |
|---|---|---|---|
| Anna | 1,2 | A1 Pfingsten | B1 Sommer |
| Ben | 1,0 | A1 Pfingsten | B1 Pfingsten |
| Cleo | 1,0 | A2 Pfingsten | B1 Pfingsten |

Gezogene Reihenfolge: **Ben – Anna – Cleo**.

| Runde | Partei | Ablauf |
|---|---|---|
| 1 | Ben | A1 Pfingsten frei → **Zuteilung** |
| 1 | Anna | A1 belegt → gleichwertig A2 frei → **Ausweichquartier A2** |
| 1 | Cleo | A2 belegt, A1 belegt → **Verlust**; gleiche Runde: B1 Pfingsten frei → **Zuteilung** |
| 2 | Ben | B1 Pfingsten belegt, Klasse B hat keine weitere Unterkunft → **Verlust** |
| 2 | Anna | B1 Sommer frei → **Zuteilung** |

Neue Faktoren: **Ben 1,1** (hatte einen Verlust – das geht dem Reset vor), **Anna
1,0** (umkämpfte Zuteilung, kein Verlust → Reset), **Cleo 1,1** (Verlust).

---

## 9. Ausgleichsfaktor (Karma)

Der Ausgleichsfaktor gleicht Pech **über die Jahre** aus, ohne die
Strategiesicherheit zu gefährden. Er startet bei **1,0** und wirkt als Gewicht bei
der Reihenfolge-Ziehung (§ 8.3).

**Fortschreibung nach jeder Losung** (je Partei, in dieser Rangfolge):

1. Hatte die Partei in dieser Losung **mindestens einen echten Verlust** →
   Faktor **+ 0,1**, höchstens **1,5**. (Einmal je Losung, nicht je Verlust.)
2. Sonst, wenn sie mindestens eine **umkämpfte** Zuteilung erhalten hat →
   Faktor zurück auf **1,0**.
3. Sonst → **unverändert**. Das gilt auch für Parteien ohne Wünsche und für reine
   Übersprünge (Budget/Saison-Grenze).

**Begründung der drei Stellschrauben:** Der Schritt ist spürbar, aber sanft; der
Deckel verhindert, dass nach mehreren Jahren ein praktisch garantierter Sieg
angesammelt wird; der Reset nur bei *umkämpften* Gewinnen verhindert, dass man fürs
bloße Buchen eines ungefragten Termins bestraft wird.

**Transparenz:** Jedes Mitglied sieht seinen Faktor auf der Wunschliste; die
Ergebnis-Nachricht erklärt jede Änderung. Der Gemeinschaftsspiegel zeigt die anonyme
Verteilung (§ 18.2). Vor jeder Losung wird der Karma-Stand gesichert, damit eine
unbestätigte Losung vollständig zurückgenommen werden kann (§ 10.3).

---

## 10. Losungs-Workflow: Prüfung, Bestätigung, Nacharbeit

### 10.1 Ziehung

Die Losung läuft **automatisch** zum Termin „Losung am" (oder wird vom Admin
gestartet). Ergebnis: Status **„Auslosung zur Prüfung"**.

- Die Zuteilungen sind **vorläufig**: Sie blockieren die Verfügbarkeit, sind für
  Mitglieder aber **unsichtbar** und zählen noch nicht gegen das Kontingent.
- Es werden **keine** Benachrichtigungen verschickt; sie werden nur vorbereitet.
- Gespeichert werden Protokoll, Kennzahlen (erfüllte/nicht erfüllte Wünsche), der
  Karma-Stand vor der Ziehung und ein anonymer Rückblick.

### 10.2 Bestätigen

Der Admin prüft das Ergebnis und **bestätigt** es:

- Zuteilungen werden sichtbar und verbindlich, Status **„Auslosung bestätigt"**.
- Jede teilnehmende Person erhält eine Nachricht (In-App, E-Mail, Push) mit allen
  **erfüllten und nicht erfüllten Wünschen samt Begründung** (§ 8.5), übersprungenen
  Wünschen und der Karma-Änderung.
- Auf der Ergebnisseite werden die eigenen Ergebnisse und der **offengelegte Seed**
  gezeigt.
- **Danach gibt es kein Zurück.**

### 10.3 Zurücknehmen

Solange **unbestätigt**, kann der Admin die Losung zurücknehmen: vorläufige
Zuteilungen werden gelöscht, das Karma wird auf den gesicherten Stand zurückgesetzt,
Status „Zur Auslosung freigegeben". Eine erneute Ziehung nimmt einen noch
unbestätigten Lauf automatisch zuerst zurück – Karma summiert sich nicht auf. Eine
bestätigte Losung kann nicht erneut ausgeführt werden.

### 10.4 Anonymer Rückblick

Nach der Bestätigung erscheint im Gemeinschaftsspiegel ein **Rückblick auf die
Losung**: Erfüllungsquote gesamt, nach Zeit (Ferien/sonst) und nach
Äquivalenzklasse, beliebteste Unterkünfte, „leicht erfüllbar" vs. „vom Los
entschieden", Karma-Bewegung und Mediane (Wünsche bzw. erfüllte Wünsche je
Mitglied). Nur grobe Aggregate ohne Namen.

### 10.5 Los-Buchung vervollständigen

Eine per Los entstandene Buchung kennt zunächst nur Unterkunft und Zeitraum. In
„Meine Buchungen" erscheint daher die Karte **„Buchung vervollständigen"**:
Personenzahl (höchstens die Kapazität der Unterkunft), Begleitung, Besonderheiten
und optional die **Endreinigung anfragen** (§ 16.4). Ist die Buchung **vier Wochen
vor Anreise** noch nicht vervollständigt, erinnert die App einmalig (In-App und
E-Mail).

---

# Teil D – Buchen und Aufenthalt

## 11. Spontanbuchung

### 11.1 Voraussetzungen

- Aktives Mitglied mit Tage-Anteil.
- Zeitraum freigeschaltet (§ 6.4) und Unterkunft frei.

### 11.2 Ablauf in zwei Schritten

**Schritt 1 – Auswahl**

- **Ampel-Kalender** (grün = frei … rot = belegt) mit Personenzahl und
  Barrierefrei-Filter; Anreise und Abreise per Klick (auch über Monatsgrenzen) oder
  direkte Datumseingabe – oder **mit eigenen Worten** (§ 11.6).
- Passende Unterkünfte mit Eignung und Mindestaufenthalt; Gruppen sehen
  Gruppen-Unterkünfte zuerst; nicht buchbare Unterkünfte erscheinen ausgegraut mit
  Grund.
- Ist alles belegt: Eintrag in die **Warteliste** (§ 12.5).
- Unter dem Kalender: **„Kurze freie Lücken zum Füllen"** – beidseitig belegte freie
  Zeiträume der nächsten Wochen, passend zu Personenzahl/Barrierefreiheit (dort
  entfallen Mindestnächte und Vorausfrist, § 6.3).

**Schritt 2 – Bestätigung**

- Unterkunft und Zeitraum prüfen; **Personenzahl** (wird sofort neu geprüft; bei zu
  vielen Personen ein klarer Hinweis), **Begleitung**, **Besonderheiten** (Hund,
  Kinder, Zustellbett …), bei mehreren Anteilen die **Zurechnung**.
- Anzeige der verbleibenden Tage nach der Buchung.
- Optional **Zusatzleistungen** mitbuchen (§ 11.7).
- Erst **„Verbindlich buchen"** legt die Buchung an. Der Knopf ist gesperrt, solange
  Mindestaufenthalt oder Tage nicht reichen.

### 11.3 Prüfungen beim Buchen

In dieser Reihenfolge; die erste Verletzung wird gemeldet:

1. Mitglied aktiv; gültiger Zeitraum; mindestens 1 Person.
2. Personenrahmen der Unterkunft – Ausnahme nur nach § 6.3.
3. Zeitraum freigeschaltet und in der Quartier-Saison (§ 6.4).
4. Unterkunft frei (keine Buchung, keine externe Buchung, keine Sperrzeit).
5. Genug verbleibende Tage (§ 3.4).
6. Spontan-Vorausfrist – außer bei Lückenfüllung.
7. Saison-Regeln: Mindestnächte (außer bei Lückenfüllung), Parallel-Limit,
   Aufenthaltsdeckel – gezählt über den ganzen Anteil.

**Doppelbuchungen sind ausgeschlossen:** Gleichzeitige Anfragen für dieselbe
Unterkunft werden nacheinander geprüft; wer zuerst bestätigt, bucht. Das gilt auch
für Buchungen, die im Backend angelegt werden.

### 11.4 Kurzfristige Buchungen

Bucht oder storniert ein Mitglied innerhalb der Kurzfrist-Grenze (14 Tage vor
Anreise), erhält die Verwaltung **sofort** eine Meldung; sonst erscheint die
Änderung im regelmäßigen Überblick (§ 19.2).

### 11.5 Buchung durch die Verwaltung

Mit der Rolle „Buchungs-Verwaltung-Erweitert" kann die Verwaltung **im Namen eines
Mitglieds** buchen:

- **Standard:** dieselben Regeln wie bei einer eigenen Buchung des Mitglieds.
- **Ausnahme „Regeln übergehen"** (bewusstes Häkchen, mit Grund): Kontingent,
  Vorausfrist, Mindestnächte, Freischaltung und Status werden übergangen; gesperrt
  bleibt allein die **Doppelbuchung** und ein ungültiger Zeitraum. Der Grund wird
  als interne Notiz protokolliert.
- Jede von der Verwaltung angelegte, geänderte oder stornierte Buchung wird dem
  Mitglied **mitgeteilt** und in „Meine Buchungen" als „von der Verwaltung
  angelegt" markiert.

### 11.6 Eingabe „mit eigenen Worten"

Statt im Kalender zu klicken, kann eine kurze Eingabe getippt werden, z. B. „2
Personen, Sommerwoche im Juli" oder „nächste Woche barrierefrei". Die App erkennt
Personenzahl, Barrierefrei-Bedarf, Unterkunft und Zeitraum (auch grobe Angaben wie
Jahreszeit, Monatsanfang/-ende oder Dauer) und **füllt die Auswahl vor**. Bei groben
Angaben schlägt sie bis zu drei konkrete freie Termine vor („Meintest du …?").

- **Es wird nie automatisch gebucht oder gewünscht** – das Mitglied sieht eine
  Vorschau und bestätigt wie gewohnt.
- Unbekannte Begriffe werden angezeigt, nicht geraten.
- **Optionales Lernen** (Standard aus): Ist es eingeschaltet, werden nicht
  verstandene Begriffe **pseudonymisiert** erfasst, um der Verwaltung
  Vokabular-Vorschläge **zur Bestätigung** zu machen; nichts ändert sich ohne
  Freigabe (§ 23.3).

### 11.7 Zusatzleistungen beim Buchen

Dienstleistungen des Hofladens, die als „beim Buchen anbieten" markiert sind (z. B.
Endreinigung), erscheinen im Bestätigungsschritt – und **nur dort**, nicht im
Hofladen-Katalog.

- **Bestätigungspflichtige Leistungen** (z. B. Endreinigung) werden nur
  **angefragt**; Abrechnung erst nach Freigabe durch die Betriebsleitung (§ 16.4).
- Andere Leistungen werden sofort als Einkauf erfasst und abgerechnet (§ 17).
- Eine Leistung kann an bestimmten Wochentagen (geprüft am **Abreisetag**) nicht
  angeboten werden, z. B. Endreinigung am Wochenende.

---

## 12. Buchungen ändern, stornieren & tauschen

### 12.1 „Meine Buchungen"

Je Buchung eine kompakte Karte (Unterkunft · Zeitraum · Personen · Quelle: Losung,
Spontan, Import, Verwaltung) mit Storno-Knopf. Unter „Details & Aktionen":
„Wer ist zur gleichen Zeit da?", „Buchung ändern", „Unterkunft tauschen",
Endreinigungs-Status (angefragt/bestätigt/abgelehnt). Dazu die eigenen
Wartelisten-Einträge, offene Tausch- und Umbuchungsanfragen und ein eingeklappter
Abschnitt **„Zuletzt storniert"** als Nachweis.

### 12.2 Buchung ändern

Eine künftige oder laufende Buchung lässt sich ändern in **Zeitraum**, **Unterkunft**
und **Personenzahl**:

| Änderung | Regel |
|---|---|
| **Verlängern** | spontan möglich, wenn die zusätzlichen Nächte frei, freigeschaltet und im Kontingent sind |
| **Verkürzen** | möglich, solange der **Mindestaufenthalt** gewahrt bleibt (außer bei exakter Lückenfüllung). Kurzfristig erlaubt, die frei werdenden Nächte **verwirken** dann (§ 12.4) |
| **Unterkunft wechseln** | nur in eine **freie** Unterkunft für den ganzen Zeitraum; ein Umzug **verwirkt nichts** |
| **Personenzahl** | muss zur (neuen) Unterkunft passen; Ausnahme nach Richtlinie (§ 6.3) |

Frei werdende Zeiträume werden **allen Mitgliedern in der App** als „spontan frei"
gemeldet und die passende **Warteliste** per E-Mail benachrichtigt.

### 12.3 Stornieren

- Möglich für künftige und laufende Buchungen (nicht für vergangene), mit Rückfrage.
- Die Buchung wird gelöscht; Verfügbarkeit und Tage werden **sofort frei** (außer
  bei Kurzfrist-Storno, § 12.4).
- Ein schlanker **Storno-Nachweis** bleibt für das Mitglied sichtbar (Löschfrist
  § 23.2).
- Die Warteliste wird benachrichtigt; eine verknüpfte offene Endreinigung entfällt.

### 12.4 Kurzfrist-Storno und Verwirkung

Liegt die Anreise **höchstens 14 Tage** entfernt (Kurzfrist-Grenze):

- Storniert oder verkürzt ein Mitglied, **verfallen** die betroffenen Tage für das
  Jahr.
- Sie kommen **zurück, soweit ein anderes Mitglied** den frei gewordenen Zeitraum in
  derselben Unterkunft neu bucht – automatisch und anteilig.
- **Alle Mitglieder** werden in der App informiert (ohne E-Mail); die App bittet das
  stornierende Mitglied, den Zeitraum selbst bekannt zu machen.
- „Meine Buchungen" warnt vor dem Storno, wenn die Grenze erreicht ist.

Bei mehr Vorlauf ist Stornieren/Verkürzen frei – die Tage kommen vollständig zurück.

### 12.5 Warteliste

- Ist eine Unterkunft im gewünschten (freigeschalteten) Zeitraum belegt, kann man
  sich auf die **Warteliste** setzen (mit Personenzahl).
- Wer dort gebucht hat, sieht, dass jemand wartet.
- Wird der Zeitraum frei (Storno, Verkürzung, Wechsel, Gast-Storno), erhalten die
  Wartenden eine Nachricht (**In-App und E-Mail**). Gebucht wird dann regulär nach
  dem Prinzip „wer zuerst bucht".

### 12.6 Unterkunfts-Tausch

- Ein Mitglied kann ein anderes um einen **Tausch der Unterkünfte** bitten – **nur
  bei exakt gleichem Zeitraum** (nur dann ist ein Tausch konfliktfrei möglich).
- Die Personenzahlen müssen zur jeweils anderen Unterkunft passen.
- Die angefragte Person **stimmt zu oder lehnt ab**; bei Zustimmung wird **sofort
  getauscht** (beide Buchungen wechseln die Unterkunft). Beide werden informiert.
- Gibt es keinen passenden Partner, verweist ein Tipp auf „Buchung ändern" (freie
  Unterkünfte bzw. Unterkünfte, die mit leicht verschobenem Zeitraum frei wären).
- Wer **keine Tausch-Anfragen** möchte, schaltet das im Profil ab und erscheint dann
  nicht als Tausch-Partner.

### 12.7 Wer ist zur gleichen Zeit da?

Rein informativ zeigt „Meine Buchungen" je Buchung die anderen **Mitglieder** im
Zeitraum – getrennt nach **exakt gleicher An-/Abreise** und **überlappend**. Externe
Gäste werden nicht namentlich gezeigt.

---

## 13. Tage teilen: Übertragung & Solidaritäts-Pool

### 13.1 Tage übertragen

- Ein Mitglied kann **Tage aus seinem Jahreskontingent** an ein anderes, **aktives**
  Mitglied abgeben – höchstens so viele, wie es noch übrig hat.
- Empfänger:in wird über ein Suchfeld gewählt (Name, Benutzername oder E-Mail, ab
  3 Zeichen); vor dem Übertrag folgt eine Bestätigungsseite.
- **Nur innerhalb desselben Kalenderjahres.**
- Der Übertrag ist **verbindlich**. Die Basis (Schenkung, Bezahlung, Tausch) regeln
  die Beteiligten **privat** – die App vermittelt keine Gegenleistung.
- Die empfangende Person wird benachrichtigt (inkl. optionaler Notiz) und kann sich
  **einmalig bedanken** (private Nachricht, keine Rangliste).

### 13.2 Solidaritäts-Pool

Ein gemeinsamer Topf für Tage, die sonst verfallen würden:

| Aktion | Wer | Regel |
|---|---|---|
| **Spenden** | jedes Mitglied mit verbleibenden Tagen – **auch passive** | höchstens die eigenen verbleibenden Tage |
| **Entnehmen** | nur **aktive** Mitglieder | nur wenn das eigene Kontingent **fast aufgebraucht** ist (höchstens 5 Tage übrig) · erst **ab September** · höchstens **10 Tage je Jahr** · nie mehr als im Topf |

- Spenden und Entnahmen wirken auf das **wirksame Jahreskontingent** (§ 3.4) und
  gelten nur fürs laufende Jahr.
- Der Topf-Stand ist sichtbar; eigene Vorgänge sieht man selbst, fremde Entnahmen
  werden **nicht namentlich** gezeigt.
- Der Zeit-Riegel verhindert „früh verbrauchen, dann nachladen".

---

## 14. Sperrzeiten & Umbuchung

### 14.1 Sperrzeit

Die Verwaltung kann eine Unterkunft für einen Zeitraum **sperren** (Reinigung,
Reparatur, Renovierung). Eine Sperrzeit wirkt **wie eine Belegung**: niemand kann
dort buchen; im Belegungsplan erscheint sie schraffiert.

### 14.2 Sperrzeit über bestehenden Buchungen

| Fall | Ablauf |
|---|---|
| **Keine Buchung betroffen** | Sperrzeit wird sofort angelegt. |
| **Buchung betroffen, Beginn mindestens 14 Tage entfernt** | Die Sperrzeit wird **abgelehnt**. Die App nennt die betroffenen Mitglieder und schlägt die **nächste freie Zeit** gleicher Länge vor. Die Verwaltung klärt die Sache vorab mit den Mitgliedern. |
| **Buchung betroffen, dringend** (Beginn weniger als 14 Tage entfernt, z. B. Wasserrohrbruch) | Die Verwaltung kann mit ausdrücklicher Warnung trotzdem sperren. Die betroffenen Buchungen erscheinen unter **„Umbuchung nötig"** (§ 14.3). |

### 14.3 Umbuchung und Ausgleich

Für jede betroffene Buchung wählt die Verwaltung:

1. **Ersatz-Unterkunft vorschlagen:** Die App listet freie Unterkünfte für den
   Zeitraum, getrennt in *passend* und *zu klein*. Das Mitglied erhält einen
   **Umbuchungsvorschlag** (In-App und E-Mail; ggf. mit Hinweis „kleiner als eure
   Gruppe") und kann ihn in „Meine Buchungen" **annehmen** (Buchung zieht sofort um,
   sofern noch frei) oder **ablehnen**. Die Verwaltung wird informiert.
2. **Stornieren mit Entschuldigung:** Die Buchung wird storniert, die Tage kommen
   **ohne Verfall** zurück (die Ursache liegt bei der Genossenschaft), und die
   Verwaltung kann je nach Schwere bis zu **2 Ausgleichstage** gutschreiben. Das
   Mitglied erhält eine Entschuldigung mit Grund.

---

## 15. Externe Gäste

### 15.1 Grundsatz

Personen **ohne Mitgliedschaft** können für Externe freigegebene Unterkünfte
**öffentlich, ohne Konto** buchen und bezahlen. Externe nehmen **nie** an der Losung
teil. Die externe Buchung ist über einen globalen Schalter ein-/ausschaltbar
(Standard: aus).

### 15.2 Ablauf

1. **Startseite** (öffentlich): Verfügbarkeitskalender (grün = buchbar, grau = nicht
   verfügbar – ohne preiszugeben, wer da ist), Zeitraum wählen, freie Unterkünfte
   mit Preis sehen. Dazu „Hilfe & Infos für Gäste" (Buchen, Bezahlen, Stornieren,
   Kontakt).
2. **Bestätigungsseite:** Gastdaten (Name, E-Mail Pflicht; Anschrift optional),
   Preis, Anzahlung und Stornobedingungen prüfen, dann **verbindlich buchen**.
3. **Bestätigung per E-Mail** mit Rechnung, Bankverbindung, Stornobedingungen und
   einem **persönlichen Link** („Magic Link") zum Ansehen, Bezahlen und Stornieren.

Ein **einbettbares Widget** bietet Kalender und freie Unterkünfte auf der
Genossenschafts-Website an.

### 15.3 Regeln für Externe

| Regel | Standard |
|---|---|
| Erlaubte Übernachtungs-**Wochentage** (jede Nacht muss passen, z. B. nur Mo–Do) | alle |
| **Mindestaufenthalt** | wie intern inkl. Saison; alternativ eigener fester Wert (2) |
| **Höchstaufenthalt** | unbegrenzt |
| **Vorlauf** (frühestens so viele Tage vor Anreise) | 1 Tag |
| **Vorausbuchung** (höchstens so weit in der Zukunft) | 365 Tage |
| **Personen** | höchstens die Kapazität der Unterkunft |
| Unterkunft für Externe freigegeben, aktiv, in Saison und frei | Pflicht |

Externe Buchungen sind **nicht** an die Buchungsperiode der Mitglieder gebunden
(siehe Anhang D, Punkt 2).

### 15.4 Preis, Anzahlung, Storno

- **Preis:** Nacht für Nacht nach Basis- bzw. Saisonpreis (§ 4.4) plus
  **Endreinigungs-Pauschale**; Umsatzsteuer Beherbergung 7 %, Reinigung 19 %
  (§ 17.5).
- **Anzahlung** (0 %): wird ausgewiesen, heute nur informativ.
- **Storno-Staffel:** bis **30 Tage** vor Anreise volle Erstattung, bis **7 Tage**
  vorher **50 %**, danach keine. Ein eigener Anzeigetext ist möglich.
- Storniert der Gast vor Zahlung, wird die offene Rechnung **storniert** (keine
  Mahnung über den vollen Betrag). Erstattungen bereits gezahlter Beträge und eine
  etwaige Storno-Gebühr werden heute **manuell** abgewickelt.
- **Säumniszuschlag** (0 €) bei verspäteter Zahlung.

### 15.5 Abrechnung und Sichtbarkeit

- Abrechnung über **dieselbe Rechnung** wie im Hofladen (§ 17), Online-Bezahlung über
  den persönlichen Link möglich.
- Externe Buchungen **blockieren die Verfügbarkeit** wie interne. Mitglieder sehen
  sie im Plan nur neutral als „extern"; die Verwaltung sieht Name, Personenzahl und
  Kontakt.

---

# Teil E – Hofladen und Finanzen

## 16. Hofladen & Dienstleistungen

### 16.1 Katalog

- Produkte sind in **Gruppen** (mit Symbol) sortiert; je Produkt: Name,
  Kurzbeschreibung, **Bruttopreis**, Einheit (Stück, kg, Liter, Bund, Glas, Portion),
  **USt-Satz** (0/7/19 %), aktiv.
- **Art:** **Ware** oder **Dienstleistung** (z. B. Sauna). Dienstleistungen können
  einen **Termin** verlangen.
- Mengen: in kg in Zehntel-Schritten, sonst ganze Einheiten.
- Den Katalog pflegt die Rolle „Hofladen-Verwaltung" im Verwaltungsbereich.

### 16.2 Einkaufen (Mitglieder)

1. **Warenkorb:** Artikel hinzufügen; gleiche Artikel werden zusammengefasst, Mengen
   änderbar. Der Preis wird beim Hinzufügen festgeschrieben.
2. **Einkauf bestätigen:** Der Warenkorb wird zu einem **Einkauf** mit Datum; danach
   ist er nicht mehr änderbar.
3. **Abrechnung:** monatlich als **Sammelrechnung** oder auf Wunsch **sofort**
   („Jetzt abrechnen" bzw. „sofort abrechnen" beim Bestätigen), § 17.

Der Hofladen-Katalog ist auch **offline** durchblätterbar; Artikel lassen sich
offline in einen lokalen Korb legen, der beim Wiederverbinden automatisch übertragen
wird. Nur das Bestätigen braucht eine Verbindung.

### 16.3 Mitbuchbare Dienstleistungen

Leistungen mit „beim Buchen anbieten" erscheinen nur im Buchungs-Bestätigungsschritt
(§ 11.7) bzw. beim Vervollständigen einer Los-Buchung (§ 10.5), nicht im Katalog.
Leistungen, die als **Endreinigung** zählen, erscheinen in der Reinigungsliste der
betroffenen Abreise.

### 16.4 Endreinigung: Anfrage und Freigabe

Bestätigungspflichtige Leistungen (insbesondere die Endreinigung) folgen einem
Freigabe-Ablauf:

1. **Anfrage** beim Buchen → Status **angefragt**; die Betriebsleitung erhält eine
   E-Mail. Noch **keine** Abrechnung.
2. **Bestätigen** → es entsteht die Rechnungs-Position, die Reinigung erscheint in
   der Reinigungsliste; Status **bestätigt**.
3. **Ablehnen** (mit Grund) → keine Abrechnung; Status **abgelehnt**.
4. Das Mitglied wird jeweils benachrichtigt und sieht den Status in „Meine
   Buchungen".
5. **Revidierbar** (bestätigt ⇄ abgelehnt) bis **7 Tage vor Anreise**; danach ist die
   Entscheidung fest. Eine noch offene Anfrage darf auch danach erstmals entschieden
   werden. Eine bereits fakturierte Bestätigung ist nicht mehr revidierbar.

Unabhängig davon wird **nach jeder Abreise gereinigt** (unbezahlt); die gebuchte
Endreinigung ist eine bezahlte Zusatzleistung.

### 16.5 Hofladen-Terminal vor Ort

Für den Laden gibt es ein **geteiltes Gerät**, an dem Mitglieder und Hofladen-Gäste
auf ihre **Monatsrechnung** einkaufen – auch **ohne Internet** (im Laden gibt es
oft kein Netz).

- **Bedienung für alle Generationen:** große Schrift und Knöpfe; Name antippen →
  **6-stellige PIN** → Artikel wählen → bestätigen.
- **Teilnahme:** standardmäßig für alle an; die PIN vergibt jede Person **selbst im
  Profil**. Ohne PIN erscheint man nicht am Terminal; die Teilnahme lässt sich im
  Profil abschalten.
- **Sicherheit:** Das Gerät weist sich über ein **Geräte-Token** aus (bei Verlust im
  Backend neu erzeugen). Es erhält nur Namen, PIN-Prüfwerte und den Katalog – keine
  weiteren persönlichen Daten. Sperre nach **5** Fehlversuchen, automatische
  Abmeldung nach **120 Sekunden** ohne Aktion.
- **Synchronisierung:** Offline erfasste Einkäufe werden beim nächsten Online-Sein
  **genau einmal** übertragen. PIN-Änderungen und Einkäufe wirken daher **nicht
  sofort**.
- Am Terminal wird **nicht bezahlt**; alles läuft über die Rechnung.
- Pflicht vor der Freigabe: Gerätehärtung (Kiosk-Modus, Verschlüsselung, physische
  Sicherung).

**Hofladen-Gäste** sind Konten ohne Mitglieds-Anteil, die nur am Terminal einkaufen.
Sie nehmen nicht an Buchung und Losung teil (§ 21.2).

---

## 17. Rechnungen, Zahlung & Steuer

### 17.1 Rechnungsarten

| Rechnung | Empfänger | Inhalt |
|---|---|---|
| **Hofladen-Rechnung** | Mitglied bzw. Hofladen-Gast | bestätigte Einkäufe, nach Einkauf gruppiert; mitgebuchte Leistungen mit Bezug zur Buchung |
| **Gäste-Rechnung** | externer Gast | Übernachtungen (je Preisstufe) und Endreinigung |

### 17.2 Rechnungsstellung

- **Monatlich:** Am Monatsanfang entsteht je Person eine Sammelrechnung über alle
  bestätigten, noch nicht abgerechneten Einkäufe des Vormonats. Der offene
  Warenkorb bleibt außen vor.
- **Sofort:** auf Wunsch des Mitglieds über alle bestätigten, offenen Einkäufe.
- **Gäste:** sofort bei der Buchung.
- **Nummernkreis:** `Präfix-JJJJ-MM-NNN` (Präfix „HL"), fortlaufend und lückenlos
  auch bei gleichzeitigen Vorgängen.
- Pflichtangaben nach § 14 UStG, Steuer-Aufschlüsselung je Satz, Anschrift und
  Bankverbindung der Genossenschaft. Empfänger- und Genossenschaftsdaten werden **je
  Rechnung festgeschrieben**.
- Jede Rechnung gibt es als Ansicht und als **PDF**; das PDF hängt an der
  „Rechnung erstellt"-E-Mail.

### 17.3 Status und offene Posten

| Status | Bedeutung |
|---|---|
| **offen** | Zahlung ausstehend |
| **als bezahlt gemeldet** | Zahlende:r hat „Habe ich überwiesen" gemeldet (abschaltbar) |
| **bestätigt (archiviert)** | Zahlungseingang verbucht |
| **storniert** | zugrunde liegende Gast-Buchung vor Zahlung storniert; Beleg bleibt erhalten |

- **Zahlungsziel** 14 Tage; danach gilt eine offene Rechnung als **überfällig**.
- **Zahlungserinnerung** stößt die Verwaltung an – für alle überfälligen oder je
  Rechnung. Frühestens **7 Tage** nach der letzten Erinnerung erneut; jede Erinnerung
  erhöht die **Mahnstufe** (1., 2., … Mahnung). Es gibt keinen automatischen
  Mahnlauf.

### 17.4 Zahlung

- **Überweisung** mit Rechnungsnummer als Verwendungszweck.
- **Online-Bezahlung** (Zahldienst Mollie) für Hofladen **und** Gäste – ein System
  für beide. **Online bezahlt ⇒ Rechnung sofort bestätigt** (kein Kontoabgleich
  nötig) und Benachrichtigung. Ohne Zugangsdaten läuft ein **Testmodus** ohne echtes
  Geld.
- **Kontoabgleich:** Die Verwaltung lädt einen Kontoauszug hoch (CSV oder CAMT.053,
  höchstens 10 MB). **Eindeutige** Treffer (Rechnungsnummer im Verwendungszweck
  **und** exakt passender Betrag) werden automatisch verbucht und die Zahlenden
  benachrichtigt; alles andere bleibt zur **manuellen** Zuordnung offen. Doppelt
  importierte Umsätze werden erkannt.
- Der Rechnungsstatus bleibt im Backend jederzeit manuell änderbar.

### 17.5 Umsatzsteuer und Kassenrecht

- **Umschaltbar im Backend:**
  - **Regelbesteuerung:** Satz je Artikel – Beherbergung **7 %**, Zusatzleistungen
    **19 %**.
  - **Kleinunternehmer (§ 19 UStG):** Rechnung **ohne** USt-Ausweis, mit Hinweis.
- Die USt-Behandlung wird **je Rechnung beim Erstellen festgeschrieben**; eine
  spätere Umstellung ändert alte Rechnungen nicht.
- Die Verwaltung sieht den aktiven Modus im Dashboard (nur lesend); ändern kann ihn
  nur der Admin.
- **Ohne TSE:** Es gibt keine Barzahlung vor Ort, daher keine Kassenfunktion im
  Sinne der KassenSichV/§ 146a AO.
- USt-Status und Kassenfrage sind vor dem Go-Live mit der Steuerberatung zu klären.

---

# Teil F – Gemeinschaft, Kommunikation und Betrieb

## 18. Gemeinschaft, Transparenz & Hilfe

### 18.1 Übersicht und Belegungsplan

Die Startseite bündelt:

- **Status-Chips:** verbleibende Tage, offene Losung mit Frist (bzw. Warnung „noch
  keine Wünsche eingetragen").
- **Benachrichtigungen** (eingeklappt) und **„Diese Woche"** (je Tag An-/Abreisen
  und freie Unterkünfte, eingeklappt).
- Den **Belegungsplan** als Zeitleiste: Unterkünfte als Zeilen (nach Gebäude
  gruppiert), Buchungen als Balken mit Namen; Zeitraum 1, 2 oder 4 Wochen ab
  wählbarem Datum (Standard: gestern). An- und Abreise am selben Tag treffen sich in
  der Tagesmitte. Je Tag die Zahl freier Unterkünfte.
- **Tagesdetail** per Klick: Anreisen, Abreisen, Anwesende, noch frei, „An diesem Tag
  buchen".
- Umschalter auf eine **Monatsansicht**.

**Sichtbarkeit:** Mitglieder sehen die Namen anderer Mitglieder; externe Gäste nur
als „extern". Die Verwaltung sieht Gastnamen, Personenzahl und Kontakt sowie
Endreinigungen und kann den Plan als **Querformat-PDF** drucken.

### 18.2 Gemeinschaftsspiegel

Aggregierte, **anonyme** Transparenz für alle Angemeldeten:

- **Auslastung** je Monat des Jahres (Balkendiagramm),
- **Los-Ergebnisse** der vergangenen Jahre und der **Rückblick** auf die letzte
  Losung (§ 10.4),
- **Karma-Verteilung** der Gemeinschaft.

Den **eigenen** Ausgleichsfaktor sieht jedes Mitglied auf der Wunschliste.

### 18.3 Fairness-Nachweis

Siehe § 8.9 – verlinkt aus Hilfe und Gemeinschaftsspiegel.

### 18.4 Hilfe

Die Hilfeseite erklärt alle Abläufe in Alltagssprache, darunter die Losung im
Detail, welche Regeln **beim Eintragen** und welche **erst in der Losung** greifen
und warum Über-Wünschen legitim ist. Sie zeigt die **aktuell im Backend
eingestellten Werte** (Mindestnächte, Fristen, Pool-Grenzen …). Einzelne Abschnitte
sind redaktionell ohne Programmierung editierbar.

### 18.5 Kontaktformular

Angemeldete Nutzer:innen senden über die Hilfe eine Nachricht an das Betriebsteam.
Die **Kategorie** bestimmt den Empfänger:

| Kategorie | Empfänger |
|---|---|
| Buchung / Wünsche, Endreinigung, Allgemeine Frage | Betriebsleitung |
| Technisches Problem / Fehler in der App | technische Adresse |

Leere Empfänger-Einstellung = Verwaltungs-Adressen. Antworten gehen direkt an die
Absender-Adresse. Das Formular ist gegen Missbrauch begrenzt.

---

## 19. Benachrichtigungen & Kommunikation

### 19.1 Kanäle

| Kanal | Regel |
|---|---|
| **In-App** | immer; Benachrichtigungen erscheinen auf der Übersicht |
| **E-Mail** | Opt-out je Mitglied im Profil; Versand über eine Warteschlange (geeignet für Massenmails) |
| **Web-Push** | Opt-in **je Gerät** im Profil; jede In-App-Benachrichtigung wird zusätzlich als Push zugestellt. Auf iPhone/iPad nur in der **installierten App** (Home-Bildschirm, ab iOS 16.4) |

### 19.2 Ereignisse

**An Mitglieder**

| Ereignis | Kanäle |
|---|---|
| Einladung „Passwort setzen" (neues Konto) | E-Mail |
| Konto freigeschaltet (Mitglieds-Profil zugeordnet) | E-Mail |
| Wunsch-Erinnerung (zweistufig, nur ohne Wünsche) | In-App, Push, E-Mail |
| Losergebnis mit Begründung (nach Bestätigung) | In-App, Push, E-Mail |
| Erinnerung „Los-Buchung vervollständigen" (4 Wochen vor Anreise) | In-App, Push, E-Mail |
| Wartelisten-Zeitraum frei | In-App, Push, E-Mail |
| „Spontan frei" (Storno/Verkürzung/Wechsel anderer) | In-App, Push (an alle) |
| Tage erhalten / Dank erhalten | In-App, Push (+ E-Mail bei Erhalt) |
| Tausch-Anfrage und -Antwort | In-App, Push |
| Umbuchungs-Vorschlag / Storno mit Entschuldigung | In-App, Push, E-Mail |
| Buchung durch die Verwaltung angelegt/geändert/storniert | In-App, Push, E-Mail |
| Endreinigung bestätigt/abgelehnt | In-App, Push, E-Mail |
| Rechnung erstellt (mit PDF), Zahlungseingang verbucht, Zahlungserinnerung | In-App/E-Mail |
| Rundnachricht | In-App, Push, E-Mail |

**An die Verwaltung** (Empfänger in den Betriebs-Einstellungen; je Ereignis an/aus,
Empfänger, Frequenz, PDF-Anhang und Vorlauf im Backend einstellbar)

| Ereignis | Art |
|---|---|
| Neue Selbstregistrierung wartet auf Zuordnung | sofort |
| Endreinigung angefragt | sofort |
| Kurzfristige Buchung/Storno (≤ 14 Tage) | sofort |
| Umbuchung angenommen/abgelehnt | sofort |
| Kontaktformular | sofort |
| Monats-Mail: Buchungen des Folgemonats | monatlich (Tag 25) |
| Buchungsübersicht mit Plan-PDF | regelmäßig |
| Auslastungs-Übersicht mit Ampel | regelmäßig |
| Überfällige Rechnungen | regelmäßig |
| Erinnerung „Losung steht an" | vor dem Losdatum |
| Vorwarnung Passivierung/Ausscheiden | vor dem Stichtag |
| Reinigungsliste ans Reinigungsteam | per Knopf |

### 19.3 Rundnachricht

Die Verwaltung kann eine Nachricht an eine **Zielgruppe** senden: alle aktiven
Mitglieder, alle Mitglieder (inkl. passive), alle in der Verwaltung, alle Admins.
Mitglieder erhalten sie In-App, per Push und per E-Mail (Opt-in). Zusätzlich lässt
sich die Empfängerliste einer Zielgruppe als **CSV** für externe Verteiler
exportieren.

---

## 20. Verwaltung & Betrieb

### 20.1 Verwaltungsbereich (Dashboard)

Der Verwaltungsbereich ist ein **Handlungsbedarf-Cockpit**; jede Rolle sieht nur die
ihr zugeordneten Seiten (§ 22).

| Seite | Inhalt |
|---|---|
| **Übersicht** | Kennzahlen des Monats (inkl. „online bezahlt"); Karten für offene Endreinigungs-Anfragen (direkt bestätigen/ablehnen), überfällige Rechnungen, neue und stornierte Buchungen der letzten 7 Tage |
| **Buchungen** | anstehende Buchungen mit Monatswahl; **interne Notiz** je Buchung (nur Team, dem Mitglied nie sichtbar); Buchung für ein Mitglied anlegen (§ 11.5); Export und Versand |
| **Wünsche & Losung** | Wunsch-Export (vor/nach Entzerrung), Wunsch nachtragen (§ 7.7) |
| **Reinigung** | **Reinigungsliste** = alle Abreisen des Monats mit Kennzeichnung „Endreinigung gebucht"; Endreinigungs-Freigabe und nachträgliche Änderung (§ 16.4); Versand ans Reinigungsteam |
| **Sperrzeiten** | Sperrzeiten anlegen, Konflikte und Umbuchungen (§ 14) |
| **Rechnungen** | offene, überfällige und online bezahlte Rechnungen; Erinnerungen; Kontoabgleich; aktiver USt-Modus |
| **Auslastung** | Mitglieder- und Kontenzahl, Auslastung aktueller/kommender Monat, letztes Losergebnis, Ampel je Unterkunft |
| **Mitglieder** | Mitgliederliste mit Kontakt; Freischaltung neuer Konten; Status passiv/aktiv |
| **Rundnachricht** | § 19.3 |
| **Hofladen-Katalog** | Produkte und Gruppen pflegen, Preise, aktiv/inaktiv |

Alle Listen lassen sich als **Excel und CSV** exportieren (mit Schutz vor
Formel-Einschleusung).

### 20.2 Backend (Admin)

Das Backend ist in fünf fachliche Bereiche gegliedert und dient den seltenen,
grundlegenden Aufgaben: Stammdaten (Unterkünfte, Klassen, Preise, Anteile, Konten),
Buchungsperioden und Regeln, **Losung bestätigen/zurücknehmen**, Rechnungs- und
Zahlungs-Einstellungen, Rechtstexte, Betriebs- und Benachrichtigungs-Einstellungen,
Fairness-Simulation, Rollenvergabe, Anonymisierung. Auch dort angelegte Buchungen
werden auf Doppelbuchung geprüft.

**Versionierung:** Änderungen an Konten, Mitgliedern, Anteilen und Tage-Anteilen
werden versioniert; frühere Stände lassen sich wiederherstellen. Löschungen und
andere starke Aktionen verlangen eine doppelte Bestätigung.

### 20.3 Datenübernahme aus Beds24 (Migration)

Ein einmaliger Assistent übernimmt bestehende Buchungen aus einem Beds24-Export:

1. CSV hochladen (höchstens 10 MB).
2. Je Zeile schlägt die App Mitglied und Unterkunft vor:
   - 🟢 nur bei **eindeutigem E-Mail-Treffer** (vorausgewählt),
   - 🟡 bei Namensähnlichkeit „prüfen" (bei mehreren Treffern **ohne** Vorauswahl),
   - 🔴 kein Treffer – Mitglied kann direkt angelegt werden (mit Einladung).
3. Zusätzlich Hinweise zu **Verfügbarkeit** und **Regelverstößen** (nicht
   blockierend).
4. Je Zeile: **übernehmen**, **überspringen** oder **offen lassen**.

Übernommene Buchungen tragen die Quelle „Import" und erzeugen **keine Rechnung**.
Der Assistent ist nur für den Admin sichtbar und nach dem Umzug abschaltbar.

### 20.4 Betriebs-Einstellungen

Zentrale Einstellungen für den Betrieb: Verwaltungs- und Reinigungsteam-Adressen,
Tag der Monats-Mail, Kontakt-Adressen je Kategorie, Beds24-Assistent an/aus,
Lernen der Freitext-Eingabe an/aus. Siehe auch Anhang A.

---

# Teil G – Querschnitt

## 21. Zugang & Konten

### 21.1 Konto-Entstehung

| Weg | Ablauf |
|---|---|
| **Selbstregistrierung** | Person legt ein Login an (E-Mail = Benutzername). Bis zur Zuordnung sieht sie nur eine **Warte-Seite**; die Verwaltung wird per E-Mail informiert. |
| **Anlage durch die Verwaltung** | nur Benutzername und **E-Mail (Pflicht)**; die Person erhält eine **Einladung, ihr Passwort selbst zu setzen**. Admins vergeben keine Passwörter. Einladung erneut sendbar. |
| **Beds24-Übernahme** | wie Anlage durch die Verwaltung (§ 20.3) |

### 21.2 Freischaltung (Onboarding)

Neue, noch nicht zugeordnete Konten erscheinen als **„Neue Benutzer"** (mit Anzahl)
im Backend und im Verwaltungsbereich. Je Konto mit wenigen Klicks:

- **als Mitglied** – Profil und Tage-Anteil an einem bestehenden oder neuen Anteil
  → kann buchen;
- **nur Hofladen** – Hofladen-Gast für das Terminal, ohne Buchung;
- **deaktivieren** – unbekannte Person.

### 21.3 Anmeldung und Sitzung

- Anmeldung mit **E-Mail oder Benutzername** und Passwort.
- **Sperre nach 5 Fehlversuchen** für die Kombination aus Konto und Gerät/IP für
  **1 Stunde** (fremde Konten lassen sich so nicht flächendeckend aussperren).
- **Automatische Abmeldung nach 8 Stunden** ohne Aktivität.
- **Passwort vergessen:** Link auf der Anmeldeseite; derselbe sichere
  Link-Mechanismus wie die Einladung.
- Sensible Eingänge (Registrierung, Passwort-Reset, persönliche Gast-Links,
  Terminal, Mitgliedersuche, Kontaktformular) sind gegen massenhafte Anfragen
  begrenzt.
- Für das **Backend** ist eine **Zwei-Faktor-Anmeldung** (Authenticator-App)
  vorgeschrieben.
- An- und Abmeldungen sowie Fehlversuche werden protokolliert.

### 21.4 Profil

Mitglieder pflegen selbst:

- **Profil- und Rechnungsdaten:** vollständiger Name, Telefon (Kontakt für die
  Betriebsleitung), Anschrift, IBAN – mit Plausibilitätsprüfung (z. B. IBAN-Prüfziffer).
- **Benachrichtigungen:** E-Mail an/aus, Push je Gerät, **Tausch-Anfragen erlauben**.
- **Absprachen:** Telefon und/oder E-Mail für Wunsch-Nachbarn verbergen (§ 7.5).
- **Hofladen-Terminal:** Teilnahme an/aus und PIN.
- **Anmeldedaten:** E-Mail (= Login, eindeutig; Bestätigung mit aktuellem Passwort)
  und Passwort ändern.
- Übersicht der eigenen **Mitglieds-Anteile** mit Tagen.

### 21.5 App auf dem Smartphone

Die Web-App ist **installierbar** (Home-Bildschirm) und mobil optimiert. Offline
bleiben bereits besuchte Seiten und der Hofladen-Katalog lesbar. **Buchen und
Wünschen brauchen eine Verbindung** – offline zeigt die App bewusst keine veralteten
Verfügbarkeiten, sondern einen Hinweis.

---

## 22. Rollen & Rechte

### 22.1 Grundrollen

| Rolle | Merkmal | Zugriff |
|---|---|---|
| **Mitglied** | hat ein Buchungs-Profil mit Tage-Anteil | Buchen, Wünschen, eigene Buchungen/Rechnungen, Hofladen, Profil, Gemeinschaft, Hilfe |
| **Hofladen-Gast** | Profil ohne Anteil | Hofladen-Terminal, eigene Rechnungen, Profil |
| **Verwaltung** | mindestens eine Verwaltungsrolle | Verwaltungsbereich je nach Rolle; **kein** Backend |
| **Admin** | technische Vollverwaltung (Superuser) | alles inkl. Backend; ist immer auch Verwaltung |
| **Externer Gast** | kein Konto | nur die eigene Buchung über den persönlichen Link |

„Mitglied" und „Admin" sind keine zuweisbaren Rollen, sondern ergeben sich aus dem
Profil bzw. der Superuser-Eigenschaft. Ein reines Verwaltungskonto ohne
Buchungs-Profil sieht keine Mitglieder-Funktionen.

### 22.2 Verwaltungsrollen

Rollen sind **additiv** (mehrere Rollen = Summe der Rechte) und werden im Backend per
Häkchen zugewiesen.

| Rolle | Rechte |
|---|---|
| **Hofladen-Verwaltung** | Hofladen-Katalog |
| **Buchungs-Verwaltung** | Buchungen sehen und annotieren, Reinigung, Sperrzeiten, Wunsch-Export |
| **Buchungs-Verwaltung-Erweitert** | zusätzlich: Buchungen **im Namen von Mitgliedern** anlegen/ändern (§ 11.5), Wünsche nachtragen |
| **Mitglieder-Verwaltung** | Konten freischalten, Anteile zuordnen, passiv/aktiv, Kontaktliste |
| **Quartiers-Verwaltung** | Sperrzeiten (Unterkünfte) |
| **Rechnungs-Verwaltung** | Rechnungen, Erinnerungen, Kontoabgleich |

**Rundnachricht** und **Auslastung** stehen jeder Verwaltungsrolle zur Verfügung. Die
frühere Sammelrolle „Verwaltung" entspricht Hofladen-, Buchungs-, Mitglieder- und
Rechnungs-Verwaltung (ohne erweiterte Buchungsrechte).

### 22.3 Dem Admin vorbehalten

Seltene oder **unumkehrbare** Aufgaben: Losung bestätigen/zurücknehmen, Perioden und
Regeln, Stammdaten der Unterkünfte, Rechts-, Zahlungs- und Steuer-Einstellungen,
Ausscheiden, Löschen und Anonymisieren, Rollenvergabe, Beds24-Übernahme.

### 22.4 Rechte-Übersicht

| Funktion | Mitglied | Passiv | Hofladen-Gast | Verwaltung (Rolle) | Admin |
|---|---|---|---|---|---|
| Spontan buchen, Wünsche, Losung | ✔ | – | – | – | (mit Profil) |
| Eigene Buchungen ändern/stornieren | ✔ | ✔ | – | – | (mit Profil) |
| Tage übertragen / Pool spenden | ✔ / ✔ | – / ✔ | – | – | – |
| Hofladen & Rechnungen | ✔ | ✔ | ✔ (Terminal) | – | – |
| Belegungsplan, Gemeinschaft, Hilfe | ✔ | bei Buchungen | – | ✔ | ✔ |
| Verwaltungsbereich | – | – | – | je Rolle | ✔ |
| Backend | – | – | – | – | ✔ |

---

## 23. Recht & Datenschutz

### 23.1 Pflichttexte

**Impressum** (§ 5 DDG), **Datenschutzerklärung** (DSGVO) und **AGB** werden im
Backend gepflegt und sind öffentlich auf jeder Seite verlinkt. Für die
Datenschutzerklärung liegt eine anpassbare Vorlage bei.

### 23.2 Aufbewahrung und Löschfristen

Abgelaufene Daten werden **täglich automatisch** gelöscht oder bereinigt (Fristen
einstellbar):

| Daten | Frist | Aktion |
|---|---|---|
| Versendete E-Mails (inkl. Anhang) | 90 Tage | löschen |
| In-App-Benachrichtigungen | 180 Tage | löschen |
| Kontoauszug-Rohzeilen | 90 Tage | leeren (Zahlungsnachweis bleibt) |
| Beds24-Importe | 180 Tage | löschen (übernommene Buchungen bleiben) |
| Kontoauszug-Importläufe | 365 Tage | löschen |
| Erledigte Tausch-Anfragen, erfüllte Wartelisten-Einträge, Storno-Nachweise | 180 Tage | löschen |
| Wünsche beendeter Perioden | 2 Jahre | löschen |
| Kurzfrist-Verwirkungen vergangener Jahre | nach Jahresende | löschen |
| Pseudonyme Lern-Signale der Freitext-Eingabe | 120 Tage | löschen |
| Abgelaufene Sitzungen | sofort | löschen |
| Anmelde-Fehlversuche | 30 Tage | löschen |

**Aufbewahrungspflicht:** **Rechnungen und Zahlungen bleiben 10 Jahre** unangetastet
(§ 147 AO, § 14b UStG).

### 23.3 Datensparsamkeit im Betrieb

- Auswertungen (Gemeinschaftsspiegel, Rückblick, Barometer, Heatmap) sind
  **anonym** und aggregiert.
- Wunsch-Nachbarn sehen nur Name und die nicht verborgenen Kontaktwege, nur bei
  überlappendem Wunsch für dieselbe Unterkunft.
- Fremde Pool-Entnahmen werden nicht namentlich gezeigt.
- Interne Notizen der Verwaltung sind für Mitglieder nie sichtbar.
- Das Lernen der Freitext-Eingabe ist **optional** (Standard aus), arbeitet mit
  Pseudonymen, speichert keine ganzen Sätze und verändert nichts ohne Bestätigung.
- Fehlerüberwachung (falls aktiviert) überträgt keine personenbezogenen Daten.
- Gästen wird im öffentlichen Kalender nicht angezeigt, wer anwesend ist.

### 23.4 Recht auf Löschung

Die **Anonymisierung** eines Mitglieds (Admin, mit Rückfrage):

- leert Profildaten (Name, Anschrift, IBAN) und Freitexte (Begleitung, Notizen zu
  Übertragungen),
- löscht Benachrichtigungen, Wünsche, Wartelisten- und Tausch-Einträge, E-Mails und
  Push-Abos,
- deaktiviert das Konto und macht es unkenntlich.

Buchungen bleiben (ohne Freitexte) wegen des Leistungsbezugs erhalten; die
gesetzlich aufzubewahrenden **Rechnungen** behalten ihre festgeschriebenen Daten.

### 23.5 Sicherheit (Zusagen)

Betrieb auf Servern in Deutschland; verschlüsselte Verbindungen; Zwei-Faktor fürs
Backend; Schutz vor Brute-Force und Massenanfragen; strenge Browser-Sicherheitsregeln;
verschlüsselte Datensicherung. Weitere Härtungen (unveränderliche Backups,
Festplattenverschlüsselung, Verschlüsselung der IBAN in der Datenbank) sind
vorbereitet bzw. geplant (Anhang D).

---

# Anhang

## Anhang A: Einstellbare Parameter

Alle Werte sind im Backend änderbar (Standardwert in Klammern).

**Buchungsregeln**

| Parameter | Standard | § |
|---|---|---|
| Mindestnächte | 3 | 6.3 |
| Spontan-Vorausfrist | 7 Tage | 6.3 |
| Lückenfüllung erlaubt | an | 6.3 |
| Personenzahl außerhalb des Rahmens zulassen | an | 6.3 |
| Gruppe ab | 6 Personen | 6.3 |
| Richtwert Winter (Mindest-Tage Okt–März) | 20 | 6.5 |
| Richtwert Wochenenden (Höchstwert) | 9 | 6.5 |
| Bezugsgröße der Richtwerte | pro vollem Anteil | 6.5 |
| Höchstzahl Wünsche je Periode | 0 = unbegrenzt | 7.2 |
| Wunsch-Erinnerungen | 7 und 2 Tage vor Frist | 7.6 |
| Entzerrungsphase | 7 Tage | 7.8 |
| Endreinigung: Frist zum Revidieren | 7 Tage vor Anreise | 16.4 |
| Kurzfrist-Grenze Storno/Verkürzen | 14 Tage | 12.4 |
| Sperrzeit: Vorlauf für Absprache | 14 Tage | 14.2 |
| Höchstzahl Ausgleichstage | 2 | 14.3 |
| Pool: Entnahme ab Rest-Kontingent ≤ | 5 Tage | 13.2 |
| Pool: Höchst-Entnahme je Jahr | 10 Tage | 13.2 |
| Pool: Entnahme ab Monat | September (0 = ganzjährig) | 13.2 |
| Saison-Regeln, Schulferien | je Zeitraum | 6.1, 6.2 |

**Losverfahren** (fest, Änderung nur per Beschluss und Entwicklung)

| Parameter | Wert | § |
|---|---|---|
| Karma-Schritt / Deckel / Reset | + 0,1 / 1,5 / 1,0 bei umkämpftem Gewinn | 9 |
| Wunsch-Budget | Hälfte des Kontingents, abgerundet | 3.3 |
| Einfrieren der Anzeige vor der Losung | 24 Stunden | 7.8 |
| Prognose: Läufe / Bänder | 200 / gut ≥ 75 %, offen ≥ 40 % | 8.8 |
| Beliebtheit „beliebt" / „sehr beliebt" | Nachfrage ≥ Kapazität / > 1,5 × Kapazität | 7.5 |

**Externe Gäste**

| Parameter | Standard | § |
|---|---|---|
| Externe Buchung aktiv | aus | 15.1 |
| Erlaubte Wochentage | alle | 15.3 |
| Mindestaufenthalt wie intern / eigener Wert | an / 2 | 15.3 |
| Höchstaufenthalt | unbegrenzt | 15.3 |
| Vorlauf / Vorausbuchung | 1 / 365 Tage | 15.3 |
| Endreinigung (brutto) | 0 € | 15.4 |
| USt Beherbergung / Reinigung | 7 % / 19 % | 15.4 |
| Zahlungsziel | 14 Tage | 15.4 |
| Anzahlung | 0 % | 15.4 |
| Kostenlos stornierbar bis / Teil-Erstattung bis / Quote | 30 / 7 Tage / 50 % | 15.4 |
| Säumniszuschlag | 0 € | 15.4 |

**Rechnungen & Zahlung**

| Parameter | Standard | § |
|---|---|---|
| Rechnungs-Präfix | HL | 17.2 |
| Zahlungsziel | 14 Tage | 17.3 |
| Mindestabstand Erinnerungen | 7 Tage | 17.3 |
| Selbst-Meldung „Habe ich überwiesen" | an | 17.3 |
| Online-Bezahlung aktiv / Testmodus | an / an | 17.4 |
| Kleinunternehmer-Regelung | einstellbar | 17.5 |

**Hofladen-Terminal**

| Parameter | Standard | § |
|---|---|---|
| Terminal aktiv | aus | 16.5 |
| Auto-Abmeldung | 120 Sekunden | 16.5 |
| PIN-Sperre nach Fehlversuchen | 5 | 16.5 |

**Betrieb, Zugang, Datenschutz**

| Parameter | Standard | § |
|---|---|---|
| Tag der Monats-Mail an die Verwaltung | 25. | 19.2 |
| Benachrichtigungs-Einstellungen je Ereignis | Katalog-Vorgaben | 19.2 |
| Beds24-Assistent | an (nach Umzug abschalten) | 20.3 |
| Lernen der Freitext-Eingabe | aus | 11.6 |
| Abmeldung bei Inaktivität | 8 Stunden | 21.3 |
| Anmeldesperre | 5 Fehlversuche / 1 Stunde | 21.3 |
| Löschfristen | siehe § 23.2 | 23.2 |

## Anhang B: Zeitgesteuerte Abläufe

| Häufigkeit | Ablauf |
|---|---|
| alle 15 Minuten | Perioden-Status vorwärts schalten; Seed-Prüfsumme veröffentlichen, sobald Wünsche offen sind; fällige Losung ziehen; Nachfrage-Stände für Export und Einfrieren festhalten; wartende E-Mails versenden |
| täglich | Hofladen-Sammelrechnungen des Vormonats (am Monatsanfang, wiederholungssicher); Monats-Mail an die Verwaltung (am eingestellten Tag); Wunsch-Erinnerungen; Mitgliedsstatus-Übergänge (Ausscheiden → Konto aus); geplante Verwaltungs-Benachrichtigungen und Erinnerung „Buchung vervollständigen"; Daten-Aufräumen (§ 23.2) |

Alle Abläufe sind **wiederholungssicher**: Ein zweiter Lauf am selben Tag erzeugt
keine doppelten Rechnungen, Erinnerungen oder Losungen.

## Anhang C: Glossar

| Begriff | Bedeutung |
|---|---|
| **Anteil (Mitglieds-Anteil)** | Genossenschaftsanteil mit eG-Nummer und Tagekontingent |
| **Äquivalenzklasse** | Gruppe gleichwertiger Unterkünfte; Grundlage für Ausweichen und Beliebtheit |
| **Ausgleichsfaktor (Karma)** | persönliches Gewicht in der Los-Reihenfolge (1,0 – 1,5) |
| **Ausweichquartier** | gleichwertige Unterkunft, die die Losung statt der gewünschten zuteilt |
| **Einheiten-Nächte** | Nächte × gleichzeitig belegte Wohneinheiten; Maß für den Aufenthaltsdeckel |
| **Entzerrungsphase** | Phase zwischen Wunsch-Frist und Losung zum Anpassen der Wünsche |
| **Hofladen-Gast** | Konto ohne Anteil, nur für Einkäufe am Terminal |
| **Losung** | Jahres-Ziehung der Wünsche (§ 8) |
| **Lückenfüllung** | Buchung, die eine beidseitig begrenzte freie Lücke exakt ausfüllt |
| **Magic Link** | persönlicher Link eines externen Gastes zur eigenen Buchung |
| **Partei** | Teilnehmer der Losung = ein Mitglied |
| **Seed** | Zufalls-Startwert der Losung; vorab per Prüfsumme festgelegt |
| **Sperrzeit** | Zeitraum, in dem eine Unterkunft wegen Reinigung/Reparatur nicht buchbar ist |
| **Strategiesicherheit** | Eigenschaft, dass ehrliches Wünschen immer mindestens so gut ist wie jede Taktik |
| **Tandem** | Anteil, den sich mehrere Mitglieder teilen |
| **Tage-Anteil** | Zahl der Tage, die ein Mitglied aus einem Anteil erhält |
| **Umkämpft** | Zuteilung, um die mindestens eine andere Partei mit überlappendem Wunsch in derselben Klasse konkurrierte |
| **Verwirkung** | Verfall von Tagen bei kurzfristigem Storno/Verkürzen |
| **Wunsch-Budget** | Höchstzahl an Tagen, die per Losung vergeben werden (halbes Kontingent) |

## Anhang D: Offene Punkte & Klärungsbedarf

**Fachlicher Klärungsbedarf** (beim Abgleich mit der Implementierung aufgefallen;
Entscheidung der Genossenschaft bzw. Betriebsleitung nötig):

1. **Überlappende eigene Wünsche.** Die Wunschliste weist darauf hin, dass „die
   Losung in einem überlappenden Zeitraum nur einen davon nimmt". Tatsächlich kann
   die Losung beide zuteilen (der zweite Wunsch weicht auf eine gleichwertige
   Unterkunft aus), wenn keine Saison-Regel mit Parallel-Limit greift und das
   Wunsch-Budget reicht. Zu entscheiden: gewünschtes Verhalten festlegen und
   Hinweistext bzw. Verfahren angleichen.
2. **Losung und bereits bestehende Belegungen.** Die Losung berücksichtigt nur die
   Wünsche der Ziehung, nicht bereits vorhandene Belegungen im Zieljahr. Externe
   Gäste können bis zu 365 Tage im Voraus buchen, und Sperrzeiten sowie
   Verwaltungsbuchungen mit Ausnahme können ebenfalls vor der Losung im Zieljahr
   liegen. Zu entscheiden: Sollen solche Belegungen die Losung begrenzen, oder soll
   die externe Buchung erst nach der Veröffentlichung der Losung möglich sein?
3. **Saison-Grenzen beim Ändern einer Buchung.** Beim Verlängern oder Wechseln
   werden Mindestnächte geprüft, Parallel-Limit und Aufenthaltsdeckel aber nicht.
   Zu entscheiden: Gelten die Saison-Grenzen auch hier (empfohlen, analog zur
   Spontanbuchung)?

**Ausbaustufen**

- Online-**Anzahlung** (heute informativ) und automatische **Storno-Erstattung**
  (heute manuell) für externe Gäste.
- Mehrere Logins für ein Mitglied (gemeinsame Buchungen/Budget, eigene
  Anmeldedaten).
- Losergebnis als PDF; Verwaltungslisten als Datei-Anhang.
- Drag-and-drop der Wunschliste auf Touch-Geräten (Pfeiltasten als Ersatz).
- Sicherheits-Härtung: IBAN-Verschlüsselung aktivieren, unveränderliche Backups,
  Festplattenverschlüsselung.
