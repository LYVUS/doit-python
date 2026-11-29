# for문
list = ["one", "two", "three"]
for i in list: print(i)

t1 = [(1, 2), (3, 4), (5, 6)]
for (first, last) in t1: print(first + last) # 자동으로 변수에 대입

# 응용
marks = [90, 25, 67, 45, 80]
number = 0
for mark in marks:
  number += 1

  if mark >= 60: print(f"{number}번 학생은 합격입니다.")
  else: print(f"{number}번 학생은 불합격입니다.")

# continue 활용
number = 0
for mark in marks:
  number += 1

  if mark < 60: continue
  print(f"{number}번 학생 축하합니다. 합격입니다.")

# 숫자 리스트를 자동으로 만들어주는 range
a = range(10)
print(a) # 0부터 10 미만

a = range(1, 11) # 1부터 11 미만
print(a)

add = 0
for i in range(1, 11): add += i
print(add)

# range 응용
marks = [90, 25, 67, 45, 80]
for num in range(len(marks)):
  if marks[num] < 60 : continue
  print(f"{num + 1}번 학생 축하합니다. 합격입니다.")

# Quiz
result = 0
for i in range(1, 101): result += i
print(result)

# for와 range 활용
for i in range(2, 10):
  for j in range(1, 10):
    print(i * j, end=" ") # end 옵션을 주면 줄바꿈을 하지 않고 end에 준 값을 삽임해 대체함

  print("")

# 리스트 내포(comprehension)
a = [1, 2, 3, 4]
result = []
for num in a: result.append(num * 3)
print(result)

a = [1, 2, 3, 4]
result = [num * 3 for num in a] # 리스트에 for문을 포함
print(result)

a = [1, 2, 3, 4]
result = [num * 3 for num in a if num % 2 == 0] # if문을 뒤에 붙여 조건을 걸 수 있음
print(result)

result = [x * y for x in range(2, 10) for y in range(1, 10)] # 2개 이상의 중첩 for문도 가능
print(result)