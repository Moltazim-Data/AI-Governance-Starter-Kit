import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tool"))
from risk_classifier import classify, classify_file  # noqa: E402

BASE = os.path.join(os.path.dirname(__file__), "..")


def test_minimal_forecast():
    r = classify({"use_case": "Portionsprognose", "personenbezogene_daten": "nein"})
    assert r.risk_class == "minimal"


def test_chatbot_is_transparency():
    r = classify({"use_case": "Speiseplan-Chatbot", "interagiert_mit_personen": "ja"})
    assert r.risk_class.startswith("begrenzt")
    assert any("informieren" in m for m in r.measures)


def test_recruiting_is_high_risk_and_needs_works_council():
    r = classify({"use_case": "CV-Vorauswahl", "personalauswahl": "ja", "personenbezogene_daten": "ja"})
    assert r.risk_class == "hoch"
    assert any("Betriebsrat" in m for m in r.measures)
    assert any("Art. 28" in m for m in r.measures)


def test_prohibited_stops_everything():
    r = classify({"use_case": "Stimmungs-Scan", "emotionserkennung_arbeitsplatz": "ja", "personenbezogene_daten": "ja"})
    assert r.risk_class == "verboten"
    assert len(r.measures) == 1


def test_health_data_flag():
    r = classify({"use_case": "Diät-Zuordnung", "personenbezogene_daten": "ja", "gesundheitsdaten": "ja"})
    assert any("Art. 9" in m for m in r.measures)


def test_register_file_runs():
    results = classify_file(os.path.join(BASE, "register", "use_cases.csv"))
    assert len(results) >= 8
    classes = {r.risk_class for r in results}
    assert {"minimal", "hoch", "verboten"} <= classes
