from pathlib import Path

def total_salary(path='data.txt'):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            total = 0
            count = 0

            for line in f:
                line = line.strip()

                if not line:
                    continue

                try:
                    name, salary = line.split(',')
                    salary = int(salary)
                except ValueError:
                    print("Помилка у структурі даних: рядок не можна розділити або зарплата не число.")
                    return None

                total += salary
                count += 1

        if count == 0:
            print("Файл порожній.")
            return (0, 0)

        average = int(total / count)

        print(f"Загальна сума зарплат: {total}")
        print(f"Середня зарплата: {average}")

        # Повернення кортежу
        return (total, average)

    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")
        return None
    except Exception as e:
        print(f"Помилка: {e}")
        return None


if __name__ == "__main__":
    total_salary("data.txt")