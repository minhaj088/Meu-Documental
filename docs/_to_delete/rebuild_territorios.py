import yaml, sys, re
p = sys.argv[1]
raw = open(p).read().replace('\r\n', '\n')
parts = raw.split('---\n', 2)
d = yaml.safe_load(parts[1])

d['pageTheme'].update({
    'primaryColor': '#666666', 'secondaryColor': '#ffffff',
    'highlightColor': '#000000', 'auxiliaryColor': '#000000',
    'displayFont': 'https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&display=swap',
    'textFont': 'https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,300;0,400;0,700;1,400&display=swap',
})

def text(c, drop=False): return {'type': 'Text', 'hasDropCap': drop, 'content': c}
def spacer(dk, t=None, m=None): return {'type': 'Spacer', 'desktop': dk, 'tablet': t or dk, 'mobile': m or dk}

def group(gid, short, long, dark, comps, menu=False, media=None):
    g = {'type': 'Group', 'id': gid, 'shortTitle': short, 'longTitle': long, 'description': '',
         'showInMenu': menu, 'animations': True,
         'txtColor': 'Custom' if dark else 'Primary', 'customTxtColor': '#ffffff' if dark else '',
         'bgColor': 'Highlight' if dark else 'Secondary', 'customBgColor': '',
         'backgroundMedia': media or [], 'overlay': 'dark' if (dark or media) else 'none',
         'components': comps}
    return g

def column(comps): return {'type': 'Column', 'paddingTop': True, 'paddingBottom': True, 'components': comps}

def opener_columns(col2):
    return {'type': 'Columns', 'paddingTop': True, 'paddingBottom': True, 'invertOnMobile': False,
            'columnsAlign': '33-66', 'column1': {'components': [spacer('10px')]},
            'column2': {'components': col2}}

comps = d['components']
by_id = {g['id']: g for g in comps}
order = [g['id'] for g in comps if not g['id'].endswith('-text')]
new = []

for gid in order:
    op = by_id[gid]; body = by_id.get(gid + '-text')
    title = op.get('longTitle') or op.get('shortTitle')
    blocks = list(body['components'][0]['column1']['components']) if body else []

    if gid == 'uttara-01':
        lead = op['components'][0]['column2']['components'][0]['content']
        hero = opener_columns([spacer('600px', '400px', '300px'), text(f"# {title.upper()}"),
                               spacer('30px'), text('A forensic reconstruction of the July 18–19, 2024 crackdown in Uttara, Dhaka')])
        new.append(group(gid, op['shortTitle'], title, True, [hero], True,
                         [{'type': 'backgroundVideo', 'videoSrc': '/uploads/uttara/hero-bg-initial-clash.mp4'}]))
        blocks = [text(lead)] + blocks
    else:
        head = op['components'][0]['column1']['components'][0]['content']
        part = re.search(r'\*\*(Part [IVXL]+)\*\*', head).group(1)
        date = re.search(r'\*\*(\d+ July 2024)\*\*', head)
        sub = part + (f' · {date.group(1)}' if date else '')
        media = [{'type': 'backgroundImage', 'imgSrc': '/uploads/uttara/battleground-bg-highway.jpg'}] if gid == 'uttara-03' else None
        oc = opener_columns([text(f"# {title}"), spacer('30px'), text(sub), spacer('300px', '200px', '120px')])
        new.append(group(gid, op['shortTitle'], title, True, [oc], True, media))

    # split body into white text runs and black video bands
    runs = []
    for b in blocks:
        is_vid = b.get('type') == 'HtmlEmbed'
        if is_vid: b = dict(b, wideHtml=True)
        if runs and runs[-1][0] == is_vid: runs[-1][1].append(b)
        else: runs.append([is_vid, [b]])
    first_text_done = False
    n_w = n_v = 0
    for is_vid, bl in runs:
        if not is_vid:
            for b in bl:
                if b.get('type') == 'Text': b['hasDropCap'] = False
            if not first_text_done:
                for b in bl:
                    c = b.get('content') or ''
                    if b.get('type') == 'Text' and 'PLACEHOLDER' not in c and not c.lstrip().startswith('#'):
                        b['hasDropCap'] = True; first_text_done = True; break
            n_w += 1
            new.append(group(f"{gid}-text" + ('' if n_w == 1 else f"-{n_w}"), op['shortTitle'] + ' (text)', '', False, [column(bl)]))
        else:
            n_v += 1
            new.append(group(f"{gid}-video-{n_v}", op['shortTitle'] + ' (video)', '', True, [column(bl)]))

d['components'] = new
out = '---\n' + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100000) + '---\n' + parts[2]
open(p, 'w').write(out)
yaml.safe_load(out.split('---\n')[1])
for g in new: print(g['id'], 'dark' if g['bgColor'] == 'Highlight' else 'white', len(g['components'][0].get('components', [])) if g['components'][0]['type'] == 'Column' else '')
