import sys
from collections import Counter

ENCODING = "utf-8"


def parse_log_line(line: str) -> dict:
    date_str, time, level, message = line.strip().split(maxsplit=3)
    return {"date": date_str, "time": time, "level": level, "message": message}


def load_logs(file_path: str) -> list:
    with open(file_path, encoding=ENCODING) as file:
        return [parse_log_line(row) for row in file if row.strip()]


def filter_logs_by_level(logs: list, level: str) -> list:
    return [log for log in logs if log["level"] == level.upper()]


def count_logs_by_level(logs: list) -> dict:
    return dict(Counter(log["level"] for log in logs).most_common())


def display_log_counts(counts: dict) -> None:
    print(f"{'Рівень логування':<20} | {'Кількість':^10}")
    print("-" * 20, "|", "-" * 10)
    for level, count in counts.items():
        print(f"{level:<20} | {count:^10}")


def main() -> None:
    if len(sys.argv) < 2:
        print(
            f"Використання: python {sys.argv[0]} <шлях до лог-файлу> [рівень]",
            file=sys.stderr,
        )
        sys.exit(1)

    file_path = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) >= 3 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"Помилка: файл не знайдено: {file_path}", file=sys.stderr)
        sys.exit(1)
    except OSError as e:
        print(f"Помилка: не вдалося прочитати файл: {e}", file=sys.stderr)
        sys.exit(1)
    except UnicodeDecodeError:
        print(
            f"Помилка: не вдалося декодувати файл (очікується {ENCODING})",
            file=sys.stderr,
        )
        sys.exit(1)
    except ValueError:
        print("Помилка: неправильний формат рядка у лог-файлі", file=sys.stderr)
        sys.exit(1)

    count_logs = count_logs_by_level(logs)

    display_log_counts(count_logs)

    if level:
        filtered_logs = filter_logs_by_level(logs, level)
        formatted_level = level.upper()

        print()
        print(f"Деталі логів для рівня '{formatted_level}':")
        if not filtered_logs:
            print(f"Записів з рівнем '{formatted_level}' не знайдено.")
            return

        for filtered_log in filtered_logs:
            print(" ".join(filtered_log.values()))


if __name__ == "__main__":
    main()
