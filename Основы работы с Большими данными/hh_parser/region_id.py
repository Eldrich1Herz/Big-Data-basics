import requests

def get_russia_subjects():
    url = "https://api.hh.ru/areas"
    resp = requests.get(url)
    data = resp.json()

    russia = next(a for a in data if a["name"] == "Россия")

    subjects = {}
    
    for region in russia["areas"]:
        subjects [region["id"]] = region["name"]

    return subjects

regions_dict = get_russia_subjects()

print("Найдено регионов:", len(regions_dict))
for name, rid in regions_dict.items():
    print(name, rid)