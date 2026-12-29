# Development

[← Overview](../README.md) · [Decision records](decisions/)

[Run it](#run-it) · [Commands](#commands) · [How it works](#how-it-works) · [Where things are](#where-things-are) · [README graphics](#readme-graphics)

## Run it

You need Docker and `make`. Go, Node, pnpm and every tool run in a dev image ([ADR 0009](decisions/0009-run-the-development-toolchain-in-docker.md)).

1. Put one or more compose projects in `dev/workspaces/`. Git ignores that folder.
2. Run `make dev`.
3. Open <http://localhost:5173>. You are signed in as `dev@localhost`.

Go and web code reload on save. Google Drive and the alert channels are fakes in a dev build, so you need no account. The dev container gets your Docker socket: the panel can start and stop real projects on your machine.

## Commands

| Command | Does |
|---|---|
| `make dev` | Runs the panel with hot reload |
| `make test` | Runs the Go tests, then the web tests |
| `make lint` | Runs golangci-lint, Biome, the TypeScript check and shellcheck |
| `make fmt` | Formats the Go and web code |
| `make typegen` | Writes the web app's API types from the Go types |
| `make build` | Builds the release binary, `bin/panel` |
| `make image` | Builds the production image, `scp-panel:local` |
| `make deploy-test` | Tests the install scripts and the compose project |
| `make ci` | Runs lint, tests and build, and checks that the API types are committed |

Run `make ci` before you open a pull request. After a change to the types in `internal/api`, run `make typegen` and commit the result.

## How it works

```mermaid
flowchart LR
    user["Browser"] -->|HTTPS| access["Cloudflare Access"]
    access --> tunnel["Cloudflare Tunnel<br/>(cloudflared on the host)"]
    tunnel -->|127.0.0.1:8471| panel

    subgraph host["Your server"]
        panel["Server Control Panel<br/>Go API + React app<br/>SQLite"]
        panel -->|fixed docker commands| docker["Docker"]
        docker --> projects["Your compose projects<br/>(WORKSPACE_ROOTS)"]
        panel -.->|read-only /proc, statfs| hostfs["Host metrics"]
    end

    panel -->|backups| drive["Google Drive"]
    panel -->|alerts| notify["Telegram / SMTP"]
```

- **Backend:** Go with the standard `net/http` router and SQLite, without cgo. Status polling, metrics, backups and alerts run in the same process.
- **Frontend:** React, Vite and Tailwind CSS, built into the binary. The charts are hand-drawn SVG.
- **Live updates:** Server-Sent Events. All open pages share one Docker read every 5 seconds.
- **Commands:** only `internal/runner` starts processes, from a fixed list and without a shell on the host ([ADR 0005](decisions/0005-run-only-whitelisted-docker-compose-commands-without-a-shell.md)). Backup scripts run inside the database's container ([ADR 0011](decisions/0011-run-fixed-dump-scripts-inside-database-containers.md)).
- **Releases:** when CI passes on `main`, an image for amd64 and arm64 goes to GitHub's registry, and each server pulls it ([ADR 0008](decisions/0008-deploy-the-panel-as-a-docker-compose-project-with-pull-based-updates.md)).

## Where things are

| Folder | Holds |
|---|---|
| `cmd/panel/` | The entry point: connects the services and starts the HTTP server |
| `internal/api/` | Routes, request checks and API types |
| `internal/runner/` | The allowed Docker commands and the backup scripts |
| `internal/scan/`, `internal/project/` | Finding projects and databases, project status, hiding secrets |
| `internal/control/` | Start, stop, restart, locks and live state |
| `internal/logs/` | Live container logs |
| `internal/backup/`, `internal/drive/` | Backups, schedules and Google Drive |
| `internal/metrics/`, `internal/alerts/` | Measurements, history and alerts |
| `internal/store/` | The database schema and queries |
| `internal/auth/`, `internal/config/`, `internal/roots/`, `internal/secret/` | Sign-in checks, settings, the allowed folders and encryption |
| `web/` | The React app |
| `deploy/` | The compose project, and the install, update and uninstall scripts |
| `knowledge/` | The product spec and the designs |

[`CLAUDE.md`](../CLAUDE.md) describes each part in detail.

## README graphics

The pictures in `docs/assets/` are drawn by a script that needs only Python 3. Change the script, then run:

```sh
python3 docs/assets/generate.py
```
