#selenium pakage
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

from selenium.webdriver.common.by import By
#class, id를 CSS_Selecter로 이용해서 컨트롤하기 위한 패키지 -> By문법
from selenium.webdriver.common.keys import Keys
#키보드의 입력 형태를 코드로 작성해서 열려있는 크롬에게 전달하기 위한 패키지

import time
import mysql.connector

keyword = input("검색을 원하는 브랜드를 입력하세요 : ")

url = "https://kream.co.kr"

#selenium option
option_ = Options()
option_.add_experimental_option("detach", True)

driver = webdriver.Chrome(options = option_)
driver.get(url)
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, ".btn_search.header-search-button.search-button-margin").click()
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, ".input_search.show_placeholder_on_focus").send_keys(keyword)
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, ".input_search.show_placeholder_on_focus").send_keys(Keys.ENTER)

for i in range(20):
  driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
  time.sleep(0.5)

html = driver.page_source
soup = BeautifulSoup(html, "html.parser")

items = soup.select(".item_inner")

product_list = [] # 앞으로 많이 사용되는 형태


for item in items:
  product_name = item.select_one(".translated_name").text
  #제품명에 '후드' 단어가 들어간 제품만을 보여주고 싶어요!!
  if '후드' in product_name :
    category = '상의'
    brand = item.select_one(".brand-name").text 
    price = item.select_one(".amount").text 
    product_info = [category, brand, product_name, price]
    product_list.append(product_info)


print(product_list)
driver.quit()

connection = mysql.connector.connect(
  host = '127.0.0.1',
  user = 'root',
  passwd = '0000',
  db = 'KREAM',
  charset = 'utf8mb4'
)

def execute_query(connection, query, args = None):
  with connection.cursor() as cursor : #긴 코드 싫어
    cursor.execute(query, args or ())
    if query.strip().upper().startswith('SELECT'): #select * from KREAM 지양
      return cursor.fetchall()# fetchall() 데이터베이스에 있는 정보 다 가져와줘 란 기능
    else:
      connection.commit() # 데이터베이스 자료가 삽입, 삭제, 변경이 일어나면 그 내용이 디비에 반영이되어야 하기 때문에 그냥 오지 말고 디비에 commiT


for i in product_list:
  execute_query(connection, 'INSERT INTO KREAM (category, brand, product_name, price) VALUES(%s, %s, %s, %s)', ( i[0], i[1], i[2], i[3]))

