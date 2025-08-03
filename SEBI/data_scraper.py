from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def get_data(url):
    driver = webdriver.Chrome()
    driver.get(url)
    time.sleep(3)

    iframe1=WebDriverWait(driver, 60).until(EC.presence_of_element_located((By.TAG_NAME,'iframe')))
    driver.switch_to.frame(iframe1)
    time.sleep(3)

    WebDriverWait(driver, 60).until(lambda d: len(d.find_elements(By.CSS_SELECTOR, "div.page")) >= 2)
    page_divs = driver.find_elements(By.CSS_SELECTOR, "div.page")
    number_of_pages=len(page_divs)
    target_page=[0,number_of_pages-1]

    all_text=""
    for i in target_page:
        page_div = page_divs[i]
        driver.execute_script("arguments[0].scrollIntoView(true);", page_div)
        WebDriverWait(driver, 60).until(
            lambda d: page_div.find_element(By.CLASS_NAME, "textLayer").text.strip() != "")
        text = page_div.find_element(By.CLASS_NAME, "textLayer").text
        all_text += text + "\n"

    driver.quit()
    # print(all_text)
    return all_text
