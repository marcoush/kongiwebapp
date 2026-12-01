"""Compile researched state profiles and source metadata without network access."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def write(path, value):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def ids(obj):
    return obj.get("source_ids", obj.get("sourceIds", []))

def basis(obj):
    value = obj.get("legal_basis", obj.get("law", obj.get("basis", obj.get("title", ""))))
    section = obj.get("section", "")
    return value + (" " + section if section and section not in value else "")

def interval(obj, kind):
    value = obj.get("interval", {})
    status = obj.get("verification_status", obj.get("status", ""))
    years = obj.get("interval_years", value.get("years") if isinstance(value, dict) else None)
    pending = any(word in status for word in ["pending", "partial", "corroboration", "needs", "need_check", "unavailable", "inaccessible", "403", "not retrieved"])
    if isinstance(value, dict):
        pending = pending or "pending" in value.get("status", "") or "pending" in value.get("currentness", "").lower()
        text = value.get("text", value.get("kind", ""))
    else:
        text = str(value)
    if obj.get("interval_rules"):
        text = "; ".join(f"{r['scope']}: {r['years']} Jahre" for r in obj["interval_rules"])
    if not text:
        text = obj.get("interval_type", "")
        if years is not None:
            text = f"{years} Jahre – {text}".strip(" –")
    if obj.get("legal_bases"):
        text = "; ".join(f"{b['title']} {b['section']}: " + (f"{b['years']} Jahre bei Anwendbarkeit" if b.get("years") else "Anwendbarkeit und Frist klären") for b in obj["legal_bases"])
        years = None
    if pending:
        return {"years": None, "text": "Objektbezogen mit der zuständigen Stelle klären; aktuelle Detailfassung noch nicht vollständig bestätigt.", "verified": False, "research_candidate": {"years": years, "text": text, "detail": value}, "verification_status": status or "detail_verification_pending"}
    return {"years": years, "text": text or "Keine landesweit einheitliche Jahresfrist bestätigt; örtliche Festlegung prüfen.", "verified": True, "verification_status": status or "primary_or_authority_guidance_researched"}

groups = [read("knowledge/research/states-south-cities.json"), read("knowledge/research-central-states.json"), read("knowledge/research/states-north-east.json")]
sources = {}
profiles = []
for group in groups:
    for source in group["sources"]:
        if source["id"] in sources and sources[source["id"]]["url"] != source["url"]:
            raise ValueError(f"Conflicting source ID: {source['id']}")
        sources[source["id"]] = source
    for raw in group["records"]:
        code = raw.get("code", raw.get("iso", raw.get("iso_code", "")).removeprefix("DE-"))
        fire = raw.get("fire_inspection", raw.get("fireInspection", {}))
        tech = raw.get("technical_inspection", raw.get("technicalInspection", {}))
        fire_ids, tech_ids = ids(fire), ids(tech)
        if tech.get("legal_bases"):
            tech_ids = list(dict.fromkeys(s for b in tech["legal_bases"] for s in ids(b)))
        unresolved = raw.get("unresolved", [])
        for topic, obj in [("fire", fire), ("technical", tech)]:
            note = obj.get("limitation", obj.get("validity_note", obj.get("warning", "")))
            if note:
                unresolved = unresolved + [f"{topic}: {note}"]
        fire_interval = interval(fire, "fire")
        tech_interval = interval(tech, "technical")
        # Administrative corroboration alone must not certify the current complete ordinance.
        if code in {"BE", "HB"} and not tech.get("full_current_text_verified"):
            tech_interval["verified"] = False
            tech_interval["research_candidate"] = {"years": tech_interval["years"], "text": tech_interval["text"]}
            tech_interval["years"] = None
            tech_interval["text"] = "Anlagen- und objektbezogene Frist anhand der aktuellen vollständigen Landesgrundlage bestätigen."
        profiles.append({
            "code": code, "name": raw["name"], "reviewed_at": "2026-11-23",
            "fire_inspection": {"name": fire.get("name", fire.get("basis", "Brand-/Gefahrenverhütungsschau")), "legal_basis": basis(fire), "scope": fire.get("applicability", fire.get("scope", "Objektkatalog und Gefährdung prüfen.")), "authority": fire.get("authority", "Zuständige örtliche Stelle klären."), "operator_duties": fire.get("operator", fire.get("operator_vs_authority", "Teilnahme, Unterlagen und konkrete behördliche Anforderungen objektbezogen klären.")), "interval": fire_interval, "source_ids": fire_ids, "exceptions": fire.get("exceptions", fire.get("scope_exceptions", ""))},
            "technical_inspection": {"legal_basis": basis(tech) or "; ".join(b["title"]+" "+b["section"] for b in tech.get("legal_bases", [])), "scope": tech.get("applicability", tech.get("scope", "Konkrete Gebäudekategorie und Anlagenart der jeweiligen Vorschrift prüfen.")), "operator_duties": tech.get("operator", tech.get("operator_duties", tech.get("responsible", "Bauherrschaft/Betreiber veranlasst die anwendbaren technischen Prüfungen."))), "interval": tech_interval, "source_ids": tech_ids, "qualification": tech.get("authority", tech.get("responsible", "Qualifikation nach Anlagenart und Landesrecht prüfen."))},
            "unresolved": unresolved,
            "automation_policy": "Nur bedingte Orientierung; Objektkatalog, Baugenehmigung und Anlagenausführung prüfen. Research candidates nie als aktive Frist injizieren.",
        })

expected = {"BW", "BY", "BE", "BB", "HB", "HH", "HE", "MV", "NI", "NW", "RP", "SL", "SN", "ST", "SH", "TH"}
assert {p["code"] for p in profiles} == expected and len(profiles) == 16
for profile in profiles:
    for subject in ("fire_inspection", "technical_inspection"):
        assert profile[subject]["source_ids"], (profile["code"], subject)
        assert all(s in sources for s in profile[subject]["source_ids"]), profile["code"]
profiles.sort(key=lambda p: p["name"])
write("config/state-regulations.json", {"version": "2026-11-23.2", "reviewed_at": "2026-11-23", "scope": "Recherchierter Grundbestand aller 16 Länder; keine vollständige Prüfung jedes Gebäudetyps. Restfragen explizit.", "states": profiles})

manifest = read("knowledge/sources/manifest.json")
for source in manifest["sources"]:
    sources[source["id"]] = {**source, **sources.get(source["id"], {})}
for source in read("config/federal-operator-rules.json")["sources"]:
    sources[source["id"]] = {**sources.get(source["id"], {}), **source}
manifest["sources"] = list(sources.values())
manifest["coverage_note"] = "Recherchierte Ländergrundlagen aller 16 Bundesländer plus ausgewählte Bundesregeln; lokale Speicherung und Prüfungstiefe je Quelle dokumentiert."
write("knowledge/sources/manifest.json", manifest)
print(f"Compiled {len(profiles)} state profiles and {len(sources)} source records.")
