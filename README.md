<a name="top"></a>

<div align="center">

<img src="docs/assets/header.svg" alt="Server Control Panel: your Docker Compose server, from the browser" width="100%" />

<a href="https://github.com/daniel-vuky/server-control-panel/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/daniel-vuky/server-control-panel/ci.yml?branch=main&style=for-the-badge&label=CI" alt="CI status" /></a>
<a href="docs/deploy.md"><img src="https://img.shields.io/badge/Docker_Compose-2.20+-2563eb?style=for-the-badge" alt="Docker Compose 2.20 or newer" /></a>
<a href="docs/development.md"><img src="https://img.shields.io/badge/Go_+_React-one_binary-0d9488?style=for-the-badge" alt="Go and React in one binary" /></a>
<a href="docs/cloudflare-access.md"><img src="https://img.shields.io/badge/sign--in-Cloudflare_Access-d97706?style=for-the-badge" alt="Sign-in through Cloudflare Access" /></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-16a34a?style=for-the-badge" alt="MIT licence" /></a>

**A small, self-hosted panel for the Docker Compose projects on one server: see what runs, control it, back up its databases and hear when something breaks.**

**Guides:** [Install](docs/deploy.md) · [Cloudflare Access](docs/cloudflare-access.md) · [Google Drive](docs/google-drive.md) · [Alerts](docs/alerts.md) · [Configuration](docs/configuration.md) · [Development](docs/development.md)

</div>

<br />

<div align="center">
  <a href="#-what-is-on-each-page"><img src="docs/assets/card-run.svg" width="32%" alt="Run: see every project live, start, stop and read its logs" /></a>
  <a href="#-from-a-database-to-google-drive"><img src="docs/assets/card-backup.svg" width="32%" alt="Back up: send database dumps to your own Google Drive" /></a>
  <a href="#-when-something-breaks"><img src="docs/assets/card-alert.svg" width="32%" alt="Alert: hear about a problem once, and again when it is over" /></a>
</div>

<br />

- 🔎 **It finds your projects.** Point it at a folder, then choose which compose projects to track. Your compose files stay as they are.
- 🖱️ **Everyday work without SSH.** Status, logs, start, stop, restart, backups and server metrics, on a computer or a phone.
- 🚪 **No open port.** The panel listens on `127.0.0.1` only. You reach it through your Cloudflare Tunnel, behind Cloudflare Access.
- 🪶 **It stays small.** One Go binary with SQLite, limited to 384 MB of memory and half a CPU.

![The dashboard: server summary, project filters and a card for each project](docs/screenshots/dashboard.png)

<img src="docs/assets/divider.svg" width="100%" alt="" />

## 🚀 Get started

You need a Linux server with Docker, a user in the `docker` group, and a [Cloudflare Tunnel with an Access application](docs/cloudflare-access.md). Then, on the server, as that user:

```sh
curl -fsSL https://raw.githubusercontent.com/daniel-vuky/server-control-panel/main/deploy/install.sh | bash
```

<img src="docs/assets/flow-setup.svg" width="100%" alt="Install → Workspace → Scan results → Google Drive → Done" />

The installer asks for your Cloudflare values and the folders that hold your projects. The first page you open takes you through the rest. New releases install themselves; the [install guide](docs/deploy.md) covers updates, rollback and removal.

<img src="docs/assets/divider.svg" width="100%" alt="" />

## 🧰 What is on each page

| Page | What you do there |
|---|---|
| 🏠 **Dashboard** | See the server and every project at a glance, and start or stop a project |
| 📦 **Project** | Follow its containers, resources and live logs, and set its backup schedule |
| 💾 **Backups** | Back up everything at once, and download or retry any backup |
| 📈 **Server** | Read CPU, RAM, disk and network over 1 hour, 24 hours or 7 days, and see which app uses the most |
| 🕘 **Activity** | See who did what and when, with every backup and alert |
| ⚙️ **Settings** | Manage workspaces, Google Drive, alerts and defaults |

<details>
<summary><b>📸 See the other pages</b></summary>
<br />
<table>
  <tr>
    <td width="50%"><img src="docs/screenshots/project-overview.png" alt="Project overview with resource charts and containers" /><p align="center"><sub>Project: resources and containers</sub></p></td>
    <td width="50%"><img src="docs/screenshots/project-database.png" alt="Database tab with backup schedule and history" /><p align="center"><sub>Project: databases, schedule and history</sub></p></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/backups.png" alt="All backups with summary cards" /><p align="center"><sub>Backups</sub></p></td>
    <td width="50%"><img src="docs/screenshots/server.png" alt="Server page with charts and usage by app" /><p align="center"><sub>Server</sub></p></td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/screenshots/activity.png" alt="Activity timeline with actions, backups and alerts" /><p align="center"><sub>Activity</sub></p></td>
    <td width="50%"><img src="docs/screenshots/settings-alerts.png" alt="Settings with alert channels and thresholds" /><p align="center"><sub>Settings</sub></p></td>
  </tr>
</table>
<p align="center"><img src="docs/screenshots/mobile-dashboard.png" alt="Dashboard on a phone" width="300" /><br /><sub>The dashboard on a phone</sub></p>
</details>

## 💾 From a database to Google Drive

<img src="docs/assets/flow-backup.svg" width="100%" alt="Check → Dump → Compress → Upload → Remove old copies; after a failure, a retry starts again from Check" />

Run a backup by hand or on a daily or weekly schedule, and choose how many copies to keep. The panel sees only the files it created in your Drive, never the rest.

| Database | Found by the scan | Backed up |
|---|---|---|
| **PostgreSQL**, **MySQL / MariaDB**, **MongoDB** in a project's container | Yes, or add it by hand | Yes |
| **SQLite**, or a database outside the project's containers | Yes | No |

**Known problem:** scheduled backups did not start on a production server ([issue 106](https://github.com/daniel-vuky/server-control-panel/issues/106)). Check the Backups page after the first scheduled time. The panel does not restore a backup for you: download it and restore it with the database's own tools.

## 🔔 When something breaks

You get a message on Telegram, by email or both when:

- a project is in Error, or its public domain stops answering;
- a scheduled backup fails;
- CPU, RAM or a disk stays over its threshold;
- the Cloudflare Tunnel drops.

A problem that lasts sends one message, and another when it is over. Alerts leave the server directly, so they still arrive when the tunnel is down. The [alerts guide](docs/alerts.md) says exactly when each one is sent.

<img src="docs/assets/divider.svg" width="100%" alt="" />

## 🔒 Safety

- **Treat access to the panel like SSH access.** It holds the Docker socket, which is as powerful as root on the server. Your Cloudflare Access policy decides who gets in, and everyone who does can do everything.
- **No terminal.** The panel runs a fixed list of Docker commands and backup scripts. Nobody can type a command into it.
- **Passwords stay in the container.** Backups read the database password there. The panel also hides the secrets it knows in logs and errors, but it can miss one, so do not print secrets in your apps.
- **A backup counts once you have restored it.** Try one before you need it.

<img src="docs/assets/divider.svg" width="100%" alt="" />

## 🤝 Support and development

Report bugs and ideas in [Issues](https://github.com/daniel-vuky/server-control-panel/issues). Issues are public, so leave out secrets, domains and private logs.

To change the panel, you need only Docker and `make`: run `make dev` and start with the [development guide](docs/development.md). The reasons behind the design are in the [decision records](docs/decisions/).

Server Control Panel is [MIT](LICENSE) licensed.

<div align="center">

[⬆ Back to top](#top)

</div>
