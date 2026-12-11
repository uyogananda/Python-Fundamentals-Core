import random
secret = random.randint(1,100)
for attempt in range(1,17):
    guess=int(input(f"Guess the number {attempt} :"))
    if guess <secret :
        print("Guess value is too low ")
    elif guess>secret:
        print("Guess value is too High")
    else:
        print(f"You exactly Guessed {attempt}")

    break
else:
    print(f"Your guess value out of range {secret}")
