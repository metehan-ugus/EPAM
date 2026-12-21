# EPAM Kursları — Çalışma Reposu

EPAM kurslarındaki görevlerin çözümleri. Her kurs kendi üst klasöründe durur.

| Kurs | Klasör | Durum |
|---|---|---|
| Python | [`python/`](python) | 39/39 çözüldü, 3'ünde test kalıyor |
| Git & GitHub | [`git-github/`](git-github) | 5/5 tamamlandı |

**Kural:** Görev ayrıca yeni bir repo istemiyorsa her şey bu repoda, ilgili klasörde yapılır.
Yeni repo isteyen görevlerde o repo ilgili görev klasörünün altındaki `repo/` klasörüne klonlanır;
bu repo onu `.gitignore` ile yok sayar, notlar görev klasörünün `README.md`'sinde tutulur.

## Testler

```
python -m pip install --user pytest   # bir kez
python -m pytest                      # tüm testler
python -m pytest python/03-oop        # tek modül
```

Her görevin testi `<görev>/tests/test_task.py` içinde; görev modülü `python/conftest.py`'deki `task` fixture'ı ile yüklenir.
Testler README'lerdeki örneklere dayanır. Görevlerin yazdığı dosyalar (ör. `log.txt`) geçici klasöre gider.

Durum: ✅ testler geçiyor · ⚠️ test kalıyor (aşağıda not) · ⏳ başlanmadı

---

## Python

### 01 — Data Types

| Konu | Görev | Durum |
|---|---|---|
| numbers | [Task 1](python/01-data-types/numbers/data-types-numbers-task-1-student-template) | ✅ |
| strings | [Task 1](python/01-data-types/strings/data-types-strings-task-1-student-template) | ✅ |
| strings | [Task 2](python/01-data-types/strings/data-types-strings-task-2-student-template) | ✅ |
| strings | [Task 3](python/01-data-types/strings/data-types-strings-task-3-student-template) | ⚠️ |
| strings | [Task 4](python/01-data-types/strings/data-types-strings-task-4-student-template) | ✅ |
| lists | [Task 1](python/01-data-types/lists/data-types-lists-task-1-student-template) | ✅ |
| lists | [Task 2](python/01-data-types/lists/data-types-lists-task-2-student-template) | ✅ |
| lists | [Task 3](python/01-data-types/lists/data-types-lists-task-3-student-template) | ✅ |
| tuples | [Task 1](python/01-data-types/tuples/data-types-tuples-task-1-student-template) | ✅ |
| tuples | [Task 2](python/01-data-types/tuples/data-types-tuples-task-2-student-template) | ✅ |
| dictionaries | [Task 1](python/01-data-types/dictionaries/data-types-dictionaries-task-1-student-template) | ✅ |
| final | [Task 1](python/01-data-types/final/data-types-final-task-1-student-template) | ✅ |
| final | [Task 2](python/01-data-types/final/data-types-final-task-2-student-template) | ✅ |

### 02 — Functions & Decorators

| Konu | Görev | Durum |
|---|---|---|
| functions-arguments | [Task 0](python/02-functions-decorators/functions-arguments/functions-decorators-functions-arguments-task-0-student-template) | ✅ |
| functions-arguments | [Task 1](python/02-functions-decorators/functions-arguments/functions-decorators-functions-arguments-task-1-student-template) | ✅ |
| functions-arguments | [Task 2](python/02-functions-decorators/functions-arguments/functions-decorators-functions-arguments-task-2-student-template) | ✅ |
| functions-arguments | [Task 3](python/02-functions-decorators/functions-arguments/functions-decorators-functions-arguments-task-3-student-template) | ✅ |
| recursions | [Task 1](python/02-functions-decorators/recursions/functions-decorators-recursions-task-1-student-template) | ✅ |
| recursions | [Task 2](python/02-functions-decorators/recursions/functions-decorators-recursions-task-2-student-template) | ✅ |
| decorators | [Task 1](python/02-functions-decorators/decorators/functions-decorators-decorators-task-1-student-template) | ✅ |
| decorators | [Task 2](python/02-functions-decorators/decorators/functions-decorators-decorators-task-2-student-template) | ✅ |
| decorators | [Task 3](python/02-functions-decorators/decorators/functions-decorators-decorators-task-3-student-template) | ✅ |
| decorators | [Task 4](python/02-functions-decorators/decorators/functions-decorators-decorators-task-4-student-template) | ✅ |
| final | [Task 1](python/02-functions-decorators/final/functions-decorators-final-task-1-student-template) | ⚠️ |
| final | [Task 2](python/02-functions-decorators/final/functions-decorators-final-task-2-student-template) | ✅ |

### 03 — OOP

| Konu | Görev | Durum |
|---|---|---|
| basics | [Task 1](python/03-oop/basics/oop-basics-task-1-student-template) | ✅ |
| basics | [Task 2](python/03-oop/basics/oop-basics-task-2-student-template) | ✅ |
| basics | [Task 3](python/03-oop/basics/oop-basics-task-3-student-template) | ✅ |
| basics | [Task 4](python/03-oop/basics/oop-basics-task-4-student-template) | ✅ |
| magic-methods | [Task 1](python/03-oop/magic-methods/oop-magic-methods-task-1-student-template) | ✅ |
| magic-methods | [Task 2](python/03-oop/magic-methods/oop-magic-methods-task-2-student-template) | ✅ |
| magic-methods | [Task 3](python/03-oop/magic-methods/oop-magic-methods-task-3-student-template) | ⚠️ |
| magic-methods | [Task 4](python/03-oop/magic-methods/oop-magic-methods-task-4-student-template) | ✅ |
| magic-methods | [Task 5](python/03-oop/magic-methods/magic-methods-task-5-student-template) | ✅ |
| magic-methods | [Task 6](python/03-oop/magic-methods/magic-methods-task-6-student-template) | ✅ |
| magic-methods | [Task 7](python/03-oop/magic-methods/oop-magic-methods-task-7-student-template) | ✅ |
| class-related-decorators | [Task 1](python/03-oop/class-related-decorators/oop-class-related-decorators-task-1) | ✅ |
| exceptions | [Task 1](python/03-oop/exceptions/oop-exceptions-task-1-student-template) | ✅ |
| exceptions | [Task 2](python/03-oop/exceptions/oop-exceptions-task-2-student-template) | ✅ |

### ⚠️ Açık hatalar

- **Data Types / strings / Task 3** — `replacer` geçici yer tutucu olarak `^` kullanıyor; girdide zaten `^` varsa o da `'` oluyor (`'a^b c'` → `"a'b c"`).
- **Functions & Decorators / final / Task 1** — `split('', sep=',')` `[]` döndürüyor, `str.split` gibi `['']` olmalı. Ayrıca `sep=''` verilince sonsuz döngüye giriyor (`str.split` `ValueError` fırlatır); bunun testi yok, test çalıştırmasını kilitler.
- **OOP / magic-methods / Task 3** — `Euro(100)` `100.0 EUR` yazdırıyor, README `100 EUR` bekliyor (`__init__` değeri her zaman `float`'a çeviriyor).

---

## Git & GitHub

| Görev | Durum |
|---|---|
| [I Can Win](git-github/i-can-win) | ✅ |
| [Bring It On](git-github/bring-it-on) | ✅ |
| [Hurt Me Plenty](git-github/hurt-me-plenty) | ✅ |
| [Hardcore](git-github/hardcore) | ✅ |
| [Nightmare!](git-github/nightmare) | ✅ |
