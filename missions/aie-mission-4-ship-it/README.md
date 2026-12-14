# Mission 4 · Ship It

**Live, monitored, on the cloud.** Demos do not get offers; production does. Take your Mission 1 to 3 work live with Docker, CI/CD and monitoring, and make your first open-source pull request.

> Learn first: **Phase 5: Ship it** in your Mission Map (Docker, CI/CD with GitHub Actions, one cloud, MLOps, AI system design).
> Time: about 24 hours.

## What is done for you

| Path | What it is |
|---|---|
| `app/` | A production-style FastAPI wrapper: `/health`, `/predict`, request logging, `/metrics` (requests, errors, p95 latency, LLM cost) |
| `app/model.py` | Where you plug in your Mission 1, 2 or 3 system (a stub runs until you do) |
| `Dockerfile` | Multi-stage, slim, non-root, with a health check |
| `.github/workflows/ci.yml` | Lint, test and Docker build on every push. You add the deploy job |
| `load_test/` | A Locust load test |
| `deploy/` | Step-by-step guides for Azure and AWS |
| `portfolio/` | A one-page portfolio site for GitHub Pages |
| `SECURITY.md` | The security pass to run before you go live |
| `budget.md`, `OPEN_SOURCE.md` | Your cost guardrails and your first-PR guide |

## Build checklist

- [ ] Plug your Phase 3 agent (Mission 2), or your best mission, into `app/model.py`
- [ ] Containerise with Docker and push to a registry
- [ ] CI/CD with GitHub Actions: lint, test, build, deploy
- [ ] Deploy on Azure or AWS with a public URL
- [ ] Security pass: tick every box in `SECURITY.md`
- [ ] Logging, latency and cost dashboard (start from `/metrics`)
- [ ] Load test with 50 users and record p95 latency
- [ ] Raise a pull request on a "good first issue" in an AI repo
- [ ] Publish `portfolio/index.html` on GitHub Pages linking all 4 missions

**Stretch:** fine-tune a small open-source model for one task and compare its cost with the API model.

## Run it

```bash
pip install -r requirements.txt
pytest                                  # passes out of the box
uvicorn app.main:app --reload           # http://127.0.0.1:8000/docs
cp .env.example .env
docker compose up --build               # same thing, in a container
```

## Learn just enough, in this order

1. Docker tutorial for beginners: https://youtu.be/_YEUMen_khg
2. AI system design tutorial: https://youtu.be/S6jy0T85DFs
3. What is MLOps?: https://bit.ly/3R4uGA0 and MLflow tutorial: https://www.youtube.com/watch?v=6ngxBkx05Fs
4. GitHub Actions docs: https://docs.github.com/actions
5. Microsoft Learn, Azure training: https://learn.microsoft.com/training/azure/
6. Good first issues on GitHub: https://github.com/topics/good-first-issue

## Ship, show, prove

- **Ship:** the live URL goes at the top of your README and your resume.
- **Show:** post your architecture, your p95 latency and your monthly cost on LinkedIn.
- **Prove:** answer these out loud:
  1. Walk me through git push to live.
  2. How do you monitor an LLM app in production?
  3. Your cloud bill doubled overnight. Where do you look first?

**Resume bullet:** Deployed an AI service on Azure/AWS with Docker, GitHub Actions CI/CD and latency and cost monitoring; contributed a pull request to an open-source AI project.

---

Part of the **Codebasics AI Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.

© 2026 Codebasics (LearnerX EdTech Pvt Ltd). For personal learning use. See LICENSE.md.
