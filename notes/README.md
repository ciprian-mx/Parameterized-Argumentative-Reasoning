# Notes · PART 2027

Research log of the project. Each file has a single role:

| File | Contents |
|---|---|
| [journal.md](ArgPart/Parameterized-Argumentative-Reasoning/notes/journal.md) | what was done, day by day |
| [data.md](data.md) | what the data shows (train + sample_test) |
| [decisions.md](decisions.md) | design decisions and their rationale (feeds the *System* section of the paper) |
| [results.md](results.md) | all results, each with the `runs/` folder and the command that produced it |
| [questions.md](questions.md) | open questions for the supervisor and the organizers |

Rules:
- every number in `results.md` has a folder in `runs/` and a command that reproduces it;
- the dev split is fixed (`configs/splits/dev_ids.txt`) and never changes;
- nothing from the official test sets is used for training, data generation or model selection.
