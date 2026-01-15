import time
import sys
from functools import lru_cache

# Настройки для рекурсии
sys.setrecursionlimit(10000)  # Увеличиваем лимит рекурсии


# Логгер для замера времени
class Timer:
    def __init__(self, name=""):
        self.name = name
        self.start_time = None

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, *args):
        elapsed = time.perf_counter() - self.start_time
        print(f"{self.name}: {elapsed:.6f} секунд")
        return False


# Итеративная функция Фибоначчи
def fibonacci_iterative(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# Рекурсивная функция Фибоначчи (наивная версия - МЕДЛЕННАЯ)
def fibonacci_recursive_naive(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive_naive(n - 1) + fibonacci_recursive_naive(n - 2)


# Рекурсивная функция Фибоначчи с мемоизацией (быстрая)
@lru_cache(maxsize=None)
def fibonacci_recursive_memo(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive_memo(n - 1) + fibonacci_recursive_memo(n - 2)


# Рекурсивная функция Фибоначчи с хвостовой рекурсией
def fibonacci_tail_recursive(n, a=0, b=1):
    if n == 0:
        return a
    elif n == 1:
        return b
    else:
        return fibonacci_tail_recursive(n - 1, b, a + b)


# Тестируем все функции
def test_fibonacci():
    n = 50

    print("=== Число Фибоначчи для n =", n, "===")

    # Итеративная версия
    with Timer("Итеративная версия"):
        result_iter = fibonacci_iterative(n)
    print(f"Результат: {result_iter}")
    print()

    # Рекурсивная версия с мемоизацией
    with Timer("Рекурсивная с мемоизацией"):
        result_rec_memo = fibonacci_recursive_memo(n)
    print(f"Результат: {result_rec_memo}")
    print()

    # Хвостовая рекурсия (Python не оптимизирует хвостовую рекурсию, но все равно быстрее наивной)
    with Timer("Хвостовая рекурсия"):
        result_tail = fibonacci_tail_recursive(n)
    print(f"Результат: {result_tail}")
    print()

    # Проверяем, что все результаты одинаковые
    print("=== Проверка корректности ===")
    print(f"Итеративная == Рекурсивная с мемоизацией: {result_iter == result_rec_memo}")
    print(f"Итеративная == Хвостовая рекурсия: {result_iter == result_tail}")
    print()

    # Наивная рекурсия - ОЧЕНЬ МЕДЛЕННО для n=50, поэтому тестируем для маленького n
    print("=== Наивная рекурсия (для сравнения, n=35) ===")
    n_small = 35
    with Timer(f"Наивная рекурсия (n={n_small})"):
        result_naive = fibonacci_recursive_naive(n_small)
    print(f"Результат для n={n_small}: {result_naive}")

    # Проверяем корректность
    result_iter_small = fibonacci_iterative(n_small)
    print(f"Корректность: {result_naive == result_iter_small}")
    print()


# 2. Рекурсивная функция для подсчета суммы всех чисел во вложенных списках

def sum_nested_list(lst):
    #Рекурсивно вычисляет сумму всех чисел во вложенном списке
    total = 0

    for item in lst:
        if isinstance(item, (int, float)):  # Если элемент - число
            total += item
        elif isinstance(item, list):  # Если элемент - список
            total += sum_nested_list(item)
        else:
            # Можно добавить обработку других типов или игнорировать их
            # В данном случае просто пропускаем
            pass

    return total


# Альтернативная версия с использованием генераторов
def sum_nested_list_gen(lst):

    def flatten(lst):
        for item in lst:
            if isinstance(item, list):
                yield from flatten(item)
            elif isinstance(item, (int, float)):
                yield item

    return sum(flatten(lst))


# Еще одна альтернативная версия (более компактная)
def sum_nested_list_compact(lst):
    return sum(
        (sum_nested_list_compact(item) if isinstance(item, list) else item)
        for item in lst
        if isinstance(item, (int, float, list))
    )


# Тестируем функцию суммы
def test_sum_nested():
    test_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]

    print("=== Тестирование суммы вложенного списка ===")
    print("Тестовый список:", test_list)
    print()

    # Базовая версия
    start = time.perf_counter()
    result1 = sum_nested_list(test_list)
    elapsed1 = time.perf_counter() - start
    print(f"Базовая рекурсивная версия: {result1}")
    print(f"Время выполнения: {elapsed1:.6f} секунд")
    print()

    # Версия с генератором
    start = time.perf_counter()
    result2 = sum_nested_list_gen(test_list)
    elapsed2 = time.perf_counter() - start
    print(f"Версия с генератором: {result2}")
    print(f"Время выполнения: {elapsed2:.6f} секунд")
    print()

    # Компактная версия
    start = time.perf_counter()
    result3 = sum_nested_list_compact(test_list)
    elapsed3 = time.perf_counter() - start
    print(f"Компактная версия: {result3}")
    print(f"Время выполнения: {elapsed3:.6f} секунд")
    print()

    # Проверяем корректность
    print("=== Проверка корректности ===")
    print(f"Все результаты равны: {result1 == result2 == result3}")
    print()

    # Дополнительные тесты
    print("=== Дополнительные тесты ===")

    # Пустой список
    empty_list = []
    print(f"Пустой список: {sum_nested_list(empty_list)} (ожидается: 0)")

    # Список без вложенности
    simple_list = [1, 2, 3, 4, 5]
    print(f"Простой список: {sum_nested_list(simple_list)} (ожидается: 15)")

    # Глубоко вложенный список
    deep_list = [1, [2, [3, [4, [5]]]]]
    print(f"Глубоко вложенный список: {sum_nested_list(deep_list)} (ожидается: 15)")

    # Список с разными типами (игнорируем не-числа)
    mixed_list = [1, [2, "hello"], [3, [4, None]], 5.5]
    print(f"Смешанный список: {sum_nested_list(mixed_list)} (ожидается: 15.5)")

    # Большой список для тестирования производительности
    big_list = list(range(1000))
    start = time.perf_counter()
    big_sum = sum_nested_list(big_list)
    elapsed = time.perf_counter() - start
    print(f"\nБольшой список (1000 элементов): сумма = {big_sum}")
    print(f"Время выполнения: {elapsed:.6f} секунд")


# Основная функция
def main():
    print("=" * 50)
    test_fibonacci()
    print("=" * 50)
    test_sum_nested()
    print("=" * 50)


if __name__ == "__main__":
    main()