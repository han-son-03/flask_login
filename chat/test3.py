# 어떻게 쓰는거냐 컹컹!! 변수 := 표현식

# my_list = [1, 2, 3, 4, 5]

# if (n := len(my_list))> 3:
#     print(f"리스트 길이 : {n}")


while True:
    name = input("이름을 입력해주세요 (종료 : quit) :")
    if name == 'quit':
        break
    print(f"이름은 {name}입니다. ")


while (name := input("이름을 입력하시요(종료 :quit)")