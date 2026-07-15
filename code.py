import string

password = input("ENTER THE PASSWORD THAT YOU WANT TO CHECK: ")


upper_case = any(c in string.ascii_uppercase for c in password)
lower_case = any(c in string.ascii_lowercase for c in password)
digits = any(c in string.digits for c in password)
special = any(c in string.punctuation for c in password)

characters = [upper_case, lower_case, digits, special]

score = 0
length = len(password)

with open("10k-most-common.txt", "r") as f:
    common = f.read().splitlines()

if password in common:
    print("THE PASSWORD IS FOUND IN THE MOST COMMON PASSWORD LIST. TRY AGAIN!")
    exit()

if length >= 8:
    score += 1
if length >= 12:
    score += 1
if length >= 18:
    score += 1
if length >= 20:
    score += 1

print(f"Password length is {length}, adding {score} points.")

if sum(characters) > 1:
    score += 1
if sum(characters) > 2:
    score += 1
if sum(characters) > 3:
    score += 1

print(f"PASSWORD HAS {sum(characters)} DIFFERENT CHARACTER TYPES, ADDING {max(0, sum(characters)-1)} POINTS")

if score < 4:
    print(f"THE PASSWORD IS PRETTY WEAK. SCORE: {score}")
elif score == 4:
    print(f"THE PASSWORD IS OK. SCORE: {score}")
else:
    print(f"THE PASSWORD IS STRONG. SCORE: {score}")