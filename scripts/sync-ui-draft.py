"""Embed validated local knowledge in the offline UI draft and index project assets."""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument("--source",type=Path,default=ROOT/"design/gebaeudecheck-ui-v2.html")
parser.add_argument("--preview",type=Path)
args=parser.parse_args()
def load(path):return json.loads((ROOT/path).read_text(encoding="utf-8"))
regulations=load("config/state-regulations.json")
copy=load("config/state-ui-copy.json")["states"]
sources={s["id"]:s for s in load("knowledge/sources/manifest.json")["sources"]}
assert len(regulations["states"])==len(copy)==16
profiles=[]
for state in regulations["states"]:
    ui=copy[state["code"]]
    fire,tech=state["fire_inspection"],state["technical_inspection"]
    expert_interval="Konkrete Frist anhand der geltenden Landesgrundlage und des Anwendungsbereichs klären."
    if tech["interval"]["verified"] and tech["interval"]["years"] is not None:
        expert_interval=f"Bei erfasster Anlage: {tech['interval']['years']} Jahre; konkrete Voraussetzungen beachten."
    if state["code"]=="NW":expert_interval="Bei erfasster Sicherheitsstromversorgung: höchstens 3 Jahre."
    profiles.append({"code":state["code"],"name":state["name"],**ui,"fire_basis":fire["legal_basis"],"technical_basis":tech["legal_basis"],"fire_url":sources[fire["source_ids"][0]]["url"],"technical_url":sources[tech["source_ids"][0]]["url"],"expert_interval":expert_interval})

text=args.source.read_text(encoding="utf-8")
stylesheet=(ROOT/"design/gebaeudecheck-style.css").read_text(encoding="utf-8").strip()
text,count=re.subn(r"<style>.*?</style>",lambda _:"<style>\n"+stylesheet+"\n</style>",text,count=1,flags=re.S)
assert count==1,"UI style block missing"
state_json=json.dumps(profiles,ensure_ascii=False).replace("</","<\\/")
pattern=r"const stateProfiles=(?:__STATE_PROFILES__|/\*STATE_PROFILES_START\*/.*?/\*STATE_PROFILES_END\*/);"
text,count=re.subn(pattern,lambda _:"const stateProfiles=/*STATE_PROFILES_START*/"+state_json+"/*STATE_PROFILES_END*/;",text,count=1,flags=re.S)
assert count==1,"State data marker missing"
visual_json=json.dumps(load("config/house-visual-builder.json"),ensure_ascii=False).replace("</","<\\/")
visual_pattern=r"const buildingVisualConfig=(?:__BUILDING_VISUAL_CONFIG__|/\*BUILDING_VISUAL_START\*/.*?/\*BUILDING_VISUAL_END\*/);"
text,count=re.subn(visual_pattern,lambda _:"const buildingVisualConfig=/*BUILDING_VISUAL_START*/"+visual_json+"/*BUILDING_VISUAL_END*/;",text,count=1,flags=re.S)
assert count==1,"Building visual configuration marker missing"
map_json=json.dumps(load("config/germany-states-map.json"),ensure_ascii=False).replace("</","<\\/")
map_pattern=r"const germanyStatesMap=(?:__GERMANY_STATES_MAP__|/\*GERMANY_MAP_START\*/.*?/\*GERMANY_MAP_END\*/);"
text,count=re.subn(map_pattern,lambda _:"const germanyStatesMap=/*GERMANY_MAP_START*/"+map_json+"/*GERMANY_MAP_END*/;",text,count=1,flags=re.S)
assert count==1,"Germany map data marker missing"
indicator_json=json.dumps(load("config/next-step-indicators.json"),ensure_ascii=False).replace("</","<\\/")
indicator_pattern=r"const nextStepIndicatorConfig=(?:__NEXT_STEP_INDICATOR_CONFIG__|/\*NEXT_STEP_INDICATORS_START\*/.*?/\*NEXT_STEP_INDICATORS_END\*/);"
text,count=re.subn(indicator_pattern,lambda _:"const nextStepIndicatorConfig=/*NEXT_STEP_INDICATORS_START*/"+indicator_json+"/*NEXT_STEP_INDICATORS_END*/;",text,count=1,flags=re.S)
assert count==1,"Next-step indicator configuration marker missing"
assert 'name="year"' not in text and 'Baujahr' not in text
# A safety-power examination fits the expert table; Berlin safety lighting belongs to Sachkundige.
text=text.replace('<td>Sicherheitsbeleuchtung<small id="gc-state-technical-title">','<td>Sicherheitsstromversorgung<small id="gc-state-technical-title">')
canonical=ROOT/"design/gebaeudecheck-ui-v2.html"
canonical.parent.mkdir(parents=True,exist_ok=True)
canonical.write_text(text,encoding="utf-8")
public_ui=ROOT/"public/gebaeudecheck-ui-v2.html"
public_ui.parent.mkdir(parents=True,exist_ok=True)
public_ui.write_text(text,encoding="utf-8")
if args.preview:
    args.preview.write_text(text,encoding="utf-8")

files=[*sorted((ROOT/"config").glob("*.json")),*sorted((ROOT/"prompts").glob("*.md")),ROOT/"design/gebaeudecheck-style.css",canonical,public_ui]
index={"version":"2026-11-24.5","technical_asset_groups":len(load("config/asset-catalog.json")["assets"]),"states":16,"sources_manifest":"knowledge/sources/manifest.json","files":[{"path":p.relative_to(ROOT).as_posix(),"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}for p in files],"visual_assets":{"images":[],"font":"Helvetica Neue für Fließtext; GFS Didot für ausgewählte Überschriften via Google Fonts, mit Times New Roman als Fallback","preview_icons":"Icons für Warnung und Info als lokale SVG-Komponenten; keine externen Bilddateien erforderlich","styles":"design/gebaeudecheck-style.css ist die Quelle; die Vorschau bettet dieses Stylesheet ein. Das Gebäudeschema wird deterministisch aus config/house-visual-builder.json zusammengesetzt. Die Umrisse und Länderflächen stammen aus config/germany-states-map.json; Quelle und Lizenzangabe sind dort dokumentiert."},"secrets":".env und secrets/ sind weder Assets noch Bestandteil dieses Verzeichnisses oder des Docker-Build-Kontexts."}
out=ROOT/"assets/manifest.json";out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"Synced UI, {len(profiles)} state profiles and {len(files)} indexed project assets.")
