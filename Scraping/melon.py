import requests
from bs4 import BeautifulSoup

header_user = {"user-Agent" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"}
url = "https://www.melon.com/chart/index.htm"
req = requests.get(url, headers=header_user)

# print(req) #예상 : 정상적인 요청을 보냈으니 200이 올것이다. / 406 : 서버가 수용할 수 없다.

html = req.text
soup = BeautifulSoup(html, 'html.parser') #--> html.parser가 뭔지 공부⭐️

# lst50 = soup.select(".lst50")
# lst100 = soup.select(".lst100")
# all_lst = lst100 +lst50 #lst50 : 50개 lst100 : 50개 -> 총 100개
#파이썬의 문법들을 이용해서 해결을 함

all_lst = soup.select(".lst50, .lst100")

# for i in all_lst:
#   rank = i.select_one(".rank").text
#   title = i.select_one(".ellipsis rank01").text
#   singer = i.select_one("ellipsis rank02")
#   album = i.select_one("ellipsis rank03")
# --> enumerate 공부 ⭐️

for rank, i in enumerate(all_lst, 1):
  title = i.select_one('.ellipsis.rank01 a').text 
  #  또는 title = i.select_one('.ellipsis.rank01 > span > a').text
  singer = i.select_one('.ellipsis.rank02 a').text
  album = i.select_one('.ellipsis.rank03 a').text

  print(f'[순위] : {rank}')
  print(f'[제목] : {title}')
  print(f'[가수] : {singer}')
  print(f'[앨범] : {album}')
  print()