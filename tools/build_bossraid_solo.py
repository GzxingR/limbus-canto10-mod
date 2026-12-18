# -*- coding: utf-8 -*-
"""映射战斗(boss raid) 允许单人出战：把 battle-bossraid 的 participantInfo 从 7/7 改成 1/1
（出战人数=1；待命人数 = 12 - max 自动变成 11），
并把 boss-raid 的 maxPartyCount 从 3 改成 1（只用一个编队即可开打）。"""
import io, json, os

MOD = r'C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\mods\Vergilius\custom_limbus_data'
DUMP = r'C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_data'

def load_list(path):
    with io.open(path, 'r', encoding='utf-8-sig') as f:
        return json.load(f)['list']

def dump_list(path, lst):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8') as f:
        json.dump({'list': lst}, f, ensure_ascii=False, indent=2)

# ---- battle-bossraid: participantInfo 7/7 -> 1/1 ----
stages = []
for fn in sorted(os.listdir(os.path.join(DUMP, 'battle-bossraid'))):
    for e in load_list(os.path.join(DUMP, 'battle-bossraid', fn)):
        pi = e.get('participantInfo') or {}
        e['participantInfo'] = {'min': 1, 'max': 1}
        stages.append(e)

dump_list(os.path.join(MOD, 'battle-bossraid', 'bossraid_solo.json'), stages)
print('battle-bossraid:', len(stages), [s['id'] for s in stages])

# ---- boss-raid: maxPartyCount 3 -> 1 ----
raids = []
for fn in sorted(os.listdir(os.path.join(DUMP, 'boss-raid'))):
    for e in load_list(os.path.join(DUMP, 'boss-raid', fn)):
        e['maxPartyCount'] = 1
        raids.append(e)

dump_list(os.path.join(MOD, 'boss-raid', 'bossraid_solo.json'), raids)
print('boss-raid:', len(raids), [r['id'] for r in raids])
