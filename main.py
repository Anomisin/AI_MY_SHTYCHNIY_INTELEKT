import random
import time

NAME = "Shadow Fiend"
STYLE = "суворий"
DELAY = 0.02

TOPICS = {
    "exit": ["биби"],
    "help": ["допомога", "help", "шо вмієш"],
    "greeting": ["привіт"],
    "status": ["як справи"],
    "motivation": ["мотив"],
    "joke": ["шутка"],
    "film": ["фільм"],
    "tip": ["порада"],
}

GREETINGS = [
    "Здоров турбо воїн",
    "Ось і ти! страж перший",
    "Вітаю! Допомогати не хочу",
]

MOTIVATION = [
    "Кожен починав з турбо головне не сидіти на ньому довго!",
    "Лп це шлях до чогось нового наприклад акаунту!",
    "Маленький крок щодня — і за місяць ти титан.",
]

JOKES = [
    "Баг — це не помилка, а шанс",
    "Чому люди люблять темну сторону? Світло притягує Фантомку!",
]

FILMS = [
    "SEVEN - «Сім» — американський класичний трилер у стилі неонуару, знятий Девідом Фінчером за сценарієм Ендрю Кевіна Вокера. Стрічка розповідає про розслідування двома детективами-напарниками серії вбивств, які пов'язані із сімома смертними гріхами. У головних ролях — Бред Пітт, Морган Фрімен, Гвінет Пелтроу та Кевін Спейсі",
    "Fight Club - «Бійці́вський клуб» — культовий американський художній фільм 1999 року. Це адаптація однойменного роману Чака Поланіка, опублікованого в 1996 році. Ідея проєкту належала продюсеру Лорі Зіскін, яка залучила до нього сценариста Джима Ульса і режисера Девіда Фінчера.",
]

RECOMMENDATIONS = [
    "Ставте варди під цілі: Огляд має прикривати ваш фарм або допомагати тиснути на обрану ділянку карти.",
    "Тренуйте добивання крипів: Золото за останні удари — головне джерело розвитку, але під час фарму герой вразливий.",
    "Слідкуйте за рунами: Руни підсилення з’являються кожні 2 хвилини, а руни багатства — кожні 5 хвилин.",
]


def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()


def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"


def do_greeting():
    return random.choice(GREETINGS)


def do_status():
    return "Зношу трон а ти як?"


def do_motivation():
    return random.choice(MOTIVATION)


def do_joke():
    return random.choice(JOKES)


def do_film():
    return random.choice(FILMS)


def do_tip():
    return random.choice(RECOMMENDATIONS)


def do_help():
    return "Вмію: привіт, як справи, мотив, шутка, фільм, порада, биби."


ACTIONS = {
    "greeting": do_greeting,
    "status": do_status,
    "motivation": do_motivation,
    "joke": do_joke,
    "film": do_film,
    "tip": do_tip,
    "help": do_help,
}


def main():
    say(f"Привіт! Я твій {STYLE} помічник.")
    say("напиши «допомога», щоб побачити команди")
    while True:
        user_text = input("Ти: ")
        topic = analyze(user_text)
        if topic == "exit":
            say("биби!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action())
        else:
            say("Я цього ще не вмію. Напиши «допомога».")


if __name__ == "__main__":
    main()