"""Render the saved-source reference handbook without altering index inputs."""
from pathlib import Path
from html import escape
import glob
import json
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak, LongTable,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'documentation'
book = json.loads((OUT / 'handbook.json').read_text())
catalog = json.loads((OUT / 'source_catalogue.json').read_text())
sources = {r['source_key']: r for r in catalog}
font_dirs = glob.glob('/opt/anaconda3/lib/python*/site-packages/matplotlib/mpl-data/fonts/ttf')
if font_dirs:
    fonts = Path(font_dirs[0])
    for name, file in [('Body', 'DejaVuSerif.ttf'), ('BodyBold', 'DejaVuSerif-Bold.ttf'),
                       ('Sans', 'DejaVuSans.ttf'), ('SansBold', 'DejaVuSans-Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name, str(fonts / file)))
    pdfmetrics.registerFontFamily('Body', normal='Body', bold='BodyBold', italic='Body', boldItalic='BodyBold')
    pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='SansBold', italic='Sans', boldItalic='SansBold')
else:
    for name, standard in [('Body', 'Times-Roman'), ('BodyBold', 'Times-Bold'),
                           ('Sans', 'Helvetica'), ('SansBold', 'Helvetica-Bold')]:
        pdfmetrics.registerFont(pdfmetrics.Font(name, standard, 'WinAnsiEncoding'))

NAVY = colors.HexColor('#19364a')
PALE = colors.HexColor('#edf2f5')
GREY = colors.HexColor('#52616b')
WIDTH = A4[0] - 88
styles = getSampleStyleSheet()
styles.add(ParagraphStyle('Text', fontName='Body', fontSize=9, leading=12.8, spaceAfter=7,
                          splitLongWords=True))
styles.add(ParagraphStyle('TitleSBII', fontName='BodyBold', fontSize=26, leading=32,
                          textColor=NAVY, spaceAfter=18))
styles.add(ParagraphStyle('Chapter', fontName='SansBold', fontSize=19, leading=24,
                          textColor=NAVY, spaceAfter=16, keepWithNext=True))
styles.add(ParagraphStyle('SectionSBII', fontName='SansBold', fontSize=12, leading=16,
                          textColor=NAVY, spaceBefore=13, spaceAfter=8, keepWithNext=True))
styles.add(ParagraphStyle('Card', fontName='SansBold', fontSize=9.4, leading=13,
                          textColor=NAVY, spaceBefore=10, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle('Cell', fontName='Sans', fontSize=7.5, leading=10.5,
                          splitLongWords=True, spaceAfter=0))
styles.add(ParagraphStyle('CellHead', parent=styles['Cell'], fontName='SansBold'))
styles.add(ParagraphStyle('Source', fontName='Sans', fontSize=7.8, leading=11,
                          textColor=GREY, spaceAfter=7, splitLongWords=True))
styles.add(ParagraphStyle('TOCEntry', fontName='Sans', fontSize=10, leading=15,
                          spaceBefore=4, leftIndent=10, firstLineIndent=-10))


def p(text, style='Text', markup=False):
    text = str(text or '').replace('\x00', '')
    return Paragraph(text if markup else escape(text), styles[style])


class Handbook(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if hasattr(flowable, 'bookmark'):
            key = flowable.bookmark
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(), key, level=0, closed=True)
            self.notify('TOCEntry', (0, flowable.getPlainText(), self.page, key))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#cbd5dd'))
    canvas.line(44, 35, A4[0]-44, 35)
    canvas.setFont('Sans', 7)
    canvas.setFillColor(GREY)
    canvas.drawString(44, 23, 'SBII | Sources and construction | 2010-2025 | Saved-evidence reference')
    canvas.drawRightString(A4[0]-44, 23, str(doc.page))
    canvas.restoreState()


def chapter(title, key):
    h = p(title, 'Chapter')
    h.bookmark = key
    return [PageBreak(), h]


def table_flow(t):
    headers, rows = t['headers'], t['rows']
    if not rows:
        return []
    # Long candidate narratives are more legible as records than narrow table cells.
    if 'Conditions / coding reason' in headers:
        out = []
        for row in rows:
            out.append(p(str(row[0]), 'Card'))
            out.extend(p(f'{h}: {v}') for h, v in zip(headers[1:], row[1:]) if str(v).strip())
        return out
    n = len(headers)
    if n == 9:
        weights = [0.085] + [0.096]*6 + [0.17, 0.169]
    elif n == 4:
        weights = [0.13, 0.65, 0.10, 0.12]
    elif n == 3 and headers[0] == 'Years':
        weights = [0.13, 0.76, 0.11]
    elif n == 3:
        weights = [0.21, 0.40, 0.39]
    else:
        weights = [1/n]*n
    grid = [[p(v, 'CellHead') for v in headers]] + [[p(v, 'Cell') for v in row] for row in rows]
    t = LongTable(grid, colWidths=[WIDTH*w/sum(weights) for w in weights], repeatRows=1,
                  hAlign='LEFT', splitByRow=True)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), PALE),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LINEBELOW', (0, 0), (-1, 0), .6, NAVY),
        ('LINEBELOW', (0, 1), (-1, -1), .25, colors.HexColor('#d7dfe4')),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    return [t, Spacer(1, 9)]


def source_links(keys):
    if not keys:
        return []
    refs = []
    for key in keys:
        r = sources[key]
        title = ' / '.join(r['titles']) or r['host'] + ' [title not recorded]'
        refs.append(f'<link href="#{key}" color="#174f7e">{key}</link>: {escape(title)}')
    return [p('Source bundle: ' + '<br/>'.join(refs), 'Source', markup=True)]


def section_flow(sec):
    out = [p(sec['title'], 'SectionSBII')]
    out.extend(p(text) for text in sec['paragraphs'])
    for t in sec['tables']:
        out.extend(table_flow(t))
    for card in sec['cards']:
        out.append(p(card['title'], 'Card'))
        out.extend(p(text) for text in card['paragraphs'])
        out.extend(source_links(card['sources']))
    return out


story = [Spacer(1, 65), p(book['title'], 'TitleSBII'), p(book['author']), p(book['version']),
         Spacer(1, 25), p('Country-by-country legal sources, annual inputs, coding decisions and cross-country comparability', 'SectionSBII'),
         p('Corporate-compatible baseline and broader legal-form extension'),
         p('31 countries | 2010-2025 | Six components | 8,928 annual parameter records'),
         Spacer(1, 18),
         p('This is a detailed reference companion, not a replacement manuscript. It records the evidence already saved for the released index. It does not imply a new independent verification of every legal rule.'),
         p('Every finite released component is reproduced from its documented inputs. Unknown broader-scope values remain unknown. Missing source metadata is explicitly identified.'),
         p('Use PDF bookmarks or the contents to select a country. Source keys link to the catalogue at the end. The HTML companion and CSV files provide searchable record-level access.'),
         PageBreak(), p('Contents', 'Chapter')]
toc = TableOfContents()
toc.levelStyles = [styles['TOCEntry']]
story.append(toc)
story.extend(chapter('Construction and comparability', 'methods'))
for sec in book['common']:
    story.extend(section_flow(sec))
for country in book['countries']:
    story.extend(chapter(country['title'], country['iso3']))
    for sec in country['sections']:
        story.extend(section_flow(sec))
story.extend(chapter('Source catalogue', 'source-catalogue'))
story.extend([
    p('Each entry identifies one exact URL. Titles, locators and access dates are copied from saved registers. Multiple locators can concern different uses of the same document; they do not all support every linked input.'),
    p('Source keys in the country chapters link here. Click the source link to open the original URL. The HTML catalogue additionally retains saved evidence summaries, access methods and registry origin. A link is not a statement that the page was freshly retrieved or that a current consolidation establishes every historical year.'),
])
for r in catalog:
    key = r['source_key']
    story.append(p(f'<a name="{key}"/>{key}', 'Card', markup=True))
    title = ' | '.join(r['titles']) or 'Title not recorded in the matched structured register'
    story.append(p(title))
    story.append(p(f'<link href="{escape(r["url"], quote=True)}" color="#174f7e">Original source: {escape(r["host"])}</link> | Countries: {escape(r["countries"])}', 'Source', markup=True))
    for field, label in [('locators', 'Saved locator'), ('recorded_access_dates', 'Recorded access/check dates'),
                         ('original_source_ids', 'Original source IDs')]:
        story.append(p(label + ': ' + (' | '.join(r[field]) or 'Not recorded'), 'Source'))

output = OUT / 'SBII_Source_and_Construction_Handbook.pdf'
doc = Handbook(str(output), pagesize=A4, leftMargin=44, rightMargin=44, topMargin=44,
               bottomMargin=47, title=book['title'], author='Alessandro Chiari',
               subject='Saved-source audit trail and construction of both SBII versions')
doc.addPageTemplates(PageTemplate(id='body', frames=[Frame(44, 47, WIDTH, A4[1]-91,
                                                          leftPadding=0, rightPadding=0,
                                                          topPadding=0, bottomPadding=0)],
                                 onPage=footer))
doc.multiBuild(story)
print(output)
