import json
import os
import random
import time
from datetime import datetime

NAME = "Shadow Fiend"
STYLE = "суворий"
DELAY = 0.02
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USER_FILE = os.path.join(BASE_DIR, "users.json")
NOTES_FILE = os.path.join(BASE_DIR, "notes.txt")

TOPICS = {
    "add_note": ["запиши", "запам'ятай"],
    "favorite": ["моя улюблена тема"],
    "color": ["мій улюблений колір"],
    "count_notes": ["скільки нотаток"],
    "delete_note": ["видали нотатку"],
    "exit": ["вихід", "стоп", "бувай", "биби"],  # лише точний збіг усього рядка
    "help": ["допомога", "help", "що вмієш"],
    "read_notes": ["прочитай мої нотатки", "мої нотатки"],
    "clear_notes": ["очисти нотатки"],
    "my_name": ["як мене звати", "моє ім'я"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "status": ["як справи"],
    "motivation": ["мотив"],
    "time": ["котра година", "скільки часу"],
    "joke": ["жарт", "анекдот", "пожартуй"],
}

GREETINGS = {
    "бадьорий": ["Привіт, {name}! Починаємо?", "Вітаю, {name}!"],
    "спокійний": ["Привіт, {name}. Я слухаю.", "Добрий день, {name}."],
    "веселий": ["Хей-хей, {name}!", "Привіт, {name}! Анекдот?"],
}

MOTIVATION = [
    "Кожен починав з турбо, головне — не сидіти на ньому довго!",
    "ЛП — це шлях до чогось нового, наприклад акаунту!",
    "Маленький крок щодня — і за місяць ти титан.",
]

JOKES = [
    "Баг — це не помилка, а шанс.",
    "Чому люди люблять темну сторону? Світло притягує Фантомку!",
]

STATUS = ["Зношу трон, а ти як?", "Тьма не питає дозволу. А ти як?"]

user = {}


def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()


# ---------- пам'ять: профіль користувача ----------
def load_user():
    if not os.path.exists(USER_FILE):
        return None
    try:
        with open(USER_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        return None
    if isinstance(data, dict) and data.get("name"):
        return data
    return None


def save_user():
    with open(USER_FILE, "w", encoding="utf-8") as f:
        json.dump(user, f, ensure_ascii=False, indent=2)


def first_meeting():
    say("Привіт! Як тебе звати?")
    name = input("Ти: ").strip() or "Вась"
    user.update({
        "name": name,
        "favorite": None,
        "color": None,
        "mood": random.choice(list(GREETINGS)),
        "visits": 1,
    })
    save_user()
    say(f"Приємно познайомитись, {name}! Я запам'ятаю.")


# ---------- дії ----------
def do_add_note(user_text):
    text = normalize(user_text)
    note = ""
    for word in TOPICS["add_note"]:
        pos = text.find(word)
        if pos != -1:
            note = user_text.strip()[pos + len(word):].strip(" :—-")
            break
    if not note:
        return "Що записати? Напиши: запиши купити хліб"
    stamp = datetime.now().strftime("%d.%m %H:%M")
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"{stamp} - {note}\n")
    return "Нотатку збережено."


def do_read_notes(user_text):
    if not os.path.exists(NOTES_FILE):
        return "Нотаток немає."
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        lines = f.read().strip().splitlines()
    if not lines:
        return "Нотаток немає."
    numbered = [f"{i}. {ln}" for i, ln in enumerate(lines, 1)]
    return "Твої нотатки:\n" + "\n".join(numbered)


def read_note_lines():
    """Повертає список непорожніх рядків notes.txt або None, якщо файлу немає."""
    if not os.path.exists(NOTES_FILE):
        return None
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        return [ln for ln in f.read().splitlines() if ln.strip()]


def do_count_notes(user_text):
    lines = read_note_lines()
    if lines is None:
        return "Файлу з нотатками ще немає. Нотаток: 0."
    if not lines:
        return "Файл порожній. Нотаток: 0."
    return f"Нотаток: {len(lines)}."


def do_delete_note(user_text):
    lines = read_note_lines()
    if lines is None:
        return "Файлу з нотатками ще немає, видаляти нічого."
    if not lines:
        return "Файл порожній, видаляти нічого."

    text = normalize(user_text)
    pos = text.find("видали нотатку")
    arg = text[pos + len("видали нотатку"):].strip(" №#:.")
    if not arg:
        return "Вкажи номер: видали нотатку 2"
    try:
        n = int(arg)
    except ValueError:
        return f"«{arg}» — не номер. Напиши: видали нотатку 2"
    if n < 1 or n > len(lines):
        return f"Нотатки №{n} немає. Доступні номери: від 1 до {len(lines)}."

    removed = lines.pop(n - 1)
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        for ln in lines:
            f.write(ln + "\n")
    return f"Видалив нотатку №{n}: {removed}"


def do_clear_notes(user_text):
    if os.path.exists(NOTES_FILE):
        os.remove(NOTES_FILE)
        return "Нотатки видалив."
    return "Нотаток і так немає."


def do_greeting(user_text):
    phrase = random.choice(GREETINGS[user.get("mood", "спокійний")])
    return phrase.format(name=user["name"])


def do_my_name(user_text):
    return f"Тебе звати {user['name']}."


def do_favorite(user_text):
    topic = normalize(user_text).split("тема", 1)[1].strip(" —-:")
    if not topic:
        return "Напиши: моя улюблена тема — космос"
    user["favorite"] = topic
    save_user()
    return f"Запам'ятовую: тобі подобається {topic}."


def do_color(user_text):
    color = normalize(user_text).split("колір", 1)[1].strip(" —-:.!")
    if not color:
        return "Напиши: мій улюблений колір — синій"
    user["color"] = color
    save_user()
    return f"Запам'ятовую: твій улюблений колір — {color}."


def do_status(user_text):
    return random.choice(STATUS)


def do_motivation(user_text):
    return random.choice(MOTIVATION)


def do_joke(user_text):
    return random.choice(JOKES)


def do_time(user_text):
    return "Зараз " + datetime.now().strftime("%H:%M")


def do_help(user_text):
    return ("Вмію: привіт, як справи, мотив, жарт, котра година, "
            "запиши ..., мої нотатки, скільки нотаток, видали нотатку N, "
            "очисти нотатки, як мене звати, "
            "моя улюблена тема — ..., мій улюблений колір — ..., биби.")


ACTIONS = {
    "greeting": do_greeting,
    "status": do_status,
    "motivation": do_motivation,
    "joke": do_joke,
    "time": do_time,
    "help": do_help,
    "add_note": do_add_note,
    "read_notes": do_read_notes,
    "clear_notes": do_clear_notes,
    "count_notes": do_count_notes,
    "delete_note": do_delete_note,
    "my_name": do_my_name,
    "favorite": do_favorite,
    "color": do_color,
}


def normalize(text):
    """нижній регістр + усі види апострофів (’ ʼ `) -> '"""
    text = text.lower()
    for ch in ("’", "ʼ", "`", "‘"):
        text = text.replace(ch, "'")
    return text


def analyze(user_text):
    text = normalize(user_text)
    for topic, words in TOPICS.items():
        if topic == "exit":
            if text.strip(" !.?") in words:
                return "exit"
            continue
        for word in words:
            if word in text:
                return topic
    return "unknown"


def main():
    loaded = load_user()
    if not loaded:
        first_meeting()
    else:
        user.update(loaded)
        user["visits"] = user.get("visits", 0) + 1
        save_user()
        say(f"З поверненням, {user['name']}! Візит №{user['visits']}.")
        if user.get("favorite"):
            say(f"Пам'ятаю, тобі подобається {user['favorite']}.")
        if user.get("color"):
            say(f"Пам'ятаю, твій колір — {user['color']}.")

    say("Напиши «допомога», щоб побачити команди.")
    while True:
        try:
            user_text = input("Ти: ")
        except (EOFError, KeyboardInterrupt):
            print()
            say("биби!")
            break
        topic = analyze(user_text)
        if topic == "exit":
            say("биби!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action(user_text))
        else:
            say("Я цього ще не вмію. Напиши «допомога».")


if __name__ == "__main__":
    main()
