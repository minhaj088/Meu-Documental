import yaml, sys
p = sys.argv[1]
raw = open(p).read().replace('\r\n', '\n')
parts = raw.split('---\n', 2)
d = yaml.safe_load(parts[1])
U = '/uploads/uttara/'

def img(name, caption, alt=None):
    return {'type': 'ImageBlock', 'wideImage': False, 'src': U + name + '.jpg',
            'alt': alt or caption, 'description': caption}

def vid(name, caption):
    html = (f'<video controls playsinline preload="metadata" '
            f'poster="../uploads/uttara/{name}-poster.jpg" style="width:100%;height:auto;display:block;background:#000">'
            f'<source src="../uploads/uttara/{name}.mp4" type="video/mp4"></video>')
    return {'type': 'HtmlEmbed', 'wideHtml': False, 'htmlCode': html, 'htmlCaption': caption}

def todo(text):
    return {'type': 'Text', 'hasDropCap': False, 'content': text}

D = 'https://drive.google.com/file/d/'
RULES = [
 ('Distance from Isakha Avenue', [img('isakha-to-station-distance', 'The distance spanning from Isakha Avenue to the station area.')]),
 ('Dynamic illustration of the APC', [todo(
   "**[ILLUSTRATION PLACEHOLDER]** Dynamic illustration of the APC moving, with Tanvin's death spot marked. "
   "Portraits of Tanvin and Asif still needed: their source videos are too large to fetch automatically "
   f"([Tanvin, BPA6039.mp4 at 0:36]({D}16P0TjbzO-RrzPoR1JycFEMUJoqGtTx4N/view) · [Asif, BPA6019.mp4]({D}1G9OotF4bhWOz8CzJKV--ujXhTbcm1MZo/view)).")]),
 ('The mother of Jahiduzzaman Tanvin', [img('tanvin-mother-hospital', 'The mother of Jahiduzzaman Tanvin grieves beside his body at a hospital on 18 July in Uttara, Dhaka.')]),
 ('Initial clash.', [vid('initial-clash-bpa6036', 'Initial clash.')]),
 ('Fahmin Zafar footage, with an illustration', [vid('fahmin-bpa0102', 'Fahmin Zafar footage.'),
   todo('**[ILLUSTRATION PLACEHOLDER]** Illustration of the market opposite the thana and Fahmin.')]),
 ("Two pieces of footage: Sabbir's and Asad's deaths", [
   img('sabbir-hossain-rajuk-complex', 'Sabbir Hossain, near the Rajuk Commercial Complex on Rabindra Sarani.'),
   img('asadullah-overpass', 'Md Asadullah on the Azampur pedestrian overpass.'),
   img('sabbir-asad-distance', 'Distance from the Uttara East Police Station rooftop to where Sabbir Hossain and Asadullah were shot.'),
   vid('sabbir-asad-footage', 'Footage.'),
   todo(f"**[VIDEO PLACEHOLDER]** VID_20240718_164405.MP4 is too large to fetch automatically (132 MB). [Drive link]({D}18dUfnUMojerMLP8IAgQ74NVliBXGRkga/view)")]),
 ('Fire from thana rooftop', [todo(
   f"**[VIDEO PLACEHOLDER]** Fire from thana rooftop. Too large to fetch automatically (43 MB). [fire from thana rooftop.mov]({D}1SeGg1DD-6h0_pYUEYOJ1JUn4ApGR-Bcz/view)")]),
 ('Tajul and Liton.', [vid('tajul', 'Tajul Islam, near Amir Complex on Rabindra Sarani.'), vid('liton', 'Md Liton.')]),
 ('The red-helmeted officer', [img('red-helmet-officer-team', 'The officer in the red helmet raises a Type 56 rifle toward the crowd.')]),
 ("Mugdho distributing water, and Mugdho's slogan", [
   todo(f"**[VIDEO PLACEHOLDER]** Mugdho distributing water. Too large to fetch automatically (764 MB). [Mir Mugdho water distribution edited 1080.mp4]({D}1ff4BKqXmOWNRazqvTgXi9L9wLpm7Z3xV/view)"),
   vid('mugdho-slogan', "Mugdho's slogan that morning.")]),
 ("Police firing under ADC Tawhid", [todo(
   f"**[VIDEO PLACEHOLDER]** Police firing under ADC Tawhid's direction. Too large to fetch automatically (26 MB). [lv_0_20240726005350.mp4]({D}1v82Bs4vfYWPpJw6MTuonZ_d_0g-gus4m/view)")]),
 ("CCTV footage of Mugdho", [todo(
   f"**[VIDEO PLACEHOLDER]** CCTV footage of Mugdho. Too large to fetch automatically (52 MB). [CCTV footage]({D}1v6lHnHZaBVmXsmVZ-Xn-CBKrb_1jCJAe/view)")]),
 ('Ratul.', [vid('ratul-bpa0112', 'Raisul Rahman Ratul.')]),
 ('Sabbir and Redwan Joy.', [vid('sakib-redwan-bpa0117', 'Sabbir Islam Sakib and Redwan Joy.')]),
 ('Naima.', [todo(
   f"**[VIDEO PLACEHOLDER]** Naima. Too large to fetch automatically (59 MB). [BPA0124.MOV]({D}1aIOYtWh3cORUHHeGysaGtShcy7GfDV71/view)")]),
 ('Assistant Sub-Inspector (ASI) Rokanuzzaman was spotted in plain clothes', [img('rokanuzzaman-rooftop-type56',
   'On July 18, Assistant Sub-Inspector (ASI) Rokanuzzaman was spotted in plain clothes discharging a Type 56 assault rifle from thana rooftop, accompanied by Sub-Inspector (SI) Khaled Anwar, who was seen without a helmet. Footage: Channel24')]),
 ('Two Police officers were firing with 12 gauge', [img('two-officers-pistol-grip-shotgun',
   "Two Police officers were firing with 12 gauge pistol grip shotgun, Possibly 'ST-12' manufactured by Brazilian firm Taurus Armas, or Turkish Hatsan or Akkar Series. Footage: BPA")]),
 ('An officer is also holding a 12 gauge Shotforce', [img('officer-shotforce-rooftop',
   'An officer is also holding a 12 gauge Shotforce pistol grip shotgun on thana rooftop. Footage: BPA')]),
 ('Still from the draft (riot gun)', []),
 ('Murtafa Umar Shatil, Wearing Green Jersey', [img('murtafa-sathil-shotgun',
   'Murtafa Umar Shatil, Wearing Green Jersey, was seen holding a Pistol grip shotgun on 4 August 2024. He was accused of killing at least seven people. Image: Prothomalo.com')]),
 ('A APBn member was observed firing with shotforce', [img('apbn-shotforce-19july',
   'On 19 July, Uttara, A APBn member was observed firing with shotforce shotgun at protesters. Footage: BPA')]),
 ('Unidentified police officers (four stills', [{'type': 'Gallery', 'uniqid': 'unidentified-officers',
   'description': 'Unidentified police officers', 'images': [
     {'image': U + f'unidentified-officer-{i}.jpg', 'caption': 'Unidentified police officer'} for i in range(1, 5)]}]),
 ('Assistant Sub-Inspector Rokonnuzzaman, in civil dress', [img('rokonuzzaman-khaled-anwar',
   'Assistant Sub-Inspector Rokonnuzzaman, in civil dress, was observed wielding a Type 56 assault rifle, positioned beside Sub-Inspector Khaled Anwar, who was present without a helmet.')]),
 ('Constable Sayem, wearing plain clothes', [img('constable-sayem-shotgun',
   'Constable Sayem, wearing plain clothes, is captured discharging a shotgun. Now he is in custody.')]),
]

used = set()
for g in d['components']:
    if not g['id'].endswith('-text'):
        continue
    col = g['components'][0]['column1']
    new = []
    for b in col['components']:
        c = b.get('content') or ''
        if b.get('type') == 'Text' and 'PLACEHOLDER' in c:
            hit = next((r for r in RULES if r[0] in c), None)
            if hit:
                used.add(hit[0]); new.extend(hit[1]); continue
        new.append(b)
    col['components'] = new

missing = [r[0] for r in RULES if r[0] not in used]
print('replaced', len(used), 'of', len(RULES), '| not found:', missing)
out = '---\n' + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100000) + '---\n' + parts[2]
open(p, 'w').write(out)
yaml.safe_load(out.split('---\n')[1])
