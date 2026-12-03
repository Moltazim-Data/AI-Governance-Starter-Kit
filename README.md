# AI Governance Starter Kit – Food Service & Catering

[![tests](https://github.com/Moltazim-Data/AI-Governance-Starter-Kit/actions/workflows/tests.yml/badge.svg)](https://github.com/Moltazim-Data/AI-Governance-Starter-Kit/actions/workflows/tests.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

> Practice project: how a food-service / catering company can introduce AI **safely, compliantly and with real benefit** – a use-case register with EU AI Act risk classes, an AI usage policy, a GDPR checklist and an AI-literacy training.

⚠️ **Sample data, not legal advice.** Deadlines as of December 2026 (incl. AI Omnibus (EU) 2026/1744). The policy, checklist and training documents are written in **German** for an Austrian company.

## Result (sample register, 11 use cases)
| EU AI Act risk class | Use cases |
|---|---|
| Minimal | Portion forecast, allergen check, invoice capture, shift-plan suggestion, diet matching*, feedback analysis |
| Limited (transparency) | Menu chatbot, knowledge assistant, marketing texts |
| High | Pre-screening of job applications |
| Prohibited | Emotion recognition via camera (negative example) |

\* Minimal under the AI Act, but **GDPR Art. 9** (health data) → impact assessment and human confirmation required.

![Use cases by risk class](docs/risk_overview.png)

## Contents
| Folder / file | Content |
|---|---|
| `register/KI_Use_Case_Register.xlsx` | 11 use cases with risk class, measures, benefit/effort, priority (formula), status dropdown, overview |
| `register/use_cases.csv` | the same use cases as input for the tool |
| `tool/risk_classifier.py` | preliminary risk class + required measures per use case (AI Act + GDPR notes) |
| `tests/` | pytest tests for the tool |
| `docs/01_KI_Nutzungsrichtlinie` (.md + .docx) | AI usage policy with traffic-light rules, roles, approval list |
| `docs/02_DSGVO_Checkliste_KI_Tools.md` | 14 GDPR checks before approving an AI tool |
| `docs/03_Risikoklassen_Entscheidungsbaum.md` | risk-class decision tree (Mermaid) + examples |
| `docs/04_AI_Act_Fristen.md` | key AI Act deadlines |
| `docs/05_Use_Case_Bewertung_Methode.md` | method: find → assess → pilot → decide |
| `training/` | 90-minute AI-literacy training (AI Act Art. 4) + quiz |

## Quick start
```bash
python tool/risk_classifier.py register/use_cases.csv
python tool/risk_classifier.py register/use_cases.csv --out register/use_cases_bewertet.csv
pip install -r requirements.txt && pytest -q
```

## What I learned
- Introducing AI = technology **and** rules **and** training.
- Many food-service use cases carry minimal AI Act risk – data protection is often the bigger issue.
- HR topics need special care (high risk, works council).

## Tech
Python 3 (standard library only) · pytest · Excel (openpyxl) · Markdown / Mermaid

## License
MIT – see [LICENSE](LICENSE). Sample data only.

---

### 🇩🇪 Kurzfassung
Praxisprojekt: KI-Governance-Starter-Kit für ein Gastronomie- und Cateringunternehmen – Use-Case-Register mit Risikoeinschätzung nach EU AI Act, Python-Klassifikator mit Tests, KI-Nutzungsrichtlinie, DSGVO-Checkliste und 90-Minuten-Schulung zur KI-Kompetenz. Alle Dokumente auf Deutsch, Musterdaten, keine Rechtsberatung.

**Author:** Abdelhamid Moltazim · Vienna
