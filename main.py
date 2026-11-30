from pathlib import Path

import pandas as pd

# CSV с измислените оценки за упражнението:
# https://drive.google.com/file/d/1k76KkRz9iKRKrxuvGJ0Hk-kSg-smFhUf/view?usp=drivesdk

CSV_FILE = Path(__file__).with_name("ocenki.csv")
SUBJECTS = ["Математика", "БЕЛ", "Програмиране"]


def main():
    if not CSV_FILE.is_file():
        print("Свали ocenki.csv от връзката в main.py и го сложи до този файл.")
        return

    students = pd.read_csv(CSV_FILE, encoding="utf-8-sig")
    print(f"Заредени ученици: {len(students)}")

    # 1. Добави колона „Среден успех“. Трите оценки са на един ред.
    # 2. Покажи класа, името и средния успех на всеки ученик.
    # 3. Намери най-високия успех. Кои редове имат точно тази стойност?
    # 4. Подай имената от тези редове на create_audio() от audio.py.
    #    Пусни върнатия WAV файл с play_audio().


if __name__ == "__main__":
    main()
