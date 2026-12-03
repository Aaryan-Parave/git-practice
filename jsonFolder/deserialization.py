import json

json_var = """{
    "Country": {
        "name": "India",
        "Language_spoken": [
            {
                "names": ["Hindi", "English", "Bangali", "Marathi"]
            }
        ]
    }
}"""

var = json.loads(json_var)
print(var)