"""챕터 02 - input의 반환값
"""

값 = input("나이 : ")  # 입력한 내용은 항상 문자열(str)

print("입력값 :", 값)
print("입력값 :", repr(값))  # repr() - 문자열이면 따옴표까지 출력
print("자료형 :", type(값).__name__)
print("길이 :", len(값))
print()
print("문자열로 더한 결과 :", 값 + "1")
print("정수로 더한 결과 :", int(값) + 1)