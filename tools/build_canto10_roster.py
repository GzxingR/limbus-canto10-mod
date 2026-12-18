import json, os, copy

MOD = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\mods\Vergilius"
DUMP = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_data"
LOC = r"C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_locale\EN"

# ---------------- load dumps ----------------
units = {}
for fn in os.listdir(os.path.join(DUMP, "abnormality-unit")):
    for e in json.load(open(os.path.join(DUMP, "abnormality-unit", fn), encoding="utf-8"))["list"]:
        units[e["id"]] = e

parts = {}
for fn in os.listdir(os.path.join(DUMP, "abnormality-part")):
    for e in json.load(open(os.path.join(DUMP, "abnormality-part", fn), encoding="utf-8"))["list"]:
        parts[e["id"]] = e

skills = {}
for fn in os.listdir(os.path.join(DUMP, "skill")):
    for e in json.load(open(os.path.join(DUMP, "skill", fn), encoding="utf-8"))["list"]:
        skills[e["id"]] = e

passive_loc = json.load(open(os.path.join(LOC, "passiveList.json"), encoding="utf-8"))

# 六个没有守备技能的 boss 统一借 148704（牧师 GUARD，10502 实测可用）
BORROW_DEFENSE = 148704

TARGETS = [
    dict(pid=10102, char=1,  name="李箱",     title="管制员",             units=[1488], part=148801, defense=BORROW_DEFENSE,
         desc="李箱 · 第十章 管制员 1488 数据"),
    dict(pid=10202, char=2,  name="浮士德",   title="改衣师安妮特",       units=[1495], part=149501, defense=BORROW_DEFENSE,
         desc="浮士德 · 第十章 改衣师安妮特 1495 数据"),
    dict(pid=10302, char=3,  name="堂吉诃德", title="不可动摇者",         units=[1466], part=146601, defense=146607,
         desc="堂吉诃德 · 第十章 不可动摇者 1466 数据"),
    dict(pid=10403, char=4,  name="良秀",     title="裁缝之王",           units=[1496], part=149601, defense=149605,
         desc="良秀 · 第十章 裁缝之王 1496 数据"),
    dict(pid=10602, char=6,  name="鸿璐",     title="爱娜温",             units=[1501], part=150101, defense=BORROW_DEFENSE,
         desc="鸿璐 · 第十章 爱娜温 1501 数据"),
    dict(pid=10702, char=7,  name="希斯克利夫", title="赤红之神",         units=[1517], part=151701, defense=151710,
         desc="希斯克利夫 · 第十章 赤红之神[成熟] 1517 数据"),
    dict(pid=10802, char=8,  name="以实玛利", title="古老海洋的黑之丝",   units=[1503], part=150301, defense=150308,
         desc="以实玛利 · 第十章 古老海洋的黑之丝 1503 数据"),
    dict(pid=10902, char=9,  name="罗佳",     title="裁缝让娜·萨特",      units=[1522, 1523, 1524], part=152201, defense=152204,
         desc="罗佳 · 第十章 裁缝让娜·萨特 1522-1524 数据"),
    dict(pid=11002, char=10, name="辛克莱",   title="3F 楼层经理",        units=[1481], part=148101, defense=BORROW_DEFENSE,
         desc="辛克莱 · 第十章 3F 楼层经理 1481 数据"),
    dict(pid=11102, char=11, name="奥提斯",   title="黑派品牌经理",       units=[1506], part=150601, defense=BORROW_DEFENSE,
         desc="奥提斯 · 第十章 黑派品牌经理 1506 数据"),
    dict(pid=11202, char=12, name="格里高尔", title="副主厨",             units=[1474], part=147401, defense=BORROW_DEFENSE,
         desc="格里高尔 · 第十章 副主厨 1474 数据"),
]

UNKNOWN_MENTAL = {
    "add": [{"level": 1, "conditionIDList": [{"conditionID": "MentalConditionUnknown"}]}],
    "min": [{"level": 1, "conditionIDList": [{"conditionID": "MentalConditionUnknown"}]}],
}


def build_one(t):
    main = units[t["units"][0]]
    part = parts[t["part"]]

    atk, dfn = [], []
    for uid in t["units"]:
        for a in units[uid]["attributeList"]:
            sd = (skills.get(a["skillId"], {}).get("skillData") or [{}])[0]
            (dfn if sd.get("defType") != "ATTACK" else atk).append(a["skillId"])
    # 守备用指定的那个（多阶段时只取一个）
    defense = t["defense"]

    passive_ids = []
    for uid in t["units"]:
        u = units[uid]
        passive_ids += (u.get("passiveSet") or {}).get("passiveIdList", [])
        for p in u.get("abnormalityPartList", []):
            passive_ids += (parts.get(p, {}).get("passiveSet") or {}).get("passiveIdList", [])
    # 去重 + 只保留有 locale 名字的（和 10502 一样）
    seen, passives = set(), []
    for x in passive_ids:
        if x in seen:
            continue
        seen.add(x)
        v = passive_loc.get(str(x))
        if v and v.get("name"):
            passives.append(x)

    return dict(
        appearance=main["appearance"],
        hp=main["hp"],
        attributeType=main["attributeType"],
        unitKeywordList=main.get("unitKeywordList", []),
        associationList=main.get("associationList", []),
        panicType=main.get("panicType") or 9999,
        mentalConditionInfo=main.get("mentalConditionInfo") or UNKNOWN_MENTAL,
        defCorrection=part.get("defCorrection", 0),
        minSpeedList=part.get("minSpeedList", [1]) * 4 if len(part.get("minSpeedList", [1])) == 1 else part.get("minSpeedList"),
        maxSpeedList=part.get("maxSpeedList", [1]) * 4 if len(part.get("maxSpeedList", [1])) == 1 else part.get("maxSpeedList"),
        breakSection=part.get("breakSection", {"sectionList": []}),
        resistInfo=part.get("resistInfo", {}),
        atk=atk,
        defense=defense,
        passives=passives,
        dropped_def=dfn,
    )


def main():
    p_pers = os.path.join(MOD, "custom_limbus_data", "personality", "3.json")
    p_pass = os.path.join(MOD, "custom_limbus_data", "personality-passive", "3.json")
    p_loc = os.path.join(MOD, "custom_limbus_locale", "EN", "personalityList", "vergilius.json")

    d = json.load(open(p_pers, encoding="utf-8"))
    tpl = next(e for e in d["list"] if e["id"] == 10402)

    for t in TARGETS:
        b = build_one(t)
        e = copy.deepcopy(tpl)
        e["id"] = t["pid"]
        e["updatedDate"] = 20261218
        e["appearance"] = b["appearance"]
        e["unitKeywordList"] = b["unitKeywordList"]
        e["associationList"] = b["associationList"]
        e["skillKeywordList"] = []
        e["characterId"] = t["char"]
        e["panicType"] = b["panicType"]
        e["season"] = 8
        e["defenseSkillIDList"] = [b["defense"]]
        e["panicSkillOnErosion"] = 1000104
        e["slotWeightConditionList"] = ["Default1"]
        e["rank"] = 3
        e["hp"] = b["hp"]
        e["defCorrection"] = b["defCorrection"]
        e["minSpeedList"] = b["minSpeedList"]
        e["maxSpeedList"] = b["maxSpeedList"]
        e["uniqueAttribute"] = b["attributeType"]
        e["mentalConditionInfo"] = b["mentalConditionInfo"]
        e["breakSection"] = b["breakSection"]
        e["resistInfo"] = b["resistInfo"]
        e["attributeList"] = [{"skillId": s, "number": 1} for s in b["atk"]]
        e["passiveSet"] = {"passiveIdList": b["passives"]}
        e["supporterPassiveSet"] = {"passiveIdList": []}

        d["list"] = [x for x in d["list"] if x["id"] != t["pid"]] + [e]
        print(t["pid"], t["name"], b["appearance"], "skills", len(b["atk"]), "def", b["defense"], "passives", len(b["passives"]), b["passives"])

    json.dump(d, open(p_pers, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("personality ids:", [x["id"] for x in d["list"]])

    pd = json.load(open(p_pass, encoding="utf-8"))
    for t in TARGETS:
        b = build_one(t)
        pd["list"] = [x for x in pd["list"] if x["personalityID"] != t["pid"]]
        pd["list"].append({
            "personalityID": t["pid"],
            "battlePassiveList": [{"level": lv, "passiveIDList": b["passives"]} for lv in (1, 2, 3, 4)],
            "supporterPassiveList": [],
        })
    json.dump(pd, open(p_pass, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("personality-passive ids:", [x["personalityID"] for x in pd["list"]])

    ld = json.load(open(p_loc, encoding="utf-8"))
    for t in TARGETS:
        ld[str(t["pid"])] = {
            "id": str(t["pid"]),
            "name": t["name"],
            "desc": t["desc"],
            "title": t["title"],
            "acquisitionMethod": "Unknown",
            "skinItemTitle": "",
            "skinItemDesc": "",
            "oneLineTitle": "",
        }
    json.dump(ld, open(p_loc, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("locale keys:", list(ld))


if __name__ == "__main__":
    main()
