# SlackSpotifyStatus

🇬🇧 [English](#english) | 🇫🇷 [Français](#français)

---

## English

Automatically updates your Slack status with the song you're currently listening to on Spotify.

### How it works

The script polls Spotify every 10 seconds. When a new track is detected, it updates your Slack status with the artist and song name. When playback stops, the status is cleared.

### Prerequisites

- Python 3.x
- A Spotify Developer account → [developer.spotify.com](https://developer.spotify.com/dashboard)
- Your Slack session tokens (retrieved from your browser)

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/LordThi/SlackSpotifyStatus.git
   cd SlackSpotifyStatus
   ```

2. Install dependencies
   ```bash
   pip install spotipy requests python-dotenv
   ```

3. Copy `.env.example` to `.env` and fill in your credentials
   ```bash
   cp .env.example .env
   ```

### Getting your credentials

**Spotify** — Create an app on [developer.spotify.com](https://developer.spotify.com/dashboard), set the redirect URI to `http://127.0.0.1:8888/callback`, and copy your Client ID and Client Secret.

**Slack** — Open Slack in your browser, open DevTools (F12), go to **Application > Cookies** and copy the values of `d` (→ `SLACK_COOKIE_D`) and your token from a network request header (→ `SLACK_TOKEN`, starts with `xoxc-`).

### Usage

```bash
python script.py
```

Or double-click `LANCE_MOI.bat` on Windows.

---

## Français

Met à jour automatiquement ton statut Slack avec la musique que tu écoutes sur Spotify.

### Fonctionnement

Le script interroge Spotify toutes les 10 secondes. Dès qu'un nouveau morceau est détecté, il met à jour ton statut Slack avec le nom de l'artiste et du titre. Quand la lecture s'arrête, le statut est effacé.

### Prérequis

- Python 3.x
- Un compte Spotify Developer → [developer.spotify.com](https://developer.spotify.com/dashboard)
- Tes tokens de session Slack (récupérés depuis le navigateur)

### Installation

1. Cloner le dépôt
   ```bash
   git clone https://github.com/LordThi/SlackSpotifyStatus.git
   cd SlackSpotifyStatus
   ```

2. Installer les dépendances
   ```bash
   pip install spotipy requests python-dotenv
   ```

3. Copier `.env.example` en `.env` et remplir tes credentials
   ```bash
   cp .env.example .env
   ```

### Récupérer ses credentials

**Spotify** — Crée une app sur [developer.spotify.com](https://developer.spotify.com/dashboard), définis l'URI de redirection sur `http://127.0.0.1:8888/callback`, et copie ton Client ID et Client Secret.

**Slack** — Ouvre Slack dans ton navigateur, ouvre les DevTools (F12), va dans **Application > Cookies** et copie la valeur de `d` (→ `SLACK_COOKIE_D`) ainsi que le token depuis un header de requête réseau (→ `SLACK_TOKEN`, commence par `xoxc-`).

### Utilisation

```bash
python script.py
```

Ou double-cliquer sur `LANCE_MOI.bat` sous Windows.