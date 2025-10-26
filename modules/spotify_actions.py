from time import sleep, time
from random import randint, choice
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
def safe_find(driver, by, locator, retries=3, wait_time=15):
    """Retry finding element if StaleElementReferenceException occurs"""
    wait = WebDriverWait(driver, wait_time)
    element = wait.until(EC.presence_of_element_located((by, locator)))
    return element

def go_to_search_tab(driver,artist_name):
    print("🔍 Navigating to Search tab...")
    timeout = 60
    start = time()
    dumped = False

    while time() - start < timeout:
        source = driver.page_source
        if "Search" in source:
            with open("safari_dump.xml", "w", encoding="utf-8") as f:
                f.write(source)
            print("📄 Found 'search' → dumped to safari_dump.xml")
            dumped = True
            break
        print("⏳ Waiting for 'search' in UI...")
        sleep(2)  # check every 2 sec
    if not dumped:
        raise Exception
    # 1️⃣ Tap Search tab
    print("click search!")
    search_tab = safe_find(driver, AppiumBy.IOS_PREDICATE, "type == 'XCUIElementTypeButton' AND name == 'tabbar-item-find'")
    search_tab.click()
    print("clicked")
    sleep(3)
    search_tab.click()
    print("clicked after dump!!")
    sleep(2)
    search_tab.click()
    sleep(1)
    print("clicked second time after dump!!")
    search_tab.send_keys(artist_name)
    search_tab.send_keys("\n")  # press Enter/Search
    print(f"🎵 Typed '{artist_name}' in Spotify search!")
    sleep(6)
    source = driver.page_source
        
    with open("safari_dump.xml", "w", encoding="utf-8") as f:
        f.write(source)
    print("📄 dumped drop down xml")




def search_artist(driver, artist_name):
    print(f"🎤 Searching artist: {artist_name}")
    predicate = f"type == 'XCUIElementTypeButton' AND name CONTAINS[c] '{artist_name}' AND name CONTAINS[c] 'Artist'"
    retries = 3
    for attempt in range(1, retries + 1):
        try:
            print(f"🔎 Attempt {attempt}: Looking for artist button...")
            artist_result = safe_find(driver, AppiumBy.IOS_PREDICATE, predicate, wait_time=10)
            
            # Re-locate once more before clicking (handles stale elements)
            artist_result = driver.find_element(AppiumBy.IOS_PREDICATE, predicate)

            try:
                artist_result.click()
            except Exception:
                # fallback: tap by coordinates if click fails
                rect = artist_result.rect
                x = rect["x"] + rect["width"] / 2
                y = rect["y"] + rect["height"] / 2
                print(f"⚠️ Click failed, tapping coordinates ({x:.1f}, {y:.1f})")
                driver.execute_script("mobile: tap", {"x": x, "y": y})

            print(f"✅ Clicked artist: {artist_name} (attempt {attempt})")
            sleep(3)

            # Confirm artist page loaded (look for shuffle/follow/etc.)
            try:
                safe_find(
                    driver,
                    AppiumBy.IOS_PREDICATE,
                    "name CONTAINS[c] 'Shuffle' OR name CONTAINS[c] 'Popular' OR name CONTAINS[c] 'Follow' OR name CONTAINS[c] 'Top Songs'",
                    wait_time=8
                )
                print(f"🎵 Artist page opened successfully for {artist_name}")
                return True
            except TimeoutException:
                print(f"⏳ Waiting for artist page to load... retry {attempt}/{retries}")
                sleep(2)

        except Exception as e:
            print(f"⚠️ Attempt {attempt} failed for artist {artist_name}: {e}")
            sleep(2)

    print(f"❌ Giving up on artist {artist_name} after {retries} retries.")
    return False

def play_artist_songs(driver, play_time_range=(60, 120)):
    """
    Play a few songs on the artist page for random durations.
    """
    try:
        songs = driver.find_elements(AppiumBy.IOS_PREDICATE, "type == 'XCUIElementTypeCell'")
        if not songs:
            print("⚠️ No songs found on artist page.")
            return
        for _ in range(randint(2, 4)):
            song = choice(songs)
            try:
                song_name = song.get_attribute("name")
                print(f"🎶 Playing: {song_name}")
                song.click()
                wait_time = randint(*play_time_range)
                print(f"⏱️ Listening for {wait_time} seconds...")
                sleep(wait_time)
                driver.execute_script("mobile: pressButton", {"name": "pause"})
                sleep(1)
            except Exception as e:
                print(f"⚠️ Failed to play song: {e}")
    except Exception as e:
        print(f"❌ Could not play songs: {e}")


def play_random_song(driver):
    try:
        print("🎲 Playing random recommended song...")
        random_tab = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Home")
        random_tab.click()
        sleep(3)
        songs = driver.find_elements(AppiumBy.IOS_PREDICATE, "type == 'XCUIElementTypeCell'")
        if songs:
            choice(songs).click()
            print("🎧 Random song playing.")
            sleep(randint(30, 90))
    except Exception as e:
        print(f"⚠️ Could not play random song: {e}")
