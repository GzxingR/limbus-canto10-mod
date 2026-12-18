import json, os, copy

MOD = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\mods\Vergilius"
DUMP = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_data"

TARGET = 10402          # 良秀 Seven协会 南部6科 -> 换成 蜚蠊皇帝
UNIT = 1339             # abnormality-unit 1339
PART = 133901           # 本体 part
SKILLS = list(range(133901, 133910))
DEFENSE = 133910
PASSIVES = [133905, 133901, 133902, 133903, 133904, 133906, 9999998, 9999999]

# ---- source data ----
unit = None
for fn in os.listdir(os.path.join(DUMP, "abnormality-unit")):
    if not fn.endswith(".json"):
        continue
    for e in json.load(open(os.path.join(DUMP, "abnormality-unit", fn), encoding="utf-8"))["list"]:
        if e.get("id") == UNIT:
            unit = e
            break
    if unit:
        break
assert unit, "unit 1339 not found"

part = None
for fn in os.listdir(os.path.join(DUMP, "abnormality-part")):
    if not fn.endswith(".json"):
        continue
    for e in json.load(open(os.path.join(DUMP, "abnormality-part", fn), encoding="utf-8"))["list"]:
        if e.get("id") == PART:
            part = e
            break
    if part:
        break
assert part, "part 133901 not found"

# ---- personality ----
pp = os.path.join(MOD, "custom_limbus_data", "personality", "3.json")
d = json.load(open(pp, encoding="utf-8"))
tpl = next(e for e in d["list"] if e["id"] == 10401)   # our Vergilius entry as the field template
e = copy.deepcopy(tpl)
e["id"] = TARGET
e["updatedDate"] = 20261218
e["appearance"] = unit["appearance"]                    # 1339_Gregor_EmperorAppearance
e["unitKeywordList"] = unit["unitKeywordList"]
e["associationList"] = unit.get("associationList", [])
e["skillKeywordList"] = []
e["characterId"] = 4
e["panicType"] = unit["panicType"]
e["season"] = 8
e["defenseSkillIDList"] = [DEFENSE]
e["panicSkillOnErosion"] = 1000104
e["slotWeightConditionList"] = ["Default1"]
e["rank"] = 3
e["hp"] = unit["hp"]                                   # 538 + 27.81/级
e["defCorrection"] = part["defCorrection"]             # 10
e["minSpeedList"] = [1, 1, 1, 1]
e["maxSpeedList"] = [2, 2, 2, 2]
e["uniqueAttribute"] = unit["attributeType"]           # SCARLET
e["breakSection"] = part["breakSection"]               # [50]
e["resistInfo"] = part["resistInfo"]
e["attributeList"] = [{"skillId": s, "number": 1} for s in SKILLS]
e["passiveSet"] = {"passiveIdList": PASSIVES}
e["supporterPassiveSet"] = {"passiveIdList": []}

d["list"] = [x for x in d["list"] if x["id"] != TARGET] + [e]
json.dump(d, open(pp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("personality written:", [x["id"] for x in d["list"]])

# ---- personality-passive ----
pv = os.path.join(MOD, "custom_limbus_data", "personality-passive", "3.json")
pd = json.load(open(pv, encoding="utf-8"))
pd["list"] = [x for x in pd["list"] if x["personalityID"] != TARGET]
pd["list"].append({
    "personalityID": TARGET,
    "battlePassiveList": [{"level": lv, "passiveIDList": PASSIVES} for lv in (1, 2, 3, 4)],
    "supporterPassiveList": [],
})
json.dump(pd, open(pv, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("personality-passive written:", [x["personalityID"] for x in pd["list"]])

# ---- locale ----
lp = os.path.join(MOD, "custom_limbus_locale", "EN", "personalityList", "vergilius.json")
ld = json.load(open(lp, encoding="utf-8"))
ld[str(TARGET)] = {
    "id": str(TARGET),
    "name": "良秀",
    "desc": "良秀 · 蜚蠊皇帝（原版蜚蠊皇帝 1339 数据）",
    "title": "蜚蠊皇帝",
    "acquisitionMethod": "Unknown",
    "skinItemTitle": "",
    "skinItemDesc": "",
    "oneLineTitle": "",
}
json.dump(ld, open(lp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("locale keys:", list(ld))
