"""تمرين استرجاع بسيط: شغّله بـ Python 3 بدون حساب أو واجهة API.

هذا خط أساس للكلمات المشتركة، وليس نموذجاً لغوياً. جرّب تعديل
الأسئلة الوهمية وتسجيل متى يرجع المقطع الصحيح ومتى يمتنع.
"""
import re
import unicodedata

SOURCES = {
    "hours": "المكتبة تفتح صباح السبت",
    "membership": "التسجيل في المكتبة مجاني للطلاب",
    "loans": "مدة استعارة الكتب أسبوعان",
}

STOP_WORDS = {"هل", "ما", "متى", "كيف", "في", "من", "عن", "هي", "هو"}


ARABIC_VARIANTS = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ـ": None})


def normalize(text):
    """Fold common Arabic spelling variants, not word stems or meanings."""
    text = unicodedata.normalize("NFKC", text).casefold().translate(ARABIC_VARIANTS)
    return "".join(
        char for char in text
        if not (unicodedata.category(char).startswith("M")
                and 0x0600 <= ord(char) <= 0x08FF)
    )


def tokens(text):
    return set(re.findall(r"[^\W_]+", normalize(text))) - STOP_WORDS


def retrieve(query, sources=SOURCES, min_matches=2):
    """Return a source ID and its excerpt, or None on low evidence or a tie."""
    words = tokens(query)
    ranking = sorted(
        ((len(words & tokens(passage)), source) for source, passage in sources.items()),
        reverse=True,
    )
    if not ranking or ranking[0][0] < min_matches:
        return None
    if len(ranking) > 1 and ranking[0][0] == ranking[1][0]:
        return None
    source = ranking[0][1]
    return source, sources[source]


if __name__ == "__main__":
    cases = [
        ("متى تفتح المكتبة السبت؟", "hours"),
        ("هل التسجيل مجاني للطلاب؟", "membership"),
        ("ما مدة استعارة الكتب؟", "loans"),
        ("هل تبيع المكتبة أجهزة؟", None),
        ("المكتبة تفتح والتسجيل مجاني", None),
    ]
    for question, expected in cases:
        result = retrieve(question)
        actual = result[0] if result else None
        assert actual == expected, (question, actual, expected)
        print(question, "←", result or "ماكو دليل كافي")
    print(f"{len(cases)} cases passed.")
