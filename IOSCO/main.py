from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pymongo import MongoClient
import time
from data import Data
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

#mongoDB connection
uri = os.getenv('MONGODB_URI')
client = MongoClient(uri)
db = client["IOSCO_DB"]
collection = db["profiles"]
checkpoint_col = db["checkpoint"]

checkpoint=checkpoint_col.find_one({"_id":"last_point"})
last_page=checkpoint["page"] if checkpoint else 0
last_row=checkpoint["row"] if checkpoint else 0

driver=webdriver.Chrome()
driver.get("https://www.iosco.org/i-scan/")



data_list=[]
total_page=3
#pagination
for i in range(last_page,total_page):
    if i>0:
        next_button=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH,f'//a[text()="{i+1}"]')))
        ActionChains(driver).move_to_element(next_button).click().perform()
        time.sleep(0.5)
    WebDriverWait(driver,10).until(EC.presence_of_element_located((By.CLASS_NAME,'pagination')))
    rows=WebDriverWait(driver,10).until(EC.presence_of_all_elements_located((By.XPATH, '//table/tbody/tr')))
    print(f"Found {len(rows)} rows on page {i+1}")
    start_row=last_row if i==last_page else 0
    for j in range(start_row,len(rows)):
        col=rows[j].find_elements(By.TAG_NAME,'td')
        table_data = {
        "Commercial_Name": col[0].text,
        "Corporate_Name": col[1].text,
        "URL": col[2].text,
        "Regulator": col[3].text,
        "Date": col[4].text
        }
        view_more_button=rows[j].find_element(By.XPATH,'.//button[contains(text(),"View More")]')
        ActionChains(driver).move_to_element(view_more_button).click().perform()
        time.sleep(3)
        content=driver.find_element(By.TAG_NAME,'tbody')
        detail_content=content.find_elements(By.TAG_NAME,'tr')
        labels={}
        for row in detail_content:
           th= row.find_elements(By.TAG_NAME, 'th')
           td = row.find_elements(By.TAG_NAME, 'td')
           key=th[0].text.strip().replace(':','')
           value=td[0].text.strip()
           #print(th[0].text, td[0].text)
           labels[key]=value
        # print(labels)
        data = Data(**{
        **table_data,
        "Warning_ID": labels.get("Warning ID", ""),
        "NCA": labels.get("National Competent Authority (NCA)", ""),
        "DPNCA": labels.get("Date Published At NCA", ""),
        "DPIOSCO": labels.get("Date Published At IOSCO", ""),
        "Last_Updated": labels.get("Last Updated", ""),
        "NCA_URL": labels.get("NCA URL", ""),
        "Other_URL": labels.get("Other URL", ""),
        "Category": labels.get("Category", ""),
        "Additional_Information": labels.get("Additional Information", "")
        })
        driver.back()
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, 'pagination')))
        collection.insert_one(data.model_dump())
        # print(data.model_dump())
        checkpoint_col.update_one(
            {"_id": "last_point"},
            {"$set":{"page":i,"row":j+1}},
            upsert=True
        )
        data_list.append(data.model_dump())
# print(data_list)
time.sleep(2)
driver.quit()