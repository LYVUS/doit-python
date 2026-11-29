# if문
money = True
if money:
  print("택시를 타자") # 반드시 들여쓰기
else:
  print("걸어서 가자")

money = 2000
if money >= 3000:
  print("택시를 타자")
else:
  print("걸어서 가자")

money = 2000
card = True
if money >= 3000 or card:
  print("택시를 타자")
else:
  print("걸어서 가자")

# 안에 있는지 판단하는 in
pocket = ["paper", "cellphone", "money"]
if "money" in pocket:
  print("택시를 타자")
else:
  print("걸어서 가자")

# Quiz
if "card" in pocket:
  print("택시를 타자")
else:
  print("걸어서 가자")

# 아무것도 하지 않으려면 pass
if "money" in pocket:
  pass
else:
  print("걸어서 가자")

# elif로 다중 판단
pocket = ["paper", "cellphone"]
card = True
if "money" in pocket:
  print("택시를 타자")
elif card:
  print("택시를 타자")
else:
  print("걸어서 가자")

# 짧은 조건문은 한줄로도 작성
if "money" in pocket: pass
else: print("걸어서 가자")

# 조건부 표현식
score = 70
message = "success" if score >= 60 else "failure" # 참인 경우의 코드가 앞에 나옴에 유의!