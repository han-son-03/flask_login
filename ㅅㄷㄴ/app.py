from flask import Flask, jsonify, render_template

app = Flask(__name__) #__main__
app.url_map.strict_slashes = True


@app.route("/")#사용자로부처 받아온 URL에 해당하는 함수를 해칭해주기 위해서 사용됩니다.
def index():
  return render_template("index.html", name="지수")


@app.route("/users")
def users():
    data = {
        "title" : "사용자 목록",
        "users": [
            {"name" : "지수", "age" : 30, "skills":["Python", "Flask"]},
            {"name" : "민수", "age" : 22, "skills":[]}
        ]
    }
    return render_template("users.html", **data)  

if __name__ == '__main__':
  app.run(debug=True)


#리스트 안에 딕트, 딕트 안에 리스트 딕트 -> 데이터 타입의 활용

# from flask.json.provider import DefaultJSONProvider





#한글깨짐 방지 코드
# class StrJson(DefaultJSONProvider):
#   def dumps(self, obj, **kwargs):
#         kwargs.setdefault("ensure_ascii", False)
#         return super().dumps(obj, **kwargs)


# app.json = StrJson(app)

# #직렬화가 불가한 데이터 타입을 직렬화 시키는 코드
# from datetime import datetime, date, time
# from decimal import Decimal
# from uuid import UUID
# from pathlib import Path

