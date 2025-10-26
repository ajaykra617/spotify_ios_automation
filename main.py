import json
from modules.csv_loader import load_artists
from modules.task_dispatcher import dispatch_tasks
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
def main():
    config_path = os.path.join(BASE_DIR, "config", "devices.json")
    csv_path = os.path.join(BASE_DIR, "data", "artists.csv")
    with open("config/devices.json", "r", encoding="utf-8") as f:
        devices = json.load(f)

    artists = load_artists("data/artists.csv")

    dispatch_tasks(devices, artists)


if __name__ == "__main__":
    main()
