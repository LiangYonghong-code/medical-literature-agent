"""Generate editable Word reading cards in memory; no files or shared user state."""
from io import BytesIO
import json
import re

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Pt, RGBColor


def _text(value) -> str:
    # XML 1.0 forbids control characters even when escaped; retain visible text.
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", "\ufffd", str(value if value is not None else ""))


def _link(doc, pmid):
    pmid = str(pmid)
    if not re.fullmatch(r"[1-9]\d{0,8}", pmid):
        return
    url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
    paragraph = doc.add_paragraph()
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    props.append(color)
    run.append(props)
    text = OxmlElement("w:t")
    text.text = f"PubMed {pmid}  {url}"
    run.append(text)
    link.append(run)
    paragraph._p.append(link)


def reading_card_docx(card: dict) -> bytes:
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.top_margin = section.bottom_margin = Inches(.75)
    section.left_margin = section.right_margin = Inches(.8)
    for name, size in (("Normal", 11), ("Title", 22), ("Heading 1", 15), ("Heading 2", 12)):
        style = doc.styles[name]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        style.paragraph_format.space_after = Pt(7)
        style.paragraph_format.line_spacing = 1.12
    doc.core_properties.title = _text(card.get("title") or "Literature reading card")
    doc.core_properties.author = "Literature Evidence Reading Assistant"
    doc.core_properties.last_modified_by = "Literature Evidence Reading Assistant"

    def body(value):
        # Separate real newlines into paragraphs so long notes can paginate normally.
        for line in _text(value).split("\n"):
            doc.add_paragraph(line)

    def labeled(label, value):
        p = doc.add_paragraph()
        p.add_run(label + ": ").bold = True
        p.add_run(_text(value))

    def heading(title, value=None):
        doc.add_heading(title, 1)
        if value is not None:
            body(value)

    library = card.get("library") or {}
    doc.add_paragraph("Literature reading card", "Title")
    body(card.get("title"))
    body("A reading record containing the original AI answer, selected evidence and your notes. "
         "For literature learning only. Citation and verbatim checks do not establish scientific claim support.")
    labeled("Saved at UTC", card.get("saved_at"))
    labeled("Library", library.get("name", "Library not recorded (legacy result)"))
    if library:
        labeled("Usable abstracts", library.get("abstract_count", "Unknown"))
    heading("Reading question", card.get("question"))
    heading("Original AI answer", card.get("answer"))
    labeled("Model status", card.get("answer_status"))
    labeled("Program checks", card.get("validation_status"))
    heading("Selected evidence")
    body("This is your selected subset, not all support for the answer. Selection is not verification.")
    if not card.get("evidence"):
        body("No evidence selected.")
    for item in card.get("evidence", []):
        ev = item["entry"]
        doc.add_heading(f"Evidence {ev.get('evidence_id') or item['index'] + 1}", 2)
        body(ev.get("title") or "Untitled")
        labeled("Verbatim check", item.get("check"))
        labeled("Answer binding check", item.get("binding_check", "binding_unknown"))
        for quote in ev.get("answer_quotes") or []:
            labeled("Linked answer passage", quote)
        if not ev.get("answer_quotes"):
            body("No answer binding recorded.")
        if ev.get("result"):
            labeled("Legacy model summary (not an answer binding)", ev["result"])
        labeled("Evidence role (model assigned)", ev.get("evidence_role"))
        labeled("Original evidence", ev.get("evidence_sentence"))
        _link(doc, ev.get("pmid"))
        for key in ("pmid", "year", "study_type", "species_or_population", "intervention",
                    "dose", "dose_unit", "route", "duration", "endpoint", "result_direction",
                    "evidence_id", "source_span", "limitations"):
            if ev.get(key) is not None and ev.get(key) != "":
                labeled(key.replace("_", " ").capitalize(), ev[key])
    heading("My notes and questions", card.get("notes") or "No notes added.")
    heading("Answer citation index")
    body("Links reflect IDs in the answer. See validation records for source validity.")
    for pmid in card.get("answer_pmids", []):
        _link(doc, pmid)
    if card.get("sources"):
        heading("Source metadata")
        for source in card["sources"]:
            body(source.get("title"))
            labeled("PMID", source.get("pmid"))
            if source.get("doi"):
                labeled("DOI", source["doi"])
            if source.get("journal") or source.get("year"):
                body(f"{source.get('journal', '')} {source.get('year', '')}".strip())
    if card.get("source_warnings"):
        heading("Source completeness notices")
        body("These abstracts are explicitly marked as truncated. Verbatim checks do not establish completeness.")
        for pmid, warning in card["source_warnings"].items():
            labeled(f"PMID {pmid}", warning)
    heading("Limitations and disclaimer")
    body(card.get("limitations"))
    body(card.get("disclaimer"))
    doc.add_page_break()
    heading("Verification and library record")
    body("Technical records retained for traceability. Automated checks do not replace professional review.")
    for label, key in (("Validation records", "checks"), ("Retrieval configuration", "retrieval_config"),
                       ("Library snapshot", "library")):
        doc.add_heading(label, 2)
        for line in json.dumps(card.get(key) or {}, ensure_ascii=False, indent=2).splitlines():
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1
            p.add_run(_text(line)).font.size = Pt(9)
    output = BytesIO()
    doc.save(output)
    return output.getvalue()
