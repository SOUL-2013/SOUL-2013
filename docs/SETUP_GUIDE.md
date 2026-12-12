# Detailed Setup Guide

This guide walks through configuring your GitHub profile repository (`SOUL-2013/SOUL-2013`) and activating every automated workflow.

## Step 1: Repository Creation

GitHub displays a special profile README only when the repository name **exactly matches** your GitHub username (`SOUL-2013`) and is set to **Public**.

1. Create `SOUL-2013/SOUL-2013` on GitHub.
2. Push the extracted contents of this archive to the `main` branch.

## Step 2: Workflow Permissions

Both `snake.yml` and `update-graphics.yml` commit updated SVG files back to `main`.

1. Navigate to **Settings -> Actions -> General**.
2. Scroll to **Workflow permissions**.
3. Select **Read and write permissions**.
4. Click **Save**.

## Step 3: Trigger Initial Workflows

1. Open the **Actions** tab.
2. Select **Generate Contribution Snake** -> **Run workflow** -> **Run workflow**.
3. Wait ~30 seconds for `Platane/snk/svg-only@v3` to generate your real contribution snake at `dist/github-contribution-grid-snake-dark.svg`.
4. Select **Validate Profile Repository** -> **Run workflow** to confirm all checks pass in CI.

## Step 4: Optional Widget Customization

If any third-party stats widget (`github-readme-stats`, `github-readme-streak-stats`, or `github-readme-activity-graph`) is temporarily rate-limited on public Vercel instances:
- You can deploy your own free instance on Vercel from the upstream open-source repositories and replace the domain in `README.md`.
- Alternatively, switch to `README_MINIMAL.md` by copying it over `README.md` for a zero-external-dependency profile.
