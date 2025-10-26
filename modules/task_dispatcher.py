import threading
from time import sleep
from modules.driver_utils import create_driver, close_driver
from modules.spotify_actions import go_to_search_tab, search_artist, play_artist_songs, play_random_song

def run_device_task(device, artists):
    driver = create_driver(device["udid"], device["port"], device["device_name"])

    try:
        
        for artist in artists:
            go_to_search_tab(driver,artist)
            if search_artist(driver, artist):
                #play_artist_songs(driver)
                #ftƒplay_random_song(driver)
                sleep(3)
    finally:
        close_driver(driver)


def dispatch_tasks(devices, artists):
    n_devices = len(devices)
    chunk_size = max(1, len(artists) // n_devices)
    threads = []

    for i, device in enumerate(devices):
        start = i * chunk_size
        end = (i + 1) * chunk_size if i < n_devices - 1 else len(artists)
        subset = artists[start:end]
        t = threading.Thread(target=run_device_task, args=(device, subset))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
