import requests
from bs4 import BeautifulSoup

#내가 원하는 키워드를 그때그때 마다 입력받아서 바꾸어 보고싶어요

keyword = input("검색할 단어를 입력해 주세요.",)
url = "https://search.naver.com/search.naver?ssc=tab.blog.all&sm=tab_jum&query=" + keyword
# get 요청 : http 메소드 중에 하나입니다. (post, update, delete) -> 보내는 데이터없이 주소 입력만으로 결과를 가져오도록 시킬때
# 인터넷에서 하는 대부분의 행위가 get 
req = requests.get(url) #네이버 url을 전달해줄테니까 니가 get요청을 서버로 보내줘
html = req.text

#파이썬은 html에 대해 하나도 몰라요!!! / 파이썬이 이해할 수 있는 문법으로 변환
soup = BeautifulSoup(html, "html.parser")

result = soup.select(".view_wrap") #<i class="spblog ico_ad">광고</i>

print(len(result))
for i in result:
    ad = i.select_one(".spblog.ico_ad") 
    
    if not ad:
      title = i.select_one(".title_link").text #우리가 원하는건 그 안에 텍스트!!
      link = i.select_one(".title_link")["href"]
      writer = i.select_one(".name").text 
      dsc = i.select_one(".dsc_link").text 
    
    
      print(f'제목 : {title}')
      print(f'링크 : {link}')
      print(f'작성자 : {writer}')
      print(f'글요약 : {dsc}')
      print()
