# BlackOne AI Academy | أكاديمية الذكاء الاصطناعي

أدلة تعليمية عربية مختصرة وتمرين Python عملي.

1. [أساسيات AI](books/01-ai-fundamentals.md)
2. [Python وتعلّم الآلة](books/02-python-ml.md)
3. [النماذج اللغوية وRAG](books/03-llm-rag.md)
4. [الوكلاء والأتمتة](books/04-ai-agents.md)

## تشغيل التمرين

من جذر المشروع، استخدم Python 3 بدون حزم خارجية:

```sh
python exercises/metrics.py
```

مصادر إضافية: [Python Tutorial](https://docs.python.org/3/tutorial/) · [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course) · [Hugging Face Learn](https://huggingface.co/learn)


## تمرين الاسترجاع العربي

من جذر المشروع، شغّل `python exercises/retrieval_baseline.py`. التمرين يقارن
الكلمات المشتركة، ويزيل التشكيل والتطويل ويوحّد أشكال الألف قبل المقارنة.
يعرض المقطع الأصلي كما هو، ويمتنع عن الإجابة إذا كان التطابق ضعيفاً أو تعادل
مصدران. لا يفهم المرادفات ولا يعتمد على نموذج لغوي أو اتصال بالإنترنت.

جرّب سؤالاً مشكولاً عن مواعيد المكتبة، ثم سؤالاً لا إجابة له في المقاطع.
للتحقق: `python -m unittest discover -s tests`.

## Download and contribute

On the repository home page, select **Code → Download ZIP** and extract the files. No GitHub account is needed to download. You can also clone a copy with Git.

After extracting the ZIP, start with the first Arabic guide and try the Python exercise above. Suggestions for new lessons are most useful when they include a learner goal, a reproducible example and a way to check the answer.
