# Fieldwork — VK Fitness equipment waiting observations

## Visit details
- Gym: **VK Fitness**
- Visit date: **29 December 2026** (date supplied by the user; verify this matches the photo metadata/actual visit)
- Person spoken to: **Akshay Sir**
- Gym operating hours: **5:00 AM to 10:30 PM** (as supplied by the user)
- Role: **Fitness trainer**
- Observation start/end time: [ADD exact time from your notes]
- Observation duration: [ADD actual duration; assignment asks for at least 20 minutes]
- Permission to identify the trainer / include photos: [CONFIRM]

## Problem observed
I exercise at VK Fitness and have personally experienced waiting for machines during busy periods. My initial estimate was around 10–20 minutes. The supplied `data.csv` contains 24 rows. The analyzer calculates elapsed time between `start_time` (when the queue wait began) and `end_time` (when access to the machine was obtained), based on the meaning confirmed by the user for this dataset.

## Conversation notes — Akshay Sir
These are paraphrases of the points the user reported, not direct quotations:

1. **Waiting can also provide recovery time for a person between exercises/sets**, so waiting is not always entirely negative; however, it can also become a disadvantage when the delay is too long.
2. **Queues can create congestion/traffic around equipment**, especially when several members are waiting.
3. **Gym entry-register information may be inaccurate or incomplete:** the user reported that some members enter fake, unreal, or shortened details. This suggests a separate data-quality issue that could be improved through clearer entry procedures and verification.

- One thing that genuinely surprised me: [WRITE YOUR OWN SURPRISING TAKEAWAY. Do not automatically reuse one of the three points unless that was truly surprising to you.]
- What Akshay Sir's feedback changed in my project: [ADD YOUR OWN ACCOUNT — for example, whether you changed the scope or added a data-quality concern.]

## Visual field evidence — supplied gym assets

The user supplied six gym photographs and three short exercise videos. They are included in `gym-assets/`.

### Photographs
1. `gym-assets/photos/01-strength-machine-rack.webp` — strength-training rack / barbell station.
2. `gym-assets/photos/02-dumbbell-shoulder-press.webp` — a member performing a seated dumbbell shoulder-press movement, with a trainer/member visible nearby.
3. `gym-assets/photos/03-gym-floor-overview.webp` — wide view of the gym floor and multiple exercise stations.
4. `gym-assets/photos/04-vk-fitness-entrance.webp` — entrance/signage identifying K.V. Fitness.
5. `gym-assets/photos/05-deadlift-area.webp` — member using a barbell in the deadlift area.
6. `gym-assets/photos/06-gym-floor-overview-2.webp` — another wide view of the gym floor and equipment.

### Exercise videos
- `gym-assets/exercise-videos/exercise-clip-01.mp4` — user-supplied exercise footage (about 9.5 seconds).
- `gym-assets/exercise-videos/exercise-clip-02.mp4` — user-supplied exercise footage (about 19.2 seconds).
- `gym-assets/exercise-videos/exercise-clip-03.mp4` — user-supplied exercise footage (about 19.1 seconds).

**Name check:** The entrance photograph visibly reads “K.V. FITNESS”, while the project notes call the gym “VK Fitness”. Confirm the official spelling with the gym before publishing the repository.

**Timestamp and consent note:** The WhatsApp filenames contain the text `2026-12-29` and times around `16.50.53`–`16.50.59`, but those filename values are not independently verified camera-capture timestamps. Do not present them as verified capture times. The images document the gym, equipment, and exercise environment; they do not by themselves prove queue duration or the 20-minute fieldwork period. Confirm permission before publicly sharing identifiable people or footage.

## Fieldwork timing and person
- Gym: VK Fitness.
- Person spoken with: Akshay Sir, fitness trainer.
- Visit date supplied by the user: 29 December 2026.
- Gym operating hours supplied by the user: 5:00 AM–10:30 PM.
- Exact 20-minute observation start/end time: [ADD the actual times]. The photos/videos do not establish this duration.

## Data collection method
- File: `data.csv`
- Rows: **24**
- Distinct machine names in the supplied file: 20 (see README output)
- Fields: date, machine, start time, end time, people waiting, and (if present) derived wait minutes.
- The program calculates waiting time as the difference between start and end time. Keep your original observation notes and be ready to explain where and how each row was recorded.
- Confirm that every row is a real observation personally collected by you. Do not submit rows you cannot verify.

## Data quality issue to investigate
Akshay Sir reportedly raised a concern about inaccurate or incomplete entry-register details. This is a conversation note, not proof that every member enters false information. A future version could use clearer required fields and staff checks, while protecting members' personal information.
