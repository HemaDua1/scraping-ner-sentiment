# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
# from data_scraper import data_of_item
# from pymongo import MongoClient
# from country_names import country_names


# def main():
#     #mongoDB connection
#     uri="mongodb+srv://hemadua:Shivaay@cluster0.vfsimi0.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
#     client = MongoClient(uri)
#     db = client["IRN_DB"]
#     collection = db["profiles"]
#     checkpoint_col = db["checkpoint"]

#     checkpoint=checkpoint_col.find_one({"_id":"last_point"})
#     last_page=checkpoint["page"] if checkpoint else 0

    
#     WebDriverWait(driver,10).until(EC.presence_of_element_located((By.ID,'paginationPanel')))
#     WebDriverWait(driver,10).until(EC.presence_of_element_located((By.CLASS_NAME,'redNoticesList__item')))
#     Items=driver.find_elements(By.CLASS_NAME, 'redNoticesList__item')

#     details={}
#     for i in range(1,9):
#         details_url=[]
#         if i>1:
#             next_button=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH,f'//a[text()="{i}"]')))
#             next_button.click()
#             time.sleep(0.5)
#         Items=driver.find_elements(By.CLASS_NAME, 'redNoticesList__item')
#         for item in Items:
#             name_element = item.find_element(By.CLASS_NAME, 'redNoticeItem__labelLink')
#             detail_url = name_element.get_attribute('data-singleurl')
#             data = data_of_item(detail_url)
#             collection.insert_one(data.model_dump())
#         checkpoint_col.update_one(
#         {"_id": "last_point"},
#         {"$set":{"page":i}},
#                 upsert=True
#         )
#     driver.quit()

# if __name__ == "__main__":
#     main()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from pymongo import MongoClient
from data_scraper import data_of_item
from country_names import country_names
from dotenv import load_dotenv

load_dotenv()
def main():
    # MongoDB connection
    uri = load_dotenv('MONGODB_URI')
    client = MongoClient(uri)
    db = client["IRN_DB"]
    collection = db["profiles"]
    checkpoint_col = db["checkpoint"]

    driver = webdriver.Chrome()
    driver.get("https://www.interpol.int/en/How-we-work/Notices/Red-Notices/View-Red-Notices")

    for country in country_names:
        print(f"Processing: {country}")
        input_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nationality"))
        )

        # type country name
        input_box.clear()
        input_box.send_keys(country)
        time.sleep(1)
        input_box.send_keys(Keys.ENTER)
        time.sleep(2)

        #search country
        search_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, "submit"))
        )
        search_button.click()
        time.sleep(3)


        #if no results found
        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.CLASS_NAME, "redNoticesList__item"))
            )
        except:
            print(f"No results for {country}, skipping.")
            continue


        page = 1
        while True:
            print(f"Page {page}")
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "redNoticesList__item"))
            )
            items = driver.find_elements(By.CLASS_NAME, "redNoticesList__item")
            for item in items:
                name_element = item.find_element(By.CLASS_NAME, 'redNoticeItem__labelLink')
                detail_url = name_element.get_attribute('data-singleurl')
                data = data_of_item(detail_url)
                collection.insert_one(data.model_dump())

            checkpoint_col.update_one(
                {"_id": f"{country}_page"},
                {"$set": {"page": page}},
                upsert=True
            )
            page += 1
            try:
                next_button = WebDriverWait(driver, 3).until(
                  EC.element_to_be_clickable((By.XPATH, f'//a[text()="{page}"]'))
                )
                driver.execute_script("arguments[0].click();", next_button)
                time.sleep(1.5)
            except:
                print(f"No more pages for {country}")
                break

    driver.quit()

if __name__ == "__main__":
    main()