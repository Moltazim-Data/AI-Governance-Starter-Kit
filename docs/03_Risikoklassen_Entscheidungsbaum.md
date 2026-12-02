# Risikoklassen – Entscheidungsbaum (vereinfacht)
*Ersteinschätzung nach EU AI Act (Verordnung (EU) 2024/1689, geändert durch den AI-Omnibus (EU) 2026/1744). Keine Rechtsberatung.*

```mermaid
flowchart TD
    A[Neuer KI-Use-Case] --> B{Verbotene Praxis?<br/>Social Scoring, Emotionserkennung<br/>am Arbeitsplatz, Manipulation}
    B -- ja --> X[VERBOTEN<br/>nicht einsetzen]
    B -- nein --> C{Anhang III?<br/>z. B. Bewerber:innen-Auswahl,<br/>Leistungsbewertung, Arbeitszuteilung<br/>nach Verhalten}
    C -- ja --> H[HOCHRISIKO<br/>Recht, Datenschutz, Betriebsrat,<br/>menschliche Aufsicht]
    C -- nein --> D{Interagiert mit Menschen<br/>oder erzeugt Inhalte?}
    D -- ja --> T[BEGRENZT – Transparenz<br/>KI kennzeichnen, Art. 50]
    D -- nein --> M[MINIMAL<br/>Richtlinie + Schulung]
    H --> G[Immer zusätzlich: DSGVO-Checkliste]
    T --> G
    M --> G
```

| Klasse | Beispiel aus der Gastronomie | Was tun? |
|---|---|---|
| Verboten | Kamera erkennt Stimmung von Mitarbeitenden | nicht einsetzen |
| Hoch | KI sortiert Bewerbungen für Küchenpersonal | nur mit Freigabe, Mensch entscheidet, Betriebsrat |
| Begrenzt (Transparenz) | Speiseplan-Chatbot auf der Website | „Sie chatten mit einer KI“ anzeigen |
| Minimal | Portionsprognose, Allergen-Check von Rezepturen | Richtlinie + Schulung, DSGVO prüfen |
