import random

def start_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("🎯 Number Guessing Game mein Aapka Swagat Hai!")
    print("Maine 1 se 100 ke beech ek number socha hai. Guess karein!\n")

    while True:
        try:
            user_guess = int(input("Aapka guess enter karein: "))
            attempts += 1

            if user_guess < secret_number:
                print("📈 Thoda BADA number try karein!\n")
            elif user_guess > secret_number:
                print("📉 Thoda CHHOTA number try karein!\n")
            else:
                print(f"🎉 Sahi Jawab! Aapne {attempts} baar mein sahi number guess kar liya!")
                break
        except ValueError:
            print("❌ Please ek valid number enter karein!\n")

start_game()
