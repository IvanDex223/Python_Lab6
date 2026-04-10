import urllib.parse
import pyperclip

encoded_url = "https://uk.wikipedia.org/wiki/%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"

decoded_url = urllib.parse.unquote(encoded_url)

print(f"Закодоване: {encoded_url}")
print(f"Декодоване: {decoded_url}")

pyperclip.copy(decoded_url)
print("\nРезультат скопійовано в буфер обміну! Можеш вставити його в браузер (Ctrl+V).")