from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
from bs4 import BeautifulSoup

from selenium.webdriver.common.by import By 
#class, id를 CSS_selecter를 이용해서 컨트롤하기 위한 패키지, By문법
from selenium.webdriver.common.keys import Keys
#카보드의 입력 형태를 코드로 작성해서 열려있는 크롬에게 전달하기 위한 패키지

import pymysql
import mysql.connector


keyword = input("검색을 원하는 브랜드를 입력해주세요 : ")

url = "https://kream.co.kr"

option_ = Options()
option_.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=option_)
driver.get(url)
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, ".btn_search.header-search-button.search-button-margin").click()

driver.find_element(By.CSS_SELECTOR, ".input_search.show_placeholder_on_focus").send_keys(keyword)
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, ".input_search.show_placeholder_on_focus").send_keys(Keys.ENTER)
time.sleep(1)

for i in range(20):
    driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.PAGE_DOWN)
    time.sleep(0.3)

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

items = soup.select(".item_inner")
print(len(items))
product_list = []
for item in items:
    product_name = item.select_one(".translated_name").text
    if '후드' in product_name:
        category = "상의"
        brand = item.select_one(".brand-name").text
        price = item.select_one(".amount").text
        
        product_info = [category, brand, product_name, price]
        product_list.append(product_info)

driver.quit()

connection = mysql.connector.connect(
    host = '127.0.0.1',
    user = 'root',
    passwd = 'ozcoding',
    db ='kream',
    charset = 'utf8mb4'
)

#함수 만들거예요 -> excute_query(connection, query, args=None):

def excute_query(connection, query, args=None):
    with connection.cursor() as cursor :
        cursor.execute(query, args or ())
        if query.strip().upper().startswith('SELECT'):
            return cursor.fetchall()
        else:
            connection.commit()

for i in product_list:
    excute_query(connection, "INSERT INTO KREAM (category, brand, product_name, price) VALUES (%s, %s, %s, %s)", (i[0], i[1], i[2], i[3]))
