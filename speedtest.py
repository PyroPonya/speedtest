# speedtest.py

import sys
import time
import urllib.request
import urllib.error

# URL по умолчанию (можно заменить на любой другой)
DEFAULT_URL = "http://speedtest.tele2.net/100MB.zip"
REQUESTS_COUNT = 10
TIMEOUT = 30  # таймаут на каждый запрос (сек)


def measure_speed(url, count=REQUESTS_COUNT, timeout=TIMEOUT):
    """
    Выполняет count запросов к url, измеряет скорость загрузки.
    Печатает результаты в консоль.
    """
    total_time = 0.0
    total_bytes = 0
    times = []

    print(f"Выполняем {count} запросов к {url}...")
    print("Ожидание ответа... (это может занять время)\n")

    for i in range(count):
        try:
            start = time.time()
            with urllib.request.urlopen(url, timeout=timeout) as response:
                # Читаем все данные, чтобы учесть полный объём
                data = response.read()
                elapsed = time.time() - start
                size = len(data)
                total_time += elapsed
                total_bytes += size
                times.append(elapsed)
                print(
                    f"Запрос {i+1:2d}: {elapsed:6.3f} с, {size/1024:8.1f} КБ")
        except urllib.error.HTTPError as e:
            print(f"Ошибка HTTP при запросе {i+1}: {e.code} {e.reason}")
            return
        except urllib.error.URLError as e:
            print(f"Ошибка сети при запросе {i+1}: {e.reason}")
            return
        except Exception as e:
            print(f"Неизвестная ошибка при запросе {i+1}: {e}")
            return

    # Вычисляем среднее и скорость
    avg_time = total_time / count
    speed_mbps = (total_bytes / total_time) / (1024 * 1024)  # МБ/с

    print("\n--- Результаты ---")
    print(f"Среднее время запроса:       {avg_time:.3f} с")
    print(f"Минимальное время:           {min(times):.3f} с")
    print(f"Максимальное время:          {max(times):.3f} с")
    print(f"Всего получено данных:       {total_bytes / (1024*1024):.2f} МБ")
    print(f"Средняя скорость загрузки:   {speed_mbps:.2f} МБ/с")


if __name__ == "__main__":
    # Если передан аргумент, используем его как URL, иначе берём DEFAULT_URL
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    measure_speed(url)
    # ========== пауза для блокировки автоматического закрытия окна ==========
    input("Нажмите Enter для выхода...")
