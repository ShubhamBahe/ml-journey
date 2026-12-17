# Find the sum of all even numbers from 1 to n

n = 10
total = 0
for i in range (1, n+1):
  if i % 2 == 0 :
    total = total + i     
print(total)


# Problem 2 of 5: count the vowels

text = "machine learning"
count = 0
for ch in text :
  if ch.lower() in "aeiou":
    count += 1

print(count)


# Problem 3 of 5 is still waiting: factorial

n = 5
fact = 1

for i in range (1, n+1):
  fact = fact * i

print(fact)

# Problem 4 of 5: reverse a string without [::-1]

text = "python"
result = ""
for ch in text :
  result = ch + result
print(result)

# Problem 5 of 5: check whether a number is prime

n = 7
is_prime = n > 1
for i in range(2, n):
    if n % i == 0:              # i divides n
        is_prime = False
        break
if is_prime:
    print("prime")
else:
    print("not prime")