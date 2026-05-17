# -*- coding: utf-8 -*-
"""
POTENTIALITY ENGINE v3.4 - GitHub Research Edition
Intentional Manifestation & Feedback Engine

Core ontology:
    pure_potentiality
        -> urbewusstsein
            -> ur_intention
                -> resonance_channel
                    -> form
                        -> substanz
                            -> empirie

Upstream analysis:
    empirie -> substanz -> form -> ur_intention -> urbewusstsein -> pure_potentiality

Downstream manifestation:
    pure_potentiality -> urbewusstsein -> ur_intention -> resonance_channel -> form -> substanz -> empirie

Important distinction:
    pure_potentiality = enabling source, not a selector
    urbewusstsein    = intentional non-physical consciousness using potentiality
    ur_intention     = directional vector of manifestation
    channel_state    = quality of flow, not identical with urbewusstsein

v3.4 GitHub Research Edition:
    1. Corrected update order:
       The next question is now generated after memory, attractors and channel_state
       have been updated with the current cycle.
    2. Better German language processing:
       Umlaut normalization, German stop words, German intention keywords,
       and simple German question synthesis.
    3. Clear research/disclaimer framing:
       This is a symbolic reflection engine, not a scientific proof engine,
       not a therapy tool and not a prediction system.
    4. No external dependencies.
    5. Compatible with ordinary Python 3 environments.

v3.4 focus:
    1. Keeps the v3.3 attractor-purity and loop-language fixes.
    2. Adds stricter German adjective filtering, including inflected forms such as "reinen".
    3. Reworks language detection with explicit EN/DE scoring so English consciousness/awareness
       questions no longer drift into German.
    4. Adds tautology protection for generated questions such as "Bewusstsein ueber Bewusstsein".

Author:
    Oliver Steinberg

Pay-what-you-want / support:
    PayPal: blaugelbolic@web.de
"""

from collections import defaultdict
import json
import math
import re


# ==============================================================
# DISCLAIMER
# ==============================================================

DISCLAIMER = """
POTENTIALITY ENGINE is an experimental symbolic reflection tool.

It does not prove metaphysical claims.
It does not predict future events.
It is not medical, psychological, legal, financial or therapeutic advice.
It is a philosophical and creative research instrument for recursive inquiry,
intention mapping, resonance tracking and question generation.
""".strip()


# ==============================================================
# UTILS
# ==============================================================

class TextTools:
    """
    Minimal text processing without external NLP libraries.

    The engine intentionally avoids heavy NLP dependencies.
    It uses simple normalization, stop-word removal and keyword matching.
    """

    STOP_EN = {
        "is", "the", "a", "an", "of", "what", "how", "why", "when", "where",
        "in", "and", "or", "from", "to", "into", "as", "does", "do", "did",
        "arise", "come", "with", "for", "on", "by", "be", "all", "this",
        "that", "it", "its", "are", "was", "were", "which", "who", "whom",
        "before", "becomes", "become", "measurable", "observable",
        "fundamental", "appear", "appears", "through", "between",
        "exist", "exists", "existed", "existing", "there"
    }

    STOP_DE = {
        "ist", "der", "die", "das", "ein", "eine", "einer", "eines", "einem",
        "was", "wie", "warum", "wann", "wo", "und", "oder", "aus", "von",
        "zu", "in", "als", "mit", "fuer", "für", "auf", "durch", "bei",
        "sich", "dem", "den", "des", "dies", "diese", "dieser", "dieses",
        "alles", "alle", "vor", "nach", "wird", "werden", "kann", "koennen",
        "können", "hat", "haben", "nicht", "nur", "noch", "auch", "im",
        "am", "an", "es", "er", "sie", "wir", "ihr",
        "existiert", "existieren", "existierte", "existierend", "gibt", "geben",
        "welche", "welcher", "welches", "bringt", "hervor", "bewahrt",
        "davor", "darin", "darauf", "verliert", "verlieren", "bleibt",
        "reine", "reiner", "reines", "reinem", "reinen",
        "zeigt", "zeigen", "ueber", "über", "bevor", "waehrend", "während",
        "daraus", "darin", "dadurch", "eigenen", "eigene", "eigener"
    }

    # Keep ontology-bearing terms out of STOP:
    # source, origin, nature, form, ursprung, quelle, form, wirklichkeit, bewusstsein.

    STOP = STOP_EN | STOP_DE

    GERMAN_HINTS = {
        "bewusstsein", "urbewusstsein", "wirklichkeit", "moeglichkeit",
        "möglichkeit", "quelle", "ursprung", "verbindung", "schoepfung",
        "schöpfung", "ordnung", "lebendig", "potenzialitaet", "potentialitaet",
        "potenzialität", "substanz", "intention", "feld", "resonanz"
    }

    ENGLISH_HINTS = {
        "awareness", "consciousness", "self", "self-aware", "self_awareness",
        "observer", "recognition", "memory", "reality", "possibility",
        "potential", "potentiality", "source", "origin", "ground",
        "connection", "relation", "field", "resonance", "creation",
        "coherence", "order", "structure", "form", "substance",
        "manifestation", "intention", "living", "life"
    }

    DISPLAY_MAP_DE = {
        "awareness": "Bewusstsein",
        "consciousness": "Bewusstsein",
        "self": "Selbst",
        "self-awareness": "Selbsterkenntnis",
        "self_awareness": "Selbsterkenntnis",
        "self-aware": "Selbstbewusstsein",
        "observer": "Beobachter",
        "recognition": "Erkenntnis",
        "memory": "Erinnerung",
        "reality": "Wirklichkeit",
        "possibility": "Moeglichkeit",
        "potential": "Potenzial",
        "potentiality": "Potenzialitaet",
        "pure": "rein",
        "source": "Quelle",
        "origin": "Ursprung",
        "ground": "Grund",
        "connection": "Verbindung",
        "relation": "Beziehung",
        "field": "Feld",
        "resonance": "Resonanz",
        "creation": "Schoepfung",
        "create": "Erschaffen",
        "creative": "schoepferisch",
        "structure": "Struktur",
        "coherence": "Kohaerenz",
        "order": "Ordnung",
        "form": "Form",
        "substance": "Substanz",
        "manifestation": "Manifestation",
        "intention": "Intention"
    }

    DISPLAY_MAP_EN = {
        "bewusstsein": "consciousness",
        "urbewusstsein": "urbewusstsein",
        "wirklichkeit": "reality",
        "moeglichkeit": "possibility",
        "potenzial": "potential",
        "potential": "potential",
        "potenzialitaet": "potentiality",
        "potentialitaet": "potentiality",
        "quelle": "source",
        "ursprung": "origin",
        "grund": "ground",
        "verbindung": "connection",
        "beziehung": "relation",
        "feld": "field",
        "resonanz": "resonance",
        "schoepfung": "creation",
        "ordnung": "order",
        "struktur": "structure",
        "kohaerenz": "coherence",
        "form": "form",
        "substanz": "substance",
        "intention": "intention"
    }

    @staticmethod
    def normalize_german_chars(text):
        """
        Normalizes common German characters before token filtering.

        Example:
            Möglichkeit -> moeglichkeit
            Schöpfung   -> schoepfung
        """
        text = str(text)
        replacements = {
            "ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss",
            "Ä": "Ae", "Ö": "Oe", "Ü": "Ue"
        }
        for old, new in replacements.items():
            text = text.replace(old, new)
        return text

    @staticmethod
    def clean_token(token):
        token = TextTools.normalize_german_chars(token)
        token = str(token).lower().strip()
        token = re.sub(r"[^a-z0-9_\-]+", "", token)
        return token

    @staticmethod
    def unique_keep_order(items):
        seen = set()
        out = []
        for item in items:
            item = TextTools.clean_token(item)
            if item and item not in TextTools.STOP and item not in seen:
                seen.add(item)
                out.append(item)
        return out

    @staticmethod
    def split_question(question):
        words = []
        raw_text = str(question)
        raw_text = raw_text.replace("?", " ").replace(".", " ").replace(",", " ")
        raw_text = raw_text.replace("!", " ").replace(":", " ").replace(";", " ")

        for raw in raw_text.split():
            token = TextTools.clean_token(raw)
            if token and token not in TextTools.STOP:
                words.append(token)

        return words

    @staticmethod
    def detect_language(question, keywords=None):
        """
        v3.4 language detector.

        Uses explicit EN/DE scoring instead of treating ontology hints as a hard switch.
        This prevents English questions about awareness/consciousness from drifting into
        German simply because both languages share nearby ontology fields.

        Returns:
            "de" for likely German
            "en" otherwise
        """
        raw_text = str(question)
        normalized = TextTools.normalize_german_chars(raw_text).lower()
        tokens = set(re.findall(r"[a-z0-9_\-]+", normalized))

        de_function_words = {
            "was", "wie", "warum", "wodurch", "woher", "welche", "welcher",
            "welches", "ist", "sind", "kann", "koennen", "wird", "werden",
            "der", "die", "das", "dem", "den", "des", "eine", "einer"
        }

        en_function_words = {
            "what", "how", "why", "where", "when", "which", "who", "whom",
            "is", "are", "can", "does", "do", "did", "will", "would",
            "the", "a", "an", "of", "from", "into", "through"
        }

        de_hints = {TextTools.clean_token(x) for x in TextTools.GERMAN_HINTS}
        en_hints = {TextTools.clean_token(x) for x in TextTools.ENGLISH_HINTS}

        de_score = 0.0
        en_score = 0.0

        if any(ch in raw_text for ch in ("ä", "ö", "ü", "ß", "Ä", "Ö", "Ü")):
            de_score += 4.0

        de_score += 3.0 * len(tokens & de_function_words)
        en_score += 3.0 * len(tokens & en_function_words)

        de_score += 1.0 * len(tokens & de_hints)
        en_score += 1.0 * len(tokens & en_hints)

        if keywords:
            key_tokens = {TextTools.clean_token(k) for k in keywords}
            # Keywords are only a weak tie-breaker. The actual question syntax wins.
            de_score += 0.35 * len(key_tokens & de_hints)
            en_score += 0.35 * len(key_tokens & en_hints)

        if de_score > en_score:
            return "de"
        if en_score > de_score:
            return "en"

        # Conservative fallback: no clear German signal means English/default.
        return "en"

    @staticmethod
    def base_term(term):
        """
        Reduces prefix chains without pretending to do true lemmatization.

        Examples:
            potential_source_of_reality -> reality
            nature_of_unit              -> unit
            quelle_der_wirklichkeit     -> wirklichkeit
        """
        if not term:
            return term

        term = TextTools.clean_token(term)
        parts = [p for p in str(term).split("_") if p]

        removable_prefixes = {
            "nature", "source", "potential", "before", "pattern",
            "substance", "trace", "field", "density",
            "natur", "quelle", "potenzial", "potential", "vor", "muster",
            "substanz", "spur", "feld", "dichte"
        }

        bridge_words = {"of", "der", "die", "das", "des", "von"}

        while len(parts) > 1 and parts[0] in removable_prefixes:
            parts = parts[1:]
            while parts and parts[0] in bridge_words:
                parts = parts[1:]

        return parts[-1] if parts else term

    @staticmethod
    def pretty_term(term, language="en"):
        """
        Keeps output language stable.

        v3.3 adds cross-language display mapping:
        - German output maps common English ontology terms to German.
        - English output maps common German ontology terms to English.

        This does not alter internal memory keys; it only improves generated questions.
        """
        raw = TextTools.clean_token(term)
        display = str(term).replace("_", " ")

        if language == "de":
            mapped = TextTools.DISPLAY_MAP_DE.get(raw)
            if mapped:
                return mapped
            replacements = {
                "moeglichkeit": "Moeglichkeit",
                "wirklichkeit": "Wirklichkeit",
                "bewusstsein": "Bewusstsein",
                "urbewusstsein": "Urbewusstsein",
                "schoepfung": "Schoepfung",
                "ursprung": "Ursprung",
                "verbindung": "Verbindung",
                "resonanz": "Resonanz",
                "potenzialitaet": "Potenzialitaet",
                "potentialitaet": "Potentialitaet",
                "substanz": "Substanz",
                "intention": "Intention",
                "form": "Form",
                "quelle": "Quelle",
                "ordnung": "Ordnung"
            }
            return replacements.get(raw, display)

        mapped = TextTools.DISPLAY_MAP_EN.get(raw)
        if mapped:
            return mapped
        return display


# ==============================================================
# TERM MEMORY
# ==============================================================

class TermMemory:
    """
    Persists terms over cycles.

    Persistence is NOT treated as proof.
    Persistence is treated as a symbolic sign of stable substance/form/intention traces.
    """

    def __init__(self, decay=0.84):
        self.weights = defaultdict(float)
        self.history = defaultdict(list)
        self.decay = float(decay)

    def snapshot(self):
        return dict(self.weights), {k: list(v) for k, v in self.history.items()}

    def update_after_cycle(self, terms, cycle_nr):
        for t in list(self.weights.keys()):
            self.weights[t] *= self.decay
            if self.weights[t] < 0.0001:
                del self.weights[t]

        for term in terms:
            base = TextTools.base_term(term)
            self.weights[base] += 1.0
            self.history[base].append(cycle_nr)

    def get_weight(self, term):
        return self.weights.get(TextTools.base_term(term), 0.0)

    def get_top(self, n=8):
        return sorted(self.weights.items(), key=lambda x: (-x[1], x[0]))[:n]

    def summary(self, n=8):
        return {t: round(w, 3) for t, w in self.get_top(n)}


# ==============================================================
# ATTRACTORS
# ==============================================================

class AttractorDetector:
    """
    Detects repeating form traces.

    Attractor status depends on:
        - recurrence
        - rhythm/regularity
        - memory weight
    """

    def __init__(self, threshold=2):
        self.threshold = int(threshold)

    def detect_from_snapshot(self, weights, history):
        attractors = {}

        for term, cycles in history.items():
            if len(cycles) < self.threshold:
                continue

            if len(cycles) > 1:
                gaps = [cycles[i + 1] - cycles[i] for i in range(len(cycles) - 1)]
                avg_gap = sum(gaps) / float(len(gaps))
                regularity = 1.0 / (1.0 + avg_gap)
            else:
                regularity = 0.0

            weight = weights.get(term, 0.0)
            recurrence = min(1.0, len(cycles) / 4.0)
            stability = round((0.55 * regularity) + (0.45 * recurrence), 3)

            if stability >= 0.58 and len(cycles) >= 3 and weight >= 1.2:
                status = "KERN_ATTRAKTOR"
            else:
                status = "ATTRAKTOR"

            attractors[term] = {
                "occurrences": len(cycles),
                "cycles": list(cycles),
                "stability": stability,
                "weight": round(weight, 3),
                "status": status
            }

        return dict(sorted(attractors.items(), key=lambda x: (-x[1]["weight"], x[0])))


# ==============================================================
# UR-INTENTION MODEL
# ==============================================================

class UrIntentionModel:
    """
    Models intention as a directional vector.

    Pure potentiality does not choose.
    Urbewusstsein is modeled as the intentional layer that uses potentiality.
    """

    AXES = {
        "coherence": {
            "keywords": {
                "coherence", "coherent", "order", "structure", "pattern", "form", "unity", "one",
                "ordnung", "struktur", "muster", "einheit", "zusammenhang", "kohärenz", "kohaerenz"
            },
            "description_en": "Orientation toward coherence, order and stable structure",
            "description_de": "Ausrichtung auf Zusammenhang, Ordnung und tragende Struktur"
        },
        "openness": {
            "keywords": {
                "open", "openness", "possibility", "potential", "infinite", "freedom", "unbounded",
                "offen", "offenheit", "moeglichkeit", "möglichkeit", "potenzial", "potential",
                "freiheit", "unbegrenzt", "weite"
            },
            "description_en": "Orientation toward possibility, openness and non-fixation",
            "description_de": "Ausrichtung auf Moeglichkeit, Weite und Nicht-Festlegung"
        },
        "self_awareness": {
            "keywords": {
                "awareness", "consciousness", "self", "observer", "recognition", "memory",
                "bewusstsein", "selbst", "beobachter", "erkenntnis", "erinnerung", "wahrnehmung"
            },
            "description_en": "Orientation toward self-awareness, recognition and reflection",
            "description_de": "Ausrichtung auf Selbsterkenntnis und Rueckbezug"
        },
        "creativity": {
            "keywords": {
                "create", "creative", "creation", "manifest", "manifestation", "emerge", "arise",
                "schoepfung", "schöpfung", "erschaffen", "kreativ", "manifestation", "entstehen",
                "hervorbringung", "gestaltung"
            },
            "description_en": "Orientation toward creation and new form",
            "description_de": "Ausrichtung auf Hervorbringung und neue Gestalt"
        },
        "connection": {
            "keywords": {
                "connection", "relation", "relate", "network", "cooperation", "exchange", "field",
                "verbindung", "beziehung", "netzwerk", "kooperation", "austausch", "feld",
                "resonanz", "wir", "gemeinsam"
            },
            "description_en": "Orientation toward relation, exchange and shared field",
            "description_de": "Ausrichtung auf Beziehung, Austausch und gemeinsames Feld"
        },
        "empirical_clarity": {
            "keywords": {
                "reality", "measurement", "empirie", "empirical", "unit", "smallest", "observable",
                "wirklichkeit", "messung", "messbar", "kleinste", "einheit", "sichtbar",
                "beobachtbar", "realitaet", "realität"
            },
            "description_en": "Orientation toward visibility, measurability and concrete appearance",
            "description_de": "Ausrichtung auf Sichtbarkeit, Messbarkeit und konkrete Erscheinung"
        },
        "living_source": {
            "keywords": {
                "life", "living", "lebendig", "source", "origin", "ground", "pure",
                "leben", "quelle", "ursprung", "grund", "rein", "urbewusstsein",
                "potenzialitaet", "potentialitaet", "potenzialität", "potentialität"
            },
            "description_en": "Orientation toward living origin and source relation",
            "description_de": "Ausrichtung auf lebendigen Ursprung und Quellenbezug"
        }
    }

    def infer_from_layers(self, question_terms, substanz, form, prior_intention=None, language="en"):
        scores = defaultdict(float)

        all_terms = [TextTools.base_term(t) for t in question_terms]

        for axis, data in self.AXES.items():
            normalized_keywords = {TextTools.clean_token(k) for k in data["keywords"]}
            for term in all_terms:
                if TextTools.clean_token(term) in normalized_keywords:
                    scores[axis] += 1.0

        for _term, info in substanz["substance_signatures"].items():
            density = info["density"]
            if density >= 0.8:
                scores["empirical_clarity"] += 0.25
                scores["coherence"] += 0.15

        for _term, info in form["form_patterns"].items():
            if info["form_level"] in ("KERN_FORM", "FORM"):
                scores["coherence"] += 0.35
                scores["self_awareness"] += 0.15
                if info.get("relation_count", 0) >= 2:
                    scores["connection"] += 0.15

        if prior_intention:
            for axis, value in prior_intention.get("axis_scores", {}).items():
                scores[axis] += 0.15 * value

        if not scores:
            scores["openness"] = 0.5

        max_score = max(scores.values()) if scores else 1.0
        normalized = {k: round(v / max_score, 3) for k, v in scores.items()}
        dominant = sorted(normalized.items(), key=lambda x: (-x[1], x[0]))
        dominant_axis = dominant[0][0]

        desc_key = "description_de" if language == "de" else "description_en"

        return {
            "layer": "ur_intention",
            "dominant_axis": dominant_axis,
            "axis_scores": dict(dominant),
            "interpretation": self.AXES[dominant_axis][desc_key],
            "role": "directional vector used by urbewusstsein to shape potentiality into form"
        }


# ==============================================================
# CHANNEL STATE
# ==============================================================

class ChannelState:
    """
    Channel is not urbewusstsein itself.
    It is the flow quality through which intention becomes form.
    """

    def __init__(self):
        self.flow_total = 0
        self.resonance_fields = defaultdict(float)
        self.clarity = 0.30
        self.noise = 0.70
        self.tension = 0.20
        self.last_dominant_axis = None

    @staticmethod
    def sigmoid(x):
        return 1.0 / (1.0 + math.exp(-x))

    def update_after_cycle(self, terms, attractors, intention):
        self.flow_total += len(terms)

        for term in terms:
            self.resonance_fields[TextTools.base_term(term)] += 1.0

        core_count = len([a for a in attractors.values() if a["status"] == "KERN_ATTRAKTOR"])
        attr_count = len(attractors)

        dominant = intention.get("dominant_axis")

        if self.last_dominant_axis is None:
            continuity = 0.5
        elif self.last_dominant_axis == dominant:
            continuity = 1.0
        else:
            continuity = 0.25
            self.tension = min(1.0, self.tension + 0.10)

        self.last_dominant_axis = dominant

        raw = (-0.5 + 0.55 * core_count + 0.18 * attr_count + 0.50 * continuity)
        target_clarity = self.sigmoid(raw)

        self.clarity = (0.72 * self.clarity) + (0.28 * target_clarity)
        self.noise = max(0.0, 1.0 - self.clarity)
        self.tension = max(0.0, self.tension * 0.92)

    def state(self):
        top_res = sorted(self.resonance_fields.items(), key=lambda x: (-x[1], x[0]))[:5]

        if self.clarity >= 0.72:
            status = "KLAR"
        elif self.clarity >= 0.48:
            status = "AKTIV"
        else:
            status = "AUFBAU"

        return {
            "clarity": round(self.clarity, 3),
            "noise": round(self.noise, 3),
            "tension": round(self.tension, 3),
            "flow_total": self.flow_total,
            "strongest_resonance": top_res,
            "channel_status": status,
            "note": "channel_state is flow quality, not urbewusstsein itself"
        }


# ==============================================================
# POTENTIALITY ENGINE v3.4
# ==============================================================

class PotentialityEngineV34:
    def __init__(self, memory_decay=0.84, freeze_loop_language=True):
        self.freeze_loop_language = bool(freeze_loop_language)
        self.loop_language = None
        self.memory = TermMemory(decay=memory_decay)
        self.attractor = AttractorDetector(threshold=2)
        self.intention_model = UrIntentionModel()
        self.channel = ChannelState()
        self.cycle_log = []
        self.last_intention = None

    # ----------------------------------------------------------
    # UPSTREAM
    # ----------------------------------------------------------

    def extract_empirie(self, question, keywords):
        language = TextTools.detect_language(question, keywords)
        words = TextTools.split_question(question)
        terms = TextTools.unique_keep_order(words + list(keywords))

        return {
            "layer": "empirie",
            "language": language,
            "terms": terms,
            "source_question": question,
            "note": "observable expression and starting point of upstream analysis"
        }

    def regress_to_substanz(self, empirie, memory_weights):
        signatures = {}

        for pos, term in enumerate(empirie["terms"]):
            base = TextTools.base_term(term)
            prior_weight = memory_weights.get(base, 0.0)

            prior_component = min(1.0, prior_weight / 3.0)
            position_component = max(0.0, 1.0 - (pos * 0.08))
            concreteness_component = 0.55 if len(base) <= 4 else 0.70

            density = (
                (0.55 * prior_component)
                + (0.25 * position_component)
                + (0.20 * concreteness_component)
            )

            if density >= 0.72:
                density_level = "DICHT"
            elif density >= 0.44:
                density_level = "MITTEL"
            else:
                density_level = "LEICHT"

            signatures[term] = {
                "base": base,
                "prior_memory_weight": round(prior_weight, 3),
                "density": round(density, 3),
                "density_level": density_level
            }

        return {
            "layer": "substanz",
            "substance_signatures": signatures,
            "note": "substanz is dense form; evaluated before current terms are written into memory"
        }

    def regress_to_form(self, substanz, attractors):
        patterns = {}
        terms = list(substanz["substance_signatures"].keys())

        for term, sinfo in substanz["substance_signatures"].items():
            base = sinfo["base"]
            is_attr = base in attractors
            relation_count = len([t for t in terms if t != term and TextTools.base_term(t) != base])
            density = sinfo["density"]
            attr_status = attractors.get(base, {}).get("status", "none")

            if attr_status == "KERN_ATTRAKTOR" and density >= 0.55:
                level = "KERN_FORM"
            elif is_attr or density >= 0.65:
                level = "FORM"
            elif density >= 0.40:
                level = "SUBSTANCE_FORM"
            else:
                level = "SURFACE"

            patterns[term] = {
                "base": base,
                "density": density,
                "is_attractor": is_attr,
                "attractor_status": attr_status,
                "relation_count": relation_count,
                "form_level": level
            }

        return {
            "layer": "form",
            "form_patterns": patterns,
            "note": "form is stable pattern, not the source itself"
        }

    def detect_intentional_trace(self, empirie, substanz, form):
        return self.intention_model.infer_from_layers(
            question_terms=empirie["terms"],
            substanz=substanz,
            form=form,
            prior_intention=self.last_intention,
            language=empirie.get("language", "en")
        )

    def regress_to_urbewusstsein(self, ur_intention):
        channel_state = self.channel.state()

        return {
            "layer": "urbewusstsein",
            "nature": "intentional non-physical consciousness",
            "role": "uses pure potentiality through intention to shape reality",
            "active_intention": ur_intention,
            "channel_state": channel_state,
            "distinction": "urbewusstsein has intention; channel_state describes flow quality"
        }

    def access_pure_potentiality(self, urbewusstsein, attractors):
        return {
            "layer": "pure_potentiality",
            "state": "lebendig",
            "nature": "unformed enabling source before form and substance",
            "does_not_choose": True,
            "made_available_to": "urbewusstsein",
            "visible_traces": {
                "attractors": attractors,
                "dominant_intention": urbewusstsein["active_intention"]["dominant_axis"],
                "channel_clarity": urbewusstsein["channel_state"]["clarity"]
            },
            "critical_note": "pure_potentiality enables; urbewusstsein intends; intention directs; form stabilizes"
        }

    # ----------------------------------------------------------
    # DOWNSTREAM
    # ----------------------------------------------------------

    def manifest_downstream(self, potentiality, urbewusstsein, ur_intention, form, cycle_nr, current_question=""):
        top_terms = self.memory.get_top(4)

        if not top_terms:
            candidates = []
            for _term, info in form["form_patterns"].items():
                candidates.append((info["base"], info["density"]))
            top_terms = sorted(candidates, key=lambda x: (-x[1], x[0]))[:4]

        if self.freeze_loop_language and self.loop_language:
            language = self.loop_language
        else:
            language = TextTools.detect_language(current_question, [t for t, _w in top_terms])

        next_question = self._synthesize_next_question(
            top_terms,
            ur_intention,
            cycle_nr,
            current_question=current_question,
            language=language
        )
        next_keywords = [t for t, _ in top_terms[:5]]

        flow = [
            {
                "layer": "pure_potentiality",
                "function": "enables",
                "output": "open field of possibility"
            },
            {
                "layer": "urbewusstsein",
                "function": "intends",
                "output": "intentional shaping impulse"
            },
            {
                "layer": "ur_intention",
                "function": "directs",
                "output": ur_intention["dominant_axis"]
            },
            {
                "layer": "resonance_channel",
                "function": "transmits",
                "output": urbewusstsein["channel_state"]["channel_status"]
            },
            {
                "layer": "form",
                "function": "stabilizes",
                "output": [
                    t for t, v in form["form_patterns"].items()
                    if v["form_level"] in ("KERN_FORM", "FORM")
                ]
            },
            {
                "layer": "substanz",
                "function": "condenses",
                "output": next_keywords
            },
            {
                "layer": "empirie",
                "function": "appears",
                "output": next_question
            }
        ]

        return {
            "layer": "downstream_manifestation",
            "cycle": cycle_nr,
            "flow": flow,
            "next_question": next_question,
            "next_keywords": next_keywords,
            "note": "generated after current memory/channel update in v3.2"
        }

    @staticmethod
    def _concept_key(value):
        """
        Normalizes concepts across EN/DE display forms for tautology detection.

        This is intentionally small and deterministic. It does not change memory keys;
        it only protects generated questions from asking the same concept about itself.
        """
        raw = TextTools.clean_token(str(value))

        equivalents = {
            "awareness": "consciousness",
            "consciousness": "consciousness",
            "self": "self",
            "self-aware": "consciousness",
            "self_aware": "consciousness",
            "self_awareness": "consciousness",
            "bewusstsein": "consciousness",
            "bewusstseins": "consciousness",
            "selbstbewusstsein": "consciousness",
            "selbsterkenntnis": "consciousness",
            "wirklichkeit": "reality",
            "realitaet": "reality",
            "reality": "reality",
            "moeglichkeit": "possibility",
            "possibility": "possibility",
            "potenzial": "potentiality",
            "potential": "potentiality",
            "potenzialitaet": "potentiality",
            "potentialitaet": "potentiality",
            "potentiality": "potentiality",
            "quelle": "source",
            "source": "source",
            "ursprung": "origin",
            "origin": "origin",
            "verbindung": "connection",
            "connection": "connection",
            "beziehung": "relation",
            "relation": "relation",
            "feld": "field",
            "field": "field",
            "resonanz": "resonance",
            "resonance": "resonance",
            "form": "form",
            "substanz": "substance",
            "substance": "substance",
            "intention": "intention"
        }

        if raw in equivalents:
            return equivalents[raw]

        if raw.endswith("s") and len(raw) > 6:
            raw = raw[:-1]

        return equivalents.get(raw, raw)

    def _select_distinct_terms(self, top_terms, language):
        primary = top_terms[0][0]

        primary_display = TextTools.pretty_term(primary, language)
        primary_key = self._concept_key(primary_display)

        secondary = None
        for term, _weight in top_terms[1:]:
            term_display = TextTools.pretty_term(term, language)
            if self._concept_key(term_display) != primary_key:
                secondary = term
                break

        if secondary is None:
            secondary = "Form" if language == "de" else "form"

        return primary, secondary

    def _is_tautological_question(self, question, primary_display, secondary_display):
        q_tokens = re.findall(r"[A-Za-zÄÖÜäöüß0-9_\\-]+", str(question))
        q_keys = [self._concept_key(t) for t in q_tokens]

        primary_key = self._concept_key(primary_display)
        secondary_key = self._concept_key(secondary_display)

        if primary_key and secondary_key and primary_key == secondary_key:
            return True

        # Reject patterns like:
        # "Was zeigt Bewusstsein ueber die Natur des Bewusstseins?"
        # "What does consciousness reveal about the nature of consciousness?"
        if q_keys.count(primary_key) >= 2:
            return True

        return False

    def _synthesize_next_question(self, top_terms, ur_intention, cycle_nr, current_question="", language="en"):
        """
        v3.2:
        Template selection is based on:
            - updated channel clarity
            - updated attractor depth
            - dominant intention axis
            - language heuristic

        It is not based on cycle_nr % len(templates).
        """

        if not top_terms:
            if language == "de":
                return "Was ist die Quelle aller Manifestation?"
            return "What is the source of all manifestation?"

        primary, secondary = self._select_distinct_terms(top_terms, language)

        axis = ur_intention["dominant_axis"]
        clarity = self.channel.state()["clarity"]

        weights, history = self.memory.snapshot()
        attractors = self.attractor.detect_from_snapshot(weights, history)
        kern_count = len([a for a in attractors.values() if a["status"] == "KERN_ATTRAKTOR"])

        last_questions = set()
        if current_question:
            last_questions.add(current_question.strip())
        if self.cycle_log:
            last_questions.add(self.cycle_log[-1]["question"].strip())
            prev_down = self.cycle_log[-1].get("downstream", {}).get("next_question", "")
            if prev_down:
                last_questions.add(prev_down.strip())

        p = TextTools.pretty_term(primary, language)
        s = TextTools.pretty_term(secondary, language)

        templates = self._question_templates(language)

        if clarity >= 0.72:
            phase = "klar"
        elif clarity >= 0.48:
            phase = "aktiv"
        else:
            phase = "aufbau"

        phase_templates = templates[phase]
        candidates = phase_templates.get(axis, list(phase_templates.values())[0])

        if kern_count >= 2 and len(candidates) > 1:
            candidates = candidates[1:]

        for candidate in candidates:
            q = candidate.format(p=p, s=s)
            if q.strip() not in last_questions and not self._is_tautological_question(q, p, s):
                return q

        if language == "de":
            fallbacks = [
                "Welche neue Grenze von {p} wird im naechsten Schritt sichtbar?",
                "Welche neue Beziehung wird durch {p} sichtbar?",
                "Welche tiefere Intention wird hinter {p} sichtbar?"
            ]
            for fallback in fallbacks:
                q = fallback.format(p=p, s=s)
                if q.strip() not in last_questions and not self._is_tautological_question(q, p, s):
                    return q
            return "Welche neue Schicht wird durch {0} sichtbar?".format(p)

        fallbacks = [
            "What new boundary of {p} becomes visible in the next step?",
            "What new relation becomes visible through {p}?",
            "What deeper intention becomes visible behind {p}?"
        ]
        for fallback in fallbacks:
            q = fallback.format(p=p, s=s)
            if q.strip() not in last_questions and not self._is_tautological_question(q, p, s):
                return q

        return "What new layer becomes visible through {0}?".format(p)

    @staticmethod
    def _question_templates(language):
        if language == "de":
            return {
                "aufbau": {
                    "empirical_clarity": [
                        "Was ist die Natur von {p}, bevor sie messbar wird?",
                        "Woher kommt {p}, bevor Form entsteht?",
                        "Was ermoeglicht {p}, als {s} zu erscheinen?"
                    ],
                    "coherence": [
                        "Was ist die gemeinsame Quelle von {p} und {s}?",
                        "Was haelt {p} zusammen, bevor daraus Muster wird?",
                        "Was ist {p}, bevor Struktur entsteht?"
                    ],
                    "living_source": [
                        "Welches lebendige Feld bringt {p} hervor?",
                        "Was ist {p} vor der Substanz?",
                        "Wo liegt der Ursprung von {p}?"
                    ],
                    "openness": [
                        "Was bleibt moeglich, bevor {p} Form annimmt?",
                        "Welches Feld der Potenzialitaet enthaelt {p}?",
                        "Wie offen ist {p} fuer andere Formen?"
                    ],
                    "self_awareness": [
                        "Was erkennt {p} als unterscheidbare Form?",
                        "Wie spiegelt {p} den eigenen Ursprung?",
                        "Welches Bewusstsein ermoeglicht {p}?"
                    ],
                    "creativity": [
                        "Welche neue Form kann aus {p} entstehen?",
                        "Wie erzeugt {p} {s}?",
                        "Welcher schoepferische Impuls bewegt {p}?"
                    ],
                    "connection": [
                        "Wie verbindet sich {p} mit {s}?",
                        "Welches Feld verbindet {p} und {s}?",
                        "Welcher Austausch geschieht zwischen {p} und {s}?"
                    ]
                },
                "aktiv": {
                    "empirical_clarity": [
                        "Wie verdichtet sich {p} zu {s}?",
                        "Welche Struktur macht {p} beobachtbar?",
                        "Wie formt Intention {p} in messbare Erscheinung?"
                    ],
                    "coherence": [
                        "Welche Struktur haelt {p} und {s} zusammen?",
                        "Wie wird {p} durch {s} kohärent?",
                        "Welches Ordnungsprinzip wirkt hinter {p}?"
                    ],
                    "living_source": [
                        "Wie bleibt {p} mit seiner lebendigen Quelle verbunden?",
                        "Was bewahrt {p} davor, den Ursprung zu verlieren?",
                        "Wie drueckt {p} den lebendigen Grund aus?"
                    ],
                    "openness": [
                        "Was zeigt {p} ueber reine Potenzialitaet?",
                        "Wie bleibt {p} offen, waehrend Form entsteht?",
                        "Welche Moeglichkeit traegt {p}, die {s} noch nicht zeigt?"
                    ],
                    "self_awareness": [
                        "Wie wird sich {p} seiner Beziehung zu {s} bewusst?",
                        "Was zeigt {p} ueber die Natur des Bewusstseins?",
                        "Wie spiegelt {p} die Intention hinter der Erscheinung?"
                    ],
                    "creativity": [
                        "Wie wird {p} durch {s} zu einem schoepferischen Akt?",
                        "Welche neue Wirklichkeit koennen {p} und {s} gemeinsam erzeugen?",
                        "Wie bewegt sich Intention durch {p}, um {s} zu erschaffen?"
                    ],
                    "connection": [
                        "Wie steht {p} durch das intentionale Feld mit {s} in Beziehung?",
                        "Welcher Austausch zwischen {p} und {s} erzeugt neue Form?",
                        "Wie erzeugen {p} und {s} gemeinsam die naechste Schicht?"
                    ]
                },
                "klar": {
                    "empirical_clarity": [
                        "Was ist {p} in seinem tiefsten Grund vor jeder Messung?",
                        "Was ist die Quelle von {p}, bevor daraus {s} wird?",
                        "Was zeigt {p} ueber den Ursprung der Wirklichkeit?"
                    ],
                    "coherence": [
                        "Welches tiefste Prinzip teilen {p} und {s}?",
                        "Was bleibt von {p}, wenn alle Form sich loest?",
                        "Woher stammt die Ordnung, die sich in {p} ausdrueckt?"
                    ],
                    "living_source": [
                        "Was ist der lebendige Grund, aus dem {p} hervorgeht?",
                        "Was ist {p}, bevor Urbewusstsein es intentional formt?",
                        "Wie wird reine Potenzialitaet durch {p} ausdrueckbar?"
                    ],
                    "openness": [
                        "Was ist reine Potenzialitaet, bevor sie als {p} ausdrueckbar wird?",
                        "Wie verweist {p} zurueck auf seine ungeformte Quelle?",
                        "Was ist {p}, wenn Intention feste Form wieder freigibt?"
                    ],
                    "self_awareness": [
                        "Welches Bewusstsein erkennt {p} als Form?",
                        "Wie spiegelt {p} das Bewusstsein, aus dem es hervorging?",
                        "Was ist {p}, wenn der Beobachter Teil des Beobachteten wird?"
                    ],
                    "creativity": [
                        "Was ist die schoepferische Quelle hinter {p} und {s}?",
                        "Wie nutzt Urbewusstsein Potenzialitaet, um {p} zu manifestieren?",
                        "Welche Ur-Intention hat {p} geformt?"
                    ],
                    "connection": [
                        "Welches Feld drueckt sich durch {p} und {s} zugleich aus?",
                        "Wie drueckt sich die Quelle durch {p} und {s} aus?",
                        "Was ist der gemeinsame Ursprung von {p} und {s}?"
                    ]
                }
            }

        return {
            "aufbau": {
                "empirical_clarity": [
                    "What is the nature of {p} before it becomes measurable?",
                    "Where does {p} come from before form?",
                    "What enables {p} to appear as {s}?"
                ],
                "coherence": [
                    "What is the common source of {p} and {s}?",
                    "What holds {p} together before it becomes pattern?",
                    "What is {p} before it has structure?"
                ],
                "living_source": [
                    "What living field gives rise to {p}?",
                    "What is {p} before substance?",
                    "Where does {p} originate?"
                ],
                "openness": [
                    "What remains possible before {p} takes form?",
                    "What field of potential contains {p}?",
                    "How open is {p} to other forms?"
                ],
                "self_awareness": [
                    "What recognizes {p} as distinct?",
                    "How does {p} reflect its own origin?",
                    "What consciousness enables {p}?"
                ],
                "creativity": [
                    "What new form can emerge from {p}?",
                    "How does {p} generate {s}?",
                    "What creative impulse drives {p}?"
                ],
                "connection": [
                    "How does {p} connect to {s}?",
                    "What field links {p} and {s}?",
                    "What exchange happens between {p} and {s}?"
                ]
            },
            "aktiv": {
                "empirical_clarity": [
                    "How does {p} condense into {s}?",
                    "What is the structure that makes {p} observable?",
                    "How does intention shape {p} into measurable form?"
                ],
                "coherence": [
                    "What structure holds {p} and {s} together?",
                    "How does {p} become coherent through {s}?",
                    "What is the ordering principle behind {p}?"
                ],
                "living_source": [
                    "How does {p} stay connected to its living source?",
                    "What keeps {p} from losing its origin?",
                    "How does {p} express the living ground?"
                ],
                "openness": [
                    "What does {p} reveal about pure potentiality?",
                    "How does {p} remain open while taking form?",
                    "What possibility does {p} hold that {s} does not?"
                ],
                "self_awareness": [
                    "How does {p} become aware of {s}?",
                    "What does {p} reveal about the nature of consciousness?",
                    "How does {p} reflect the intention behind it?"
                ],
                "creativity": [
                    "How does {p} become a creative act through {s}?",
                    "What new reality can {p} and {s} together generate?",
                    "How does intention move through {p} to create {s}?"
                ],
                "connection": [
                    "How does {p} relate to {s} through the intentional field?",
                    "What exchange between {p} and {s} generates new form?",
                    "How do {p} and {s} co-create the next layer?"
                ]
            },
            "klar": {
                "empirical_clarity": [
                    "What is {p} at its most fundamental before measurement?",
                    "What is the source of {p} before it becomes {s}?",
                    "What does {p} reveal about the origin of reality?"
                ],
                "coherence": [
                    "What is the deepest principle that {p} and {s} share?",
                    "What is {p} when all form dissolves?",
                    "What is the origin of the order expressed in {p}?"
                ],
                "living_source": [
                    "What is the living ground from which {p} emerges?",
                    "What is {p} before urbewusstsein intentionally shaped it?",
                    "How is pure potentiality made expressible through {p}?"
                ],
                "openness": [
                    "What is pure potentiality before it becomes expressible as {p}?",
                    "How does {p} point back to its unformed source?",
                    "What is {p} when intention releases fixed form?"
                ],
                "self_awareness": [
                    "What is the consciousness that recognizes {p} as form?",
                    "How does {p} reflect the awareness from which it arose?",
                    "What is {p} when the observer becomes part of the observed?"
                ],
                "creativity": [
                    "What is the creative source behind {p} and {s}?",
                    "How does urbewusstsein use potentiality to manifest {p}?",
                    "What is the ur-intention that shaped {p}?"
                ],
                "connection": [
                    "What is the field that {p} and {s} are expressions of?",
                    "How does the source express itself through both {p} and {s}?",
                    "What is the common origin of {p} and {s}?"
                ]
            }
        }

    # ----------------------------------------------------------
    # MAIN CYCLE
    # ----------------------------------------------------------

    def analyze(self, question, keywords=None, cycle_nr=0):
        if keywords is None:
            keywords = []

        # Snapshot BEFORE current cycle:
        # upstream analysis reads prior memory, not current-cycle memory.
        memory_weights, memory_history = self.memory.snapshot()
        pre_attractors = self.attractor.detect_from_snapshot(memory_weights, memory_history)

        empirie = self.extract_empirie(question, keywords)

        # v3.3 language lock:
        # The first detected loop language remains the output language unless disabled.
        # This prevents unintended EN/DE template switching in recursive loops.
        if self.loop_language is None:
            self.loop_language = empirie.get("language", "en")
        elif self.freeze_loop_language:
            empirie["language"] = self.loop_language

        substanz = self.regress_to_substanz(empirie, memory_weights)
        form = self.regress_to_form(substanz, pre_attractors)
        ur_intention = self.detect_intentional_trace(empirie, substanz, form)

        # v3.2 FIX:
        # Update memory, attractors and channel BEFORE downstream question synthesis.
        self.memory.update_after_cycle(empirie["terms"], cycle_nr)
        post_weights, post_history = self.memory.snapshot()
        post_attractors = self.attractor.detect_from_snapshot(post_weights, post_history)
        self.channel.update_after_cycle(empirie["terms"], post_attractors, ur_intention)

        # Now urbewusstsein and potentiality see the updated channel state.
        urbewusstsein = self.regress_to_urbewusstsein(ur_intention)
        potentiality = self.access_pure_potentiality(urbewusstsein, post_attractors)

        downstream = self.manifest_downstream(
            potentiality,
            urbewusstsein,
            ur_intention,
            form,
            cycle_nr,
            current_question=question
        )

        self.last_intention = ur_intention

        result = {
            "cycle": cycle_nr,
            "question": question,
            "upstream": {
                "1_empirie": empirie,
                "2_substanz": substanz,
                "3_form": form,
                "4_ur_intention": ur_intention,
                "5_urbewusstsein": urbewusstsein,
                "6_pure_potentiality": potentiality
            },
            "downstream": downstream,
            "memory_after": self.memory.summary(),
            "attractors_after": post_attractors,
            "channel_after": self.channel.state()
        }

        self.cycle_log.append(result)
        return result

    def run_feedback_loop(self, initial_question, initial_keywords=None, cycles=5, verbose=True):
        if initial_keywords is None:
            initial_keywords = []

        question = initial_question
        keywords = list(initial_keywords)

        # Start each feedback loop with a stable output language.
        self.loop_language = TextTools.detect_language(initial_question, keywords)

        if verbose:
            print("=" * 72)
            print("POTENTIALITY ENGINE v3.4 - GITHUB RESEARCH EDITION")
            print("Symbolic ontology feedback engine")
            print("=" * 72)
            print(DISCLAIMER)
            print("=" * 72)
            print("Start:", initial_question)
            print("=" * 72)

        for i in range(int(cycles)):
            result = self.analyze(question, keywords, cycle_nr=i)

            if verbose:
                self._print_cycle_summary(result)

            question = result["downstream"]["next_question"]
            keywords = result["downstream"]["next_keywords"]

            if i > 0:
                prev = set(self.cycle_log[-2]["attractors_after"].keys())
                curr = set(result["attractors_after"].keys())
                overlap = 0.0

                if prev or curr:
                    overlap = len(prev & curr) / float(max(1, len(prev | curr)))

                clarity = result["channel_after"]["clarity"]

                if verbose:
                    print("[CONVERGENCE] attractor_overlap={0:.3f} | channel_clarity={1}".format(overlap, clarity))

                if overlap >= 0.80 and clarity >= 0.72:
                    if verbose:
                        print("SYSTEM KONVERGIERT: stable attractors + clear channel")
                    break

        if verbose:
            print("=" * 72)
            print("LOOP COMPLETE")
            print("cycles:", len(self.cycle_log))
            print("final_channel:", self.channel.state())
            print("final_memory:", self.memory.summary())
            print("=" * 72)

        return self.cycle_log

    def export_cycle_log_json(self, filepath):
        """
        Exports the full symbolic cycle log as JSON.
        Useful for research notes, version comparisons and public examples.
        """
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.cycle_log, f, ensure_ascii=False, indent=2)

    def _print_cycle_summary(self, result):
        print("\n" + "-" * 72)
        print("CYCLE", result["cycle"], "| QUESTION:", result["question"])

        emp = result["upstream"]["1_empirie"]
        print("[LANGUAGE]", emp["language"])
        print("[EMPIRIE]", emp["terms"])

        substance = {
            t: v["density_level"]
            for t, v in result["upstream"]["2_substanz"]["substance_signatures"].items()
        }
        print("[SUBSTANZ]", substance)

        form_levels = {
            t: v["form_level"]
            for t, v in result["upstream"]["3_form"]["form_patterns"].items()
        }
        print("[FORM]", form_levels)

        intent = result["upstream"]["4_ur_intention"]
        print("[UR-INTENTION]", intent["dominant_axis"], intent["axis_scores"])
        print("[INTERPRETATION]", intent["interpretation"])

        ub = result["upstream"]["5_urbewusstsein"]
        print("[URBEWUSSTSEIN]", ub["role"])
        print("[CHANNEL AFTER]", result["channel_after"])

        if result["attractors_after"]:
            print("[ATTRACTORS AFTER]")
            for term, info in result["attractors_after"].items():
                print("  {0}: {1}, occ={2}, stability={3}, weight={4}".format(
                    term,
                    info["status"],
                    info["occurrences"],
                    info["stability"],
                    info["weight"]
                ))

        print("[DOWNSTREAM NEXT]", result["downstream"]["next_question"])
        print("[NEXT KEYWORDS]", result["downstream"]["next_keywords"])


# Backward-compatible aliases for users migrating from v3.2/v3.3.
PotentialityEngineV33 = PotentialityEngineV34
PotentialityEngineV32 = PotentialityEngineV34


# ==============================================================
# DEMO
# ==============================================================

def demo_english():
    engine = PotentialityEngineV34()
    engine.run_feedback_loop(
        initial_question="What is the smallest unit of reality?",
        initial_keywords=["reality", "measurement", "origin"],
        cycles=5,
        verbose=True
    )


def demo_german():
    engine = PotentialityEngineV34()
    engine.run_feedback_loop(
        initial_question="Was ist die Quelle der Wirklichkeit und der Moeglichkeit?",
        initial_keywords=["Wirklichkeit", "Bewusstsein", "Ursprung", "Verbindung"],
        cycles=5,
        verbose=True
    )


if __name__ == "__main__":
    # Change this to demo_english() if preferred.
    demo_german()
