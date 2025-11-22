import nltk

# Спершу завантажте ресурси
# nltk.download('popular')  # розкоментуйте цей рядок і запустіть один раз

from nltk.tokenize import word_tokenize

# Простий приклад без POS tagging
text = "Natural language processing helps computers understand human language."

print("Простий аналіз тексту:")
print("Текст:", text)

# Токенізація
words = word_tokenize(text.lower())
print("Слова:", words)

# Фільтрація
clean_words = [word for word in words if word.isalpha()]
print("Чисті слова:", clean_words)

print("Кількість слів:", len(clean_words))
print("Унікальні слова:", set(clean_words))