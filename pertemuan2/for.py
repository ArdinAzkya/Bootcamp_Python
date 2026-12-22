import random

level = int(input("pilih level 1-3: "))

if level == 1:
    max_angka = 10
elif level == 2:
    max_angka = 50
else:
    max_angka = 100

   
secret_number = random.randint(1, max_angka)

for guess in range (1, 4):
    guess = int(input("tebak: "))

    if guess > secret_number:
        print("Too High!")
    elif guess < secret_number:
        print("Too Low!")
    else :
        print("COrrect")
        

else :
    print(f"Correct Answer: {secret_number}")
