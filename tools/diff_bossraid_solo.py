# -*- coding: utf-8 -*-
import io, json, os

MOD = r'C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\mods\Vergilius\custom_limbus_data'
DUMP = r'C:\Program Files (x86)\Steam\steamapps\common\Limbus Company\BepInEx\plugins\Lethe\dumpedData\limbus_data'

def norm(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)

for table in ('battle-bossraid', 'boss-raid'):
    dump_entries = {}
    for fn in os.listdir(os.path.join(DUMP, table)):
        for e in json.load(io.open(os.path.join(DUMP, table, fn), encoding='utf-8'))['list']:
            dump_entries[e['id']] = e
    mod_entries = {}
    for fn in os.listdir(os.path.join(MOD, table)):
        for e in json.load(io.open(os.path.join(MOD, table, fn), encoding='utf-8'))['list']:
            mod_entries[e['id']] = e
    print(table, 'dump ids', len(dump_entries), 'mod ids', len(mod_entries), 'same ids', set(dump_entries) == set(mod_entries))
    for i in dump_entries:
        a, b = dump_entries[i], mod_entries[i]
        diffs = [k for k in a if norm(a[k]) != norm(b.get(k))]
        extra = [k for k in b if k not in a]
        print(' ', i, 'changed:', diffs, 'extra:', extra)
