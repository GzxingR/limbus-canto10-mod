import json, os, copy

MOD = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\mods\Vergilius"
DUMP = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_data"

TARGET = 10502           # 默尔索 六协会 南部6科 -> 换成 莫里斯（看守/牧师）
UNIT = 1487              # 牧师（最终形态）
PART = 148701

# 三个阶段全部非守备技能（148604 / 148704 是守备，不进牌组）
SKILLS = [148501, 148502, 148503, 148504, 148505,
          148601, 148602, 148603, 148605, 148606, 148607, 148608, 148609, 148610,
          148701, 148702, 148703, 148705, 148706, 148707, 148708, 148709]
DEFENSE = 148704

PASSIVES = [148501, 148502, 148503, 148504, 148511,
            148601, 148602, 148603, 148604, 148605, 148611,
            148701, 148702, 148703, 148704, 148705, 148706, 148711,
            9999998, 9999999]

# ---- source data ----
unit = None
for fn in os.listdir(os.path.join(DUMP, "abnormality-unit")):
    for e in json.load(open(os.path.join(DUMP, "abnormality-unit", fn), encoding="utf-8"))["list"]:
        if e.get("id") == UNIT:
            unit = e
assert unit

part = None
for fn in os.listdir(os.path.join(DUMP, "abnormality-part")):
    for e in json.load(open(os.path.join(DUMP, "abnormality-part", fn), encoding="utf-8"))["list"]:
        if e.get("id") == PART:
            part = e
assert part

# ---- personality ----
pp = os.path.join(MOD, "custom_limbus_data", "personality", "3.json")
d = json.load(open(pp, encoding="utf-8"))
tpl = next(e for e in d["list"] if e["id"] == 10402)
e = copy.deepcopy(tpl)
e["id"] = TARGET
e["updatedDate"] = 20261218
e["appearance"] = unit["appearance"]
e["unitKeywordList"] = unit["unitKeywordList"]
e["associationList"] = unit["associationList"]
e["skillKeywordList"] = []
e["characterId"] = 5
e["panicType"] = unit["panicType"]
e["season"] = 8
e["defenseSkillIDList"] = [DEFENSE]
e["panicSkillOnErosion"] = 1000104
e["slotWeightConditionList"] = ["Default1"]
e["rank"] = 3
e["hp"] = unit["hp"]
e["defCorrection"] = part["defCorrection"]
e["minSpeedList"] = [2, 2, 2, 2]
e["maxSpeedList"] = [2, 2, 2, 2]
e["uniqueAttribute"] = unit["attributeType"]
e["mentalConditionInfo"] = unit["mentalConditionInfo"]
e["breakSection"] = part["breakSection"]
e["resistInfo"] = part["resistInfo"]
e["attributeList"] = [{"skillId": s, "number": 1} for s in SKILLS]
e["passiveSet"] = {"passiveIdList": PASSIVES}
e["supporterPassiveSet"] = {"passiveIdList": []}

d["list"] = [x for x in d["list"] if x["id"] != TARGET] + [e]
json.dump(d, open(pp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("personality ids:", [x["id"] for x in d["list"]])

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
print("personality-passive ids:", [x["personalityID"] for x in pd["list"]])

# ---- locale ----
lp = os.path.join(MOD, "custom_limbus_locale", "EN", "personalityList", "vergilius.json")
ld = json.load(open(lp, encoding="utf-8"))
ld[str(TARGET)] = {
    "id": str(TARGET),
    "name": "默尔索",
    "desc": "默尔索 · 莫里斯（第十章 看守 / 牧师 1485-1487 数据）",
    "title": "西西弗刑的看守",
    "acquisitionMethod": "Unknown",
    "skinItemTitle": "",
    "skinItemDesc": "",
    "oneLineTitle": "",
}
json.dump(ld, open(lp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("locale keys:", list(ld))
