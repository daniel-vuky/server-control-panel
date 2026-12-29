# Configuration

[← Overview](../README.md) · [Install guide](deploy.md)

The panel reads its settings from `/opt/server-control-panel/panel.env`. The installer writes the required ones and never overwrites the file.

After a change, apply it:

```sh
cd /opt/server-control-panel && docker compose up -d
```

A change to `WORKSPACE_ROOTS` also needs new mounts, so [run the install command again](deploy.md#7-add-a-workspace-root) instead. The panel refuses to start with a wrong value, and its log names the variable.

## `panel.env`

| Variable | Needed | What it is |
|---|---|---|
| `CF_ACCESS_TEAM_DOMAIN`, `CF_ACCESS_AUD` | Yes | Your Cloudflare Access team domain and the application's AUD tag. Every sign-in is checked against them. See [Cloudflare Access](cloudflare-access.md). |
| `WORKSPACE_ROOTS` | Yes | The folders that may become workspaces, comma-separated. Nothing outside them is scanned. |
| `PANEL_SECRET_KEY` | For Google Drive and Telegram | A 32-byte key that encrypts the Google Drive token and the Telegram bot token. The installer generates it. |
| `PANEL_PUBLIC_URL` | For Google Drive | The panel's public `https://` address, with no path. Alerts also use it for their links. |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | For Google Drive | The Google OAuth client. Set both or neither. See [Google Drive](google-drive.md). |
| `SMTP_HOST`, `SMTP_FROM` | For email alerts | The mail server and the sender. See [Alerts](alerts.md#email). |
| `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD` | No | The mail server's port (587 by default) and login. |
| `TZ` | No | The time zone of schedules and displayed times, such as `Asia/Ho_Chi_Minh`. The installer detects it; empty means UTC. |
| `CLOUDFLARED_METRICS` | No | The address of cloudflared's metrics server, if you moved it off ports 20241 to 20245. It must be on the server itself. |
| `PANEL_ADDR` | No | The address the panel listens on, `127.0.0.1:8471` by default. Only `127.0.0.1` is accepted. |
| `PANEL_DATA_DIR` | No | Where the panel keeps its own data inside the container, `/data` by default. Leave it unless you also change the mount. |

## `.env`

This file is for the updater, in the same folder.

| Variable | What it is |
|---|---|
| `PANEL_TAG` | The release to run: `latest`, or `sha-<7 characters>` to [stay on one build](deploy.md#6-rollback). |
| `UPDATE_INTERVAL` | Seconds between two checks for a new release, 300 by default. |

Everything else, such as alert thresholds, backup defaults and how long metrics are kept, is in the panel's **Settings** page.
