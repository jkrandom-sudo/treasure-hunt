# 宝藏猎人 / Treasure Hunt

一个使用 Python 标准库实现的控制台探索小游戏。玩家在隐藏网格中移动，依靠冷热提示寻找宝藏，同时避开陷阱并节省步数。支持中英双语、难度设置、音效、音量、排行榜和自动化测试。

A pure Python standard-library console exploration game. Move through a hidden grid, use hot/warm/cold hints to find the treasure, avoid traps, and save moves. Includes bilingual zh/en UI, difficulty settings, terminal sound, volume control, score history, and automated tests.

## 功能 / Features

- 纯 Python 标准库，无第三方依赖 / Pure Python stdlib, no third-party dependencies
- 隐藏网格探索 / Hidden grid exploration
- 热/温/冷距离提示 / Hot/warm/cold distance hints
- 陷阱、宝藏、已访问格显示 / Traps, treasure, and visited cells
- 中英双语界面，可在设置中切换 / Bilingual zh/en UI with language toggle
- 三档难度：easy / normal / hard / Three difficulty levels
- 剩余步数影响得分 / Remaining moves affect score
- JSON 持久化设置和排行榜 / JSON-persistent settings and top scores
- 终端铃声音效，音量 0-3 / Terminal bell sound with volume 0-3
- 自动化测试覆盖核心逻辑、菜单、设置、音效和分数 / Automated tests for core logic, menus, settings, sound, and scores

## 快速开始 / Quick start

```bash
cd ~/games/treasure-hunt
python3 game.py
```

## 操作 / Controls

主菜单 / Main menu:

| 输入 / Input | 作用 / Action |
|---|---|
| `p` | 开始游戏 / play |
| `h` | 查看帮助 / help |
| `s` | 设置语言、音效、音量、难度 / settings |
| `c` | 查看排行榜 / scores |
| `q` | 退出 / quit |

游戏中 / During a round:

| 输入 / Input | 作用 / Action |
|---|---|
| `w` / `up` / `上` | 向上移动 / move up |
| `s` / `down` / `下` | 向下移动 / move down |
| `a` / `left` / `左` | 向左移动 / move left |
| `r` / `right` / `右` | 向右移动 / move right |
| `h` | 查看当前冷热提示 / show hint |
| `q` | 放弃本局 / quit round |

地图符号 / Map symbols:

| 符号 | 含义 |
|---|---|
| `P` | 玩家 / player |
| `?` | 未探索 / unknown |
| `.` | 已访问 / visited |
| `T` | 宝藏，结局揭示 / treasure, revealed at end |
| `X` | 陷阱，结局揭示 / trap, revealed at end |

## 难度与计分 / Difficulty and scoring

| 难度 / Difficulty | 地图 / Size | 步数 / Moves | 陷阱 / Traps | 倍率 / Bonus |
|---|---:|---:|---:|---:|
| easy | 5x5 | 12 | 3 | 1 |
| normal | 6x6 | 14 | 6 | 2 |
| hard | 7x7 | 16 | 10 | 3 |

找到宝藏得分 / Treasure score:

```text
(50 + moves_left * 10) * difficulty_bonus
```

踩陷阱、步数耗尽或放弃不得分。
Traps, running out of moves, or quitting give no score.

## 测试 / Tests

```bash
cd ~/games/treasure-hunt
python3 -m py_compile game.py treasure_hunt.py i18n.py settings.py score.py sound.py
python3 tests/run_tests.py
```

当前测试数量 / Current test count: 55.

## 文件结构 / Project layout

```text
treasure-hunt/
├── game.py           # 主菜单与交互流程 / menus and gameplay
├── treasure_hunt.py  # 核心地图与移动逻辑 / core board and movement logic
├── i18n.py           # 中英文本 / bilingual strings
├── settings.py       # 设置保存 / settings persistence
├── score.py          # 排行榜 / scoreboard
├── sound.py          # 终端音效 / terminal sound
└── tests/
    ├── test_core.py
    ├── test_game.py
    ├── test_modules.py
    └── run_tests.py
```
