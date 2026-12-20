# =====================================================================
#  PYTHON-CHEATSHEET FÜR MESSDATEN  (Phase 1: Grundlagen, NumPy, pandas, matplotlib)
# =====================================================================
#  Beispiel: Motorprüfstand-Lauf (5 Minuten, 1 Messwert pro Sekunde)
#  Gemessen: Drehzahl, Drehmoment, Öltemperatur
#  Ziel:     Leistung berechnen, Grenzwert Öltemperatur prüfen,
#            Kennwerte bestimmen, Ergebnis plotten
#
#  Das Skript ist selbstständig lauffähig (erzeugt seine Daten selbst).
#  In Colab: komplett in EINE Zelle kopieren und ausführen.
#
#  Legende:  [MATLAB: ...] = so heißt das Gleiche in MATLAB
#            !!! = typische Falle
# =====================================================================


# ---------------------------------------------------------------------
# 0. IMPORTS  (immer ganz oben, sonst NameError nach Neustart!)
# ---------------------------------------------------------------------
import numpy as np                # Rechnen mit Arrays      [MATLAB: Kern von MATLAB]
import pandas as pd               # Tabellen mit Spaltennamen [MATLAB: table]
import matplotlib.pyplot as plt   # Diagramme               [MATLAB: plot, figure, ...]
import math                       # Einzelne Zahlen: math.pi, math.sqrt(...)
# (np.pi geht genauso. Mit NumPy braucht man math selten.)


# ---------------------------------------------------------------------
# 1. VARIABLEN, DATENTYPEN, AUSGABE
# ---------------------------------------------------------------------
pruefstand = "PS-07"      # str   (Text)          -> in Anführungszeichen
dt = 1.0                  # float (Dezimalzahl)   -> Dezimalzeichen ist der PUNKT
anzahl_zyklen = 3         # int   (ganze Zahl)
laeuft = True             # bool  (True / False, groß geschrieben!)

print(type(dt), type(anzahl_zyklen), type(pruefstand), type(laeuft))
print(type(10 / 2))       # <class 'float'>: "/" liefert IMMER float, auch 10 / 2 = 5.0

# f-String: Text + Variablen. Format hinter dem Doppelpunkt:
#   :.2f = 2 Nachkommastellen   :.0f = ganzzahlig gerundet   :>8.2f = 8 Zeichen breit
# !!! f-Strings erzeugen TEXT. Rechne immer mit Zahlen, formatiere erst beim print.
print(f"Prüfstand {pruefstand}: Abtastintervall {dt:.1f} s, {anzahl_zyklen} Zyklen")

# Rechenoperatoren
print(2 ** 3)             # 8   Potenz           [MATLAB: 2^3]
print(17 // 5)            # 3   Ganzzahl-Division (wie oft passt 5 in 17?)
print(17 % 5)             # 2   Rest (Modulo)    [MATLAB: mod(17, 5)]
# Vergleiche: ==  !=  <  >  <=  >=       Logik: and  or  not   [MATLAB: &&  ||  ~]
# !!! "=" speichert einen Wert, "==" vergleicht.


# ---------------------------------------------------------------------
# 2. LISTEN  (allgemeiner Container, KEIN Vektor zum Rechnen!)
# ---------------------------------------------------------------------
gaenge = [1, 2, 3, 4, 5, 6]
print(gaenge[0])          # 1       Index startet bei 0!        [MATLAB: gaenge(1)]
print(gaenge[-1])         # 6       letztes Element             [MATLAB: gaenge(end)]
print(gaenge[1:4])        # [2, 3, 4]  Start inklusive, Ende EXKLUSIVE (Anzahl = Ende - Start)
print(gaenge[:3])         # [1, 2, 3]  die ersten 3
print(gaenge[-2:])        # [5, 6]     die letzten 2
print(gaenge[::2])        # [1, 3, 5]  jedes 2. Element (Schrittweite)
gaenge.append(7)          # hängt GENAU EIN Element hinten an
print(len(gaenge))        # 7       Anzahl                      [MATLAB: length]
print(gaenge * 2)         # !!! Liste wird WIEDERHOLT, nicht elementweise multipliziert
# Merke: ( ) = Funktion aufrufen, [ ] = Liste anlegen / auf Element zugreifen


# ---------------------------------------------------------------------
# 3. SCHLEIFEN & BEDINGUNGEN  (Einrückung = 4 Leerzeichen ist PFLICHT)
# ---------------------------------------------------------------------
oel_stichproben = [82.4, 85.1, 79.8, 91.3, 88.0]   # °C

# --- Akkumulator-Muster: Startwert VOR der Schleife! ---
summe = 0
for wert in oel_stichproben:      # "wert" = direkt das Element (kein Index nötig)
    summe += wert                 # += heißt "addiere dazu"  (!!! nicht =+)
mittelwert = summe / len(oel_stichproben)
print(f"Mittelwert: {mittelwert:.2f} °C")

# --- Zählen + if / elif / else: strengste Bedingung ZUERST ---
anzahl_kritisch = 0
for wert in oel_stichproben:
    if wert > 90:
        status = "KRITISCH"
        anzahl_kritisch += 1      # Zähler: pro Treffer um 1 erhöhen
    elif wert > 85:               # [MATLAB: elseif]
        status = "erhöht"
    else:
        status = "OK"
    print(f"{wert:6.1f} °C -> {status}")
print(f"Kritische Werte: {anzahl_kritisch}")

# --- range(): Schleife über Zahlen, Ende exklusiv ---
for i in range(3):                # i = 0, 1, 2     [MATLAB: for i = 0:2]
    print("Durchlauf", i)

# --- Minimum "von Hand" suchen (Kandidaten-Muster) ---
kleinster = oel_stichproben[0]    # Startwert = erstes Element
for wert in oel_stichproben:
    if wert < kleinster:
        kleinster = wert
print("Minimum:", kleinster)


# ---------------------------------------------------------------------
# 4. FUNKTIONEN  (eine Funktion = eine Aufgabe, Ergebnis mit return)
# ---------------------------------------------------------------------
def ms_aus_kmh(v_kmh):
    """Rechnet km/h in m/s um. (Der Text hier ist die Dokumentation der Funktion.)"""
    return v_kmh / 3.6            # return gibt den Wert ZURÜCK; print würde ihn nur anzeigen


def leistung_kw(moment_nm, drehzahl_1min):
    """Mechanische Leistung P = M * omega, omega = 2*pi*n/60. Ergebnis in kW."""
    omega = 2 * np.pi * drehzahl_1min / 60     # rad/s
    return moment_nm * omega / 1000            # W -> kW


def status_oel(temp, grenze=100.0):
    """Gibt einen Text zurück. 'grenze' hat einen Standardwert (optionaler Parameter)."""
    if temp > grenze:
        return "ZU HEISS"
    elif temp > grenze - 10:
        return "Achtung"
    return "OK"                   # (else ist nicht nötig, wenn davor return steht)


print(ms_aus_kmh(100))                      # 27.77...
print(leistung_kw(250, 4000))               # 104.7 kW  (hier mit Zahlen, unten auch mit ganzen Spalten)
print(status_oel(95), status_oel(95, grenze=90))   # Keyword-Argument: name=wert
# !!! Parameter (Platzhalter in def) und Argument (Wert beim Aufruf) nicht verwechseln:
#     In der Funktion nur mit den PARAMETERN rechnen, nie mit Variablen von außen.
# !!! print vs. return: Eine Funktion, die nur print macht, liefert None zurück.


# ---------------------------------------------------------------------
# 5. NUMPY  (Rechnen auf ganzen Arrays, ohne Schleife)
# ---------------------------------------------------------------------
a = np.array([4, 7, 9, 12])
print(a * 2)                      # [ 8 14 18 24]  elementweise (anders als Liste!)  [MATLAB: a .* 2]
print(a + a, a ** 2)              # elementweise; Matrixprodukt wäre a @ b

# Zeitachsen und Wertebereiche
zeit = np.arange(0, 300, dt)      # 0, 1, 2, ... 299     (Ende exklusiv!)  [MATLAB: 0:dt:299]
t_fein = np.linspace(0, 1, 5)     # 5 Punkte von 0 bis 1 (Ende INKLUSIVE)    [MATLAB: linspace]
print(t_fein)

# Mathe-Funktionen wirken auf das ganze Array
print(np.sqrt(a), np.exp(-a), np.sin(a))

# Kennwerte
print(np.mean(a), np.max(a), np.min(a), np.std(a), np.sum(a))
print(np.argmax(a))               # POSITION (Index) des Maximums, nicht der Wert

# Maske (True/False pro Element) + logisches Indexieren   [MATLAB: a(a > 5)]
maske = a > 5                     # [False  True  True  True]
print(a[maske])                   # nur die Elemente, bei denen True steht
print(np.sum(maske))              # Anzahl True (True=1, False=0)  -> "Wie viele sind > 5?"
print(a[(a > 5) & (a < 12)])      # mehrere Bedingungen: & (und)  | (oder), jede in Klammern!
# !!! In NumPy/pandas: & und | mit Klammern. NICHT "and"/"or" (die gehen nur bei Einzelwerten).

# Zufallszahlen (Messrauschen simulieren) + Interpolation (Stützstellen -> Verlauf)
np.random.seed(1)                 # gleiche "Zufallszahlen" bei jedem Lauf (reproduzierbar)
rauschen = np.random.normal(0, 1, 5)    # 5 Werte, Mittelwert 0, Streuung 1
verlauf = np.interp([0, 30, 60], [0, 60], [1000, 3000])   # np.interp(gesucht, x-Stützstellen, y-Stützstellen)
print(verlauf)                    # [1000. 2000. 3000.]


# ---------------------------------------------------------------------
# 6. PRÜFSTANDSDATEN ERZEUGEN UND ALS "DEUTSCHE CSV" SPEICHERN
# ---------------------------------------------------------------------
# (Normalerweise bekommst du so eine Datei vom Datenlogger.)
np.random.seed(42)
drehzahl = np.interp(zeit, [0, 60, 240, 300], [1000, 1000, 6000, 1000])      # U/min
drehzahl = drehzahl + np.random.normal(0, 15, len(zeit))                      # + Rauschen
moment = 350 - 0.00003 * (drehzahl - 4000) ** 2 + np.random.normal(0, 3, len(zeit))   # Nm
oeltemp = 90 - 70 * np.exp(-zeit / 120) + np.random.normal(0, 0.3, len(zeit)) # °C

# DataFrame aus einem Dictionary: {"Spaltenname": Werte, ...}
roh = pd.DataFrame({"zeit_s": zeit,
                    "n_1min": drehzahl.round(1),
                    "M_Nm": moment.round(1),
                    "oel_C": oeltemp.round(2)})
roh.loc[[50, 51, 200], "oel_C"] = np.nan     # 3 Messaussetzer simulieren (NaN = fehlt)
# Deutsches Format: Semikolon als Trenner, Komma als Dezimalzeichen
roh.to_csv("pruefstand.csv", index=False, sep=";", decimal=",")


# ---------------------------------------------------------------------
# 7. PANDAS: EINLESEN, PRÜFEN, FILTERN, RECHNEN
# ---------------------------------------------------------------------
# --- Einlesen: sep= und decimal= an die Datei anpassen (Keyword-Argumente) ---
# !!! Ohne diese Parameter erkennt read_csv bei deutschen Dateien Unsinn (4 Spalten, Zahlen kaputt).
df = pd.read_csv("pruefstand.csv", sep=";", decimal=",")

# --- Datei mit Kopfzeilen (Metadaten VOR den Spaltennamen) ---
# !!! "ParserError" heißt meistens: vor der Tabelle stehen Zeilen mit anderem Format.
#     Erst die Rohdatei ansehen:  print(open("datei.csv", encoding="utf-8").read()[:500])
# Dann entweder die ersten Zeilen überspringen (Anzahl abzählen, Leerzeilen zählen mit) ...
#     df = pd.read_csv("datei.csv", sep=";", decimal=",", skiprows=5)
# ... oder alle Zeilen ignorieren, die mit einem bestimmten Zeichen beginnen:
#     df = pd.read_csv("datei.csv", sep=";", decimal=",", comment="#")

# --- Spalten umbenennen, Fehlwerte säubern (Demo mit kleiner Tabelle) ---
demo = pd.DataFrame({"Zeit [s]": [0.0, 0.1, 0.2], "Druck [bar]": [1.0, -999, 2.5]})
demo.columns = ["zeit_s", "p_bar"]         # ALLE Namen auf einmal: Liste in der Reihenfolge der Spalten
# demo = demo.rename(columns={"alt": "neu"})   # einzelne Spalten; liefert NEUE Tabelle -> zuweisen!
demo = demo.replace(-999, np.nan)          # Fehlwertcode (Zahl, ohne Anführungszeichen) -> echte Lücke
# gezielt nur EINE Spalte (Maske als Zeilenauswahl, wie bei .loc[[50, 51], ...] oben):
# demo.loc[demo["p_bar"] == -999, "p_bar"] = np.nan
print(demo)
# Faustregel für jede Auswertung: Einlesen -> Bereinigen -> Berechnen
# Tipp: Fehlwertcodes (-999, 9999, ...) fallen im describe() beim min oder max auf.

# --- Erster Check bei JEDER neuen Datei ---
print(df.head())                  # erste 5 Zeilen   (tail() = letzte 5, head(10) = 10 Zeilen)
print(df.shape)                   # (Zeilen, Spalten) = (300, 4)
print(df.dtypes)                  # Datentyp je Spalte: alles float64? Sonst stimmt das Einlesen nicht
print(df.describe())              # count, mean, std, min, Quartile, max pro Spalte
print(df.isna().sum())            # fehlende Werte pro Spalte (count < Zeilenzahl in describe = Lücken!)
print(df[df["oel_C"].isna()])     # welche Zeilen haben Lücken?

# --- Spalten ansprechen & neue Spalten anlegen (rechnet für ALLE Zeilen auf einmal) ---
df["P_kW"] = leistung_kw(df["M_Nm"], df["n_1min"])      # deine eigene Funktion, auf ganze Spalten!
df["oel_K"] = df["oel_C"] + 273.15

# --- Kennwerte einer Spalte ---
print(df["oel_C"].mean())         # Mittelwert: pandas ÜBERSPRINGT NaN automatisch
print(np.mean(df["oel_C"].to_numpy()))   # !!! NumPy ergibt hier nan, weil es NaN nicht überspringt
print(df["P_kW"].max())           # Wert des Maximums

# --- Zeile des Maximums finden: Spalte mit Maximum VERGLEICHEN (==), nicht nur .max() einsetzen ---
p_max = df["P_kW"].max()
print(df[df["P_kW"] == p_max])    # ganze Zeile, inkl. Zeitpunkt und Drehzahl
print(df["zeit_s"][df["P_kW"] == p_max].iloc[0])   # nur die Zeit, als nackte Zahl (.iloc[0] = erster Wert)
# Kurzform: df["P_kW"].idxmax() liefert direkt die Zeilennummer, df.loc[nr, "spalte"] den Wert

# --- Filtern mit Masken (wie bei NumPy) ---
heiss = df[df["oel_C"] > 80]                                   # eine Bedingung
phase = df[(df["zeit_s"] >= 60) & (df["zeit_s"] <= 240)]       # zwei Bedingungen: & und Klammern!
print(len(heiss), "Messpunkte über 80 °C")
print(f"Mittlere Leistung im Hochlauf: {phase['P_kW'].mean():.1f} kW")

# --- Erster Zeitpunkt, an dem eine Grenze überschritten wird ---
t_80 = df["zeit_s"][df["oel_C"] > 80].iloc[0]       # [Bedingung] filtert, .iloc[0] nimmt den ersten
print(f"80 °C erstmals erreicht bei {t_80:.0f} s")

# --- Dauer über einem Grenzwert: Anzahl Messpunkte x Abtastintervall ---
dauer_80 = (df["oel_C"] > 80).sum() * dt
print(f"Dauer über 80 °C: {dauer_80:.0f} s")
# Gleichwertig mit der gefilterten Tabelle: len(df[df["oel_C"] > 80]) * dt
# !!! NICHT df["zeit_s"][...].sum() * dt  -> das addiert die ZEITSTEMPEL selbst statt sie zu zählen.

# --- Strecke aus Geschwindigkeit: Summe von (v in m/s x dt), nur über eine Teilmenge der Zeilen ---
teil = df[df["n_1min"] > 4000]                  # gefilterte Tabelle: nur Zeilen mit hoher Drehzahl
v_ms_demo = teil["n_1min"] / 60                 # (nur ein Zahlenbeispiel, hier kein echter Weg)
print(f"Summe über Teilmenge: {(v_ms_demo * dt).sum():.1f}")   # Einheit im Text MUSS zum Ergebnis passen!
# !!! Rauschen: Der ERSTE Treffer kann durch einen einzelnen Ausreißer zu früh sein
#     (deshalb nimmt man in der Praxis gleitende Mittelwerte oder Mindestdauern).

# --- Sortieren, Fehlende Werte, Datei speichern ---
top3 = df.sort_values("P_kW", ascending=False).head(3)    # 3 Zeilen mit der höchsten Leistung
print(top3[["zeit_s", "n_1min", "P_kW"]])                 # nur bestimmte Spalten: Liste in [ ]
sauber = df.dropna()                                      # Zeilen mit NaN entfernen (neue Tabelle)
print(len(df), "->", len(sauber), "Zeilen")
df.to_csv("pruefstand_ausgewertet.csv", index=False, sep=";", decimal=",")


# ---------------------------------------------------------------------
# 8. MATPLOTLIB: MESSSCHRIEB
# ---------------------------------------------------------------------
# Reihenfolge: erst ALLES zeichnen, dann beschriften / legend(), ganz am Ende savefig + show!
plt.figure(figsize=(9, 8))               # Bildgröße in Zoll (Breite, Höhe)

plt.subplot(3, 1, 1)                     # 3 Zeilen, 1 Spalte, Diagramm Nr. 1  [MATLAB: subplot(3,1,1)]
plt.plot(df["zeit_s"], df["n_1min"], label="Drehzahl")
plt.ylabel("Drehzahl in 1/min")
plt.title("Prüfstandslauf PS-07")
plt.legend()
plt.grid(True)

plt.subplot(3, 1, 2)                     # Diagramm Nr. 2
plt.plot(df["zeit_s"], df["P_kW"], color="tab:green", label="Leistung")
plt.scatter(df["zeit_s"][df["P_kW"] == p_max], [p_max],      # einzelne Punkte hervorheben
            color="red", zorder=3, label="Maximum")           # zorder=3: Punkt liegt VOR der Linie
plt.ylabel("Leistung in kW")
plt.legend()
plt.grid(True)

plt.subplot(3, 1, 3)                     # Diagramm Nr. 3
plt.plot(df["zeit_s"], df["oel_C"], label="Öltemperatur")
plt.axhline(80, color="r", linestyle="--", label="Warngrenze")    # horizontale Linie  [MATLAB: yline]
plt.xlabel("Zeit in s")
plt.ylabel("Öltemperatur in °C")
plt.xlim(0, 300)                         # Achsenbereich festlegen (ylim analog)
plt.legend()                             # !!! erst NACH axhline aufrufen, sonst fehlt die Linie in der Legende
plt.grid(True)

plt.tight_layout()                       # verhindert überlappende Beschriftungen
plt.savefig("pruefstand.png", dpi=150)   # !!! VOR plt.show(), sonst ist das Bild leer
plt.show()

# Schnellplot direkt aus pandas (nutzt intern matplotlib):
# df.plot(x="zeit_s", y="oel_C")


# ---------------------------------------------------------------------
# 9. MESSBERICHT (alles in Variablen, sauber formatiert ausgeben)
# ---------------------------------------------------------------------
print("=" * 44)
print(f" MESSBERICHT {pruefstand}")
print("=" * 44)
print(f" Max. Leistung:     {p_max:8.1f} kW  (t = {df['zeit_s'][df['P_kW'] == p_max].iloc[0]:.0f} s)")
print(f" Max. Drehzahl:     {df['n_1min'].max():8.0f} 1/min")
print(f" Mittl. Öltemp.:    {df['oel_C'].mean():8.1f} °C")
print(f" 80 °C erreicht bei:{t_80:8.0f} s")
print(f" Dauer über 80 °C:  {dauer_80:8.0f} s")
print(f" Fehlende Werte:    {int(df['oel_C'].isna().sum()):8d}")
print("=" * 44)


# =====================================================================
#  FALLEN ZUM NACHSCHLAGEN
# =====================================================================
#  1. Notebook: alte Variablen bleiben im Speicher -> vor "fertig" Sitzung neu starten, alles ausführen.
#  2. Nur die LETZTE Zeile einer Colab-Zelle wird automatisch angezeigt -> print() benutzen.
#  3. Index ab 0, Slice-Ende exklusiv: x[1:4] hat 3 Elemente.
#  4. ( ) = Funktion aufrufen, [ ] = Element / Liste.
#  5. "+=" erhöht, "=+" setzt nur. Startwerte (summe = 0) stehen VOR der Schleife.
#  6. Liste * 2 wiederholt, Array * 2 rechnet. Zum Rechnen: NumPy.
#  7. Maske: Spalte mit Zahl VERGLEICHEN (df[df["x"] == df["x"].max()]), nicht nur die Zahl einsetzen.
#  8. Mehrere Bedingungen: (a) & (b), nicht "and"; jede in Klammern.
#  9. print zeigt nur an, return gibt zurück. Rechnende Funktionen -> return.
# 10. Deutsche CSV: sep=";" und decimal="," angeben. Danach immer df.head(), df.shape und df.dtypes prüfen.
# 11. Dauer = ANZAHL Messpunkte x dt (len(...) oder Maske.sum()), nicht die Summe der Zeit-Spalte.
# 12. Einheit im Ausgabetext muss zum Ergebnis passen (m vs. km). Läuft fehlerfrei, ist aber falsch!
# 13. Grenzwerte als Variable anlegen (grenze = 300), damit Rechnung, Plot und Bericht dieselbe Zahl nutzen.
# 14. replace(...) und rename(...) liefern eine NEUE Tabelle -> wieder zuweisen.
