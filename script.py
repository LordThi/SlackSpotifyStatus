import os
import time
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()

SPOTIPY_CLIENT_ID = os.getenv('SPOTIPY_CLIENT_ID')
SPOTIPY_CLIENT_SECRET = os.getenv('SPOTIPY_CLIENT_SECRET')
SPOTIPY_REDIRECT_URI = os.getenv('SPOTIPY_REDIRECT_URI')
SLACK_TOKEN = os.getenv('SLACK_TOKEN')
SLACK_COOKIE_D = os.getenv('SLACK_COOKIE_D')

def update_slack_status(text, emoji):
    url = "https://slack.com/api/users.profile.set"
    headers = {
        "Authorization": f"Bearer {SLACK_TOKEN}",
        "Cookie": f"d={SLACK_COOKIE_D}",
        "Content-Type": "application/json; charset=utf-8"
    }
    data = {
        "profile": {
            "status_text": text,
            "status_emoji": emoji,
            "status_expiration": 0
        }
    }
    try:
        r = requests.post(url, headers=headers, json=data)
        if not r.json().get("ok"):
            print(f"Erreur Slack: {r.text}")
    except Exception as e:
        print(f"Erreur connexion: {e}")

print("--- Lancement du module Slack/Spotify ---")
print("Authentification Spotify en cours...")

# Connexion Spotify
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=SPOTIPY_CLIENT_ID,
                                               client_secret=SPOTIPY_CLIENT_SECRET,
                                               redirect_uri=SPOTIPY_REDIRECT_URI,
                                               scope="user-read-currently-playing"))

print("Succès ! Écoute en cours (Ctrl+C pour arrêter)...")

last_track_id = None

while True:
    try:
        current = sp.current_user_playing_track()
        
        if current and current['is_playing']:
            track_id = current['item']['id']
            if track_id != last_track_id:
                artist = current['item']['artists'][0]['name']
                song = current['item']['name']
                status = f": {artist} - {song} :notes:"
                
                # On coupe si trop long
                if len(status) > 99: status = status[:96] + "..."
                
                print(f"En cours : {status}")
                update_slack_status(status, ":spotify:")
                last_track_id = track_id
        else:
            # Si rien ne joue et qu'on avait un statut mis par nous, on nettoie
            if last_track_id is not None:
                print("Musique en pause, nettoyage statut.")
                update_slack_status("", "")
                last_track_id = None
                
    except Exception as e:
        print(f"Petite erreur (rien de grave) : {e}")
    
    time.sleep(10)