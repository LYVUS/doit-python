# while문
treeHit = 0
while treeHit < 10:
  treeHit += 1
  print(f"나무를 {treeHit}번 찍었습니다.")

  if (treeHit == 10):
    print("나무가 넘어갑니다.")

# 선택지 입력 예제
prompt = """
1. Add
2. Del
3. List
4. Quit

Enter number : """

number = 0
# while number != 4:
#   print(prompt)
#   number = int(input())

# 강제로 빠져나가기
coffee = 10
money = 300
while money:
  print("돈을 받았으니 커피를 줍니다.")
  
  coffee -= 1
  print(f"남은 커피의 양은 {coffee}개입니다.")

  if coffee == 0:
    print("커피가 다 떨어졌습니다. 판매를 중지합니다.")
    break

# 처음으로 돌아갈 때는 continue
# 아는 내용이니 생략