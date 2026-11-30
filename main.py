from pathlib import Path

import pandas as pd

from audio import create_audio, play_audio

# CSV с измислените оценки за упражнението:
# https://drive.google.com/file/d/1k76KkRz9iKRKrxuvGJ0Hk-kSg-smFhUf/view?usp=drivesdk

CSV_FILE = Path(__file__).with_name("ocenki.csv")
SUBJECTS = ["Математика", "БЕЛ", "Програмиране"]


def format_grade(value):
    """Връща успеха с два знака след десетичната запетая, например 4,67."""
    return f"{value:.2f}".replace(".", ",")


def main():
    if not CSV_FILE.is_file():
        print("Свали ocenki.csv от връзката в main.py и го сложи до този файл.")
        return

    students = pd.read_csv(CSV_FILE, encoding="utf-8-sig")
    print(f"Заредени ученици: {len(students)}")

    # 1. Среден успех за всеки ученик – средно аритметично на трите оценки.
    students["Среден успех"] = students[SUBJECTS].mean(axis=1)

    # 2. Клас, име и среден успех на всеки ученик.
    print()
    for _, row in students.iterrows():
        print(f"{row['Клас']}  {row['Име']:<35} {format_grade(row['Среден успех'])}")

    # 3. Най-високият успех за двете паралелки (сравняваме незакръглените стойности).
    best = students["Среден успех"].max()
    top = students[students["Среден успех"] == best]

    print()
    print(f"Най-висок среден успех: {format_grade(best)}")
    print("Ученици с този успех:")
    for _, row in top.iterrows():
        print(f"  {row['Клас']}  {row['Име']}")

    # 4. Прочитаме имената на глас.
    names = top["Име"].tolist()
    try:
        wav_file = create_audio(names)
    except RuntimeError as error:
        print()
        print(error)
        return
    play_audio(wav_file)


if __name__ == "__main__":
    main()
