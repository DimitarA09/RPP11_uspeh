import pandas as pd
from audio import create_audio, play_audio


def main() -> None:
    df = pd.read_csv("ocenki.csv")
    print(f"Заредени ученици: {len(df)}")

    col_klas = "Клас"
    col_ime = "Име"
    grade_cols = ["Математика", "БЕЛ", "Програмиране"]

    df["sreden_uspeh"] = df[grade_cols].mean(axis=1)

    print("\n--- Среден успех на всеки ученик ---")
    for _, row in df.iterrows():
        print(f"{row[col_klas]} | {row[col_ime]} | {row['sreden_uspeh']:.2f}")

    max_uspeh = df["sreden_uspeh"].max()
    top_students = df[df["sreden_uspeh"].round(9) == round(max_uspeh, 9)]

    print(f"\nНай-висок среден успех: {max_uspeh:.2f}")
    print("Ученици с най-висок успех:")
    for _, row in top_students.iterrows():
        print(f"- {row[col_klas]} | {row[col_ime]} ({row['sreden_uspeh']:.2f})")

    imena = top_students[col_ime].tolist()
    audio_path = create_audio(imena)
    play_audio(audio_path)


if __name__ == "__main__":
    main()
    
