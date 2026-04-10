import re

def custom_sort(word):
    first_char = word.strip().lower()[0]
    # Пріоритет українським літерам (кирилиця)
    if 'а' <= first_char <= 'я' or first_char in 'єіїґ':
        return (0, word.lower())
    # Латинські літери
    return (1, word.lower())

content = """Дехтярьов Іван Дмитрович
Dekhtiarov Ivan
Найпопулярнішими продуктами корпорації є операційні системи Microsoft Windows та єдиний офісний пакет Microsoft Office. Microsoft володіє значними компаніями в інших частинах ринку, як от кабельна телевізійна мережа MSNBC, інтернет-портал MSN і мультимедійна енциклопедія Microsoft Encarta."""

with open("text_data.txt", "w", encoding="utf-8") as f:
    f.write(content)

with open("text_data.txt", "r", encoding="utf-8") as f:
    original_text = f.read()

print("--- Оригінальний текст ---")
print(original_text)

words = re.findall(r'\b\w+\b', original_text)
sorted_words = sorted(words, key=custom_sort)

print("\n--- Відсортовані слова ---")
print(sorted_words)