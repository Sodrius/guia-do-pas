# -*- coding: utf-8 -*-
"""Junta os itens recebidos dos criadores num único .docx, na ordem da planilha mestra.

NÃO formata: só concatena o conteúdo bruto de cada item, com um rótulo em negrito
identificando qual item do espelho é, e quebra de página entre itens.
O gabarito sai só no JSON à parte.

O mapeamento arquivo -> item mestre fica em JOBS e é ajustado a cada lote novo.
"""
import copy, re, json, hashlib, os, unicodedata
from docx import Document
from docx.shared import Pt, Cm, Mm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.opc.part import Part
from docx.opc.packuri import PackURI

BASE = r"C:/davi_sousa_o_mestre/guia_do_pas/simulados_ssa_upe/simulados/simulado_01_ssa1"
SRC = BASE + "/feitos_bagunçado"
OUT_DOCX = BASE + "/feitos_arrumado/simulado_01_ssa1_ORGANIZADO_CORRIGIDO.docx"
OUT_GAB = BASE + "/feitos_arrumado/GABARITO_simulado_01_CORRIGIDO.json"
OUT_REL = BASE + "/feitos_arrumado/RELATORIO_simulado_01_CORRIGIDO.txt"
# snapshot da aba SIMULADO 1 da planilha mestra (linhas na ordem oficial)
ROWS = BASE + "/planilha_mestra_sim1.json"
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
IMG_RT = RT.IMAGE
CT_EXT = {'image/png':'png','image/jpeg':'jpg','image/svg+xml':'svg','image/gif':'gif',
          'image/x-emf':'emf','image/x-wmf':'wmf','image/tiff':'tiff','image/bmp':'bmp'}

# ---------------------------------------------------------------- planilha mestra
# linhas na ordem da aba SIMULADO 1: [ID, prova, n, print, matéria, conteúdo, ideia, obra, ...]
rows = json.load(open(ROWS, encoding="utf-8"))
INFO = {i: {'id': r[0], 'n': int(r[2]), 'materia': r[4], 'conteudo': r[5]}
        for i, r in enumerate(rows)}

def row_of(n, materia=None):
    """Índice da linha da planilha para o item n (matéria só é precisa nos 20-23 ING/ESP)."""
    cand = [i for i, v in INFO.items() if v['n'] == n and (materia is None or v['materia'] == materia)]
    assert len(cand) == 1, (n, materia, cand)
    return cand[0]

ING = lambda n: row_of(n, 'Inglês')
ESP = lambda n: row_of(n, 'Espanhol')
M   = lambda n: row_of(n)

# ---------------------------------------------------------------- mapeamento
# arquivo -> [(índice do elemento onde o item começa, linha da planilha)]
JOBS = {
 # Arthur Dioclecio — 1º lote
 "itens_arthur.docx": [(1,M(1)),(11,M(2)),(18,M(52)),(30,M(53)),(38,M(60)),(53,M(59)),
                       (63,M(72)),(75,M(5)),(86,M(6)),(97,M(12)),(109,M(13)),(120,M(88))],
 # Arthur Dioclecio — 2º lote (arquivo já rotulado "Espelho NN")
 "Questoes_17_PRONTO_PARA_ENTREGA (2).docx": [
      (0,M(30)),(10,M(31)),(21,M(32)),(32,M(33)),(43,M(34)),(52,M(35)),(63,M(36)),
      (71,M(37)),(81,M(38)),(99,M(39)),(116,M(40)),(126,M(41)),(137,M(42)),(147,M(43)),
      (159,M(44)),(169,M(83)),(179,M(87))],
 # Luiz Pedro
 "itens_LP.docx": [(1,M(3)),(30,M(4)),(58,M(15)),(69,M(17)),(81,M(28))],
 "Itens_LP (2).docx": [(0,M(46)),(12,M(47))],
 # o item de índice 28 (gráfico, achar lei de formação f(x)=a·b^x a partir de dois
 # pontos) é modelagem a partir de dados, não o item oficial de "Função exponencial"
 # — o usuário confirmou que o Q49 real é o "Questão 49_1.docx" (decaimento exponencial
 # de temperatura); este vai para Q67 (Modelagem com funções)
 "SSA1_questoes_bloco2 (1).docx": [(1,M(64)),(10,M(65)),(21,M(66)),(28,M(67)),
                                   (39,ING(20)),(52,ING(21)),(59,ING(22)),(66,ING(23))],
 "SSA1_questoes_matematica_biologia (3).docx": [(1,M(56)),(11,M(57)),(18,M(58)),
                                                (26,M(81)),(36,M(90))],
 # Gabriel Barros
 "questoes-espelho-ssa-upe.docx": [(0,M(10)),(20,M(11)),(27,M(24)),(50,M(25)),(62,M(79))],
 # Mariana Kaori
 "item_marikaori.docx": [(0,M(68))],
 # Aline Yume (parágrafos "71" / "73" identificam o item)
 "Documento sem título (2) (1).docx": [(0,M(71)),(32,M(73))],
 # Bianca
 "Questão 48.docx": [(0,M(48))],
 # Júlia Mai
 "questão50 (3).docx": [(0,M(50))],
 "questão51 (2).docx": [(0,M(51))],
 # Ian Bicudo
 "questão70 (1) (2) (1) (2) (1).docx": [(0,M(70))],
 # Iago Cardoso
 "fisica_leis-de-newton_q30_v3 (1).docx": [(0,M(80))],
 "fisica_referencial-nao-inercial_q35 (1).docx": [(0,M(75))],
 "espanhol_lingua-estrangeira (1).docx": [(0,ESP(20)),(17,ESP(21)),(22,ESP(22)),(31,ESP(23))],
 # Arthur Dioclecio — 3º lote (revisado; rótulos internos "Espelho NN" conferidos
 # contra matéria+conteúdo+observação+elaborador da planilha. Só o rótulo "Espelho 17"
 # (calistenia/treinamento) diverge — Q17 já tinha sido preenchido por Luiz Pedro
 # (Ginástica), então esse item vai por conteúdo pra Q16 (mesmo a planilha listando
 # Luiz Pedro como elaborador de Q16 — sinalizar isso pro usuário). Os rótulos 18/19
 # (e-sports / estética esportiva) batem exatamente com a observação de Q18 ("e-sport")
 # e o elaborador de Q19, então ficam como o próprio Dioclecio rotulou. O rótulo
 # "Espelho 55" também está certo: a observação de Q55 ("condição de existência de
 # função, se x for real...") descreve exatamente o item do domínio da função composta.
 "Itens_Dioclecio_revisados.docx": [
      (0,M(7)),(15,M(8)),(30,M(9)),(40,M(14)),(58,M(29)),(74,M(45)),(90,M(54)),
      (106,M(82)),(118,M(84)),(136,M(85)),(147,M(86)),(157,M(16)),(172,M(18)),
      (184,M(19)),(200,M(26)),(214,M(27)),(224,M(55)),(235,M(76)),(248,M(77)),
      (264,M(78)),(278,M(89))],
 # Mariana Kaori — 2º lote (ela mesma corrigiu o rótulo interno do item de bombas de "3" para
 # "63" nesta versão — o problema é fundamentalmente um cálculo de volume, então confirma Q63,
 # não Q55 como eu tinha suposto pelo conteúdo antes dela rotular)
 "QUESTÕES- MARI.docx": [(0,M(69)),(15,M(61)),(33,M(62)),(57,M(63))],
 # Ian Bicudo — item de física básica
 "questão74.docx": [(0,M(74))],
 # Bianca — item de função exponencial (decaimento de temperatura), confirmado pelo usuário
 "Questão 49_1.docx": [(0,M(49))],
}

# ---------------------------------------------------------------- limpeza
KNOWN_HEADERS = {"LINGUAGENS E SUAS TECNOLOGIAS","Língua Portuguesa","Educação Física","Geografia",
 "Matemática","História","Arte","Biologia","Física","Química","Sociologia","Filosofia",
 "Inglês","Espanhol","Língua estrangeira"}
STEM_RE = re.compile(r'^\s*(Quest[ãa]o\s+)?\d+\s*[\.\-\u2013\)]\s*')
ESPELHO_RE = re.compile(r'^\s*Espelho\s+\d+\s*$', re.I)   # rótulo interno do criador
SONUM_RE = re.compile(r'^\s*\d{1,3}\s*$')                 # parágrafo que é só o número do item
BLOCK_STOP = re.compile(r'^\s*(GABARITOS?\b|Quest[ãa]o\s+\d+\s*[-–]\s*alternativa|Resolu[çc][ãa]o\b|Coment[áa]rio\b)', re.I)
ALT_POS_RE = re.compile(r'(?:(?<=^)|(?<=[\s\.\,\;\)]))([a-eA-E])\)')
MARK_RE = re.compile(r'\(\s*(?:C|Correta|Correto|CORRETA|Gabarito|GABARITO)\s*\)'
                     r'|[-\u2013]\s*GABARITO\b'
                     r'|\sC(?=\s*$|\s*[a-e]\))')
# gabaritos que só vêm em chave separada (linha da planilha -> letra)
# Q69 (Mari): gabarito vem dentro de uma tabela — detect_gab só varre parágrafos
# resolvidos manualmente (o script não detecta gabarito quando a marcação some, as
# alternativas são fórmulas/tabelas, ou o criador não marcou nada) — resolvidos por mim
# a partir do enunciado de cada item, conferidos passo a passo:
MANUAL_GAB = {
    M(69): 'a',  # enzima em tabela: Hidrolases = digestão intracelular/autofagia
    M(46): 'd',  # PG ~1,7x/ano; 2023=37,6 GW; 37,6*1,7^3 ≈ 185 GW
    M(47): 'b',  # carro 9h-16h = 7h estacionado: 12,50+3,80*3+2,50*2 = 28,90
    M(49): 'a',  # T=T0*(1/2)^(t/k); t=2->T0/4 dá k=1; T0/32=(1/2)^5 -> t=5
    M(50): 'a',  # cilindro 14x32cm=19712cm3 /200cm3=98,56->98 (sem derramar); 27dm3/0,2dm3=135
    M(51): 'c',  # planta: 6,8m x 11,4m (paredes ext. 0,3 + int. 0,2 somadas) = 77,52m² * R$60 = 4.651,20
    M(70): 'a',  # robô no telhado 37°: F entre mg.senθ-μmg.cosθ=20N e mg.senθ+μmg.cosθ=100N
    M(74): 'c',  # resultante (3,4,12)×10⁻⁶ N -> módulo 13×10⁻⁶ = 1,3×10⁻⁵ N
    M(75): 'b',  # trem acelera 2,0 m/s²; μ_min = a/g = 0,2
    M(80): 'd',  # elevador sobe com a=2,0 m/s²: N = m(g+a) = 50*12 = 600 N
}

def body_children(doc):
    return [c for c in doc.element.body.iterchildren() if c.tag in (qn('w:p'), qn('w:tbl'))]
def is_p(el): return el.tag == qn('w:p')
def has_img(el): return el.find('.//'+qn('w:drawing')) is not None
def ptext(el):
    return '' if not is_p(el) else ''.join(t.text or '' for t in el.iter(qn('w:t')))
def is_empty_p(el):
    return is_p(el) and not has_img(el) and ptext(el).strip()==''

def drop_lead(el):
    """Remove a numeração interna do criador do começo do parágrafo."""
    ts=list(el.iter(qn('w:t')))
    if not ts: return
    m=STEM_RE.match(''.join(t.text or '' for t in ts))
    if not m: return
    rem=m.end()
    for t in ts:
        s=t.text or ''
        if rem<=0: break
        if len(s)<=rem: rem-=len(s); t.text=''
        else: t.text=s[rem:]; rem=0

# ---------------------------------------------------------------- extração
questions=[]
def find_file(fname):
    """Resolve fname em SRC ou SRC/implementados tolerando NFC/NFD (arquivos vindos de Mac)."""
    target = unicodedata.normalize('NFC', fname)
    for d in (SRC, os.path.join(SRC, "implementados")):
        if not os.path.isdir(d): continue
        for n in os.listdir(d):
            if unicodedata.normalize('NFC', n) == target:
                return os.path.join(d, n)
    raise FileNotFoundError(fname)

for fname, jobs in JOBS.items():
    path = find_file(fname)
    doc = Document(path)
    kids = body_children(doc); n=len(kids)
    for i,(start,row) in enumerate(jobs):
        end = jobs[i+1][0] if i+1 < len(jobs) else n
        block=[el for el in kids[start:end]
               if not (is_p(el) and (ptext(el).strip() in KNOWN_HEADERS
                                     or ESPELHO_RE.match(ptext(el))))]
        for _i,_el in enumerate(block):
            if is_p(_el) and BLOCK_STOP.match(ptext(_el)): block=block[:_i]; break
        while block and is_empty_p(block[0]): block.pop(0)
        # parágrafo que é só o número do item (ex.: "71")
        while block and is_p(block[0]) and not has_img(block[0]) and SONUM_RE.match(ptext(block[0])):
            block.pop(0)
        while block and is_empty_p(block[0]): block.pop(0)
        # tira a numeração interna do primeiro enunciado
        for el in block:
            if is_p(el) and STEM_RE.match(ptext(el)):
                drop_lead(el); break
        block=[el for el in block if not is_empty_p(el)]
        questions.append({'row':row,'doc':doc,'block':block,'src':fname})
questions.sort(key=lambda q:q['row'])

# ---------------------------------------------------------------- documento de saída
out = Document()
normal = out.styles['Normal']
normal.font.name = 'Arial'; normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn('w:eastAsia'),'Arial')
pf = normal.paragraph_format; pf.space_after = Pt(0); pf.line_spacing = 1.0
sec = out.sections[0]
sec.page_height = Mm(297); sec.page_width = Mm(210)
sec.top_margin=Cm(2); sec.bottom_margin=Cm(2); sec.left_margin=Cm(2); sec.right_margin=Cm(2)

PPR_ORDER=['w:pStyle','w:keepNext','w:keepLines','w:pageBreakBefore','w:framePr','w:widowControl',
 'w:numPr','w:suppressLineNumbers','w:pBdr','w:shd','w:tabs','w:suppressAutoHyphens','w:kinsoku',
 'w:wordWrap','w:overflowPunct','w:topLinePunct','w:autoSpaceDE','w:autoSpaceDN','w:bidi',
 'w:adjustRightInd','w:snapToGrid','w:spacing','w:ind','w:contextualSpacing','w:mirrorIndents',
 'w:suppressOverlap','w:jc','w:textDirection','w:textAlignment','w:outlineLvl','w:rPr','w:sectPr']

def _ordered_child(parent, tag, order):
    ex=parent.find(qn(tag))
    if ex is not None: return ex
    el=OxmlElement(tag); idx=order.index(tag)
    for c in parent:
        ct='w:'+c.tag.split('}')[-1]
        if ct in order and order.index(ct)>idx:
            c.addprevious(el); return el
    parent.append(el); return el

def get_pPr(el):
    pPr=el.find(qn('w:pPr'))
    if pPr is None: pPr=OxmlElement('w:pPr'); el.insert(0,pPr)
    return pPr
def pPr_child(el, tag): return _ordered_child(get_pPr(el), tag, PPR_ORDER)

# ---- imagens + remap de relacionamentos
_uid=[2000]; _imgn=[0]; _cache={}
def add_image(rel):
    blob=rel.target_part.blob; h=hashlib.sha1(blob).hexdigest()
    if h in _cache: return _cache[h]
    ct=rel.target_part.content_type; ext=CT_EXT.get(ct,(rel.target_part.partname.ext or '.bin').lstrip('.'))
    _imgn[0]+=1; uri=PackURI('/word/media/img%03d.%s'%(_imgn[0],ext))
    part=Part(uri,ct,blob,out.part.package)
    rid=out.part.relate_to(part,RT.IMAGE); _cache[h]=rid; return rid
def remap(el, src_doc):
    sp=src_doc.part
    for e in el.iter():
        if e.tag==qn('wp:docPr'): _uid[0]+=1; e.set('id',str(_uid[0]))
        if e.tag==qn('pic:cNvPr'): _uid[0]+=1; e.set('id',str(_uid[0]))
        for k in list(e.attrib.keys()):
            if k.startswith('{'+R_NS+'}'):
                rel=sp.rels[e.attrib[k]]
                if rel.reltype==IMG_RT and not rel.is_external: nr=add_image(rel)
                elif rel.is_external: nr=out.part.relate_to(rel.target_ref,rel.reltype,is_external=True)
                else: nr=out.part.relate_to(rel.target_part,rel.reltype)
                e.attrib[k]=nr

MAXW_EMU = int(15.2*360000)
def normalize_drawings(el):
    """Toda imagem vira inline e é escalada só para caber na página (senão vaza)."""
    for drawing in el.findall('.//'+qn('w:drawing')):
        inner=drawing.find(qn('wp:anchor'))
        if inner is None: inner=drawing.find(qn('wp:inline'))
        if inner is None: continue
        graphic=inner.find(qn('a:graphic'))
        if graphic is None: continue
        extent=inner.find(qn('wp:extent'))
        cx=cy=None
        if extent is not None:
            try: cx=int(extent.get('cx')); cy=int(extent.get('cy'))
            except: pass
        if cx and cy and cx>MAXW_EMU:
            sc=MAXW_EMU/cx; ncx=int(cx*sc); ncy=int(cy*sc)
        elif cx and cy: ncx,ncy=cx,cy
        else: ncx=ncy=None
        graphic=copy.deepcopy(graphic)
        if ncx:
            for aext in graphic.findall('.//'+qn('a:ext')):
                aext.set('cx',str(ncx)); aext.set('cy',str(ncy))
        _uid[0]+=1
        inline=OxmlElement('wp:inline')
        for a in ('distT','distB','distL','distR'): inline.set(a,'0')
        if ncx:
            ext=OxmlElement('wp:extent'); ext.set('cx',str(ncx)); ext.set('cy',str(ncy)); inline.append(ext)
        eff=OxmlElement('wp:effectExtent')
        for a in ('l','t','r','b'): eff.set(a,'0')
        inline.append(eff)
        dp=OxmlElement('wp:docPr'); dp.set('id',str(_uid[0])); dp.set('name','img%d'%_uid[0]); inline.append(dp)
        inline.append(OxmlElement('wp:cNvGraphicFramePr'))
        inline.append(graphic)
        drawing.remove(inner); drawing.append(inline)

body=out.element.body
sectPr=body.find(qn('w:sectPr'))
def emit(el): sectPr.addprevious(el)

def add_run_to(p, text, bold=False, size=11, color=None):
    r=OxmlElement('w:r'); rpr=OxmlElement('w:rPr')
    rf=OxmlElement('w:rFonts')
    for a in ('w:ascii','w:hAnsi','w:cs'): rf.set(qn(a),'Arial')
    rpr.append(rf)
    if bold: rpr.append(OxmlElement('w:b'))
    if color:
        c=OxmlElement('w:color'); c.set(qn('w:val'),color); rpr.append(c)
    for tag in ('w:sz','w:szCs'):
        e=OxmlElement(tag); e.set(qn('w:val'),str(int(size*2))); rpr.append(e)
    r.append(rpr)
    t=OxmlElement('w:t'); t.set(qn('xml:space'),'preserve'); t.text=text; r.append(t)
    p.append(r); return r

def detect_gab(block):
    """Letra correta a partir dos marcadores inline do criador."""
    letters=[]
    for el in block:
        if not is_p(el): continue
        txt=ptext(el)
        alts=[(m.start(),m.group(1).lower()) for m in ALT_POS_RE.finditer(txt)]
        for m in MARK_RE.finditer(txt):
            prev=[l for pos,l in alts if pos<m.start()]
            if prev: letters.append(prev[-1])
    uniq=sorted(set(letters))
    if len(uniq)==1: return uniq[0]
    if len(uniq)>1: return '?multi:'+''.join(uniq)
    return '?'

# ---------------------------------------------------------------- montagem
def gab_of(q):
    g=detect_gab(q['block'])
    return MANUAL_GAB.get(q['row'], g) if g.startswith('?') else g

# itens cujo gabarito foi resolvido pela coordenação (o criador não marcou nada no
# original): escreve "(Gabarito)" na alternativa correta dentro do próprio .docx,
# igual aos itens que já vinham marcados pelos criadores.
ALT_START_RE = re.compile(r'^[\s​]*([a-eA-E])\)')

# Referências internas que vieram com a numeração local dos lotes dos
# elaboradores. A troca ocorre somente na cópia montada, sem alterar os DOCX
# recebidos nem a formatação dos runs.
INTERNAL_NUMBER_FIXES = {
    56: ('As questões 11 e 12 referem-se', 'As questões 56 e 57 referem-se'),
    65: ('As questões 20 e 21 referem-se', 'As questões 65 e 66 referem-se'),
}

def fix_internal_numbering(el, logical_n):
    fix = INTERNAL_NUMBER_FIXES.get(logical_n)
    if not fix:
        return
    old, new = fix
    for t in el.iter(qn('w:t')):
        if t.text and old in t.text:
            t.text = t.text.replace(old, new)

section_breaks = {
    ('Inglês', 20): 'LÍNGUA INGLESA — QUESTÕES 20 A 23',
    ('Espanhol', 20): 'LÍNGUA ESPANHOLA — QUESTÕES 20 A 23',
    ('Geografia', 24): 'QUESTÕES COMUNS — CONTINUAÇÃO',
}
seen_sections = set()

for q in questions:
    info=INFO[q['row']]; src=q['doc']; block=q['block']
    manual_letter = MANUAL_GAB.get(q['row']) if detect_gab(block).startswith('?') else None
    section_key = (info['materia'], info['n'])
    section_title = section_breaks.get(section_key)
    if section_title and section_key not in seen_sections:
        seen_sections.add(section_key)
        section = OxmlElement('w:p')
        if q is not questions[0]:
            pPr_child(section,'w:pageBreakBefore')
        add_run_to(section, section_title, bold=True, size=12)
        emit(section)
        instruction = OxmlElement('w:p')
        if info['materia'] in ('Inglês', 'Espanhol'):
            add_run_to(
                instruction,
                'Responda às questões 20 a 23 somente se esta for a língua estrangeira escolhida.',
                size=10,
            )
        else:
            add_run_to(instruction, 'A numeração da prova continua na questão 24.', size=10)
        emit(instruction)

    # Numeração lógica da prova. Inglês e Espanhol são variantes das mesmas
    # posições 20–23, portanto esses números aparecem uma vez em cada seção.
    lbl=OxmlElement('w:p')
    if q is not questions[0] and not section_title:
        pPr_child(lbl,'w:pageBreakBefore')
    add_run_to(lbl, '%d.' % info['n'], bold=True, size=11)
    emit(lbl)
    for el in block:
        ne=copy.deepcopy(el); remap(ne,src); normalize_drawings(ne)
        fix_internal_numbering(ne, info['n'])
        if manual_letter and is_p(ne):
            m = ALT_START_RE.match(ptext(ne))
            if m and m.group(1).lower() == manual_letter:
                add_run_to(ne, '  (Gabarito — resolvido pela coordenação)', bold=True)
                manual_letter = None
        emit(ne)

os.makedirs(BASE+"/feitos_arrumado",exist_ok=True)
outpath=OUT_DOCX
try:
    out.save(outpath)
except PermissionError:
    outpath=BASE+"/feitos_arrumado/simulado_01_ssa1_ORGANIZADO_CORRIGIDO_NOVO.docx"
    out.save(outpath)

gab_out={}
for q in questions:
    info=INFO[q['row']]
    gab_out['%s (%s %d)'%(info['id'],info['materia'],info['n'])]=gab_of(q)
json.dump(gab_out, open(OUT_GAB,"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- relatório
tidos={q['row'] for q in questions}
faltam=[INFO[i] for i in sorted(INFO) if i not in tidos]
rel=[]
rel.append("MONTADOS: %d de %d itens da planilha  |  imagens: %d"%(len(questions),len(INFO),_imgn[0]))
rel.append("")
rel.append("=== ORDEM DO CADERNO ===")
for k,q in enumerate(questions,1):
    info=INFO[q['row']]
    rel.append("%3d. %-10s item %2d  %-16s %-55s [%s]  gab=%s"%(
        k, info['id'], info['n'], info['materia'], info['conteudo'][:55], q['src'], gab_of(q)))
rel.append("")
rel.append("=== FALTAM (%d) ==="%len(faltam))
for info in faltam:
    rel.append("%-10s item %2d  %-16s %s"%(info['id'],info['n'],info['materia'],info['conteudo']))
txt=chr(10).join(rel)
open(OUT_REL,"w",encoding="utf-8").write(txt)
print("SALVO:",outpath)
print(txt)
