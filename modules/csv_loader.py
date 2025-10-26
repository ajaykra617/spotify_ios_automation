import csv

def load_artists(csv_path):
    with open(csv_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        artists = [row["artist_name"] for row in reader]
    print(f"🎤 Loaded {len(artists)} artists from {csv_path}")
    return artists
