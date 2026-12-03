import json
# food_ratings = {"organic Dog food": 2, "Human Food": 10}
# json.dumps(food_ratings)
# print(food_ratings)

person = {
    "name": "Manmohan",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 8,
    "address": {
        "work": None,
        "home": ["India", "Delhi"]
    },
    "friends": [
        {
            "name": "Samba",
            "hobbies": ["eating", "sleeping", "reading"]
        },
        {
            "name": "Alok",
            "hobbies": ["running", "swimming"]
        }
    ]
}

with open("Hello_person.json", mode = "w", encoding = "utf-8") as write_file:
    json.dump(person, write_file)