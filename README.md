# Potentiality Engine v3.4

**GitHub Research Edition**

Potentiality Engine is an experimental symbolic ontology and resonance feedback engine for philosophical reflection.

It transforms a question into a recursive inquiry loop:

```text
Empirie -> Substanz -> Form -> Ur-Intention -> Urbewusstsein -> Pure Potentiality
```

Then it generates a new question downstream:

```text
Pure Potentiality -> Urbewusstsein -> Ur-Intention -> Resonance Channel -> Form -> Substanz -> Empirie
```

The result is not a prediction system. It is a philosophical research instrument for recursive self-reflection, intention mapping, resonance tracking and question synthesis.

---

## What is new in v3.4?

v3.4 is a precision release. It fixes the remaining visible quality issues found in v3.3 without adding external dependencies.

1. **Adjective attractor fix**  
   German inflected adjectives such as `reinen`, `reine`, `reiner`, `reines`, `reinem` are filtered out so they cannot become false core attractors.

2. **Improved EN/DE language detector**  
   Language detection now uses explicit German/English scoring instead of allowing ontology hints to dominate. English questions about `awareness` or `consciousness` remain English.

3. **Tautology protection**  
   Generated questions are rejected when they ask a concept about itself, for example:  
   `Was zeigt Bewusstsein ueber die Natur des Bewusstseins?`

4. **Cleaner recursive loops**  
   Generated template helper words such as `zeigt`, `ueber`, `bevor`, `waehrend` are more aggressively filtered.

5. **Backward-compatible aliases**  
   `PotentialityEngineV33` and `PotentialityEngineV32` remain available as aliases for `PotentialityEngineV34`.

---

## Previous improvements kept

- Corrected update order: downstream generation happens after memory/channel update.
- German and English question templates.
- Loop-language lock.
- Cross-language display mapping.
- JSON export.
- No external dependencies.
- Clear research/disclaimer framing.

---

## Installation

No installation is required.

Download the file:

```text
potentiality_engine_v3_4.py
```

Run it with Python 3:

```bash
python potentiality_engine_v3_4.py
```

---

## Minimal usage

```python
from potentiality_engine_v3_4 import PotentialityEngineV34

engine = PotentialityEngineV34()

log = engine.run_feedback_loop(
    initial_question="Was ist die Quelle der Wirklichkeit und der Moeglichkeit?",
    initial_keywords=["Wirklichkeit", "Bewusstsein", "Ursprung", "Verbindung"],
    cycles=5,
    verbose=True
)

engine.export_cycle_log_json("cycle_log.json")
```

---

## English loop example

```python
from potentiality_engine_v3_4 import PotentialityEngineV34

engine = PotentialityEngineV34()

engine.run_feedback_loop(
    initial_question="How can awareness become self-aware?",
    initial_keywords=["awareness", "consciousness", "origin"],
    cycles=5,
    verbose=True
)
```

---

## Core concept

The engine treats language as an empirical trace and recursively maps it through symbolic layers:

| Layer | Meaning |
|---|---|
| Empirie | observable language/question |
| Substanz | condensed symbolic density |
| Form | stable pattern and relation structure |
| Ur-Intention | directional vector of meaning |
| Urbewusstsein | intentional non-physical consciousness model |
| Pure Potentiality | unformed enabling source |
| Resonance Channel | flow quality between intention and form |

---

## Important disclaimer

Potentiality Engine is an experimental symbolic reflection tool.

It does **not** prove metaphysical claims.  
It does **not** predict future events.  
It is **not** medical, psychological, legal, financial or therapeutic advice.  
It is a philosophical and creative research instrument for recursive inquiry, intention mapping, resonance tracking and question generation.

---

## Suggested repository structure

Keep the repository simple:

```text
potentiality-engine/
├── potentiality_engine_v3_4.py
├── README.md
├── LICENSE
└── FUNDING.md
```

---

## Pay what you want / Support

If this tool is useful for your own research, creative work or philosophical exploration, you can support the project voluntarily.

**PayPal:** blaugelbolic@web.de

---

## License

MIT License.
