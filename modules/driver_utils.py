from appium import webdriver
from time import sleep
import socket
from appium.options.ios import XCUITestOptions

def get_free_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("", 0))
    port = s.getsockname()[1]
    s.close()
    return port

def create_driver(udid, port, device_name="iPhone", platform_version="18.0"):
    wda_port = get_free_port()
    print(f"🔌 Using free port: {wda_port} for WebDriverAgent")
    # --- Appium capabilities for Spotify ---
    options = XCUITestOptions()
    options.set_capability("platformName", "iOS")
    options.set_capability("automationName", "XCUITest")
    options.set_capability("deviceName", "iPhone")
    options.set_capability("udid", "00008030-001D65EC22D2402E")  # <-- change to your UDID
    options.set_capability("platformVersion", "18.6.2")           # <-- change if needed
    options.set_capability("bundleId", "com.spotify.client")      # Launch Spotify
    options.set_capability("wdaLocalPort", wda_port)

    # Preserve app state like Safari script
    options.set_capability("noReset", True)
    options.set_capability("useNewWDA", False)
    options.set_capability("shouldUseSingletonTestManager", True)
    options.set_capability("fullContextList", True)
    options.set_capability("autoUnlock", True)
    options.set_capability("autoAcceptAlerts",True)

    # --- Start WebDriver session ---
    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    sleep(3)
    return driver

def close_driver(driver):
    try:
        print("🛑 Closing Spotify app...")
        driver.terminate_app("com.spotify.client")
        sleep(2)
        print("✅ Spotify app closed successfully.")
    except Exception as e:
        print(f"⚠️ Failed to close app gracefully: {e}")
    finally:
        driver.quit()
        print("👋 Appium session ended.")