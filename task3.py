import json

students = {
    "Дехтярьов": ["Іван", "Дмитрович", 2006],
    "Іванов": ["Петро", "Олегович", 2005],
    "Петренко": ["Микола", "Сергійович", 2006],
    "Сидоренко": ["Ольга", "Василівна", 2005],
    "Мельник": ["Анна", "Михайлівна", 2006],
    "Бондаренко": ["Олександр", "Вікторович", 2004],
    "Коваленко": ["Дмитро", "Андрійович", 2005],
    "Ткаченко": ["Марія", "Ігорівна", 2006],
    "Кравченко": ["Віталій", "Миколайович", 2005],
    "Олійник": ["Світлана", "Юріївна", 2006]
}

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=4)

print("Дані записано у data.json")

with open("data.json", "r", encoding="utf-8") as f:
    data_from_file = json.load(f)

print("\n--- Читання з JSON ---")
for surname, info in data_from_file.items():
    print(f"{surname}: {info[0]} {info[1]}, {info[2]} р.н.")