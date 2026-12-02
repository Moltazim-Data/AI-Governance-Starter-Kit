"""KI-Use-Case Risiko-Check (vereinfachte Ersteinschätzung nach EU AI Act + DSGVO-Hinweise).

Praxisprojekt / Lernprojekt – KEINE Rechtsberatung.
Liest ein Use-Case-Register (CSV), ordnet jedem Use Case eine vorläufige
Risikoklasse zu und listet die nötigen Maßnahmen auf.

Aufruf:
    python tool/risk_classifier.py register/use_cases.csv
    python tool/risk_classifier.py register/use_cases.csv --out register/use_cases_bewertet.csv
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass, field

# Vereinfachte Prüffragen. Spaltennamen im CSV = Schlüssel unten (ja/nein).
PROHIBITED_FLAGS = {
    "social_scoring": "Bewertung von Personen nach Sozialverhalten (Social Scoring)",
    "emotionserkennung_arbeitsplatz": "Emotionserkennung am Arbeitsplatz",
    "manipulation": "Manipulative / täuschende Beeinflussung von Personen",
}
HIGH_RISK_FLAGS = {
    "personalauswahl": "Auswahl von Bewerber:innen (Anhang III – Beschäftigung)",
    "leistungsbewertung_mitarbeitende": "Leistungsbewertung / Überwachung von Mitarbeitenden (Anhang III)",
    "arbeitszuteilung_nach_verhalten": "Arbeitszuteilung auf Basis von Verhalten/Merkmalen (Anhang III)",
}
TRANSPARENCY_FLAGS = {
    "interagiert_mit_personen": "System interagiert direkt mit Menschen (z. B. Chatbot) → Art. 50(1)",
    "erzeugt_inhalte": "System erzeugt Texte/Bilder/Audio → Kennzeichnung prüfen (Art. 50)",
}


@dataclass
class Result:
    use_case: str
    risk_class: str
    reasons: list[str] = field(default_factory=list)
    measures: list[str] = field(default_factory=list)


def _yes(value: str | None) -> bool:
    return str(value or "").strip().lower() in {"ja", "yes", "y", "1", "true", "x"}


def classify(row: dict) -> Result:
    name = row.get("use_case", "").strip() or "(ohne Namen)"
    res = Result(use_case=name, risk_class="minimal")

    prohibited = [txt for key, txt in PROHIBITED_FLAGS.items() if _yes(row.get(key))]
    high = [txt for key, txt in HIGH_RISK_FLAGS.items() if _yes(row.get(key))]
    transp = [txt for key, txt in TRANSPARENCY_FLAGS.items() if _yes(row.get(key))]

    if prohibited:
        res.risk_class = "verboten"
        res.reasons += prohibited
        res.measures.append("NICHT einsetzen – Use Case stoppen und mit Rechtsabteilung klären")
        return res  # keine weiteren Maßnahmen sinnvoll

    if high:
        res.risk_class = "hoch"
        res.reasons += high
        res.measures += [
            "Rechtsabteilung / Datenschutz vor Start einbinden",
            "Menschliche Aufsicht festlegen (Mensch entscheidet)",
            "Betriebsrat einbinden (ArbVG §§ 96, 96a)",
            "Datenschutz-Folgenabschätzung (DSGVO Art. 35) prüfen",
            "Hochrisiko-Pflichten nach Anhang III ab 02.12.2027 beachten (nach AI-Omnibus)",
        ]
    elif transp:
        res.risk_class = "begrenzt (Transparenz)"
        res.reasons += transp
        res.measures.append("Nutzer:innen klar informieren, dass sie mit KI interagieren bzw. Inhalte KI-generiert sind")
    else:
        res.reasons.append("Keine Hochrisiko-, Verbots- oder Transparenzmerkmale angegeben")

    # DSGVO-Hinweise gelten unabhängig von der AI-Act-Klasse
    if _yes(row.get("personenbezogene_daten")):
        res.measures += [
            "Rechtsgrundlage nach DSGVO Art. 6 dokumentieren",
            "Auftragsverarbeitungsvertrag mit dem Anbieter (DSGVO Art. 28)",
            "Datenminimierung: nur nötige Daten verwenden",
        ]
    if _yes(row.get("gesundheitsdaten")):
        res.measures.append("Besondere Kategorie (z. B. Allergien/Diäten einer Person) – DSGVO Art. 9 prüfen, DSFA wahrscheinlich nötig")
    if _yes(row.get("datentransfer_drittland")):
        res.measures.append("Drittlandtransfer prüfen (DSGVO Art. 44 ff., z. B. Data Privacy Framework / SCC)")
    if _yes(row.get("automatische_entscheidung")):
        res.measures.append("Keine rein automatisierte Entscheidung mit Rechtswirkung (DSGVO Art. 22) – Mensch prüft")

    res.measures.append("Mitarbeitende schulen (KI-Kompetenz, AI Act Art. 4) und Nutzungsrichtlinie anwenden")
    return res


def classify_file(path: str) -> list[Result]:
    with open(path, newline="", encoding="utf-8") as f:
        return [classify(row) for row in csv.DictReader(f)]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv_path")
    ap.add_argument("--out", help="Optional: Ergebnis als CSV speichern")
    args = ap.parse_args()

    results = classify_file(args.csv_path)
    for r in results:
        print(f"\n■ {r.use_case}  →  Risikoklasse: {r.risk_class.upper()}")
        for reason in r.reasons:
            print(f"   Grund: {reason}")
        for m in r.measures:
            print(f"   - {m}")

    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["use_case", "risikoklasse", "gruende", "massnahmen"])
            for r in results:
                w.writerow([r.use_case, r.risk_class, " | ".join(r.reasons), " | ".join(r.measures)])
        print(f"\nGespeichert: {args.out}")


if __name__ == "__main__":
    main()
