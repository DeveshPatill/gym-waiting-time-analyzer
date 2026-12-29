# \# VK Fitness — Gym Equipment Waiting-Time Analyzer

# 

# A small Python command-line tool that analyzes recorded waiting times for gym equipment using CSV data.

# 

# \*\*Intended real-world user:\*\* Akshay Sir (fitness trainer)  

# \*\*Visit date supplied:\*\* 29 December 2026  

# \*\*Gym operating hours supplied:\*\* 5:00 AM–10:30 PM

# 

# \## Gym Details

# 

# \- \*\*Name used in this project:\*\* VK Fitness. The supplied entrance photo appears to show “K.V. FITNESS”; confirm the official spelling before final public submission.

# \- \*\*Operating hours:\*\* 5:00 AM–10:30 PM (user-provided; confirm with the gym before publishing).

# \- \*\*Trainer / intended user:\*\* Akshay Sir.

# \- \*\*Visit date:\*\* 29 December 2026.

# 

# \## Problem

# 

# During busy periods, gym members may wait around 10–20 minutes for equipment. These queues can interrupt workouts and create congestion around machines.

# 

# Feedback from Akshay Sir added important considerations:

# 

# 1\. Waiting between exercises can sometimes provide recovery time, but excessive waiting can become a disadvantage.

# 2\. Queues can create congestion in the gym.

# 3\. He raised a concern that some gym entry-register details may be incomplete or inaccurate. This is a reported concern to investigate, not a verified claim about every member.

# 

# The project explores how basic data analysis can help a trainer understand recorded equipment waiting times.

# 

# \## What the Tool Does

# 

# \- Reads observations from `data.csv`.

# \- Calculates elapsed waiting time using `start\_time` and `end\_time`.

# \- Reports average, median, shortest and longest waiting times.

# \- Groups observations by machine and displays each machine's sample count, average wait and maximum wait.

# \- Identifies the largest recorded queue.

# \- Provides a cautious suggestion based on the available data.

# \- Skips invalid rows with a warning instead of silently treating them as valid.

# 

# \## Project Structure

# 

# ```text

# gym-waiting-analyzer/

# ├── main.py

# ├── data.csv

# ├── sample-run-output.txt

# ├── README.md

# ├── research.md

# ├── fieldwork.md

# ├── reflection.md

# ├── AI\_USAGE\_LOG.md

# ├── gym-assets/

# │   ├── photos/

# │   ├── exercise-videos/

# │   └── ASSET\_INDEX.md

# └── ai-chats/

# &#x20;   ├── README.md

# &#x20;   └── AI\_ASSISTANCE\_SUMMARY.md

# ```

# 

# The `ai-chats/` folder currently contains an AI-generated assistance summary, not an exported ChatGPT conversation transcript.

# 

# \## Requirements and How to Run

# 

# \- Python 3.9 or newer.

# \- No third-party Python packages are required.

# 

# Open PowerShell in the project directory and run:

# 

# ```powershell

# python main.py

# ```

# 

# To specify another CSV file:

# 

# ```powershell

# python main.py .\\data.csv

# ```

# 

# \## CSV Fields

# 

# The dataset contains these fields:

# 

# \- `date`

# \- `machine`

# \- `start\_time`

# \- `end\_time`

# \- `people\_waiting`

# \- `wait\_minutes` (optional precomputed field)

# 

# The program calculates waiting time from the start and end times. It does not rely on a supplied derived waiting-time value instead of calculating it.

# 

# \## Sample Results

# 

# The current CSV contains 24 valid observations and 20 distinct machine names.

# 

# The program produced the following overall results:

# 

# | Metric | Result |

# |---|---:|

# | Valid observations | 24 |

# | Different machines | 20 |

# | Average waiting time | 16.25 minutes |

# | Median waiting time | 14 minutes |

# | Shortest recorded wait | 12 minutes |

# | Longest recorded wait | 25 minutes |

# 

# The longest individual wait in the current dataset was recorded for Windcycles: 25 minutes on 11 December 2026.

# 

# The captured program output is available in `sample-run-output.txt`.

# 

# \*\*Data verification note:\*\* These are user-supplied records. Each row must be checked against the original notes before claiming that all observations were personally collected. The program cannot independently verify the authenticity of the data.

# 

# \## How the Code Works

# 

# \- `load\_observations()` reads the CSV and validates the required columns and values.

# \- `calculate\_wait\_minutes()` calculates elapsed waiting time.

# \- `defaultdict(list)` groups observations by machine.

# \- `mean()` and `median()` calculate summary statistics.

# \- `print\_report()` displays the results and limitations.

# 

# \## Limitations

# 

# \- The report summarizes only the observations supplied in the CSV.

# \- It cannot establish the gym's busiest time for every day.

# \- A machine with only one observation has an average based on that single record.

# \- More observations across different days and time periods are needed for reliable comparisons.

# \- The program cannot verify whether CSV records are genuine or whether gym entry-register details are accurate.

# \- It does not manage reservations, control machines, adjust weights, scan heartbeats or brain signals, assess fatigue, or prevent injuries. These were early brainstorming ideas, not implemented or medically validated features.

# \- The results should support a discussion with the trainer, not independently determine staffing or equipment-purchase decisions.

# 

# \## Fieldwork and Submission Checklist

# 

# \- \[x] Add the six supplied gym photos and three exercise clips under `gym-assets/`.

# \- \[ ] Confirm the actual photo capture timestamps and record the exact 20-minute fieldwork start and end times. WhatsApp filename times are not verified capture times.

# \- \[ ] Add the exact observation start and end time and confirm at least 20 minutes of fieldwork.

# \- \[ ] Add a genuine surprising takeaway and explain what changed after speaking with Akshay Sir.

# \- \[ ] Read both research links personally and complete the three-line notes in `research.md`.

# \- \[ ] Confirm that `reflection.md` contains your own final half-page reflection. Keep your own wording unchanged.

# \- \[ ] Add the actual ChatGPT conversation export to `ai-chats/`. The existing `AI\_ASSISTANCE\_SUMMARY.md` is an AI-generated summary, not a transcript.

# \- \[ ] Add your three-minute screen recording URL here: \*\*\[Add recording link]\*\*

# \- \[x] Create at least five meaningful Git commits.

# \- \[ ] Push the public repository to GitHub.

# 

# \## AI Transparency

# 

# AI assistance was used for code and documentation drafting, explanations, and data calculations. The fieldwork, original observations, source reading, and final reflection must remain authentic and verifiable.

# 

# For transparency, see:

# 

# \- `AI\_USAGE\_LOG.md`

# \- `ai-chats/AI\_ASSISTANCE\_SUMMARY.md`

# 

# The assistance summary is not an original conversation export.

