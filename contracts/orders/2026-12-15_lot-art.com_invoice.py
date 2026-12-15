"""Invoice (EN) for lot-art.com — Stage 1 of Appendix 1 to Agreement No. 091226/2, EUR 425.

    python3 contracts/orders/2026-12-15_lot-art.com_invoice.py

Шаблон — templates/invoice_en.docx (інвойс dropandwalk.com): реквізити Виконавця беремо з нього без змін.
Замовник — Lot Art BV (назва з https://www.lot-art.com/terms; Амстердам, Нідерланди).
Реєстраційного номера (KvK), VAT, адреси й представника на сайті немає — порожні рядки.
"""
from pathlib import Path

import docx

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "Invoice_SEO_lot-art.com_2026-1512.docx"

DATE = "15-12-2026"
NUMBER = "2026-1512"
EUR = 425  # етап 1 з 2 (Додаток 1: 2 × €425)
DESCRIPTION = "SEO services for lot-art.com - Stage 1 (Appendix 1 to Agreement No. 091226/2)"
CUSTOMER = [  # абзаци блоку «Subscriber:» у шаблоні: назва, номер, представник, адреса, рахунок
    "LOT ART BV",
    "KvK: ____________________   VAT: ____________________",
    "Representative: ____________________",
    "Address: ____________________, Amsterdam, The Netherlands",
    "E-mail: info@lot-art.com",
]


def set_text(p, text):
    runs = [r for r in p.runs if r.text.strip()] or p.runs
    for r in p.runs:
        if r._r is not runs[0]._r:
            r._r.getparent().remove(r._r)
    runs[0].text = text


def par(doc, start):
    hits = [p for p in doc.paragraphs if p.text.strip().startswith(start)]
    assert len(hits) == 1, (start, len(hits))
    return hits[0]


def build():
    doc = docx.Document(ROOT / "templates" / "invoice_en.docx")

    set_text(par(doc, "INVOICE for the period"), "INVOICE - Stage 1, Appendix 1 to Agreement No. 091226/2")
    set_text(par(doc, "Date:"), f"Date: {DATE}")
    set_text(par(doc, "Invoice number:"), f"Invoice number: {NUMBER}")

    # блок Замовника — п'ять абзаців після «Subscriber:»
    pars = doc.paragraphs
    start = next(i for i, p in enumerate(pars) if p.text.strip() == "Subscriber:") + 1
    for p, text in zip(pars[start:start + len(CUSTOMER)], CUSTOMER):
        set_text(p, text)

    rows = doc.tables[0].rows
    set_text(rows[0].cells[3].paragraphs[0], "Subtotal, €")  # у шаблоні «Subtorial»
    for cell, text in zip(rows[1].cells, (DESCRIPTION, str(EUR), "1", str(EUR))):
        set_text(cell.paragraphs[0], text)
    set_text(rows[2].cells[3].paragraphs[0], f"{EUR} €")

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
