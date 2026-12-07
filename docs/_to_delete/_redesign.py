import yaml, sys, re
p = sys.argv[1]
raw = open(p).read().replace('\r\n', '\n')
parts = raw.split('---\n', 2)
d = yaml.safe_load(parts[1])

d['pageTheme'].update({
    'primaryColor': '#000000',
    'secondaryColor': '#14882a',
    'highlightColor': '#ffffff',
    'auxiliaryColor': '#484848',
    'displayFont': '',
    'textFont': '',
})

ROMAN = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
DATES = {'uttara-02':'18 July 2024','uttara-03':'18 July 2024','uttara-04':'18 July 2024',
         'uttara-05':'18 July 2024','uttara-06':'18 July 2024','uttara-07':'18 July 2024',
         'uttara-08':'18 July 2024','uttara-09':'19 July 2024'}
QUOTES = {
 'uttara-01': ("33 individuals lost their lives in the first surge on July 18 and 19 alone.", ""),
 'uttara-02': ("Rather than returning his remains to his family, they later disposed of his body in a river.", ""),
 'uttara-04': ("Both students lost their lives in rapid succession.", ""),
 'uttara-05': ("Struck in the back by close-range shrapnel on the stairwell, Zafar collapsed after three steps.", ""),
 'uttara-06': ("The high-velocity round severed major blood vessels, causing instant death from catastrophic hemorrhaging.", ""),
 'uttara-07': ("At approximately 5:20 p.m., the officer in the red helmet rested the Type 56 rifle on a plastic road barrier and fired directly into the crowd.", ""),
 'uttara-08': ("Amader bhaier roktô britha jete debo na. We will not let our brothers' blood go in vain.", "Chant on Rabindra Sarani, 18 July"),
 'uttara-09': ("A live bullet fired by police struck her directly in the head, causing her to collapse instantly to the floor.", ""),
 'uttara-11': ("Of the 26 individuals indicted by the tribunal, eight are currently in custody.", ""),
 'uttara-12': ("shall use as little force, and do as little injury to person and property, as may be consistent with dispersing the assembly.", "Code of Criminal Procedure, Section 130(2)"),
}

def text(c, drop=False):
    return {'type':'Text','hasDropCap':drop,'content':c}

def group(gid, short, long, bg, comps, menu, media=None, overlay='none'):
    return {'type':'Group','id':gid,'shortTitle':short,'longTitle':long,'description':'',
            'showInMenu':menu,'animations':True,'txtColor':'Primary','customTxtColor':'',
            'bgColor':bg,'customBgColor':'','backgroundMedia':media or [],'overlay':overlay,
            'components':comps}

def columns(align, c1, c2, pad=False):
    return {'type':'Columns','paddingTop':pad,'paddingBottom':pad,'invertOnMobile':False,
            'columnsAlign':align,'column1':{'components':c1},'column2':{'components':c2}}

def quote_block(gid):
    if gid not in QUOTES: return []
    q, by = QUOTES[gid]
    s = f"### “{q}”"
    if by: s += f"\n\n*{by}*"
    return [text(s)]

new = []
for i, g in enumerate(d['components']):
    if g.get('type') != 'Group':
        new.append(g); continue
    gid = g['id']
    title = g.get('longTitle') or g.get('shortTitle')
    blocks = [c for c in g['components'] if not (c.get('type') == 'Text' and not (c.get('content') or '').strip())]

    if gid == 'uttara-01':
        # hero: title left, lead paragraph right
        lead_i = next(k for k,c in enumerate(blocks) if 'northern gateway' in (c.get('content') or ''))
        lead = blocks.pop(lead_i)['content']
        lead = re.sub(r'^#.*\n+', '', lead).strip()
        opener = columns('33-66', [text(f"# {title}")], [text(lead)], pad=True)
        new.append(group(gid, g['shortTitle'], title, 'Secondary', [opener], True,
                         g.get('backgroundMedia'), 'light' if g.get('backgroundMedia') else 'none'))
    else:
        label = f"Part {ROMAN[i]}"
        head = f"**{label}**\n\n## {title}"
        if gid in DATES: head += f"\n\n**{DATES[gid]}**"
        opener = columns('33-66', [text(head)], [], pad=True)
        new.append(group(gid, g['shortTitle'], title, 'Secondary', [opener], True,
                         g.get('backgroundMedia'), 'light' if g.get('backgroundMedia') else 'none'))

    # body: drop cap on first real paragraph
    for b in blocks:
        if b.get('type') == 'Text': b['hasDropCap'] = False
    for b in blocks:
        c = b.get('content') or ''
        if b.get('type') == 'Text' and 'PLACEHOLDER' not in c and not c.lstrip().startswith('#'):
            b['hasDropCap'] = True; break
    body = columns('66-33', blocks, quote_block(gid), pad=True)
    new.append(group(gid + '-text', g['shortTitle'] + ' (text)', '', 'Highlight', [body], False))

d['components'] = new
out = '---\n' + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100000) + '---\n' + parts[2]
open(p, 'w').write(out)
yaml.safe_load(out.split('---\n')[1])
print('groups:', len(new))
