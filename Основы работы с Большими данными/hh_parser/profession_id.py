import requests
import json

TARGET_ROLES = {
    "Бизнес-тренер",
    "Воспитатель, няня",
    "Лаборант",
    "Методист",
    "Научный специалист, исследователь",
    "Психолог",
    "Учитель, преподаватель, педагог"
}

url = "https://api.hh.ru/professional_roles"
resp = requests.get(url)
data = resp.json()

result = {}

for area in data["categories"]:
    for role in area["roles"]:
        if role["name"] in TARGET_ROLES:
            result[role["name"]] = role["id"]

print(json.dumps(result, indent=4, ensure_ascii=False))
