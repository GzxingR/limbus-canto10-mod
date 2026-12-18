import json, os, shutil

MOD = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\mods\Vergilius"
DUMP = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_data"

# ---- personality ----
p = os.path.join(MOD, "custom_limbus_data", "personality", "3.json")
d = json.load(open(p, encoding="utf-8"))
e = d["list"][0]
assert e["id"] == 10401

e["appearance"] = "400012_VergiliusAppearance"
e["hp"] = {"defaultStat": 3500, "incrementByLevel": 0}
e["defCorrection"] = -1
e["minSpeedList"] = [6, 6, 6, 6]
e["maxSpeedList"] = [8, 8, 8, 8]
e["uniqueAttribute"] = "CRIMSON"
e["breakSection"] = {"sectionList": []}
e["attributeList"] = [{"skillId": 40001200 + i, "number": 1} for i in range(1, 10)]
e["passiveSet"] = {"passiveIdList": [40001208, 40001209, 40001201, 40001202, 40001203,
                                      40001204, 999905, 40001205, 40001206, 40001207, 9999998]}
e["supporterPassiveSet"] = {"passiveIdList": []}
# resistInfo from assistant 400012
a6 = json.load(open(os.path.join(DUMP, "assistant", "6.json"), encoding="utf-8"))["list"]
a = next(x for x in a6 if x["id"] == 400012)
e["resistInfo"] = a["resistInfo"]
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("personality written")

# ---- skills 40001201..40001209 ----
src = json.load(open(os.path.join(DUMP, "skill", "114.json"), encoding="utf-8"))["list"]
sk = [x for x in src if 40001201 <= x["id"] <= 40001209]
assert len(sk) == 9, len(sk)
sp = os.path.join(MOD, "custom_limbus_data", "skill")
os.makedirs(sp, exist_ok=True)
json.dump({"list": sk}, open(os.path.join(sp, "114.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
old = os.path.join(sp, "2.json")
if os.path.exists(old):
    os.remove(old)
print("skills written", [x["id"] for x in sk])

# ---- passives 40001201..40001209 ----
psrc = json.load(open(os.path.join(DUMP, "passive", "53.json"), encoding="utf-8"))["list"]
pv = [x for x in psrc if 40001201 <= x["id"] <= 40001209]
assert len(pv) == 9, len(pv)
pp = os.path.join(MOD, "custom_limbus_data", "passive")
json.dump({"list": pv}, open(os.path.join(pp, "53.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
old = os.path.join(pp, "1.json")
if os.path.exists(old):
    os.remove(old)
print("passives written", [x["id"] for x in pv])
