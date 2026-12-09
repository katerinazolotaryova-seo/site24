"""Правки ФОП Золотарьової до проєкту Угоди про партнерство з БО «БФ «Брейв Фаундейшн»
(braveinventors.com) — у режимі рецензування (Track Changes).

    python3 contracts/negotiations/brave_foundation_redline.py

Контакти Виконавця — з entities/zolotaryova.yaml.
"""
import copy
import datetime as dt
from pathlib import Path

import docx
import yaml
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "negotiations" / "Угода_Brave_Foundation_проєкт_фонду.docx"
OUT = ROOT / "output" / "Угода_Brave_Foundation_правки_Золотарьова.docx"
AUTHOR = "Катерина Золотарьова"
DATE = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
_id = [9000]


def _mark(tag):
    _id[0] += 1
    el = OxmlElement(tag)
    el.set(qn("w:id"), str(_id[0]))
    el.set(qn("w:author"), AUTHOR)
    el.set(qn("w:date"), DATE)
    return el


def _run(rpr, text, deleted=False):
    r = OxmlElement("w:r")
    if rpr is not None:
        r.append(copy.deepcopy(rpr))
    t = OxmlElement("w:delText" if deleted else "w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def replace(run, old, new):
    """Замінює old у межах одного run: «до» + del(old) + ins(new) + «після»."""
    text = run.text
    i = text.index(old)
    rpr = run._r.find(qn("w:rPr"))
    parts = []
    if text[:i]:
        parts.append(_run(rpr, text[:i]))
    if old:
        d = _mark("w:del")
        d.append(_run(rpr, old, deleted=True))
        parts.append(d)
    if new:
        ins = _mark("w:ins")
        ins.append(_run(rpr, new))
        parts.append(ins)
    if text[i + len(old):]:
        parts.append(_run(rpr, text[i + len(old):]))
    for el in parts:
        run._r.addprevious(el)
    run._r.getparent().remove(run._r)


def append(par, text, rpr_from=None):
    """Додає вставлений текст у кінець абзацу."""
    src = rpr_from or (par.runs[-1] if par.runs else None)
    rpr = src._r.find(qn("w:rPr")) if src is not None else None
    ins = _mark("w:ins")
    ins.append(_run(rpr, text))
    par._p.append(ins)


def new_par_after(par, text):
    """Новий (вставлений) абзац після par з тим самим форматуванням."""
    p = copy.deepcopy(par._p)
    for child in list(p):
        if child.tag != qn("w:pPr"):
            p.remove(child)
    ppr = p.find(qn("w:pPr"))
    if ppr is None:
        ppr = OxmlElement("w:pPr")
        p.insert(0, ppr)
    rpr = ppr.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        ppr.append(rpr)
    rpr.append(_mark("w:ins"))  # знак абзацу — вставлений
    ins = _mark("w:ins")
    src_rpr = par.runs[0]._r.find(qn("w:rPr")) if par.runs else None
    ins.append(_run(src_rpr, text))
    p.append(ins)
    par._p.addnext(p)
    return docx.text.paragraph.Paragraph(p, par._parent)


def par(doc, start):
    hits = [p for p in doc.paragraphs if p.text.strip().startswith(start)]
    assert len(hits) == 1, (start, len(hits))
    return hits[0]


def build():
    ent = yaml.safe_load((ROOT / "entities" / "zolotaryova.yaml").read_text(encoding="utf-8"))
    email = next(l for l in ent["requisites"] if l.startswith("Вчасно")).split(":", 1)[1].strip()
    doc = docx.Document(SRC)

    # Преамбула: Партнер 1 — ФОП Золотарьова
    p = par(doc, "________________________, ")
    r = p.runs
    replace(r[0], "________________________", "Фізична особа-підприємець Золотарьова Катерина Володимирівна")
    r = p.runs
    replace(next(x for x in r if "в особі " in x.text), "в особі ", "")
    r = p.runs
    replace(next(x for x in r if x.text == "____________________________"), "____________________________", "")
    r = p.runs
    replace(next(x for x in r if "який діє на підставі _______" in x.text),
            ", який діє на підставі _______",
            "яка діє на підставі свідоцтва про державну реєстрацію № 492659 від 28.05.2013")

    # «Оскільки»: роль Партнера 1
    p = par(doc, "Партнер 1 є")
    replace(next(x for x in p.runs if "____________" in x.text), "____________",
            "маркетинговим агентством, що надає послуги з пошукової оптимізації (SEO) та цифрового маркетингу,")
    replace(next(x for x in p.runs if "надавати технічну" in x.text),
            "надавати технічну, експертну  чи іншу допомогу Збройним Силам України іншим законним воєнізованим формуванням,  органам державної влади тощо",
            "надавати експертну допомогу у сфері цифрового маркетингу проєкту Brave Inventors та його учасникам.")

    # 3.1: конкретні зобов'язання Партнера 1
    head = par(doc, "3.1.")
    first = docx.text.paragraph.Paragraph(head._p.getnext(), head._parent)  # перший пункт-тире — зразок форматування
    anchor = head
    for text in (
        "- безоплатно провести технічний SEO-аудит поточного веб-сайту https://braveinventors.com та передати Партнеру 2 його результати;",
        "- протягом 1 (одного) місяця після передачі результатів технічного SEO-аудиту надавати відповіді на питання Партнера 2 щодо аудиту;",
        "- надати Партнеру 2 додаткові консультації з питань пошукової оптимізації веб-сайту загальним обсягом до 3 (трьох) годин;",
    ):
        tmp = new_par_after(first, text)  # копія форматування пункту-тире
        anchor._p.addnext(tmp._p)
        anchor = tmp
    replace(par(doc, "- надати всю необхідну інформацію").runs[0], "для співпраці в межах цієї Угоди",
            "в обсязі, необхідному для розміщення інформації про Партнера 1 на веб-сайті Партнера 2")
    new_par_after(par(doc, "- реалізовувати інші програми"),
                  "Зобов'язання Партнера 1, передбачені цим пунктом, крім проведення технічного SEO-аудиту, "
                  "відповідей на питання щодо нього та додаткових консультацій, виконуються в обсязі та на умовах, "
                  "окремо письмово погоджених Партнерами. Усі роботи та консультації Партнера 1 за цією Угодою "
                  "надаються безоплатно.")

    # 5.2: межі відповідальності Партнера 1
    append(par(doc, "5.2."),
           "Партнер 1 не несе відповідальності за зміни, внесені Партнером 2 до наданих Партнером 1 інформації "
           "та матеріалів, а також за використання таких інформації та матеріалів Партнером 2 поза межами "
           "обсягу, погодженого Партнерами.")

    # Реквізити Партнера 1
    cell = doc.tables[0].rows[1].cells[0]
    cp = cell.paragraphs
    replace(cp[1].runs[0], "НАЗВА", "ФОП Золотарьова Катерина Володимирівна")
    append(cp[2], " 03168, м. Київ, пр. Глушкова, 24, кв. 1")
    append(cp[3], "3178815880")
    append(cp[4], "UA073510050000026005450205200 в АКІБ «Укрсіббанк», МФО 351005")
    append(cp[5], "3178815880")
    replace(cp[6].runs[0], "Тел", "Тел.: +38 (050) 900-14-80")
    append(cp[7], email, rpr_from=cp[7].runs[0])
    replace(cp[12].runs[0], "Посада", "ФОП")
    replace(cp[13].runs[0], "ПІБ", "Катерина ЗОЛОТАРЬОВА")

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
