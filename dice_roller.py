import random

print("🎲 Dice Roller\n")

while True:
    choice = input("Roll the dice? (y/n): ").lower()

    if choice == "y":
        dice = random.randint(1, 6)
        print(f"🎯 You rolled: {dice}\n")
    elif choice == "n":
        print("👋 Exiting Dice Roller")
        break
    else:
        print("❌ Invalid choice, please enter y or n\n")
