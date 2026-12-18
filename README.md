# Limbus Company — Canto X「西西弗百货」Boss 人格替换（Lethe 私服 Mod）

把 12 名罪人的部分人格替换成 Canto X「凝视之下」的 Boss（西西弗百货）数据，共 14 个人格；
另外附带「映射战斗单人化」数据改动。

- 适用：**Lethe 私服**（`BepInEx\plugins\Lethe\mods\Vergilius\`）
- **不要**往官方客户端里放（Lethe 是独立客户端，官方不认这些文件）

## 人格替换

| 人格 ID | 罪人 | 人格名 | 数据来源 |
|---|---|---|---|
| 10401 | 良秀 | 维吉里乌斯 · 猩红视线 | 原版维导数据 |
| 10402 | 良秀 | 蜚蠊皇帝 | 蜚蠊皇帝 1339 |
| 10502 | 默尔索 | 西西弗刑的看守 | 看守 / 牧师 1485→1486→1487（三阶段） |
| 10102 | 李箱 | 管制员 | 1488 |
| 10202 | 浮士德 | 改衣师安妮特 | 1495 |
| 10302 | 堂吉诃德 | 不可动摇者 | 1466 |
| 10403 | 良秀 | 裁缝之王 | 1496 |
| 10602 | 鸿璐 | 爱娜温 | 1501 |
| 10702 | 希斯克利夫 | 赤红之神 [成熟] | 1517 |
| 10802 | 以实玛利 | 古老海洋的黑之丝 | 1503 |
| 10902 | 罗佳 | 裁缝让娜·萨特 | 1522→1523→1524（三阶段） |
| 11002 | 辛克莱 | 3F 楼层经理 | 1481 |
| 11102 | 奥提斯 | 黑派品牌经理 | 1506 |
| 11202 | 格里高尔 | 副主厨 | 1474 |

## 映射战斗单人化

| 表 | 字段 | 改动 |
|---|---|---|
| `battle-bossraid` | `participantInfo` | 7/7 → **1/1**（10 个关卡：912520 等） |
| `boss-raid` | `maxPartyCount` | 3 → **1**（5 个 raid：10001–10005） |

改完以后映射战斗只需要 1 个编队、1 个出战罪人（待命人数 = 12 − 1 = 11）。

## 安装

1. 把 `Vergilius` 文件夹整个复制到 `<Limbus Company>\BepInEx\plugins\Lethe\mods\`
   （和 Lethe 自带的 `mods\LimbusPvP` 同级）。
2. 启动游戏，在「罪人」界面按 **8** 重载数据（Lethe 的 ReloadData 热键，可在 `BepInEx\config\Lethe.cfg` 里改），
   或者直接重启游戏。
3. 「罪人」→ 编队里就能看到新的人格了。

## 目录结构

```
Vergilius/
  custom_limbus_data/
    personality/3.json          14 个人格的 personality 数据
    personality-passive/3.json  人格被动列表
    skill/114.json              技能
    passive/53.json             被动
    battle-bossraid/bossraid_solo.json   映射战斗单人化（关卡）
    boss-raid/bossraid_solo.json          映射战斗单人化（raid 配置）
  custom_limbus_locale/
    CN/personalityList/vergilius.json     人格名/标题（中）
    EN/personalityList/vergilius.json     人格名/标题（英）
tools/                          生成上面 JSON 的原始 Python 脚本 + Boss 调研笔记
```

## tools/

脚本直接从 Lethe 的 `dumpedData\limbus_data` 读原表，改字段后写进 `mods\Vergilius\custom_limbus_data`。
里面的路径写死为 Steam 默认安装路径，换机器用之前先改 `MOD` / `DUMP` 两个变量。

- `build_canto10_roster.py` — 生成 11 个新人格（v3 名单）
- `build_warden_meursault.py` — 默尔索 10502（看守/牧师）
- `build_roach_emperor.py` — 良秀 10402（蜚蠊皇帝）
- `build_vergilius_400012.py` — 良秀 10401（维吉里乌斯）
- `build_bossraid_solo.py` / `diff_bossraid_solo.py` — 映射战斗单人化 + 差异校验
- `canto10_bosses.md` — Canto X Boss 调研与分配笔记

## 声明

游戏数据（人格、技能、文本等）版权归 Project Moon 所有；本仓库只是对 Lethe dumpedData 的数据改写，
仅供学习交流，请勿商用。
