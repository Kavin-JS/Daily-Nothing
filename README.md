<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/dark/hero.svg">
    <img src=".github/readme/light/hero.svg" alt="Daily Nothing: A robot commits here on a schedule. That is all it does." width="100%">
  </picture>
</p>

GitHub Actions commits to this repo on a schedule. The messages are generated at random and the commit history is not hand-written work.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/dark/flow.svg">
    <img src=".github/readme/light/flow.svg" alt="The entire product: cron, then GitHub Actions, then random message, then commit" width="100%">
  </picture>
</p>

<a id="files"></a>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/readme/dark/h-01.svg">
    <img src=".github/readme/light/h-01.svg" alt="Files" width="100%">
  </picture>
</p>

| File | Job |
|---|---|
| [`.github/workflows/`](.github/workflows) | The scheduled workflows |
| [`scripts/commit-strategy.sh`](scripts/commit-strategy.sh) | Picks a random commit message and decides whether to commit today |
| [`.commitrc`](.commitrc) | Commit frequency and message vocabulary |
| `.activity.log` | The file that changes |
