```
#selenium pakage
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

from selenium.webdriver.common.by import By
#class, id를 CSS_Selecter로 이용해서 컨트롤하기 위한 패키지 -> By문법
from selenium.webdriver.common.keys import Keys
#키보드의 입력 형태를 코드로 작성해서 열려있는 크롬에게 전달하기 위한 패키지

import time

keyword = input("검색을 원하는 브랜드를 입력하세요 : ")

url = "https://kream.co.kr"

#selenium option
option_ = Options()
option_.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=option_)
driver.get(url)
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, ".btn_search.header-search-button.search-button-margin").click()
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, ".input_search.show_placeholder_on_focus").send_keys(keyword)
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, ".input_search.show_placeholder_on_focus").send_keys(Keys.ENTER)
```
