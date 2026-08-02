# -*- coding: utf-8 -*-
"""Passada final sobre o ORGANIZADO.docx (que já tem os 94 itens juntados):

1. Cabeçalho de cada item vira só o número sequencial em negrito (1..N), tira o
   "■ ITEM N DO ESPELHO · ..." usado só de controle interno.
2. Tira itálico de alternativas que não são o gabarito (distratores).
3. Tira os marcadores de gabarito que vinham soltos dentro da alternativa
   ("(Correta)", "(Gabarito)", "(C)" etc.) e escreve uma linha padronizada
   "(x)" (letra minúscula) logo depois da última alternativa de cada item.
4. Normaliza pontuação/espaçamento das linhas de referência bibliográfica
   (":http" -> ": http", ".. " -> ". ", "URL.Acesso" -> "URL. Acesso").
5. Reordena as alternativas (só reposiciona os 2 blocos trocados — o que era
   a correta e o que ocupava a letra-alvo — sem tocar em mais nada) pra
   equilibrar a distribuição de gabaritos A-E ao longo da prova e evitar
   sequências longas da mesma letra. Itens sem estrutura a)-e) (ex.: item de
   associação em tabela) ficam fora da redistribuição, só recebem a limpeza
   de cabeçalho.

Roda sobre o próprio simulado_01_ssa1_ORGANIZADO.docx e regrava nele mesmo —
não deixa cópia extra.
"""
import copy, random, re
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

PATH = r"C:/davi_sousa_o_mestre/guia_do_pas/simulados_ssa_upe/simulados/simulado_01_ssa1/feitos_arrumado/simulado_01_ssa1_ORGANIZADO.docx"

random.seed(42)  # resultado reprodutível

LETTERS = ['a', 'b', 'c', 'd', 'e']
LABEL_RE = re.compile(r'^■ ITEM (\d+) DO ESPELHO')
ALT_START_RE = re.compile(r'^[\s\u200b]*([a-eA-E])\)')
MARK_PATTERNS = [
    re.compile(r'\(\s*(?:C|Correta|Correto|CORRETA|Gabarito|GABARITO)\b[^)]*\)', re.I),
    re.compile(r'[-\u2013]\s*GABARITO\b', re.I),
    re.compile(r'\s+C\s*$'),
]
CIT_HINT_RE = re.compile(r'Dispon[íi]vel em|Acesso em|Adaptad[oa]|Excert[oa]|Trecho\.?$', re.I)


def ptext(el):
    if el.tag != qn('w:p'):
        return ''
    return ''.join(t.text or '' for t in el.iter(qn('w:t')))


def is_p(el):
    return el.tag == qn('w:p')


def remove_span_from_para(p, start, end):
    """Remove o intervalo [start,end) do texto concatenado do parágrafo, respeitando
    os limites de cada w:t (pode atravessar mais de um run)."""
    pos = 0
    for r in p.findall(qn('w:r')):
        for t in r.findall(qn('w:t')):
            s = t.text or ''
            s_len = len(s)
            ov_start = max(start, pos)
            ov_end = min(end, pos + s_len)
            if ov_start < ov_end:
                local_s = ov_start - pos
                local_e = ov_end - pos
                t.text = s[:local_s] + s[local_e:]
            pos += s_len


def clean_alt_text_and_find_mark(paras):
    """Remove marcador de gabarito do texto das alternativas; devolve True se achou."""
    found = False
    for p in paras:
        if not is_p(p):
            continue
        txt = ptext(p)
        spans = []
        for pat in MARK_PATTERNS:
            for mm in pat.finditer(txt):
                spans.append((mm.start(), mm.end()))
        if not spans:
            continue
        found = True
        for s, e in sorted(spans, key=lambda x: -x[0]):
            remove_span_from_para(p, s, e)
        # tira espaço em branco que sobrou no fim do parágrafo
        for r in reversed(p.findall(qn('w:r'))):
            ts = r.findall(qn('w:t'))
            if not ts:
                continue
            last = ts[-1]
            if last.text:
                last.text = last.text.rstrip()
            break
    return found


def set_alt_letter(paras, letter):
    """Troca só o caractere da letra no prefixo 'a)'/'A)' do 1º parágrafo do bloco,
    preservando maiúscula/minúscula original e todo o resto do conteúdo intacto."""
    for p in paras:
        if not is_p(p):
            continue
        txt = ptext(p)
        m = ALT_START_RE.match(txt)
        if not m:
            continue
        start = m.start(1)
        pos = 0
        for r in p.findall(qn('w:r')):
            for t in r.findall(qn('w:t')):
                s = t.text or ''
                s_len = len(s)
                if pos <= start < pos + s_len:
                    local = start - pos
                    new_letter = letter.upper() if s[local].isupper() else letter.lower()
                    t.text = s[:local] + new_letter + s[local + 1:]
                    return
                pos += s_len
        return


def do_split(p, offsets):
    """Quebra um parágrafo em N pedaços nos offsets de caractere dados (concatenando o
    texto original e recriando runs simples com a formatação do 1º run como molde)."""
    txt = ptext(p)
    bounds = [0] + offsets + [len(txt)]
    pPr_src = p.find(qn('w:pPr'))
    template_rpr = None
    for r in p.findall(qn('w:r')):
        rpr = r.find(qn('w:rPr'))
        if rpr is not None:
            template_rpr = rpr
            break
    pieces = []
    for i in range(len(bounds) - 1):
        seg_text = txt[bounds[i]:bounds[i + 1]]
        newp = OxmlElement('w:p')
        if pPr_src is not None:
            newp.append(copy.deepcopy(pPr_src))
        r = OxmlElement('w:r')
        if template_rpr is not None:
            r.append(copy.deepcopy(template_rpr))
        t = OxmlElement('w:t')
        t.set(qn('xml:space'), 'preserve')
        t.text = seg_text
        r.append(t)
        newp.append(r)
        pieces.append(newp)
    return pieces


def maybe_split_merged_alt(p):
    """Alguns itens vieram com 2+ alternativas coladas no mesmo parágrafo (sem quebra
    de linha entre elas). Detecta isso e separa em parágrafos de verdade, sem tocar
    no texto — só insere a quebra onde a próxima letra (b), c)...) aparece colada."""
    if not is_p(p):
        return [p]
    txt = ptext(p)
    m0 = ALT_START_RE.match(txt)
    if not m0:
        return [p]
    search_from = m0.end()
    cur_ord = ord(m0.group(1).lower())
    offsets = []
    while cur_ord < ord('e'):
        cur_ord += 1
        target = chr(cur_ord)
        pat = re.compile('[' + target + target.upper() + r']\)')
        mm = pat.search(txt, search_from)
        if not mm:
            break
        offsets.append(mm.start())
        search_from = mm.end()
    if not offsets:
        return [p]
    return do_split(p, offsets)


def append_inline_text(paras, text):
    """Acrescenta texto (sem negrito) no fim do último parágrafo do bloco."""
    target = None
    for p in paras:
        if is_p(p):
            target = p
    if target is None:
        return
    r = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), 'Arial')
    rpr.append(rf)
    r.append(rpr)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    r.append(t)
    target.append(r)


def strip_bold(el):
    for e in list(el.iter()):
        if e.tag != qn('w:rPr'):
            continue
        for tag in (qn('w:b'), qn('w:bCs')):
            for child in e.findall(tag):
                e.remove(child)


def strip_italic(paras):
    for p in paras:
        if not is_p(p):
            continue
        for r in p.findall(qn('w:r')):
            rpr = r.find(qn('w:rPr'))
            if rpr is None:
                continue
            i = rpr.find(qn('w:i'))
            if i is not None:
                rpr.remove(i)
            ic = rpr.find(qn('w:iCs'))
            if ic is not None:
                rpr.remove(ic)


# legendas de imagem que vieram com descrição longa antes da fonte — no padrão SSA,
# a legenda de imagem é só "Disponível em: URL. Acesso em: DATA." (conferido no
# corpus de provas oficiais). Cada entrada é um trecho único do texto original que
# identifica o parágrafo, e o texto novo que deve substituí-lo por inteiro.
IMAGE_CAPTION_FIXES = [
    ("Usina de Arte, Água Preta",
     "Disponível em: https://www.usinadearte.org/a-usina. Acesso em: 22 jul. 2026."),
    ("Ponte Maurício de Nassau sobre o Rio Capibaribe",
     "Disponível em: https://www.preparaenem.com/historia-do-brasil/mauricio-de-nassau.htm. Acesso em: 22 jul. 2026."),
    ("Imagem disponível em: https://commons.wikimedia.org/wiki/File:Valjean_e_Javert.JPG",
     "Disponível em: https://commons.wikimedia.org/wiki/File:Valjean_e_Javert.JPG. Acesso em: 24 jul. 2026."),
    ("Imagem disponível em: https://commons.wikimedia.org/wiki/File:Serra_Negra",
     "Disponível em: https://commons.wikimedia.org/wiki/File:Serra_Negra_-_Bezerros_-_PE_-_Brazil.jpg. Acesso em: 24 jul. 2026."),
]


def fix_image_captions(paras):
    for p in paras:
        if not is_p(p):
            continue
        txt = ptext(p)
        for hint, new_text in IMAGE_CAPTION_FIXES:
            if hint not in txt:
                continue
            runs = p.findall(qn('w:r'))
            template_rpr = None
            for r in runs:
                rpr = r.find(qn('w:rPr'))
                if rpr is not None:
                    template_rpr = rpr
                    break
            for r in runs:
                p.remove(r)
            r = OxmlElement('w:r')
            if template_rpr is not None:
                r.append(copy.deepcopy(template_rpr))
            t = OxmlElement('w:t')
            t.set(qn('xml:space'), 'preserve')
            t.text = new_text
            r.append(t)
            p.append(r)
            break


def fix_citation_text(paras):
    for p in paras:
        if not is_p(p):
            continue
        txt = ptext(p)
        if not CIT_HINT_RE.search(txt):
            continue
        for r in p.findall(qn('w:r')):
            for t in r.findall(qn('w:t')):
                if not t.text:
                    continue
                s = t.text
                s = re.sub(r':(https?://)', r': \1', s)
                s = re.sub(r'\.{2,}', '.', s)
                s = re.sub(r'(?<=[a-zA-Z0-9%])\.(Acesso em)', r'. \1', s)
                s = re.sub(r'(?<=[a-zA-Z0-9%])\.(Adaptad)', r'. \1', s)
                t.text = s


def make_bold_p(text, size=11):
    p = OxmlElement('w:p')
    r = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), 'Arial')
    rpr.append(rf)
    rpr.append(OxmlElement('w:b'))
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(int(size * 2))); rpr.append(sz)
    szc = OxmlElement('w:szCs'); szc.set(qn('w:val'), str(int(size * 2))); rpr.append(szc)
    r.append(rpr)
    t = OxmlElement('w:t'); t.set(qn('xml:space'), 'preserve'); t.text = text
    r.append(t)
    p.append(r)
    return p


def make_plain_p(text, size=11):
    p = OxmlElement('w:p')
    r = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), 'Arial')
    rpr.append(rf)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(int(size * 2))); rpr.append(sz)
    szc = OxmlElement('w:szCs'); szc.set(qn('w:val'), str(int(size * 2))); rpr.append(szc)
    r.append(rpr)
    t = OxmlElement('w:t'); t.set(qn('xml:space'), 'preserve'); t.text = text
    r.append(t)
    p.append(r)
    return p


def get_pPr(el):
    pPr = el.find(qn('w:pPr'))
    if pPr is None:
        pPr = OxmlElement('w:pPr')
        el.insert(0, pPr)
    return pPr


def set_page_break_before(p):
    pPr = get_pPr(p)
    if pPr.find(qn('w:pageBreakBefore')) is None:
        pb = OxmlElement('w:pageBreakBefore')
        pPr.insert(0, pb)


# ---------------------------------------------------------------- carregar e agrupar
doc = Document(PATH)
body = doc.element.body
sectPr = body.find(qn('w:sectPr'))
kids = [c for c in body.iterchildren() if c.tag in (qn('w:p'), qn('w:tbl'))]

items = []  # cada item: {'n':int, 'label_p':el, 'pre':[els], 'alts':[[els],...], 'post':[els]}
cur = None
for el in kids:
    t = ptext(el)
    m = LABEL_RE.match(t) if is_p(el) else None
    if m:
        if cur:
            items.append(cur)
        cur = {'n': int(m.group(1)), 'label_p': el, 'body': []}
        continue
    if cur is not None:
        cur['body'].append(el)
if cur:
    items.append(cur)

# conserta parágrafos com 2+ alternativas coladas sem quebra de linha — só mexe se o
# item já não tiver as 5 alternativas certinhas em parágrafos separados (senão corre o
# risco de "b)"/"c)" aparecerem por acaso dentro do texto de uma alternativa normal)
for it in items:
    n_alt_paras = sum(1 for el in it['body'] if is_p(el) and ALT_START_RE.match(ptext(el)))
    if n_alt_paras == 5:
        continue
    fixed = []
    for el in it['body']:
        fixed.extend(maybe_split_merged_alt(el))
    it['body'] = fixed

# separa pre / alternativas / post dentro de cada item
for it in items:
    pre, alts, post = [], [], []
    cur_alt = None
    for el in it['body']:
        if is_p(el) and ALT_START_RE.match(ptext(el)):
            if cur_alt is not None:
                alts.append(cur_alt)
            cur_alt = [el]
            continue
        if cur_alt is not None:
            cur_alt.append(el)
        else:
            pre.append(el)
    if cur_alt is not None:
        alts.append(cur_alt)
    it['pre'] = pre
    it['alts'] = alts
    it['post'] = []

# itens resolvidos manualmente pela coordenação (o marcador de gabarito não veio no
# texto original) — mesmo mapeamento do MANUAL_GAB de montar_caderno_simulado.py.
# Q69 não entra aqui pois não tem estrutura a)-e) (é item de associação em tabela).
FALLBACK_GAB = {46: 'd', 47: 'b', 49: 'a', 50: 'a', 51: 'c', 70: 'a', 74: 'c', 75: 'b', 80: 'd'}

# ---------------------------------------------------------------- limpeza + achar gabarito
STANDARD_IDX = []  # índices em `items` que têm estrutura a)-e) padrão (5 alternativas)
for idx, it in enumerate(items):
    if len(it['alts']) != 5:
        it['correct'] = None
        continue
    correct_i = None
    for i, block in enumerate(it['alts']):
        if clean_alt_text_and_find_mark(block):
            correct_i = i
    if correct_i is None and it['n'] in FALLBACK_GAB:
        correct_i = LETTERS.index(FALLBACK_GAB[it['n']])
    it['correct'] = correct_i
    if correct_i is not None:
        STANDARD_IDX.append(idx)
    for i, block in enumerate(it['alts']):
        if i != correct_i:
            strip_italic(block)
    fix_citation_text(it['pre'])
    fix_image_captions(it['pre'])

missing_mark = [it['n'] for it in items if len(it['alts']) == 5 and it['correct'] is None]
if missing_mark:
    raise SystemExit(f"item(ns) sem marcador de gabarito detectável: {missing_mark}")

# ---------------------------------------------------------------- distribuição alvo balanceada
n_std = len(STANDARD_IDX)
base = n_std // 5
extra = n_std % 5
counts = {L: base for L in LETTERS}
extra_letters = random.sample(LETTERS, extra)
for L in extra_letters:
    counts[L] += 1

target_seq = []
last = None
pool_state = dict(counts)
while sum(pool_state.values()) > 0:
    avail = [L for L, c in pool_state.items() if c > 0]
    # evita repetir a mesma letra da rodada anterior quando possível
    choices = [L for L in avail if L != last] or avail
    random.shuffle(choices)
    round_letters = choices[:min(5, len(choices))]
    for L in round_letters:
        target_seq.append(L)
        pool_state[L] -= 1
    last = round_letters[-1] if round_letters else last

# ---------------------------------------------------------------- reordenar alternativas
for idx, target in zip(STANDARD_IDX, target_seq):
    it = items[idx]
    cur_correct = it['correct']
    cur_letter = LETTERS[cur_correct]
    if cur_letter == target:
        continue
    target_i = LETTERS.index(target)
    alts = it['alts']
    alts[cur_correct], alts[target_i] = alts[target_i], alts[cur_correct]
    set_alt_letter(alts[cur_correct], cur_letter)
    set_alt_letter(alts[target_i], target)
    it['correct'] = target_i

# ---------------------------------------------------------------- reescrever cabeçalho + montar saída
for el in list(body):
    if el.tag in (qn('w:p'), qn('w:tbl')):
        body.remove(el)

for seq, it in enumerate(items, start=1):
    # tira negrito indevido de tudo (só o número do item fica em negrito)
    for el in it['pre']:
        strip_bold(el)
    for block in it['alts']:
        for el in block:
            strip_bold(el)
    # gabarito inline, no fim da própria alternativa correta — sempre "(c)" de "certo",
    # não a letra da posição (a/b/c/d/e)
    if it['correct'] is not None:
        append_inline_text(it['alts'][it['correct']], ' (c)')

    header = make_bold_p('%d.' % seq)
    if seq > 1:
        set_page_break_before(header)
    sectPr.addprevious(header)
    for el in it['pre']:
        sectPr.addprevious(el)
    for block in it['alts']:
        for el in block:
            sectPr.addprevious(el)

doc.save(PATH)
print("FINALIZADO:", PATH, "| itens:", len(items), "| padronizados a-e:", len(STANDARD_IDX))
print("fora do padrao a-e (nao reordenados):", [it['n'] for it in items if it['correct'] is None and len(it['alts']) != 5])

import json
gab_out = {'%d' % seq: LETTERS[it['correct']] for seq, it in enumerate(items, start=1) if it['correct'] is not None}
json.dump(gab_out, open(PATH.replace('feitos_arrumado/simulado_01_ssa1_ORGANIZADO.docx',
                                     'feitos_arrumado/GABARITO_simulado_01.json'), 'w',
                          encoding='utf-8'), ensure_ascii=False, indent=1)
