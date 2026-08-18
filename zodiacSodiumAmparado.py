def zodiacYear(year):
    if year < 1900:
        print("Pick another year!! :( ")
        zodiac = int(input("Put your birth year!! :)  ->  "))
        print("Your zodiac sign is  -> ", zodiacYear(zodiac), "!! :) ")
    else:
        animals = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
        return animals[(year - 1900) % 12]

zodiac = int(input("Put your birth year!! :)  ->  "))
print("Your zodiac sign is  -> ", zodiacYear(zodiac) + "!! :) ")