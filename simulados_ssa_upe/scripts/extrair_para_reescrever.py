# -*- coding: utf-8 -*-
"""Extrai os itens do Arthur Dioclecio cujo texto-base está "adaptado" (não é cópia
literal de uma fonte real) num .docx à parte, em ordem, pra ele substituir o texto
por um trecho na íntegra. Mantém item, texto atual, citação, comando e alternativas
intactos — só serve de lista de trabalho; o conteúdo é reinserido no caderno depois
que ele reenviar.
"""
import copy, re, os, sys
from docx import Document
from docx.shared import Pt, Cm, Mm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.opc.part import Part
from docx.opc.packuri import PackURI

BASE = r"C:/davi_sousa_o_mestre/guia_do_pas/simulados_ssa_upe/simulados/simulado_01_ssa1"
SRC = BASE + "/feitos_arrumado/simulado_01_ssa1_ORGANIZADO.docx"

# uso: python extrair_para_reescrever.py <nome_saida_sem_ext> <n1,n2,n3,...>
OUT_NAME = sys.argv[1] if len(sys.argv) > 1 else "dioclecio_trocar_texto_integra"
ITEM_NUMS = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else \
    [8, 16, 18, 19, 30, 31, 33, 37, 38, 39, 40, 41, 43, 44, 45, 54, 60, 72, 78, 83, 84, 87]

doc = Document(SRC)
kids = [c for c in doc.element.body.iterchildren() if c.tag in (qn('w:p'), qn('w:tbl'))]

def ptext(el):
    return ''.join(t.text or '' for t in el.iter(qn('w:t'))) if el.tag == qn('w:p') else ''

# mapeia número do item -> lista de elementos do bloco (do rótulo até o próximo rótulo)
LBL_RE = re.compile(r'■ ITEM (\d+) DO ESPELHO')
blocks = {}
cur_n = None
cur_els = []
for el in kids:
    t = ptext(el)
    m = LBL_RE.match(t) if el.tag == qn('w:p') else None
    if m:
        if cur_n is not None:
            blocks[cur_n] = cur_els
        cur_n = int(m.group(1))
        cur_els = [el]
        continue
    if cur_n is not None:
        cur_els.append(el)
if cur_n is not None:
    blocks[cur_n] = cur_els

missing = [n for n in ITEM_NUMS if n not in blocks]
if missing:
    raise SystemExit(f"itens nao encontrados no ORGANIZADO: {missing}")

# ---------------------------------------------------------------- documento de saída
out = Document()
normal = out.styles['Normal']
normal.font.name = 'Arial'; normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
pf = normal.paragraph_format; pf.space_after = Pt(0); pf.line_spacing = 1.0
sec = out.sections[0]
sec.page_height = Mm(297); sec.page_width = Mm(210)
sec.top_margin = Cm(2); sec.bottom_margin = Cm(2); sec.left_margin = Cm(2); sec.right_margin = Cm(2)

PPR_ORDER = ['w:pStyle','w:keepNext','w:keepLines','w:pageBreakBefore','w:framePr','w:widowControl',
 'w:numPr','w:suppressLineNumbers','w:pBdr','w:shd','w:tabs','w:suppressAutoHyphens','w:kinsoku',
 'w:wordWrap','w:overflowPunct','w:topLinePunct','w:autoSpaceDE','w:autoSpaceDN','w:bidi',
 'w:adjustRightInd','w:snapToGrid','w:spacing','w:ind','w:contextualSpacing','w:mirrorIndents',
 'w:suppressOverlap','w:jc','w:textDirection','w:textAlignment','w:outlineLvl','w:rPr','w:sectPr']

def _ordered_child(parent, tag, order):
    ex = parent.find(qn(tag))
    if ex is not None: return ex
    el = OxmlElement(tag); idx = order.index(tag)
    for c in parent:
        ct = 'w:' + c.tag.split('}')[-1]
        if ct in order and order.index(ct) > idx:
            c.addprevious(el); return el
    parent.append(el); return el

def get_pPr(el):
    pPr = el.find(qn('w:pPr'))
    if pPr is None: pPr = OxmlElement('w:pPr'); el.insert(0, pPr)
    return pPr

def pPr_child(el, tag): return _ordered_child(get_pPr(el), tag, PPR_ORDER)

R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
IMG_RT = RT.IMAGE
CT_EXT = {'image/png':'png','image/jpeg':'jpg','image/svg+xml':'svg','image/gif':'gif',
          'image/x-emf':'emf','image/x-wmf':'wmf','image/tiff':'tiff','image/bmp':'bmp'}
_uid = [3000]; _imgn = [0]; _cache = {}

def add_image(rel):
    blob = rel.target_part.blob; h = hash(blob)
    if h in _cache: return _cache[h]
    ct = rel.target_part.content_type
    ext = CT_EXT.get(ct, (rel.target_part.partname.ext or '.bin').lstrip('.'))
    _imgn[0] += 1; uri = PackURI('/word/media/img%03d.%s' % (_imgn[0], ext))
    part = Part(uri, ct, blob, out.part.package)
    rid = out.part.relate_to(part, RT.IMAGE); _cache[h] = rid; return rid

def remap(el, src_doc):
    sp = src_doc.part
    for e in el.iter():
        if e.tag == qn('wp:docPr'): _uid[0] += 1; e.set('id', str(_uid[0]))
        if e.tag == qn('pic:cNvPr'): _uid[0] += 1; e.set('id', str(_uid[0]))
        for k in list(e.attrib.keys()):
            if k.startswith('{' + R_NS + '}'):
                rel = sp.rels[e.attrib[k]]
                if rel.reltype == IMG_RT and not rel.is_external: nr = add_image(rel)
                elif rel.is_external: nr = out.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
                else: nr = out.part.relate_to(rel.target_part, rel.reltype)
                e.attrib[k] = nr

body = out.element.body
sectPr = body.find(qn('w:sectPr'))
def emit(el): sectPr.addprevious(el)

def add_run_to(p, text, bold=False, size=11, color=None, italic=False):
    r = OxmlElement('w:r'); rpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'): rf.set(qn(a), 'Arial')
    rpr.append(rf)
    if bold: rpr.append(OxmlElement('w:b'))
    if italic: rpr.append(OxmlElement('w:i'))
    if color:
        c = OxmlElement('w:color'); c.set(qn('w:val'), color); rpr.append(c)
    for tag in ('w:sz', 'w:szCs'):
        e = OxmlElement(tag); e.set(qn('w:val'), str(int(size * 2))); rpr.append(e)
    r.append(rpr)
    t = OxmlElement('w:t'); t.set(qn('xml:space'), 'preserve'); t.text = text; r.append(t)
    p.append(r); return r

first = True
for n in ITEM_NUMS:
    note = OxmlElement('w:p')
    if not first:
        pPr_child(note, 'w:pageBreakBefore')
    first = False
    add_run_to(note, '>>> SUBSTITUIR O TEXTO-BASE DESTE ITEM POR TRECHO NA ÍNTEGRA (fonte real, sem adaptação) <<<',
               bold=True, size=11, color='C00000')
    emit(note)
    note2 = OxmlElement('w:p')
    add_run_to(note2, '(o texto novo precisa continuar fazendo sentido com o comando e as alternativas, e não pode entregar a resposta no próprio texto)',
               bold=True, size=10, italic=True, color='C00000')
    emit(note2)
    for el in blocks[n]:
        ne = copy.deepcopy(el)
        remap(ne, doc)
        emit(ne)

os.makedirs(BASE + "/pendentes_reescrita", exist_ok=True)
outpath = BASE + "/pendentes_reescrita/%s.docx" % OUT_NAME
try:
    out.save(outpath)
except PermissionError:
    outpath = BASE + "/pendentes_reescrita/%s_NOVO.docx" % OUT_NAME
    out.save(outpath)
print("SALVO:", outpath, "| itens:", len(ITEM_NUMS))
