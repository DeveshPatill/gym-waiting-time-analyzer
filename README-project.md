# VK Fitness — Gym Equipment Waiting-Time Analyzer

A small Python command-line tool for analyzing recorded gym equipment queue waits at **VK Fitness**. The intended real-world user is **Akshay Sir (fitness trainer)**. Visit date supplied for this project: **29 December 2026**. Gym operating hours: **5:00 AM–10:30 PM**.

## Gym details
- **Name used in project:** VK Fitness (the supplied entrance photo appears to read “K.V. FITNESS”; confirm official spelling before public submission).
- **Operating hours:** 5:00 AM–10:30 PM (provided by the user; confirm with the gym if publishing publicly).
- **Trainer / intended user:** Akshay Sir.
- **Visit date:** 29 December 2026.

## Problem
During busy periods, gym members may wait around 10–20 minutes for equipment. Akshay Sir's feedback added two useful considerations: waiting can sometimes act as recovery time but can also become a disadvantage, and queues can create congestion. He also raised a concern that some gym entry-register details may be incomplete or inaccurate. That register concern is a reported observation to investigate, not a verified claim about every member.

## What the tool does
- Reads the observations from `data.csv`.
- Calculates elapsed waiting time from `start_time` and `end_time`.
- Reports average, median, shortest and longest waits.
- Groups observations by machine and shows each machine's sample count, average and maximum wait.
- Shows the largest recorded queue and a cautious suggestion for review.
- Skips invalid rows with a warning rather than silently treating them as valid.

## Project files
```text
gym-waiting-analyzer/
├── main.py
├── data.csv
├── sample-run-output.txt
├── README.md
├── research.md
├── fieldwork.md
├── reflection.md
├── gym-assets/       # supplied gym photos and exercise videos
│   ├── photos/
│   ├── exercise-videos/
│   └── ASSET_INDEX.md
└── ai-chats/          # AI usage log; add actual conversation export
```

## Requirements and run
Python 3.9 or newer. No third-party packages are needed.

```powershell
python main.py
```
Or pass another CSV path:
```powershell
python main.py .\data.csv
```

## CSV fields
`date`, `machine`, `start_time`, `end_time`, `people_waiting` (and an optional precomputed `wait_minutes` field). The program calculates waiting time from the start and end times; it does not trust a supplied derived value instead of calculating it.

## Verified run from the CSV included here
The current CSV has **24 rows** and **20 distinct machine names**. Treat the records as user-supplied data and verify each row against your original notes before describing them as personally observed. The captured output is in [`sample-run-output.txt`](sample-run-output.txt). Review every source row and retain your original field notes before submission; the software cannot prove the observations were personally collected.

## How the code works
1. `load_observations()` reads the CSV and validates the required columns and values.
2. `calculate_wait_minutes()` calculates the elapsed minutes.
3. `defaultdict(list)` groups observations by machine.
4. `mean()` and `median()` calculate summary statistics.
5. `print_report()` prints the report and limitations.

## What it gets wrong / limitations
- It only summarizes the rows supplied; it cannot establish the gym's busiest time for every day.
- A machine with one record has an average based on one observation, so machine-level comparisons need more samples.
- It cannot verify whether the CSV rows are genuine or whether entry-register details are accurate.
- It does not manage reservations, control machines, adjust weights, scan heartbeats/brain signals, assess fatigue, or prevent injuries. Those were early brainstorming ideas, not implemented or medically validated features.
- The report should support a conversation with the trainer, not make staffing or equipment-purchase decisions on its own.

## Fieldwork and submission checklist
- [ ] Add the six supplied gym photos and three exercise clips under `gym-assets/` and describe them in `fieldwork.md`.
- [ ] Confirm actual photo capture timestamps and record the exact 20-minute fieldwork start/end time; WhatsApp filename times are not verified capture times.
- [ ] Add the exact observation start/end time and confirm at least 20 minutes of fieldwork.
- [ ] Add your own genuine surprising takeaway and what changed after speaking with Akshay Sir.
- [ ] Read both research links yourself and complete the three-line notes in `research.md`.
- [ ] Confirm that `reflection.md` contains your own final half-page reflection and keep your wording unchanged.
- [ ] Add the actual ChatGPT conversation export to `ai-chats/`; `AI_USAGE_LOG.md` is only a summary.
- [ ] Add your 3-minute screen recording URL here: **[ ]**.
- [ ] Make at least five meaningful commits over time and push the public repository.

## AI transparency
AI assistance was used for code/documentation drafting and data calculations. The user's fieldwork, photos, source reading, and final reflection must remain authentic and verifiable. See `ai-chats/AI_USAGE_LOG.md`.
