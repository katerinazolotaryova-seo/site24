"""Рахунок-фактура за Додатком 1 до Договору №171126/1 (bringkidsback.org.ua, ГО «Едюкейшнал Ера»).

    python3 contracts/orders/2026-12-23_bringkidsback.org.ua_invoice.py

Базовий шаблон — templates/invoice.xlsx (реквізити Виконавця, ФОП Золотарьова, уже в ньому).
Платник — з витягу з ЄДР від 07.05.2026 і платіжних реквізитів, наданих клієнтом (ПриватБанк).
Сума — Додаток 1 (етап 1, технічний аудит): 16 514 грн.
"""
import datetime as dt
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import ONES_F, fmt_amount, plural, triple, words_uk  # noqa: E402

CONTRACT_NO, CONTRACT_DATE = "171126/1", "17.11.2026"
INVOICE_NO = CONTRACT_NO  # номер рахунку = номер договору
DATE = dt.date(2026, 12, 23)
UAH = 16514
SITE = "bringkidsback.org.ua"
OUT = ROOT / "output" / f"Рахунок_{SITE}_{INVOICE_NO.replace('/', '-')}.xlsx"


def uah_words(n):
    """Сума в гривнях прописом: гривня жіночого роду — «дві», «одна»."""
    words = words_uk(n - n % 1000) if n >= 1000 else ""
    tail = " ".join(triple(n % 1000, ONES_F))
    text = " ".join(w for w in (words, tail) if w)
    return f"{text} {plural(n, 'гривня', 'гривні', 'гривень')} 00 копiйок"


def build():
    wb = openpyxl.load_workbook(ROOT / "templates" / "invoice.xlsx", rich_text=True)  # жирне ім'я в D1 — rich text
    ws = wb.active

    ws["A11"] = f"РАХУНОК-ФАКТУРА №{INVOICE_NO}"
    ws["B13"] = "ГО «ЕДЮКЕЙШНАЛ ЕРА», код ЄДРПОУ 40379160"
    ws["B14"] = "р/р UA283052990000026000005010429 в АТ КБ «ПРИВАТБАНК»"
    ws["B18"] = ("Консультування з питань інформатизації: SEO оптимізація сайту "
                 f"{SITE} - етап 1, технічний аудит сканування та індексації "
                 f"(Додаток 1 до Договору №{CONTRACT_NO} від {CONTRACT_DATE})")
    ws["C18"] = "послуга"
    ws["E18"] = fmt_amount(UAH)  # як у шаблоні: текстом з пробілом; F18/F19/D21 посилаються на E18
    ws["E21"] = f"грн ({uah_words(UAH)})"
    ws["B26"] = dt.datetime.combine(DATE, dt.time())

    wb.save(OUT)
    print(OUT, UAH, uah_words(UAH))


if __name__ == "__main__":
    build()
