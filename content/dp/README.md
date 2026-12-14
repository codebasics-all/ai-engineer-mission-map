# Dhaval's Mission Map (the `_dp` page)

The **Sync with GitHub** button on `AI Engineer Mission Map_dp.html` reads these two files:

| File | What it is |
|---|---|
| `mission-map.json` | The whole map: 6 missions, topics, free resources, builds, industries, side quests. Built from Dhaval's golden YAML |
| `job-pulse.json` | Skills that 1,026 AI engineer job posts on Naukri.com require (Dhaval's scan, 13 Dec 2026) |

The page uses them only when `meta.built` here is newer than the copy built into the file.
They are separate from `content/mission-map.json` and `data/job-pulse.json`, which Hem's page and the weekly job scan use.
