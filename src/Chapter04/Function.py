# 함수
def add(a, b):
  return a + b

a = 3
b = 4
c = add(a, b)
print(c)

# 매개변수 지정해 전달
result = add(a = 3, b = 7)
print(result)

# 이 경우 순서가 바뀌어도 됨
result = add(b = 5, a = 3)
print(result)

# 입력값이 몇 개가 될지 모르는 경우
def add_many(*args):
  result = 0
  for i in args: result += i
  return result

result = add_many(1, 2, 3)
print(result)

result = add_many(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(result)

def add_mul(choice, *args):
  if choice == "add":
    result = 0
    for i in args: result += i
  elif choice == "mul":
    result = 1
    for i in args: result *= i

  return result

result = add_mul("add", 1, 2, 3, 4, 5)
print(result)

result = add_mul("mul", 1, 2, 3, 4, 5)
print(result)

# 키워드 파라미터
def print_kwargs(**kwargs):
  print(kwargs)

print_kwargs(a = 1) # 매개변수가 딕셔너리가 되고, 모든 key = value 형태의 인자가 딕셔너리로 저장됨
print_kwargs(name = "Aokumo Rin", age = 18)

# 함수의 결괏값
def add_and_mul(a, b):
  return a + b, a * b

result = add_and_mul(3, 4)
print(result) # 튜플 형태로 반환받음

result1, result2 = add_and_mul(3, 4)
print(result1) # 각 반환값이 각 변수에 들어감
print(result2)

# 매개변수 초깃값 설정
def say_myself(name, old, man = True): # 초깃값을 준 매개변수는 항상 뒤에 있어야 함
  print(f"나의 이름은 {name}입니다.")
  print(f"나이는 {old}살입니다.")

  if man: print("남자입니다.")
  else: print("여자입니다.")

say_myself("Aokumo Rin", 18, False)

# global
a = 1
def vartest():
  global a # 함수 밖의 변수를 끌어다 쓸 수 있음 (사용 X)
  a += 1

vartest()
print(a)

# lambda
add = lambda a, b: a + b # 일회성 함수 선언 (일회용이거나 복잡하지 않거나 def 사용 불가할 때)
result = add(3, 4)
print(result)