"""Agreement (EN) for SEO services — lot-art.com (LOT-ART), Contractor — ФОП Золотарьова.

    python3 contracts/orders/2026-12-09_lot-art.com.py

Текст — англійська частина стандартного SEO-договору (templates/seo.docx) у перекладі з першої
версії двомовного договору CraftTory (коміт 7df551b) — БЕЗ пунктів, погоджених окремо з CraftTory
(USD/SHA, W-8BEN, використання матеріалів, підписання сканом/DocuSign, пріоритет мов).
План — 1-й місяць з КП lot-art-com-2026-12-07-seo-kp-v4; бюджет погоджено з клієнтом:
€850 перший місяць, €700 на місяць далі. Реквізитів Замовника в КП немає — порожні рядки.
"""
import importlib.util
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.shared import Cm, Pt

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ai", HERE / "2026-12-09_creatorsglobalpr.com_ai_visibility.py")
ai = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ai)  # той самий макет англомовного договору і таблиця реквізитів
write = ai.write

ROOT = HERE.parent
NUMBER = "091226/2"
DATE_EN = "9 December 2026"
SITE = "lot-art.com"
EUR = 850  # 1st month; next months — €700 under separate Appendices

PREAMBLE = ("LOT-ART (hereinafter the “Customer”), represented by ____________________, acting on the basis of "
            "____________________, on the one part, and Individual Entrepreneur Kateryna Volodymyrivna Zolotarova, "
            "acting on the basis of state registration certificate No. 492659 dated 28.05.2013 and being a single "
            "tax payer under single tax certificate series AV No. 342537 dated 03.07.2013, on the other part, "
            "hereinafter referred to as the “Contractor”, together the “Parties” and each individually a “Party”, "
            "have entered into this Agreement (hereinafter the “Agreement”) as follows:")

CONTRACT_BODY = [
    ('h', '1. DEFINITIONS'),
    ('p', '1.1. Contractor means a business entity that provides advertising services.'),
    ('p', '1.2. Customer means an individual or legal entity that engages the Contractor to perform advertising services.'),
    ('p', '1.3. Project Start Date means the date on which the promotion and popularization of the website on the Internet actually began.'),
    ('p', '1.4. Agreement means a written agreement between the Customer and the Contractor on the quality, timing, price and other terms on which advertising services are provided.'),
    ('p', '1.5. Internet means the global network that connects information resources owned by various legal entities and individuals and enables the transmission and receipt of information between computers.'),
    ('p', '1.6. Website Image means the appearance of the website that harmoniously combines visual design and informational content and is convenient to use.'),
    ('p', '1.7. Website Optimization means one-time work to change the Website Image and to increase its relevance (website authority) in search engines.'),
    ('p', "1.8. Website Promotion means a set of measures aimed at improving the website's ranking, increasing the number of visitors and building a target audience."),
    ('p', '1.9. Search Engine means a system designed to search for information on the Internet, created to organize information and make it easier to find.'),
    ('p', "1.10. Search Engine Promotion means work to increase the website's authority in search engines."),
    ('p', '1.11. Relevance means the degree to which search results match the task expressed in a search query.'),
    ('p', '1.12. Website means a set of information data, united by meaning, located navigationally and physically on one server.'),
    ('p', '1.13. Popularization Quality means the website being among the first ten search results in the relevant search engine.'),
    ('h', '2. SUBJECT OF THE AGREEMENT'),
    ('p', "2.1. The Customer engages the Contractor, and the Contractor undertakes to provide services for planning and implementing a project to popularize the Customer's website, and the Customer undertakes to pay for and accept the services."),
    ('h', '3. RIGHTS AND OBLIGATIONS OF THE CONTRACTOR'),
    ('p', '3.1. The Contractor undertakes:'),
    ('p', '3.1.1. To perform the services defined in clause 2.1 of this Agreement properly and on time.'),
    ('p', '3.1.2. To begin providing the services within two business days after receiving the first payment.'),
    ('p', '3.1.3. The scope of work for each project stage is defined and agreed in writing between the Contractor and the Customer in the Appendices to this Agreement. The Contractor sends the scope of work for the next project stage together with the report on the work and results of the previous period.'),
    ('p', '3.2. The Contractor has the right:'),
    ('p', "3.2.1. To publish information on the progress, methods and results of the Services provided to the Customer on its own resources without disclosing the Customer's website, company name or brand lot-art.com."),
    ('h', '4. RIGHTS AND OBLIGATIONS OF THE CUSTOMER'),
    ('p', '4.1. The Customer has the right to monitor the progress of work on the website:'),
    ('p', '4.1.1. Based on mandatory monthly reports.'),
    ('p', "4.1.2. At the Customer's request, the Contractor shall provide a report on the work performed within 48 hours."),
    ('p', '4.2. The Customer undertakes:'),
    ('p', "4.2.1. To pay for the Contractor's services in accordance with the prices and terms set out in Section 5 of this Agreement."),
    ('h', '5. PRICE OF SERVICES, DETERMINATION OF COST AND PAYMENT PROCEDURE'),
    ('p', '5.1. The cost of services under the Agreement is as follows:'),
    ('p', "5.1.1. The price of the services is specified in the relevant Appendix depending on the plan and scope of work. The Contractor's services are paid as a 100% prepayment each month during the term of the Agreement; the relevant Appendix may split the monthly prepayment into stage payments, each paid before the start of the corresponding stage."),
    ('p', '5.1.2. The Customer shall make the payments provided for in clause 5.1.1 within 5 business days after receiving the invoice.'),
    ('p', '5.1.3. If an invoice is not paid within 10 business days after its receipt, the Contractor has the right to terminate this Agreement unilaterally.'),
    ('h', '6. LIABILITY OF THE PARTIES'),
    ('p', "6.1. In case of partial non-performance by the Contractor of clause 3.1.3 of this Agreement (incomplete performance of the monthly task), the amount the Contractor shall refund to the Customer equals the estimated cost of each item of the monthly work plan. Together with the invoice, the Contractor provides a monthly work plan with the cost itemized by tasks, agreed by the Parties' representatives."),
    ('p', '6.2. By agreement of the Parties, the amount subject to refund may be provided to the Customer as a discount on the price of services for the next period determined under clause 5.1.1 of the Agreement. The invoice will then be issued to the Customer taking this discount into account.'),
    ('p', '6.3. In case of full or partial non-performance or late performance of clauses 4.2.1, 5.1.3 of this Agreement, the Contractor is released from financial liability and obligations to the Customer. Within 2 days after the breach is discovered, the Contractor suspends the services under this Agreement (services are not provided) and sends the Customer a written or electronic notice thereof. If payment for the services is not resumed for more than 3 months from the date of the notice, the Agreement is deemed terminated and ceases to be effective for the Parties.'),
    ('p', '6.4. If the Contractor discovers a breach of clause 4.2.1, it shall send the Customer a Notice of Breach of the Agreement by e-mail within 24 hours after discovery. The Parties agree that sending such a notice entails the consequences provided for in clause 6.3.'),
    ('h', '7. DELIVERY AND ACCEPTANCE OF SERVICES'),
    ('p', '7.1. Performance of the services under the Agreement is recorded and confirmed by a Certificate of Acceptance of Services Rendered, drawn up and signed monthly by the Contractor and the Customer, which forms an integral part of this Agreement. The Certificate is provided by the 5th day of each month for the previous month; together with it the Contractor provides a Report on the services performed during the month and an invoice for the services of the following month.'),
    ('p', '7.2. Achievement of the results specified in clause 3.1.3 is reflected by the Contractor in the relevant Certificate of Acceptance of Services Rendered.'),
    ('p', '7.3. Within 5 business days after receiving the Certificate of Acceptance of Services Rendered, the Customer shall send the Contractor the signed Certificate or a reasoned refusal to accept the work.'),
    ('p', '7.4. If no written claims are received from the Customer within the period set out in clause 7.3 of the Agreement, the services under this Agreement are deemed accepted by the Customer.'),
    ('h', '8. FORCE MAJEURE'),
    ('p', "8.1. The Parties are released from liability for partial or complete non-performance or improper performance of their obligations under the Agreement if it results from force majeure (fire, flood, earthquake, natural disaster, military action, as well as unstable operation of Internet systems and search engines, actions of government authorities and other circumstances beyond the Parties' control). If such circumstances directly affected the Parties' performance of the Agreement, the time for performance is extended for the period during which such circumstances continued."),
    ('p', '8.2. A Party unable to perform its obligations under the Agreement shall notify the other Party in writing within five business days of the occurrence of force majeure and the suspension of its obligations, with a proposal for settling mutual obligations.'),
    ('p', '8.3. Failure to notify, or late notification, of the occurrence or cessation of force majeure deprives the Party of the right to rely on it.'),
    ('h', '9. CONFIDENTIALITY'),
    ('p', '9.1. The Parties acknowledge that all information directly or indirectly related to this Agreement, as well as information about the activities of either Party or of any third party related to the Parties, which is not publicly available and which became known to the Parties as a result of concluding and/or performing this Agreement, is confidential. In addition, for the purposes of this Agreement, confidential information includes information that is secret in the sense that, as a whole or in a certain form and combination of its components, it is unknown to and not readily accessible by persons who normally deal with such information, has commercial value for that reason, and has been subject to measures reasonable under the circumstances taken by the Parties to protect its secrecy. Confidential information also includes other information that does not constitute a trade secret under the laws of Ukraine but which the Parties have declared to be confidential.'),
    ('p', '9.2. Unless otherwise agreed by the Parties, they undertake not to divulge or disclose confidential information to third parties and not to use it for any purpose other than the proper performance of the Agreement, both during its term and after its termination. Each Party undertakes to limit the number of persons with access to such information to the number reasonably necessary for the proper performance of the Agreement.'),
    ('p', '9.3. The Parties undertake, during the term of the Agreement and for three years after its expiry, under no circumstances to disclose confidential information and to ensure its protection. Confidential information may be disclosed by a Party on the basis of a lawful demand of a government authority or a court decision, in which case the disclosing Party shall immediately notify the other Party of the receipt of such demand.'),
    ('p', '9.4. A Party that breaches the Agreement with respect to disclosure of confidential information is liable in accordance with the Agreement and the applicable laws of Ukraine and shall compensate the losses caused by such disclosure.'),
    ('h', '10. DISPUTE RESOLUTION'),
    ('p', '10.1. All disagreements and disputes related to the performance of this Agreement shall be resolved by the Parties through negotiations and, failing that, in court.'),
    ('h', '11. TERM OF THE AGREEMENT'),
    ('p', '11.1. The Agreement enters into force upon its signing and fulfillment of clause 5.1.2; if that clause is not fulfilled, this Agreement is deemed not concluded.'),
    ('p', "11.2. The Agreement is valid until 31.12.2027 from the receipt of the first prepayment to the Contractor's bank account, with the possibility to stop the work at any time."),
    ('h', '12. FINAL PROVISIONS'),
    ('p', '12.1. Amendments and additions to this Agreement are made only by mutual consent of the Parties.'),
    ('p', '12.2. Amendments and additions are executed as a separate written document, which forms an integral part of the Agreement.'),
    ('p', '12.3. In performing this Agreement, the Parties are guided by its terms and the applicable laws of Ukraine.'),
    ('p', '12.4. The Agreement is executed in two counterparts, one for each Party, both having equal legal force.'),
    ('p', "12.5. The Parties have agreed that, for the purpose of performing the Agreement, they will exchange documents in electronic form to confirm the business transactions described therein, using the ME.DOC or VCHASNO system. The Parties create electronic documents in accordance with the Laws of Ukraine “On Electronic Documents and Electronic Document Management”, “On Electronic Trust Services” and other applicable regulations of Ukraine. Electronic documents sent and signed by the Parties with a QES (an advanced electronic signature created using a qualified electronic signature creation device and based on a qualified public key certificate) have full legal force, create rights and obligations for the Parties, may be submitted to court as admissible evidence and are deemed equivalent to paper documents. A Party's signature on an electronic document confirms that Party's participation in executing the document. Confirmation of transmission of electronic documents (sending, receipt, etc.) is deemed legitimate confirmation of the actual delivery and acceptance of such documents by the Parties' authorized persons and requires no further proof. The date of an electronic document is the date of its creation (stated in the preamble), regardless of the date it is signed by the Parties."),
]

# Місяць 1 поділено на 2 рівні за часом етапи (оцінка ~26 год кожен), по €425:
# етап 1 — критична технічна частина (аудит за ~2 тижні, як у КП), етап 2 — семантика, шаблони, мовні версії
# і план впровадження (спирається на результати етапу 1)
STAGE1 = [
    'Analysis of the causes of the traffic decline since 2022 using Google Search Console data: indexing, pages and queries that lost traffic, crawl stats report (including 429 responses to Googlebot); for a site of about 150 million pages - search for patterns among URLs that Google crawled or discovered but did not index. Search Console access is required from the first day',
    "Technical SEO audit of the site (sitemap, canonicals, duplicate pages, redirects of expired auctions, speed of catalogues and categories, rate limiting for search bots, lot markup). Specification for the developer to implement. The crawl covers pages reachable via internal links, at a speed agreed with the Customer's team. Each task in the specification is marked as critical, important or optional",
    'Technical specification for improving the site structure: making the existing artist pages indexable - permanent URLs without parameters, a link from every lot to its artist page, sitemap; permanent URLs for brand and auction house pages with internal links from lots and catalogues; separate category and subcategory pages instead of search pages with parameters',
    "Coordination with WordLift (generative AI optimisation): agreeing with the Customer's team who changes which pages and elements, so that the work does not overlap",
]

STAGE2 = [
    'Keyword research for priority page types - artists, watch brands and models, auction houses, auction categories (English) - 40 groups: the query patterns needed for the page templates',
    "Analysis of competitors' artist and category pages (Invaluable, MutualArt, LiveAuctioneers, the-saleroom). Specification for these page templates: headings, text, upcoming and past lots, prices, similar artists, markup",
    'Optimising template meta tags for lot and artist pages',
    'Specification for language versions of the site (separate URLs with a language code and hreflang) for priority markets agreed with the Customer; forecast of traffic from these markets',
    "Implementation plan by impact: each task is linked to the page type and the share of forecast traffic it affects, so that the Customer's developers start with the changes that give the most",
]

HALF = EUR // 2
CONDITIONS = [
    f"The cost of the Services (work) specified in this Appendix is EUR {EUR} (eight hundred fifty euros) and consists of two stages of equal scope: Stage 1 - EUR {HALF} (four hundred twenty-five euros), Stage 2 - EUR {EUR - HALF} (four hundred twenty-five euros). The report is provided after completion of each stage and/or at the Customer's request.",
    f"The Contractor's services are paid in two payments on the basis of the Contractor's invoices: payment 1 - EUR {HALF}, a prepayment for Stage 1, within 5 (five) banking days after the Parties sign this Appendix and the invoice is issued; payment 2 - EUR {EUR - HALF}, a prepayment for Stage 2, within 5 (five) banking days after the Contractor delivers the results of Stage 1 and issues the invoice.",
    "The term for providing the services (performing the work) of each stage is up to 3 (three) weeks from the payment for that stage under clause 2 of this Appendix.",
    "This Appendix is executed in two counterparts of equal legal force, one for each Party.",
]

CUSTOMER = [
    "LOT-ART",
    "Legal entity: ____________________",
    "Registration No. / Tax ID: ____________________",
    "Address: ____________________",
    "Bank: ____________________",
    "Account (IBAN): ____________________",
    "SWIFT: ____________________",
    f"Website: https://www.{SITE}/",
]


def build():
    ai.CUSTOMER[:] = CUSTOMER  # таблиця реквізитів з AI-договору бере Замовника звідси
    ai.CUSTOMER_SIG = ""  # підписант LOT-ART ще невідомий
    doc = docx.Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2)
    doc.styles["Normal"].font.name, doc.styles["Normal"].font.size = ai.base.FONT, Pt(11)

    write(doc, f"AGREEMENT No. {NUMBER}", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=Pt(14), first=True)
    write(doc, "on the provision of web project informatization services", bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER)
    write(doc, f"Kyiv, {DATE_EN}", bold=True, after=Pt(8))
    write(doc, PREAMBLE, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=Pt(11))
    for kind, text in CONTRACT_BODY:
        if kind == "h":
            p = write(doc, text, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=Pt(11))
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.keep_with_next = True
        else:
            write(doc, text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=Pt(11))
    write(doc, "")
    ai.requisites(doc)

    write(doc, "").add_run().add_break(WD_BREAK.PAGE)
    write(doc, "Appendix 1", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=Pt(12))
    write(doc, f"to Agreement No. {NUMBER} dated {DATE_EN}", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    write(doc, "on the provision of web project informatization services", bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, after=Pt(8))
    write(doc, "I. Work plan for the first period", bold=True, size=Pt(11))
    k = 0
    for title, stage in (("Stage 1", STAGE1), ("Stage 2", STAGE2)):
        write(doc, title, bold=True, size=Pt(11))
        for item in stage:
            k += 1
            write(doc, f"{k}. {item}", align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=Pt(11))
    p = write(doc, "II. Terms of service (performance of work)", bold=True, size=Pt(11))
    p.paragraph_format.space_before = Pt(8)
    for k, item in enumerate(CONDITIONS, 1):
        write(doc, f"{k}. {item}", align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=Pt(11))
    write(doc, "")
    ai.requisites(doc)

    out = ROOT / "output" / f"Agreement_SEO_{SITE}_12-2026.docx"
    doc.save(out)
    print(out)


if __name__ == "__main__":
    build()
