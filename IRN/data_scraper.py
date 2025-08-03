from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from data import Data
import json
from datetime import datetime

driver=webdriver.Chrome()

def get_age(date_of_birth):
    if not date_of_birth:
        return ''
    
    if len(str(date_of_birth)) == 4: 
        birth_year = int(date_of_birth)
        current_year = datetime.today().year
        age = current_year - birth_year
    elif '/' in str(date_of_birth): 
        birth_date = datetime.strptime(date_of_birth, '%Y/%m/%d')
        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    elif '-' in str(date_of_birth):  
        birth_date = datetime.strptime(date_of_birth, '%Y-%m-%d')
        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    else:         
        birth_year = int(date_of_birth)
        current_year = datetime.today().year
        age = current_year - birth_year
            
    return str(age)

def data_of_item(detail_url):
    driver.get(detail_url)
    time.sleep(2)
    body=driver.find_element(By.TAG_NAME,'body')
    data=json.loads(body.text)

    gender=data.get("sex_id",'')
    if gender=='M':
        gender='Male'
    elif gender=='F':
        gender='Female'

    Charges = ''
    warrants = data.get("arrest_warrants", [])
    if warrants and isinstance(warrants, list):
        Charges = warrants[0].get("charge", "")

    data1=Data(
        First_Name=data.get("forename", '') or "",
        Last_Name=data.get("name", '') or "",  
        Weight=str(data.get("weight", '')) or "",
        Age=get_age(data.get("date_of_birth", '')) or "",
        Gender=gender,
        Height=str(data.get("height", '')) or "",
        Nationality=data.get("place_of_birth", '') or "",
        Charges=Charges
    )

    return data1
