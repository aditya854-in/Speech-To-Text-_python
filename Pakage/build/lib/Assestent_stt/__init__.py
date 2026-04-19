from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from os import getcwd

# Setup Chrome options
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--use-fake-ui-for-media-stream")
chrome_options.add_argument("--headless=new")

# Proper driver setup
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

# Correct file path
website = "https://allorizenproject1.netlify.app/"
driver.get(website)

rec_file = f"{getcwd()}/input.txt"

def listen():
    try:
        start_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.ID, 'startButton'))
        )
        
        start_button.click()
        print("Listening...")

        output_text = ""

        while True:
            output_element = WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.ID, 'output'))
            )

            current_text = output_element.text.strip()

            if current_text and current_text != output_text:
                output_text = current_text

                with open(rec_file, "w", encoding="utf-8") as file:
                    file.write(output_text.lower())

                print("USER:", output_text)

    except KeyboardInterrupt:
        print("\nStopped by user")
    
    except Exception as e:
        print("Error:", e)

    finally:
        driver.quit()

listen()