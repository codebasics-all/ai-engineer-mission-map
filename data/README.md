# Job data

`job-pulse.json` and `ai-engineer-jobs.csv` are written every Monday by `scripts/jobs_pulse.py` (see `.github/workflows/jobs-pulse.yml`).

`job-pulse.json` fields: `updated`, `date`, `jobs`, `regions`, `bySource`, `source`, and `skills`, `india`, `us` as lists of `[skill, percent of posts that mention it, "rising"?]`.
