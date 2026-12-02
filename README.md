# KI-Governance-Starter-Kit für Gastronomie & Catering

> Praxisprojekt: Wie ein Gastronomie-/Cateringunternehmen KI **sicher, rechtskonform und mit Nutzen** einführen kann – Use-Case-Register mit Risikoeinschätzung nach EU AI Act, Nutzungsrichtlinie, DSGVO-Checkliste und Schulungskonzept für KI-Kompetenz.
> *Practice project: an AI governance starter kit for a catering company – use-case register with EU AI Act risk classes, usage policy, GDPR checklist and AI-literacy training.*

⚠️ **Musterdaten, keine Rechtsberatung.** Fristen: Stand Dezember 2026 (inkl. AI-Omnibus (EU) 2026/1744).

## Inhalt
| Ordner / Datei | Inhalt |
|---|---|
| `register/KI_Use_Case_Register.xlsx` | 11 Use Cases mit Risikoklasse, Maßnahmen, Nutzen/Aufwand, Priorität (Formel), Status-Auswahl, Übersicht |
| `register/use_cases.csv` | dieselben Use Cases als Eingabe für das Tool |
| `tool/risk_classifier.py` | vorläufige Risikoklasse + Maßnahmen je Use Case (AI Act + DSGVO-Hinweise) |
| `tests/` | pytest-Tests für das Tool |
| `docs/01_KI_Nutzungsrichtlinie` (.md + .docx) | Muster-Richtlinie mit Ampel, Rollen, Freigabeliste |
| `docs/02_DSGVO_Checkliste_KI_Tools.md` | 14 Prüfpunkte vor der Freigabe eines KI-Tools |
| `docs/03_Risikoklassen_Entscheidungsbaum.md` | Entscheidungsbaum (Mermaid) + Beispiele |
| `docs/04_AI_Act_Fristen.md` | wichtige Fristen |
| `docs/05_Use_Case_Bewertung_Methode.md` | finden → bewerten → Pilot → entscheiden |
| `training/` | 90-Min.-Schulung „KI-Kompetenz“ + Quiz |

## Schnellstart
```bash
python tool/risk_classifier.py register/use_cases.csv
python tool/risk_classifier.py register/use_cases.csv --out register/use_cases_bewertet.csv
pip install pytest && pytest -q
```

## Ergebnis (Beispielregister)
| Risikoklasse | Use Cases |
|---|---|
| Minimal | Portionsprognose, Allergen-Check, Rechnungserfassung, Dienstplan-Vorschlag, Diät-Zuordnung*, Feedback-Auswertung |
| Begrenzt (Transparenz) | Speiseplan-Chatbot, Wissens-Assistent, Marketing-Texte |
| Hoch | Bewerbungs-Vorauswahl |
| Verboten | Stimmungserkennung per Kamera (Negativbeispiel) |

\* AI-Act-Klasse minimal, aber **DSGVO Art. 9** (Gesundheitsdaten) → Folgenabschätzung und menschliche Bestätigung.

## Was ich dabei gelernt habe
- KI-Einführung = Technik **und** Regeln **und** Schulung.
- Viele Gastro-Use-Cases haben minimales AI-Act-Risiko – Datenschutz ist oft der wichtigere Punkt.
- Personalthemen brauchen besondere Vorsicht (Hochrisiko, Betriebsrat).

## Tech
Python 3 · pandas-frei (nur Standardbibliothek) · pytest · Excel (openpyxl) · Markdown/Mermaid

**Autor:** Abdelhamid Moltazim · Wien
