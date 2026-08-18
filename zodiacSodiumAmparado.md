Requirements:
Gives a zodiac sign based off the year, but the year cannot be below 1900.

def zodiacYear(year):
    if year < 1900:
        print("Pick another year!! :( ")
        zodiac = int(input("Put your birth year!! :)  ->  "))
        return zodiacYear(zodiac)
    else:
        animals = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake",
                   "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
                   return animals[(year - 1900) % 12]

zodiac = int(input("Put your birth year!! :)  ->  "))
print("Your zodiac sign is ->", zodiacYear(zodiac) + "!! :)"

<img width="335" height="43" alt="image" src="https://github.com/user-attachments/assets/f950c297-d5fe-4ab3-a2b7-cb5deea95ed4" />


