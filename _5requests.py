import requests
import time

def check_website_status(urls):
    """
    Перевіряє статус веб-сайтів
    """
    print("🔍 ПЕРЕВІРКА СТАТУСУ САЙТІВ")
    print("-" * 40)
    
    for url in urls:
        try:
            start_time = time.time()
            response = requests.get(url, timeout=5)
            end_time = time.time()
            
            response_time = round((end_time - start_time) * 1000, 2)
            
            if response.status_code == 200:
                print(f"✅ {url} - Доступний ({response_time}мс)")
            else:
                print(f"⚠️  {url} - Код: {response.status_code} ({response_time}мс)")
                
        except requests.exceptions.Timeout:
            print(f"❌ {url} - Таймаут (>5 сек)")
        except requests.exceptions.ConnectionError:
            print(f"❌ {url} - Помилка з'єднання")
        except Exception as e:
            print(f"❌ {url} - Помилка: {e}")

# Список сайтів для перевірки
websites = [
    'https://google.com',
    'https://github.com',
    'https://jsonplaceholder.typicode.com',
    'https://nonexistent-website-12345.com'
]

# Запускаємо перевірку
check_website_status(websites)