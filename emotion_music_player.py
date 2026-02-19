# =========================================
# 🎶 KANNADA SONG LIST FOR ALL 7 EMOTIONS
# =========================================

emotion_songs = {
    "happy": [
        "Belageddu Kirik Party",
        "Neene Naalillade Love Mocktail",
        "Ondu Malebillu Kannada Song"
    ],
    "sad": [
        "Anisuthide Yaako Indu Mungaru Male",
        "Soul of Dia",
        "Ninna Nodalenthu Gaalipata"
    ],
    "angry": [
        "Salaam Rocky Bhai KGF",
        "Dheera Dheera KGF",
        "Tagaru Banthu Tagaru"
    ],
    "fear": [
        
        "Ugramm Intense BGM",
        "6-5=2 Horror Theme"
        "Kantara Forest Fear BGM",
    ],
    "surprise": [
        "Hey Who Are You Kirik Party",
        "Currentu Hodha Timealli Love Mocktail",
        "Guru BGM"
    ],
    "disgust": [
        "Tagaru Villain Theme",
        "Ulidavaru Kandanthe Raw BGM",
        "Mufti Theme"
    ],
    "neutral": [
        "Kannada Lofi Mix",
        "Kantara Calm Instrumental",
        "Ninna Raja Ninne Acoustic"
    ]
}




from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = None   # global browser

from selenium.webdriver.common.action_chains import ActionChains


def play_music_for_emotion(emotion):
    global driver

    
    emotion = emotion.lower()
    song_list = emotion_songs.get(emotion, emotion_songs["neutral"])
    query = song_list[0]

    print(f"\n🎧 Emotion Detected: {emotion}")
    print(f"🎵 Searching on YouTube for: {query}")

    
    if driver is None:
        from selenium import webdriver
        print("🌐 Opening Chrome...")
        driver = webdriver.Chrome()
        driver.maximize_window()
    else:
        try:
            driver.title
        except:
            from selenium import webdriver
            print("⚠️ Chrome crashed → restarting...")
            driver = webdriver.Chrome()
            driver.maximize_window()

    
    driver.get("https://www.youtube.com/")
    time.sleep(2)

    search_box = driver.find_element(By.NAME, "search_query")
    search_box.clear()
    search_box.send_keys(query)
    search_box.submit()

    
    results = WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a#video-title"))
    )

   
    videos = [v for v in results if "shorts" not in v.get_attribute("href")]

    video = videos[0]

  
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", video)
    time.sleep(1.5)

    actions = ActionChains(driver)
    actions.move_to_element(video).pause(0.5).click().perform()

    print("▶️ Playing Kannada song... (action chain click)")
