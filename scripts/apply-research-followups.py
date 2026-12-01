"""Apply primary-source follow-ups read on 2026-11-23; no network calls."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[1]

def load(path): return json.loads((ROOT / path).read_text(encoding="utf-8"))
def save(path, obj): (ROOT / path).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

path="knowledge/research/states-south-cities.json"
data=load(path)
for record in data["records"]:
    if record["code"]=="BE":
        tech=record["technical_inspection"]
        tech.update({"full_current_text_verified":True,"verification_status":"primary_current_text_verified_in_browser","section":"§2 Abs.1–8; Prüfsachverständige Abs.2–3, Sachkundige Abs.5–6","interval_years":3,"scope":"Bauordnungsrechtlich erforderliche oder brandschutzrechtlich geregelte Anlagen: Lüftung mit Ausnahme einfacher Einzelraumanlagen; CO-Warnung; Rauchabzug; Druckbelüftung; Löschung mit Ausnahme trockener Steigleitungen ohne Druckerhöhung; Brandmeldung/Alarmierung; Sicherheitsstrom. Werkfeuerwehr-Sonderregel beachten.","operator_duties":"Prüfungen vor Nutzungsaufnahme, nach wesentlicher Anlagenänderung und alle drei Jahre veranlassen; wiederkehrende Berichte mindestens fünf Jahre aufbewahren; Unterlagen/Arbeitskräfte bereitstellen.","qualification_exceptions":[{"asset":"safety_lighting","qualification":"Sachkundige nach §2 Abs.5–6","interval_years":3,"step":"operator_and_fire_prevention"},{"asset":"Schutzvorhänge","qualification":"Sachkundige nach §2 Abs.5–6","interval_years":3,"step":"operator_and_fire_prevention"}],"source_ids":["be_tech_current"]})
        record["unresolved"]=["Anwendbarkeit im konkreten Gebäude und Werkfeuerwehr-Sonderregel prüfen; Sicherheitsbeleuchtung nicht als Sachverständigenprüfung ausgeben."]
    if record["code"]=="BW":
        for base in record["technical_inspection"]["legal_bases"]:
            if base["title"]=="VkVO":base.update({"years":3,"scope":"VkVO§30: Sprinkler, Rauchabzug, Sicherheitsbeleuchtung, Brandmeldung, Sicherheitsstrom; im VkVO-Geltungsbereich vor Erstinbetriebnahme, nach wesentlicher Änderung und mindestens alle3Jahre."})
        record["unresolved"]=[note for note in record["unresolved"] if not note.startswith("VkVO §30")]
new={"id":"be_tech_current","title":"BetrVO Berlin §2, aktuelle Einzelnorm seit08.04.2017, am23.11.2026 im amtlichen Portal gelesen","url":"https://gesetze.berlin.de/bsbe/document/jlr-NNLBE00004ECDNN00000000061","references":["§2 Abs.1–8"],"evidence":"Browsergestützter Volltextabgleich: Absatz3 nennt drei Jahre für Absatz2-Prüfungen durch Prüfsachverständige; Absatz5 nennt gesondert Sicherheitsbeleuchtung/Schutzvorhänge durch Sachkundige. Absatz4: wiederkehrende Berichte fünf Jahre aufbewahren.","verification_method":"rendered_official_current_text","reviewed_at":"2026-11-23"}
data["sources"]=[source for source in data["sources"] if source["id"]!=new["id"]]+[new]
save(path,data)

path="knowledge/research/states-north-east.json"
data=load(path)
for source in data["sources"]:
    if source["id"]=="sl-gvs":source.update({"url":"https://recht.saarland.de/bssl/document/jlr-NNLSL0000A335","verification":"Aktuelle Gesamtausgabe im amtlichen Browserportal am23.11.2026 vollständig gelesen; zuletzt geändert12.11.2015. §§2,3,5,6 bestätigt.","download_url":"https://recht.saarland.de/jportal/recherche3doc/BrandschauV_SL_2009.pdf?json=%7B%22format%22%3A%22pdf%22%2C%22docPart%22%3A%22X%22%2C%22docId%22%3A%22jlr-NNLSL0000A335%22%2C%22portalId%22%3A%22bssl%22%7D&_=%2FBrandschauV_SL_2009.pdf"})
for record in data["records"]:
    if record["code"]=="SL":
        record["fireInspection"].update({"status":"primary_current_text_verified_in_browser","interval":{"years":None,"text":"Regelmäßig5Jahre; Krankenhäuser/Versammlungsstätten3Jahre. Gemeinde kann objektbezogen1–10Jahre festlegen; bei Krankenhäusern/Versammlungsstätten keine Verlängerung.","rules":[{"years":5,"kind":"Regelfrist"},{"years":3,"kind":"Krankenhäuser und Versammlungsstätten"},{"min_years":1,"max_years":10,"kind":"Objektbezogene Anpassung; Verlängerungsverbot beachten"}]},"scope":"§2-Objektkatalog: unter anderem Hochhäuser>22m, Verkaufsstätten>2000m², bestimmte Versammlungsstätten, Gaststätten>100Gastplätze, Beherbergung>12Betten, Industrie/Lager>1600m² oder Lagergut>7,5m, Garagen>1000m²; Einzelfallanordnungen möglich. Jeweils genaue Begriffsbestimmungen prüfen."})
data["unresolved"]=[note for note in data["unresolved"] if not note.startswith("Saarland Gefahrenverhütungsschau:")]
save(path,data)

path="config/state-ui-copy.json"
data=load(path)
data["states"]["SL"]["fire_interval"]="In der Regel 5 Jahre; Krankenhäuser und Versammlungsstätten 3 Jahre. Objektbezogene Anpassung und Verlängerungsverbote beachten."
save(path,data)
print("Applied Berlin, Baden-Württemberg and Saarland primary-text follow-ups.")
