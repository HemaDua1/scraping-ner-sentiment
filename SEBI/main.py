from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from pymongo import MongoClient
from data_scraper import get_data
from text_processing import get_extract_data,get_clean_text
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def go_to_page(driver,last_page):
    for i in range(1,last_page+1):
        if i>1:
            next_button=WebDriverWait(driver,20).until(EC.element_to_be_clickable((By.XPATH,f'//a[text()="{i}"]')))
            next_button.click()
            time.sleep(0.5)

def main():
    #mongodb connection
    uri = os.getenv('MONGODB_URI')
    if not uri:
        raise ValueError("MONGODB_URI not found in environment variables")
    
    client = MongoClient(uri)
    db = client["SEBI_DB"]
    collection = db["profiles"]
    checkpoint_col = db["checkpoint"]

    checkpoint=checkpoint_col.find_one({"_id":"last_point"})
    last_page=checkpoint["page"] if checkpoint else 425

    driver=webdriver.Chrome()
    driver.get("https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=2&ssid=9&smid=6")

    WebDriverWait(driver,20).until(EC.presence_of_element_located((By.CLASS_NAME,"pagination")))
    go_to_page(driver,last_page)
    urls=[]
    for i in range(last_page,436):
        rows = driver.find_elements(By.XPATH, '//table/tbody/tr')
        for idx,row in enumerate(rows):
            link=row.find_element(By.TAG_NAME,'a')
            href=link.get_attribute('href')
            urls.append(href)
            checkpoint_col.update_one(
                {"_id": "last_point"},
                {"$set": {"page": i, "row": idx + 1}},
                upsert=True
                )
        if i + 1 <= 435:
            next_button=WebDriverWait(driver,20).until(EC.element_to_be_clickable((By.XPATH,f'//a[text()="{i+1}"]')))
            next_button.click()
            time.sleep(0.5)
    driver.quit()
    print(len(urls))
    texts=[]
    
    # Create texts directory if it doesn't exist
    os.makedirs('texts', exist_ok=True)
    
    # i=0
    for url in urls:
        data = get_data(url)
        texts.append(data)
        # print(f'{i+1}')
        # i+=1
        time.sleep(1)

    print(len(texts))
    for text,url in zip(texts, urls):
        text = get_clean_text(text)
        data = get_extract_data(text,url)
        collection.insert_one(data)
    

if __name__ == "__main__":
    main()