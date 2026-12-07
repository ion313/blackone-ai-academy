import unittest

from exercises.retrieval_baseline import SOURCES, normalize, retrieve


class RetrievalTests(unittest.TestCase):
    def test_unvocalized_query(self):
        self.assertEqual(retrieve("متى تفتح المكتبة السبت؟"), ("hours", SOURCES["hours"]))

    def test_vocalized_query_keeps_source_excerpt(self):
        self.assertEqual(retrieve("مَتَى تَفْتَحُ الْمَكْتَبَةُ السَّبْتَ؟"), ("hours", SOURCES["hours"]))

    def test_tatweel_and_common_alef_variants(self):
        self.assertEqual(retrieve("مُـدَّة إستعارة الكُتُب"), ("loans", SOURCES["loans"]))
        self.assertEqual(normalize("أ إ آ ٱ"), "ا ا ا ا")

    def test_evidence_threshold_and_blank(self):
        for question in ["المكتبة", " ", "هل تبيع المكتبة أجهزة؟"]:
            with self.subTest(question=question):
                self.assertIsNone(retrieve(question))

    def test_equal_scores_abstain(self):
        self.assertIsNone(retrieve("مَكتبة مدرسة", {"a": "مكتبة مدرسة", "b": "مكتبة مدرسة"}))

    def test_returns_unedited_passage(self):
        self.assertEqual(retrieve("موعد افتتاح", {"x": "مَوعد اِفتتاح"}), ("x", "مَوعد اِفتتاح"))

    def test_does_not_guess_synonyms(self):
        self.assertIsNone(retrieve("مَتَى يفتح مركز القراءة؟"))
