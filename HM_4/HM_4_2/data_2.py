from pathlib import Path

# функція читає файл та повертає список словників з інфо про котів
def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                cat_id, name, age = line.split(",")

                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": int(age)
                })

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
    except ValueError:
        print("Помилка у форматі даних файлу")
    except Exception as e:
        print(f"Невідома помилка: {e}")

    return cats


if __name__ == "__main__":
    result = get_cats_info("HM_4/HM_4_2/cat.txt")
    print(result)
