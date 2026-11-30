"""Помощни функции за българска реч с Google Text-to-Speech (gTTS)."""

import os
from pathlib import Path
import subprocess
import sys

from gtts import gTTS


def create_audio(names):
    """Приема списък с имена, създава imenata.mp3 и връща пътя до него."""
    if not names:
        raise ValueError("Подай поне едно име.")

    output = Path(__file__).with_name("imenata.mp3")
    text = "Най-висок среден успех имат следните ученици. " + ". ".join(names) + "."
    try:
        gTTS(text=text, lang="bg").save(str(output))
    except Exception as error:
        raise RuntimeError(
            "Не успях да създам звука с Google. Провери интернет връзката."
        ) from error
    return output


def play_audio(path):
    """Пуска създадения MP3 файл с програмата по подразбиране."""
    if sys.platform == "win32":
        os.startfile(str(path))
    elif sys.platform == "darwin":
        subprocess.run(["afplay", str(path)], check=True)
    else:
        subprocess.run(["xdg-open", str(path)], check=True)
