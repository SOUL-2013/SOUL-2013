# Setup & Activation Guide

Follow these steps to deploy your profile repository on GitHub and activate every animation, live counter, and automated workflow.

## 1. Create the Profile Repository

1. Sign in to GitHub as **`SOUL-2013`**.
2. Create a new **public** repository named **`SOUL-2013`** (matching your exact username so GitHub displays `README.md` on your profile page).
3. Extract the ZIP archive and push all files (including hidden `.github/` and `.gitignore`) to the `main` branch:

```bash
git init
git branch -M main
git add .
git commit -m "feat: initialize SOUL-2013 max-level futuristic profile"
git remote add origin https://github.com/SOUL-2013/SOUL-2013.git
git push -u origin main
```

## 2. Enable GitHub Actions Workflows

1. Open your repository on GitHub and click the **Actions** tab.
2. If prompted, click **"I understand my workflows, go ahead and enable them"**.
3. Go to **Settings -> Actions -> General -> Workflow permissions**, select **Read and write permissions**, and click **Save**.
4. In **Actions**, run these workflows manually once to sync immediately:
   - **Generate Contribution Snake** (`snake.yml`) — updates `dist/github-contribution-grid-snake-dark.svg` with your live contribution snake.
   - **Sync Live GitHub Telemetry** (`update-stats.yml`) — fetches your real Total Stars, Public Repos, Followers, and Total Forks from the GitHub API and updates `assets/telemetry-hud.svg` every 12 hours.

## 3. Live Counters & External Widgets

- **Top Counter Strip**: Uses `komarev.com/ghpvc` (Profile Views) and `img.shields.io` (Followers, Total Stars, Repo Stars, Forks) — all live and real.
- **YouTube Link**: Update the YouTube badge URL in `README.md`, `README_ALT.md`, and `README_MINIMAL.md` if you have a direct `@handle` URL (currently linked to YouTube search for `soumadip biswas` so it never 404s).
- **GitHub Stats, Trophies & Activity Graph**: Configured for `SOUL-2013`. Your custom `assets/telemetry-hud.svg` (powered by `update-stats.yml`) also serves as a zero-rate-limit backup directly inside the repository.

## 4. Regenerating SVG Graphics Locally

```bash
python scripts/generate_all.py
python scripts/validate_repo.py
```

For deeper customization details, see [`docs/CUSTOMIZATION.md`](./docs/CUSTOMIZATION.md) and [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md).
