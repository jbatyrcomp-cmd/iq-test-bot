import random

CURATED_QUESTIONS = [
    {
        "category": "sequence",
        "difficulty": 1,
        "text_uz": "Ketma-ketlikni davom ettiring: 2, 6, 12, 20, 30, ?",
        "text_ru": "Продолжите последовательность: 2, 6, 12, 20, 30, ?",
        "text_en": "Continue the sequence: 2, 6, 12, 20, 30, ?",
        "options_uz": ["38", "40", "42", "44"],
        "options_ru": ["38", "40", "42", "44"],
        "options_en": ["38", "40", "42", "44"],
        "correct_index": 2,
    },
    {
        "category": "sequence",
        "difficulty": 1,
        "text_uz": "Ketma-ketlikda keyingi son qaysi: 1, 1, 2, 3, 5, 8, 13, ?",
        "text_ru": "Какое число следующее: 1, 1, 2, 3, 5, 8, 13, ?",
        "text_en": "What is the next number: 1, 1, 2, 3, 5, 8, 13, ?",
        "options_uz": ["18", "20", "21", "24"],
        "options_ru": ["18", "20", "21", "24"],
        "options_en": ["18", "20", "21", "24"],
        "correct_index": 2,
    },
    {
        "category": "sequence",
        "difficulty": 1,
        "text_uz": "Tushib qolgan sonni toping: 3, 9, 27, 81, ?",
        "text_ru": "Найдите пропущенное число: 3, 9, 27, 81, ?",
        "text_en": "Find the missing number: 3, 9, 27, 81, ?",
        "options_uz": ["162", "243", "216", "324"],
        "options_ru": ["162", "243", "216", "324"],
        "options_en": ["162", "243", "216", "324"],
        "correct_index": 1,
    },
    {
        "category": "sequence",
        "difficulty": 2,
        "text_uz": "Ketma-ketlikni davom ettiring: 100, 95, 85, 70, 50, ?",
        "text_ru": "Продолжите ряд: 100, 95, 85, 70, 50, ?",
        "text_en": "Continue the series: 100, 95, 85, 70, 50, ?",
        "options_uz": ["25", "30", "20", "35"],
        "options_ru": ["25", "30", "20", "35"],
        "options_en": ["25", "30", "20", "35"],
        "correct_index": 0,
    },
    {
        "category": "sequence",
        "difficulty": 2,
        "text_uz": "Keyingi tub sonni toping: 2, 3, 5, 7, 11, 13, ?",
        "text_ru": "Найдите следующее простое число: 2, 3, 5, 7, 11, 13, ?",
        "text_en": "Find the next prime number: 2, 3, 5, 7, 11, 13, ?",
        "options_uz": ["15", "16", "17", "19"],
        "options_ru": ["15", "16", "17", "19"],
        "options_en": ["15", "16", "17", "19"],
        "correct_index": 2,
    },
    {
        "category": "analogy",
        "difficulty": 1,
        "text_uz": "Kitob : O'qish :: Vilka : ?",
        "text_ru": "Книга : Чтение :: Вилка : ?",
        "text_en": "Book : Reading :: Fork : ?",
        "options_uz": ["Yozish", "Ovqatlanish", "Chizish", "Uxlash"],
        "options_ru": ["Письмо", "Еда", "Рисование", "Сон"],
        "options_en": ["Writing", "Eating", "Drawing", "Sleeping"],
        "correct_index": 1,
    },
    {
        "category": "analogy",
        "difficulty": 1,
        "text_uz": "Barmoq : Qo'l :: Barg : ?",
        "text_ru": "Палец : Рука :: Лист : ?",
        "text_en": "Finger : Hand :: Leaf : ?",
        "options_uz": ["Tosh", "Shox", "Bulut", "Daryo"],
        "options_ru": ["Камень", "Ветка", "Облако", "Река"],
        "options_en": ["Stone", "Branch", "Cloud", "River"],
        "correct_index": 1,
    },
    {
        "category": "logic",
        "difficulty": 2,
        "text_uz": "Barcha A lar B dir. Barcha B lar C dir. Qaysi fikr ALBATTA to'g'ri?",
        "text_ru": "Все A являются B. Все B являются C. Какое утверждение ОБЯЗАТЕЛЬНО верно?",
        "text_en": "All A are B. All B are C. Which statement MUST be true?",
        "options_uz": [
            "Barcha C lar A dir",
            "Barcha A lar C dir",
            "Hech bir A C emas",
            "Ba'zi C lar B emas",
        ],
        "options_ru": [
            "Все C являются A",
            "Все A являются C",
            "Ни одно A не является C",
            "Некоторые C не являются B",
        ],
        "options_en": [
            "All C are A",
            "All A are C",
            "No A are C",
            "Some C are not B",
        ],
        "correct_index": 1,
    },
    {
        "category": "classification",
        "difficulty": 1,
        "text_uz": "Qaysi biri ortiqcha?",
        "text_ru": "Что здесь лишнее?",
        "text_en": "Which one does not belong?",
        "options_uz": ["Olma", "Banan", "Sabzi", "Uzum"],
        "options_ru": ["Яблоко", "Банан", "Морковь", "Виноград"],
        "options_en": ["Apple", "Banana", "Carrot", "Grape"],
        "correct_index": 2,
    },
    {
        "category": "classification",
        "difficulty": 2,
        "text_uz": "Qaysi son qolganlaridan farq qiladi: 4, 9, 16, 20, 25?",
        "text_ru": "Какое число лишнее: 4, 9, 16, 20, 25?",
        "text_en": "Which number is the odd one out: 4, 9, 16, 20, 25?",
        "options_uz": ["4", "9", "20", "25"],
        "options_ru": ["4", "9", "20", "25"],
        "options_en": ["4", "9", "20", "25"],
        "correct_index": 2,
    },
    {
        "category": "math",
        "difficulty": 2,
        "text_uz": "5 ta mashina 5 daqiqada 5 ta detal yasasa, 100 ta mashina 100 ta detalni necha daqiqada yasaydi?",
        "text_ru": "Если 5 машин за 5 минут делают 5 деталей, за сколько минут 100 машин сделают 100 деталей?",
        "text_en": "If 5 machines take 5 minutes to make 5 widgets, how long would 100 machines take to make 100 widgets?",
        "options_uz": ["100 daqiqa", "20 daqiqa", "5 daqiqa", "1 daqiqa"],
        "options_ru": ["100 минут", "20 минут", "5 минут", "1 минута"],
        "options_en": ["100 minutes", "20 minutes", "5 minutes", "1 minute"],
        "correct_index": 2,
    },
    {
        "category": "math",
        "difficulty": 3,
        "text_uz": "Raketka va to'p birgalikda 110 so'm turadi. Raketka to'pdan 100 so'm qimmat. To'p necha so'm?",
        "text_ru": "Ракетка и мяч вместе стоят 110 рублей. Ракетка на 100 рублей дороже мяча. Сколько стоит мяч?",
        "text_en": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost?",
        "options_uz": ["10 so'm", "5 so'm", "15 so'm", "1 so'm"],
        "options_ru": ["10 рублей", "5 рублей", "15 рублей", "1 рубль"],
        "options_en": ["$0.10", "$0.05", "$0.15", "$0.01"],
        "correct_index": 1,
    },
    {
        "category": "math",
        "difficulty": 3,
        "text_uz": "Soat 3:15 bo'lganda, soat va minut millari orasidagi burchak necha gradus bo'ladi?",
        "text_ru": "Какой угол между часовой и минутной стрелками в 3:15?",
        "text_en": "At 3:15, what is the angle between the hour and minute hands?",
        "options_uz": ["0°", "7.5°", "15°", "22.5°"],
        "options_ru": ["0°", "7.5°", "15°", "22.5°"],
        "options_en": ["0°", "7.5°", "15°", "22.5°"],
        "correct_index": 1,
    },
    {
        "category": "pattern",
        "difficulty": 3,
        "text_uz": "Agar ingliz alifbosida CAT = 24 va DOG = 26 bo'lsa, SUN nechaga teng?",
        "text_ru": "Если в английском алфавите CAT = 24, а DOG = 26, то чему равно SUN?",
        "text_en": "If CAT = 24 and DOG = 26 (by letter positions), what does SUN equal?",
        "options_uz": ["48", "52", "54", "56"],
        "options_ru": ["48", "52", "54", "56"],
        "options_en": ["48", "52", "54", "56"],
        "correct_index": 2,
    },
    {
        "category": "math",
        "difficulty": 2,
        "text_uz": "Ali Validan 2 baravar katta. 5 yildan keyin ularning yoshlari yig'indisi 40 bo'ladi. Vali hozir necha yoshda?",
        "text_ru": "Али вдвое старше Вали. Через 5 лет сумма их возрастов будет 40. Сколько лет Вали сейчас?",
        "text_en": "Ali is twice as old as Vali. In 5 years, the sum of their ages will be 40. How old is Vali now?",
        "options_uz": ["8", "10", "12", "15"],
        "options_ru": ["8", "10", "12", "15"],
        "options_en": ["8", "10", "12", "15"],
        "correct_index": 1,
    },
    {
        "category": "spatial",
        "difficulty": 2,
        "text_uz": "Siz shimolga 10 m yurdingiz, o'ngga burilib 5 m, yana o'ngga burilib 10 m yurdingiz. Boshlang'ich nuqtadan necha metr uzoqdasiz?",
        "text_ru": "Вы прошли 10 м на север, повернули направо и прошли 5 м, затем снова направо и прошли 10 м. Как далеко вы от старта?",
        "text_en": "You walk 10m North, turn right and walk 5m, turn right and walk 10m. How far are you from the start?",
        "options_uz": ["0 m", "5 m", "10 m", "15 m"],
        "options_ru": ["0 м", "5 м", "10 м", "15 м"],
        "options_en": ["0 m", "5 m", "10 m", "15 m"],
        "correct_index": 1,
    },
    {
        "category": "math",
        "difficulty": 3,
        "text_uz": "Mahsulot narxi avval 20% ga oshdi, keyin esa 20% ga tushdi. Boshlang'ich narxga nisbatan yakuniy narx qanday o'zgardi?",
        "text_ru": "Цена сначала выросла на 20%, а затем снизилась на 20%. Как изменилась цена по сравнению с исходной?",
        "text_en": "A price increases by 20% and then decreases by 20%. Compared to the original price, the final price is:",
        "options_uz": [
            "O'zgarmadi",
            "4% ga arzonlashdi",
            "4% ga qimmatlashdi",
            "2% ga arzonlashdi",
        ],
        "options_ru": [
            "Не изменилась",
            "Снизилась на 4%",
            "Выросла на 4%",
            "Снизилась на 2%",
        ],
        "options_en": [
            "Unchanged",
            "4% lower",
            "4% higher",
            "2% lower",
        ],
        "correct_index": 1,
    },
    {
        "category": "logic",
        "difficulty": 1,
        "text_uz": "Poygada siz 2-o'rindagi yuguruvchini quvib o'tdingiz. Hozir siz nechanchi o'rindasiz?",
        "text_ru": "В забеге вы обогнали бегуна, занимавшего 2-е место. На каком месте вы сейчас?",
        "text_en": "In a race, you overtake the person in 2nd place. What place are you in now?",
        "options_uz": ["1-o'rin", "2-o'rin", "3-o'rin", "4-o'rin"],
        "options_ru": ["1-е место", "2-е место", "3-е место", "4-е место"],
        "options_en": ["1st place", "2nd place", "3rd place", "4th place"],
        "correct_index": 1,
    },
    {
        "category": "sequence",
        "difficulty": 1,
        "text_uz": "Keyingi sonni toping: 1, 4, 9, 16, 25, 36, ?",
        "text_ru": "Найдите следующее число: 1, 4, 9, 16, 25, 36, ?",
        "text_en": "Find the next number: 1, 4, 9, 16, 25, 36, ?",
        "options_uz": ["42", "45", "48", "49"],
        "options_ru": ["42", "45", "48", "49"],
        "options_en": ["42", "45", "48", "49"],
        "correct_index": 3,
    },
    {
        "category": "pattern",
        "difficulty": 3,
        "text_uz": "Qonuniyatni toping: 2 + 3 = 10, 7 + 2 = 63, 6 + 5 = 66, 8 + 4 = ?",
        "text_ru": "Найдите закономерность: 2 + 3 = 10, 7 + 2 = 63, 6 + 5 = 66, 8 + 4 = ?",
        "text_en": "Find the pattern: 2 + 3 = 10, 7 + 2 = 63, 6 + 5 = 66, 8 + 4 = ?",
        "options_uz": ["84", "92", "96", "104"],
        "options_ru": ["84", "92", "96", "104"],
        "options_en": ["84", "92", "96", "104"],
        "correct_index": 2,
    },
]


def _make_numeric_options(answer: int | float, rng: random.Random, suffix: str = "") -> tuple[list[str], int]:
    """Build 4 distinct numeric options around `answer` and return (options, correct_index)."""
    is_float = isinstance(answer, float) and not answer.is_integer()
    candidates = {answer}
    deltas = [-12, -8, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15]
    rng.shuffle(deltas)
    for d in deltas:
        val = round(answer + d, 1) if is_float else int(answer) + d
        if val >= 0 and val not in candidates:
            candidates.add(val)
        if len(candidates) == 4:
            break
    while len(candidates) < 4:
        val = round(answer + len(candidates) * 3, 1) if is_float else int(answer) + len(candidates) * 3
        candidates.add(val)

    ordered = sorted(candidates)
    rng.shuffle(ordered)
    correct_idx = ordered.index(answer)

    def fmt(v: int | float) -> str:
        if isinstance(v, float) and v.is_integer():
            v = int(v)
        return f"{v}{suffix}"

    return [fmt(v) for v in ordered], correct_idx


def _build_500_questions() -> list[dict]:
    rng = random.Random(20261202)
    questions: list[dict] = []
    seen_en: set[str] = set()
    seen_uz: set[str] = set()

    def add_q(q: dict) -> bool:
        if q["text_en"] in seen_en or q["text_uz"] in seen_uz:
            return False
        seen_en.add(q["text_en"])
        seen_uz.add(q["text_uz"])
        questions.append(q)
        return True

    for q in CURATED_QUESTIONS:
        add_q(q)

    # 1. Second-order arithmetic sequences (up to 120)
    for start in range(1, 26):
        for step in range(2, 6):
            for accel in range(1, 4):
                if len(questions) >= 120:
                    break
                seq = [start + step * i + accel * i * (i - 1) // 2 for i in range(6)]
                ans = seq[5]
                seq_str = ", ".join(str(x) for x in seq[:5])
                opts, idx = _make_numeric_options(ans, rng)
                add_q({
                    "category": "sequence",
                    "difficulty": 1 if accel == 1 else 2,
                    "text_uz": f"Ketma-ketlikni davom ettiring: {seq_str}, ?",
                    "text_ru": f"Продолжите последовательность: {seq_str}, ?",
                    "text_en": f"Continue the sequence: {seq_str}, ?",
                    "options_uz": opts,
                    "options_ru": opts,
                    "options_en": opts,
                    "correct_index": idx,
                })

    # 2. Multiplier + offset sequences (up to 190)
    for start in range(1, 12):
        for mult in (2, 3):
            for offset in (-2, -1, 1, 2, 3):
                if len(questions) >= 190:
                    break
                seq = [start]
                for _ in range(4):
                    seq.append(seq[-1] * mult + offset)
                if seq[-1] <= 0 or seq[-1] > 5000:
                    continue
                ans = seq[-1]
                seq_str = ", ".join(str(x) for x in seq[:-1])
                opts, idx = _make_numeric_options(ans, rng)
                add_q({
                    "category": "sequence",
                    "difficulty": 2 if mult == 2 else 3,
                    "text_uz": f"Keyingi sonni toping: {seq_str}, ?",
                    "text_ru": f"Найдите следующее число: {seq_str}, ?",
                    "text_en": f"Find the next number: {seq_str}, ?",
                    "options_uz": opts,
                    "options_ru": opts,
                    "options_en": opts,
                    "correct_index": idx,
                })

    # 3. Alternating operations sequences (up to 250)
    for start in range(2, 18):
        for add_v in (3, 4, 5, 7):
            for mult_v in (2, 3):
                if len(questions) >= 250:
                    break
                seq = [start]
                for i in range(5):
                    seq.append(seq[-1] + add_v if i % 2 == 0 else seq[-1] * mult_v)
                if seq[-1] > 5000:
                    continue
                ans = seq[-1]
                seq_str = ", ".join(str(x) for x in seq[:-1])
                opts, idx = _make_numeric_options(ans, rng)
                add_q({
                    "category": "sequence",
                    "difficulty": 3,
                    "text_uz": f"Qonuniyatni aniqlang va keyingi sonni toping: {seq_str}, ?",
                    "text_ru": f"Определите закономерность и найдите следующее число: {seq_str}, ?",
                    "text_en": f"Identify the pattern and find the next number: {seq_str}, ?",
                    "options_uz": opts,
                    "options_ru": opts,
                    "options_en": opts,
                    "correct_index": idx,
                })

    # 4. Symbolic operator puzzles (up to 340)
    formulas = [
        (lambda a, b: a * (a + b), "#"),
        (lambda a, b: a * b + a, "★"),
        (lambda a, b: (a + b) * (a - b) if a > b else (a + b) * 2, "◆"),
        (lambda a, b: a * a + b, "⊕"),
    ]
    for fn, sym in formulas:
        for base in range(2, 26):
            if len(questions) >= 340:
                break
            pairs = [(base, 2), (base + 1, 3), (base + 2, 4), (base + 3, 5)]
            examples = ", ".join(f"{a} {sym} {b} = {fn(a, b)}" for a, b in pairs[:3])
            qa, qb = pairs[3]
            ans = fn(qa, qb)
            opts, idx = _make_numeric_options(ans, rng)
            add_q({
                "category": "pattern",
                "difficulty": 2,
                "text_uz": f"Qonuniyatni toping: {examples}. {qa} {sym} {qb} = ?",
                "text_ru": f"Найдите закономерность: {examples}. {qa} {sym} {qb} = ?",
                "text_en": f"Find the pattern: {examples}. {qa} {sym} {qb} = ?",
                "options_uz": opts,
                "options_ru": opts,
                "options_en": opts,
                "correct_index": idx,
            })

    # 5. Clock angle problems (up to 390)
    for hour in range(1, 12):
        for minute in (10, 20, 25, 30, 40, 50):
            if len(questions) >= 390:
                break
            if hour == 3 and minute == 15:
                continue
            angle = abs(30.0 * hour - 5.5 * minute)
            if angle > 180.0:
                angle = 360.0 - angle
            ans = int(angle) if angle.is_integer() else round(angle, 1)
            opts, idx = _make_numeric_options(ans, rng, suffix="°")
            time_str = f"{hour}:{minute:02d}"
            add_q({
                "category": "math",
                "difficulty": 3,
                "text_uz": f"Soat {time_str} bo'lganda soat va minut millari orasidagi kichik burchak necha gradus?",
                "text_ru": f"Какой меньший угол между стрелками часов в {time_str}?",
                "text_en": f"At {time_str}, what is the smaller angle between the hour and minute hands?",
                "options_uz": opts,
                "options_ru": opts,
                "options_en": opts,
                "correct_index": idx,
            })

    # 6. Age puzzles (up to 430)
    for ratio in (2, 3, 4):
        for vali_age in range(4, 22):
            for years in (3, 5, 6, 8):
                if len(questions) >= 430:
                    break
                total_future = (ratio * vali_age + years) + (vali_age + years)
                opts, idx = _make_numeric_options(vali_age, rng)
                add_q({
                    "category": "math",
                    "difficulty": 2,
                    "text_uz": f"Akasi ukasidan {ratio} baravar katta. {years} yildan keyin ularning yoshlari yig'indisi {total_future} bo'ladi. Ukasi hozir necha yoshda?",
                    "text_ru": f"Брат старше младшего в {ratio} раза. Через {years} лет сумма их возрастов будет {total_future}. Сколько лет младшему сейчас?",
                    "text_en": f"An older brother is {ratio} times as old as his younger brother. In {years} years, their ages will sum to {total_future}. How old is the younger brother now?",
                    "options_uz": opts,
                    "options_ru": opts,
                    "options_en": opts,
                    "correct_index": idx,
                })

    # 7. Speed / Distance problems (up to 470)
    for speed in range(40, 120, 5):
        for hours in (2, 3, 4, 5):
            if len(questions) >= 470:
                break
            dist = speed * hours
            opts, idx = _make_numeric_options(dist, rng)
            add_q({
                "category": "math",
                "difficulty": 1,
                "text_uz": f"Poyezd {speed} km/soat tezlik bilan {hours} soatda necha km masofa bosib o'tadi?",
                "text_ru": f"Сколько км проедет поезд за {hours} ч со скоростью {speed} км/ч?",
                "text_en": f"How many km will a train travel in {hours} hours at {speed} km/h?",
                "options_uz": [f"{o} km" for o in opts],
                "options_ru": [f"{o} км" for o in opts],
                "options_en": [f"{o} km" for o in opts],
                "correct_index": idx,
            })

    # 8. Letter-sum coding puzzles (up to 500)
    words = [
        "ACE", "ACT", "ADD", "AGE", "AIM", "AIR", "ALE", "ANT", "APE", "ARC",
        "ARM", "ART", "ASH", "ASK", "ATE", "BAD", "BAG", "BAN", "BAR", "BAT",
        "BED", "BEE", "BIG", "BIT", "BOX", "BOY", "BUD", "BUG", "BUS", "BUY",
        "CAB", "CAM", "CAN", "CAP", "CAR", "COB", "COD", "COG", "COP", "COT",
        "COW", "CRY", "CUB", "CUP", "CUT", "DAD", "DAM", "DAY", "DEN", "DEW",
    ]

    def word_val(w: str) -> int:
        return sum(ord(c) - ord("A") + 1 for c in w)

    for i in range(0, len(words) - 2):
        if len(questions) >= 500:
            break
        w1, w2, w3 = words[i], words[i + 1], words[i + 2]
        ans = word_val(w3)
        opts, idx = _make_numeric_options(ans, rng)
        add_q({
            "category": "pattern",
            "difficulty": 3,
            "text_uz": f"Alifbo tartibi bo'yicha {w1} = {word_val(w1)} va {w2} = {word_val(w2)} bo'lsa, {w3} nechaga teng?",
            "text_ru": f"По позициям букв алфавита {w1} = {word_val(w1)} и {w2} = {word_val(w2)}. Чему равно {w3}?",
            "text_en": f"Using alphabet positions, if {w1} = {word_val(w1)} and {w2} = {word_val(w2)}, what does {w3} equal?",
            "options_uz": opts,
            "options_ru": opts,
            "options_en": opts,
            "correct_index": idx,
        })

    return questions[:500]


SEED_QUESTIONS = _build_500_questions()
