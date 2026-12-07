#!/usr/bin/env python3
"""Ocean Paradise — immersive (Ayana-inspired) concept. Same content as the first concept, new design."""
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))
# pull shared content (ROOMS, VENUES, AMEN, image helper) from the first concept's generator
src = open(os.path.join(HERE, 'build.py'), encoding='utf-8').read()
exec(src.split('# ------------------------------------------------------------------ chrome')[0])
OUT = os.path.join(HERE, '..')
E = html.escape
WA = 'https://wa.me/255774440990'
OLD = 'https://oceanparadisezanzibar.com/'
MYRES = 'https://oceanparadiseresort.securedreservations.com/'

LOGO_IMG = '<img class="lc" src="assets/img/opr-logo-colour.png" alt="Ocean Paradise Resort &amp; Spa Zanzibar" width="180" height="70">'
LOGO_COLOUR = '<img class="lc" src="assets/img/opr-logo-colour.png" alt="Ocean Paradise Resort &amp; Spa Zanzibar" width="180" height="70">'
LOGO = '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1"><path d="M6 21 L20 8 L34 21"/><path d="M9 19v4a11 6 0 0 0 22 0v-4"/><path d="M14 17h12M20 8v9" opacity=".6"/><path d="M4 31c4-3 8-3 12 0s8 3 12 0 6-2 8-1"/><path d="M4 35c4-3 8-3 12 0s8 3 12 0 6-2 8-1" opacity=".5"/></svg>'
ORN = '<div class="orn"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width=".9"><path d="M10 2v16M2 10h16"/><circle cx="10" cy="10" r="2.2"/></svg></div>'
FAN = '<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width=".9"><path d="M13 22V9M13 22 6 11M13 22l7-11M13 22 3 15M13 22l10-7M13 22 9 8M13 22l4-14"/><path d="M8 22h10"/></svg>'

EXPS = [
  ('Diving','A PADI-accredited dive company on site runs supervised trips, with full tuition and certification for beginners.','recration-1.jpg'),
  ('Windsurf, sail &amp; kayak','Take to the water on a windsurfer, a sailing boat or a kayak, right off the beach.','activities2.jpg'),
  ('Dolphin tours','Boat trips out along the coast to look for dolphins.','activities1.jpg'),
  ('Beach games','Volleyball on the sand, billiards and table tennis, with friendly competitions run by the animation team.','recration-2.jpg'),
  ('Spice Island &amp; Stone Town','Visit the spice farms, then explore Stone Town for its history and shopping.','resort4.jpg'),
  ('Jozani Forest','A trip into the island\'s forest to see the rare Red Colobus monkeys.','resort2.jpg'),
]

MENU = [
  ('Stay','rooms.html',[(r['name'],f"room-{r['slug']}.html") for r in ROOMS]),
  ('Dining','dining.html',[(v['name'],f"dining-{v['slug']}.html") for v in VENUES]),
  ('Experiences','recreation.html',[('Health &amp; recreation','recreation.html'),('Spa &amp; wellness','recreation.html#spa'),('Weddings &amp; honeymoons','weddings.html'),('Conference &amp; groups','conference.html')]),
  ('Offers','offers.html',[('10% off direct bookings','offers.html#direct'),('All Inclusive','offers.html#all-inclusive'),('Long stay','offers.html#long-stay')]),
  ('The resort','about.html',[('About us','about.html'),('About Zanzibar','zanzibar.html'),('Community project','community.html'),('Gallery','gallery.html')]),
  ('Contact','contact.html',[('Locate us','locate.html'),('Contact us','contact.html'),('Careers','careers.html')]),
]

def chrome(side='OCEAN PARADISE · ZANZIBAR'):
    cols = [MENU[0:2], MENU[2:4], MENU[4:6]]
    colhtml = ''
    for col in cols:
        g = ''
        for t, h, sub in col:
            g += f'<div class="grp"><a href="{h}">{t}<span class="ci"></span></a><ul>' + ''.join(f'<li><a href="{sh}">{st}<span class="ci"></span></a></li>' for st, sh in sub) + '</ul></div>'
        colhtml += f'<div>{g}</div>'
    return f'''<div class="chrome-l"><button class="menu-btn" data-menu aria-label="Open menu"><span class="dots">{'<i></i>'*10}</span><span class="bar"></span></button></div>
<div class="chrome-r"><a class="reserve" href="#" data-book>Reserve</a><span class="bar"></span></div>
<div class="side-label">{side}</div><nav class="pager" aria-label="Sections"></nav>
<a class="chat" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><span><i></i><i></i><i></i></span><em>Chat with us on WhatsApp</em></a>
<div id="menu" aria-hidden="true"><button class="close"><i>×</i> Close</button><div class="inner">
  <div class="top"><h4><a href="index.html" class="menu-logo">{LOGO_COLOUR}</a></h4><div class="links"><a href="{MYRES}" target="_blank" rel="noopener">My reservation</a><a href="#" data-book>Book a stay</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div></div>
  <div class="cols">{colhtml}</div>
  <div class="foot"><span>Kiwengwa Road, Pwani Mchangani · North East Coast, Zanzibar</span><span>+255 24 550 4000 · info@oceanparadisezanzibar.com</span></div>
</div></div>'''

def footer():
    return f'''<footer>
  <a class="fl" href="index.html"><span class="logo-card">{LOGO_IMG}</span></a>
  <p class="addr">Kiwengwa Road, Pwani Mchangani, North East Coast of Zanzibar, Tanzania</p>
  <nav><a href="#" data-book>Book a stay</a><a href="{MYRES}" target="_blank" rel="noopener">My reservation</a><a href="offers.html">Offers</a><a href="gallery.html">Gallery</a><a href="contact.html">Contact</a><a href="careers.html">Careers</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav>
  <div class="soc"><a href="https://www.instagram.com/oceanparadisezanzibar/" target="_blank" rel="noopener">instagram</a><a href="https://www.facebook.com/oceanparadisezanzibar" target="_blank" rel="noopener">facebook</a><a href="https://www.youtube.com/channel/UCmcEpdFY7DHeXuQx_mKeOdw" target="_blank" rel="noopener">youtube</a><a href="https://twitter.com/OPRzanzibar" target="_blank" rel="noopener">x</a><a href="https://www.linkedin.com/company/2889367" target="_blank" rel="noopener">linkedin</a><a href="{WA}" target="_blank" rel="noopener">whatsapp</a></div>
  <div class="copy"><span>© 2026 Ocean Paradise Resort &amp; Spa Zanzibar</span><span>Partially owned &amp; managed by</span><a href="https://www.gulfhotelsgroup.com/" target="_blank" rel="noopener"><img src="{I('members.png')}" alt="Gulf Hotels Group"></a></div>
</footer>'''

PAGES = []
def page(fname, title, body, side='OCEAN PARADISE · ZANZIBAR', desc=''):
    doc = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc or 'Ocean Paradise Resort & Spa, a five-star roundhouse resort on Zanzibar\'s North East coast.')}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Barlow:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head><body>
<div id="curtain"><div class="mk"><span class="logo-card">{LOGO_IMG}</span></div></div>
{chrome(side)}
<main>
{body}
</main>
{footer()}
<div id="lb"><img alt=""><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><button class="n" aria-label="Next">›</button><div class="c"></div></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="assets/app.js"></script>
</body></html>'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(doc)
    PAGES.append(fname)

# ------------------------------------------------------------ components
def lines(t):  # "A|B" -> masked lines; "<em>of</em>" allowed
    return ''.join(f'<span class="ln"><span>{x}</span></span>' for x in t.split('|'))

def top_logo(sub='ZANZIBAR'):
    return f'<a class="top-logo" href="index.html" aria-label="Ocean Paradise home"><span class="logo-card">{LOGO_IMG}</span>{f"<small>{sub}</small>" if sub else ""}</a>'

def hero(img, title, label='', sub='', caption='', sublogo='ZANZIBAR', video=False):
    media = ('<video class="sv on intro" autoplay muted playsinline preload="auto" disablepictureinpicture tabindex="-1" poster="assets/video/intro-poster.jpg"><source src="assets/video/intro-720.mp4" type="video/mp4" media="(max-width: 900px)"><source src="assets/video/intro-1080.mp4" type="video/mp4"></video><video class="sv" muted playsinline preload="auto" disablepictureinpicture tabindex="-1" poster="assets/video/hero-poster.jpg"><source src="assets/video/hero-720.mp4" type="video/mp4" media="(max-width: 900px)"><source src="assets/video/hero-1080.mp4" type="video/mp4"></video>' if video else f'<img src="{I(img)}" alt="">')
    return f'''<section class="hero{'' if video else ' inner'}" id="top">
  <div class="media"{" data-seq" if video else ""}>{media}</div>
  {top_logo(sublogo)}
  <div class="ttl">{f'<span class="label fade">{label}</span>' if label else ''}<h1>{lines(title)}</h1>{f'<p class="sub fade">{sub}</p>' if sub else ''}</div>
  {f'<div class="caption fade">{caption}</div>' if caption else ''}
  <a class="scroll" href="#start" aria-label="Scroll down">Scroll<i></i></a>
</section>'''

def intro(title, paras, label='', cls='', sid='start'):
    ps = ''.join(f'<p>{p}</p>' for p in paras)
    return f'''<section class="sec intro {cls}" id="{sid}"><div class="w">
  <div class="vdots" style="margin-bottom:40px"></div>
  {f'<span class="label">{label}</span><div style="height:18px"></div>' if label else ''}
  <h2 class="rv-lines">{lines(title)}</h2>{ORN}
  <div class="copy">{ps}</div>
</div></section>'''

def localnav(crumbs, tabs=()):
    c = '<span class="crumb">' + '<i>›</i>'.join(f'<a href="{h}">{t}</a>' if h else f'<b>{t}</b>' for t, h in crumbs) + '</span>'
    tb = ''.join(f'<a href="{h}"{" class=on" if on else ""}>{t}<span class="ci"></span></a>' for t, h, on in tabs)
    return f'<div class="w"><div class="lnav">{c}<div class="tabs">{tb}</div></div></div>'

def chead(title, tag='', label='OCEAN PARADISE'):
    return f'<div class="chead w">{f"<span class=tag>{tag}</span>" if tag else ""}<span class="label">{label}</span><h2 class="rv-lines">{lines(title)}</h2>{ORN}</div>'

def carousel(imgs):
    sl = ''.join(f'<div class="slide" data-lb><img src="{I(x)}" alt="" loading="lazy"></div>' for x in imgs)
    return f'''<div class="car" data-lb-group><div class="vp"><div class="track">{sl}</div></div>
<div class="ctl"><span class="cnt">01 / {len(imgs):02d}</span><span class="bar"><i></i></span><span class="arrows"><button class="prev" aria-label="Previous">←</button><button class="nxt" aria-label="Next">→</button></span></div></div>'''

def bleed(img, no, title, sub=''):
    return f'<section class="bleed"><div class="im"><img src="{I(img)}" alt="" loading="lazy"></div><div class="t"><div class="no"><sup>N°</sup>{no:02d}</div><h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}</div></section>'

def numgrid(items, light=False):
    return f'<div class="numgrid{" on-light" if light else ""}">' + ''.join(f'<a href="{h}"><span class="no"><span><sup>N°</sup>{i+1:02d}</span><span class="ci"></span></span><small>{s}</small><b>{t}</b></a>' for i, (s, t, h) in enumerate(items)) + '</div>'

def tiles(items):
    return '<section class="tiles">' + ''.join(f'''<a class="tile" href="{h}"><img src="{I(img)}" alt="" loading="lazy">
  <div class="hd"><div><small>OCEAN PARADISE</small><h3>{t}</h3></div><p>{tag}</p></div>
  <div class="ft"><p>{d}</p><span class="round">→</span></div></a>''' for t, tag, d, img, h in items) + '</section>'

def card(img, title, text, pill, meta_l, meta_r, href):
    return f'''<a class="card" href="{href}"><div class="ph"><img src="{I(img)}" alt="" loading="lazy"><span class="pill">{pill}</span></div>
<div class="meta"><span>{meta_l}</span><span>{meta_r}</span></div><h3>{title}</h3><p>{text}</p></a>'''

def room_card(r):
    sd = dict(r['spec'])
    return card(r['thumb'], E(r['name']), r['card'], r['tag'], sd.get('Size'), 'Up to ' + sd.get('Max guests'), f"room-{r['slug']}.html")

def venue_card(v):
    return card(v['thumb'], E(v['name']), v['lead'], v['short'].split(' · ')[0], v['location'], v['hours'][0][2], f"dining-{v['slug']}.html")

def split(img, label, title, paras, rev=False, extra=''):
    ps = ''.join(f'<p>{p}</p>' for p in paras)
    return f'''<section class="sec"><div class="split{' rev' if rev else ''}"><div class="media"><img data-speed="-10" src="{I(img)}" alt="" loading="lazy"></div>
<div class="rv"><span class="label">{label}</span><h2>{title}</h2>{ps}{extra}</div></div></section>'''

def reserve_band(title='Your room by the|Indian Ocean <em>awaits</em>', text='Book direct for 10% off on qualifying nights, or message us on WhatsApp and we\'ll help you plan your stay.'):
    return f'''<section class="sec rband paper"><div class="w"><div class="divider">{FAN}</div><div style="height:60px"></div>
<span class="label">Book direct</span><div style="height:16px"></div><h2 class="rv-lines">{lines(title)}</h2><p>{text}</p>
<div class="ctas"><a class="btn fill" href="#" data-book>Check availability</a><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp +255 774 440 990</a></div></div></section>'''

def nextp(label, title, href, img):
    return f'<a class="next" href="{href}"><img src="{I(img)}" alt="" loading="lazy"><div class="t"><span class="label">{label}</span><h3>{title}</h3></div></a>'

def bookbar():
    return '''<section class="bookbar" id="book"><form class="bookform">
  <label><span>Check in</span><input type="date" name="ci" required></label>
  <label><span>Check out</span><input type="date" name="co" required></label>
  <label><span>Adults</span><select name="ad"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></label>
  <label><span>Children</span><select name="ch"><option>0</option><option>1</option><option>2</option><option>3</option></select></label>
  <button type="submit">Check availability <span>→</span></button>
  <div class="ages">Ages of children at check-in: <span class="ages-in" style="display:flex;gap:10px;flex-wrap:wrap"></span></div>
</form><div class="note"><span>Best rate guaranteed when you book direct.</span><span>Secure booking with the resort's reservation system.</span></div></section>'''

def strip_rows(hours):
    return '<ul class="rows">' + ''.join(f'<li><div><b>{a}</b><span>{b}</span></div><time>{c}</time></li>' for a, b, c in hours) + '</ul>'

os.makedirs(OUT, exist_ok=True)

# ================================================================ HOME
home = f'''{hero(None, 'A dream is|<em>closer</em> than you think', label='Ocean Paradise Resort &amp; Spa · Zanzibar', caption='Paradise awaits · Kiwengwa, North East Coast', video=True, sublogo='')}
{bookbar()}
<section class="sec intro sky" id="start" data-pg="Welcome" style="padding-bottom:0"><div class="w">
  <h2 class="rv-lines">{lines('Where the gardens|<em>meet</em> the Indian Ocean')}</h2>{ORN}
  <div class="copy"><p>Impressive, intimate and instantly inviting. Discover a touch of unconventional, a touch of Ocean Paradise.</p>
  <p>Built in the style of a traditional African roundhouse, with every modern comfort inside, the resort sits in six and a half hectares of tropical gardens on Zanzibar's best beach.</p>
  <p>Large patio doors open onto balconies beneath thatched makuti roofs, around a waterfall feature and one of the largest pools on the island.</p>
  <p>Make this holiday yours at Ocean Paradise.</p></div>
</div><div class="aerial"><img src="{I('zanzibar.jpg')}" alt="Aerial view of the resort grounds"></div></section>

<section class="sec deep" id="highlights" data-pg="Highlights"><div class="w bignum">
  <span class="label">A roundhouse resort on the North East coast</span>
  <div class="n" style="margin-top:22px"><span data-count="6.5" data-dec="1">6.5</span><small>ha</small></div>
  <div class="dash"></div>
  <span class="label">Tropical gardens to wander, from reception to the sand</span>
  <h2 class="hl-title" style="margin-top:20px">5 highlights <em>of</em><br>Ocean Paradise</h2>
  {numgrid([('Roundhouse rooms with balconies &amp; terraces','98 Rooms &amp; Suites','#ch-rooms'),('From two floors up to the water\'s edge','3 Restaurants &amp; 2 Bars','#ch-dining'),('Fed by a waterfall feature, framed by palms','One of the largest pools on the island','#ch-pool'),('Hot &amp; cold tubs, steam &amp; sauna','An African-themed Spa','#ch-spa'),('Full tuition &amp; certification for beginners','PADI dive centre on site','recreation.html')])}
</div></section>

<div id="ch-rooms" data-pg="Rooms">{bleed('garden6-820x600.jpg', 1, 'Rooms &amp; Suites', 'Traditional roundhouses under thatched makuti roofs')}</div>
<section class="paper" style="padding-bottom:clamp(80px,9vw,130px)">
  {chead('Rest beneath|a makuti roof', 'Six ways to stay')}
  {carousel([r['thumb'] for r in ROOMS] + ['Superior-Seafront-Exterior-820x600.jpg'])}
  <div class="cdesc"><p class="rv">Ninety-eight rooms and suites, each with large patio doors onto a balcony or terrace. Garden rooms sit on the upper terraces; the Deluxe and Seafront chalets are moments from the sand.</p></div>
  {localnav([('Stay','rooms.html'),('Rooms &amp; suites',None)], [('Overview','rooms.html',True),('Junior Suite','room-junior-suite.html',False),('Seafront','room-superior-seafront.html',False)])}
</section>

<div id="ch-dining" data-pg="Dining">{bleed('restaurant6.jpg', 2, 'Restaurants &amp; Bars', 'Seafood from the village fishermen, Swahili spice and cocktails in the pool')}</div>
<section class="paper" style="padding-bottom:clamp(80px,9vw,130px)">
  {chead('From sunrise|to lantern light', 'Three restaurants, two bars')}
  {carousel([v['thumb'] for v in VENUES] + ['mr2s.jpg','oc-rest3s.jpg'])}
  <div class="cdesc"><p class="rv">Breakfast with panoramic views at the Ocean Restaurant, lunch on the beach at Mawimbi, wood-fired pizza and themed buffets at Jahazi by the pool, and the big match at the Bahari Bar.</p></div>
  {localnav([('Dining','dining.html'),('Restaurants &amp; bars',None)], [('Overview','dining.html',True),('Mawimbi','dining-mawimbi-restaurant.html',False),('Pool Bar','dining-pool-bar.html',False)])}
</section>

<div id="ch-pool" data-pg="Pool">{bleed('beach7.jpg', 3, 'Pool &amp; Beach', 'One of the largest pools on the island, then the white sand')}</div>
<div id="ch-spa" data-pg="Spa">{bleed('Spa-Jacuzzi.jpg', 4, 'Spa &amp; Wellness', 'Four massage rooms, two Jacuzzis, a steam room and a sauna')}</div>
<section class="paper" style="padding-bottom:clamp(80px,9vw,130px)">
  {chead('Days shaped|<em>by</em> the ocean', 'Health &amp; recreation')}
  {carousel(['recration-1.jpg','activities2.jpg','Spa-Reception.jpg','recration-2.jpg','Spa-Lounge-Area.jpg','activities4.jpg'])}
  <div class="cdesc"><p class="rv">Dive with the on-site PADI centre, windsurf, sail and kayak off the beach, take a dolphin tour, then come back to the hot and cold tubs at the spa.</p></div>
  {localnav([('Experiences','recreation.html'),('Health &amp; recreation',None)], [('Overview','recreation.html',True),('Spa','recreation.html#spa',False)])}
</section>

<div id="moments" data-pg="Moments">
{tiles([('Weddings','Say yes|on the sand'.replace('|','<br>'),'A white-sand beach and the Indian Ocean behind you, plus three gifts for honeymooners.','weddings2.jpg','weddings.html'),
        ('Conference','Meet by<br>the ocean','A 415 m² round conference room for up to 145, and a boardroom for breakouts.','2017/12/AMP_9066.jpg','conference.html'),
        ('Offers','Stay longer,<br>save more','10% off direct bookings, All Inclusive with no wristbands, and stay 7, pay 6.','beach5.jpg','offers.html'),
        ('Zanzibar','The Spice<br>Island','Stone Town, spice farms, Jozani Forest, and the seasons for diving and kitesurfing.','resort5.jpg','zanzibar.html')])}
</div>

<section class="dark collage" id="community" data-pg="Community">
  <figure class="f1"><img src="{I('photo1.jpg')}" alt="" loading="lazy"></figure>
  <figure class="f2"><img src="{I('resort6.jpg')}" alt="" loading="lazy"></figure>
  <figure class="f3"><img src="{I('activities3.jpg')}" alt="" loading="lazy"></figure>
  <figure class="f4"><img src="{I('photo.jpg')}" alt="" loading="lazy"></figure>
  <figure class="f5"><img src="{I('resort3.jpg')}" alt="" loading="lazy"></figure>
  <figure class="f6"><img src="{I('beach2.jpg')}" alt="" loading="lazy"></figure>
  <div class="txt"><span class="label">Since 2004</span><div style="height:18px"></div><h2>Rooted in<br>Pwani Mchangani</h2>
  <p>From the day the resort opened, its owners have worked hand in hand with the neighbouring village.</p>
  <p>First a mosque, then a school and a dispensary. In December 2013, a maternity clinic, handed to the Ministry of Health.</p>
  <p>Today most of the seafood comes from village fishermen, and many of our team are neighbours.</p>
  <div style="margin-top:40px"><a class="btn" href="community.html">Our community project</a></div></div>
</section>
{reserve_band()}
'''
page('index.html', 'Ocean Paradise Resort & Spa · Zanzibar', home)

# ================================================================ ROOMS
comp = ''.join(f"<tr><td><a href='room-{r['slug']}.html'>{E(r['name'])}</a></td><td>{dict(r['spec']).get('Size')}</td><td>{dict(r['spec']).get('Max guests')}</td><td>{dict(r['spec']).get('Beds')}</td><td>{dict(r['spec']).get('View')}</td><td>{dict(r['spec']).get('To the beach')}</td></tr>" for r in ROOMS)
rooms = f'''{hero('garden6-820x600.jpg', 'Rooms <em>&amp;</em>|Suites', label='Stay', sub='Ninety-eight roundhouses under thatched makuti roofs, from the garden terraces down to the sea.', sublogo='ROOMS &amp; SUITES')}
{intro('Every room|<em>a</em> roundhouse', ['Every room is a traditional African roundhouse, with large patio doors opening onto a balcony or terrace.','The higher terraces sit among the gardens near reception and the Bahari Bar. The lower terrace is closer to the pool and the beach, and the Seafront chalets are just steps from the sand.','Which will you choose?'])}
{localnav([('Stay','index.html#ch-rooms'),('Rooms &amp; suites',None)], [('Overview','rooms.html',True),('Compare','#compare',False),('Amenities','#amenities',False)])}
<section class="sec"><div class="cards">{''.join(room_card(r) for r in ROOMS)}</div></section>
{bleed('Superior-Seafront-Exterior-820x600.jpg', 1, 'Seafront', 'Just eight chalets, five to ten metres from the private beach')}
<section class="sec" id="compare">{chead('At a glance', 'Compare the rooms', 'SIZES INCLUDE BALCONY OR TERRACE')}
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Room</th><th>Size</th><th>Guests</th><th>Beds</th><th>View</th><th>To the beach</th></tr></thead><tbody>{comp}</tbody></table></div></section>
<section class="sec deep" id="amenities">{chead('In every room', 'The comforts that come as standard', 'AMENITIES')}<div class="w"><div class="amen">{''.join(f'<div>{a}</div>' for a in AMEN)}</div></div></section>
{reserve_band()}
{nextp('Next', 'Restaurants <em>&amp;</em> Bars', 'dining.html', 'jr1-1140x469.jpg')}'''
page('rooms.html', 'Rooms & Suites · Ocean Paradise Zanzibar', rooms, side='ROOMS &amp; SUITES')

for i, r in enumerate(ROOMS):
    nxt = ROOMS[(i + 1) % len(ROOMS)]
    sd = dict(r['spec'])
    spec = ''.join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in r['spec'])
    notes = ''.join(f'<div><b>{k}</b><span>{v}</span></div>' for k, v in r['notes'])
    others = [x for x in ROOMS if x is not r][:3]
    title = r['name'].replace(' (Deluxe) ', '|<em>(Deluxe)</em> ').replace(' (Deluxe)', '|<em>(Deluxe)</em>').replace(' Family Unit', '|Family Unit')
    body = f'''{hero(r['hero'], title, label=r['tag'] + ' · Roundhouse', sub=r['lead'], sublogo='ROOMS &amp; SUITES')}
{intro(r['tag'] + '|<em>at</em> Ocean Paradise', r['body'], label=E(r['name']))}
{localnav([('Rooms','rooms.html'),(E(r['name']),None)], [('Overview','#start',True),('Gallery','#gallery',False),('Details','#details',False)])}
<section class="sec" id="gallery" style="padding-bottom:0">{carousel(r['gallery'])}</section>
<section class="sec" id="details">{chead('The details', E(r['name']), 'AT A GLANCE')}
<div class="w"><div class="spec2">{spec}</div>
<div class="center" style="margin-top:44px;display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn fill" href="#" data-book>Book this room</a><a class="btn" href="{WA}" target="_blank" rel="noopener">Ask on WhatsApp</a></div></div></section>
<section class="sec paper">{chead('In the room', '', 'AMENITIES')}<div class="w"><div class="amen">{''.join(f'<div>{a}</div>' for a in AMEN)}</div></div></section>
<section class="sec tight">{chead('Good to know', '', 'NOTES')}<div class="w"><div class="notes">{notes}</div></div></section>
<section class="sec paper">{chead('You may|<em>also</em> like', '', 'OTHER ROOMS')}<div class="cards">{''.join(room_card(o) for o in others)}</div></section>
{nextp('Next room', E(nxt['name']), f"room-{nxt['slug']}.html", nxt['hero'])}'''
    page(f"room-{r['slug']}.html", f"{r['name']} · Ocean Paradise Zanzibar", body, side='ROOMS &amp; SUITES', desc=r['lead'])

# ================================================================ DINING
dining = f'''{hero('restaurant6.jpg', 'Restaurants|<em>&amp;</em> Bars', label='Dining', sub='Panoramic breakfasts two floors up, seafood on the beach, cocktails in the pool.', sublogo='DINING')}
{intro('Eat <em>with</em>|the tide', ['Fresh seafood bought each day from the village fishermen, Swahili spice, wood-fired pizza and cocktails in the pool.','The day moves around the resort: breakfast at the Ocean Restaurant, lunch on the beach at Mawimbi, happy hour at Jahazi by the pool, and a film or the big match at Bahari in the evening.'])}
{localnav([('Dining',None)], [('Venues','#venues',True),('All Inclusive','#ai',False),('Dress code','#dress',False)])}
<section class="sec" id="venues"><div class="cards">{''.join(venue_card(v) for v in VENUES)}</div></section>
{''.join(bleed(v['hero'], k+1, E(v['name']), v['short']) for k, v in enumerate(VENUES[:2]))}
<section class="sec deep" id="ai"><div class="w center">
  <span class="label">All Inclusive</span><div style="height:18px"></div><h2 class="rv-lines" style="font-size:clamp(42px,5vw,74px)">{lines('Sign the docket.|<em>No</em> wristbands.')}</h2>{ORN}
  <p class="muted" style="max-width:560px;margin:0 auto 50px">Upgrade from Half Board and everything from the buffets to the house cocktails goes on the docket, 100% discounted.</p>
  <div class="stats"><div><b>46</b><small>USD per adult / night</small></div><div><b>23</b><small>USD children 3–12</small></div><div><b>Free</b><small>Infants 0–2</small></div><div><b>10–23</b><small>Drinks served daily</small></div></div>
  <div style="margin-top:50px"><a class="btn" href="offers.html#all-inclusive">Offer details</a></div>
</div></section>
<section class="sec" id="dress">{chead('Dress codes', 'Good to know', 'DINING')}
  <details class="acc"><summary>Breakfast, lunch &amp; afternoon tea</summary><div class="b">Casual, but respectful of other guests and staff.</div></details>
  <details class="acc"><summary>Dinner: gentlemen</summary><div class="b">Knee-length cargo shorts or trousers, with a shirt that covers the shoulders. No bare feet, tank tops, swimwear or gym wear.</div></details>
  <details class="acc"><summary>Dinner: ladies</summary><div class="b">A non-transparent summer dress, or knee-length shorts with a top that covers the shoulders and upper body. No bare feet, transparent clothing, mini skirts or shorts, swimwear or gym wear.</div></details>
  <details class="acc"><summary>Children</summary><div class="b">Children are also asked not to come to dinner barefoot.</div></details>
</section>
{reserve_band('Reserve a table,|<em>or</em> your stay', 'Call +255 774 440 990 or message us on WhatsApp. For Mawimbi dinners and groups, visit Guest Relations during your stay.')}
{nextp('Next', 'Health <em>&amp;</em> Recreation', 'recreation.html', 'beach7.jpg')}'''
page('dining.html', 'Restaurants & Bars · Ocean Paradise Zanzibar', dining, side='DINING')

for i, v in enumerate(VENUES):
    nxt = VENUES[(i + 1) % len(VENUES)]
    extra = []
    if v.get('meal'): extra.append(('Meal plan', v['meal']))
    if v.get('reserve'): extra.append(('Reservations', v['reserve']))
    extra.append(('Dress code', v['dress'][1]))
    notes = ''.join(f'<div><b>{k}</b><span>{t}</span></div>' for k, t in extra)
    others = [x for x in VENUES if x is not v][:3]
    title = v['name'].replace(' Restaurant', '|<em>Restaurant</em>').replace(' & ', '|<em>&amp;</em> ').replace('Pool Bar', 'Pool|<em>Bar</em>')
    body = f'''{hero(v['hero'], title, label=v['short'], sub=v['lead'], sublogo='DINING')}
{intro(v['location'] + '|<em>at</em> Ocean Paradise', v['body'], label=E(v['name']))}
{localnav([('Dining','dining.html'),(E(v['name']),None)], [('Overview','#start',True),('Hours','#hours',False),('Gallery','#gallery',False)])}
<section class="sec" id="hours">{chead('Opening hours', v['location'], E(v['name']).upper())}<div class="w">{strip_rows(v['hours'])}</div>
<div class="w" style="margin-top:50px"><div class="notes">{notes}</div></div>
<div class="center" style="margin-top:44px;display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn fill" href="tel:+255774440990">Call to reserve</a><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div></section>
<section class="sec paper" id="gallery">{chead('Moments', '', 'GALLERY')}{carousel(v['gallery'])}</section>
<section class="sec">{chead('Elsewhere|<em>at</em> the resort', '', 'MORE PLACES TO EAT &amp; DRINK')}<div class="cards">{''.join(venue_card(o) for o in others)}</div></section>
{nextp('Next', E(nxt['name']), f"dining-{nxt['slug']}.html", nxt['hero'])}'''
    page(f"dining-{v['slug']}.html", f"{v['name']} · Ocean Paradise Zanzibar", body, side='DINING', desc=v['lead'])

# ================================================================ RECREATION
exps = numgrid([(d, t, '#exp') for t, d, img in EXPS], light=True)
rec = f'''{hero('beach7.jpg', 'Health <em>&amp;</em>|Recreation', label='Experiences', sub='Dive the reef, sail the lagoon, explore Stone Town, then come back to a hot tub, a cold tub and a massage.', sublogo='EXPERIENCES')}
{intro('Days shaped|<em>by</em> the ocean', ['Everything starts on the beach, at the dive centre or at the tour desk.','The animation team runs friendly competitions through the afternoon, and the tour office can book every excursion.'])}
{localnav([('Experiences',None)], [('Activities','#exp',True),('Spa','#spa',False),('Fitness','#fitness',False)])}
<section class="sec paper" id="exp">{chead('Six ways|<em>to</em> spend the day', '', 'ACTIVITIES')}<div class="w">{exps}</div></section>
{bleed('activities2.jpg', 1, 'On the water', 'Windsurfing, sailing and kayaking from the beach')}
{split('recration-1.jpg', 'Diving', 'Learn <em>to</em> dive', ['A PADI-accredited dive company on site runs and supervises every dive trip. Beginners can take full tuition and certification with qualified instructors.','For the best visibility, come in July, August, February or March.'], extra='<div style="margin-top:30px"><a class="tlink" href="https://www.zanzibaroneocean.com" target="_blank" rel="noopener">One Ocean dive centre <span class="ci"></span></a></div>')}
<section class="sec deep" id="spa">{chead('An African-|themed Spa', 'Spa &amp; wellness', 'WELLNESS')}
  <div class="w"><div class="stats"><div><b data-count="4">4</b><small>Massage rooms</small></div><div><b data-count="2">2</b><small>Jacuzzis</small></div><div><b>Steam</b><small>Steam room</small></div><div><b>Sauna</b><small>Dry heat</small></div></div>
  <p class="center muted" style="max-width:560px;margin:50px auto 30px">Move between the hot tub and the cold tub, then choose a massage, a facial or a body, hand or foot treatment.</p>
  <div class="chips"><span>Massages</span><span>Therapies</span><span>Facials</span><span>Body treatments</span><span>Hand treatments</span><span>Foot treatments</span><span>Hot &amp; cold tubs</span></div></div>
  <div style="height:70px"></div>{carousel(['Spa-Reception.jpg','Spa-Jacuzzi.jpg','Spa-Lounge-Area.jpg'])}
</section>
<div id="fitness">{split('Spa-Fitness-Centre.jpg', 'Fitness centre', 'Keep <em>moving</em>', ['The fitness centre is set up for light exercise, with dumbbells up to 14 kg. Or swap the gym for a game of beach volleyball, billiards or table tennis.'], rev=True)}</div>
{split('activities3.jpg', 'Evenings', 'Live music <em>under</em> the stars', ['Local bands play at the themed buffet dinners at Jahazi, and there are movies and the big sporting events on the screen at the Bahari Bar every night.'])}
{tiles([('Spice tour','The Spice<br>Island','Visit the plantations that gave Zanzibar its nickname.','resort4.jpg','zanzibar.html'),('Stone Town','The old<br>city','Winding alleys, bazaars, mosques and grand Arab houses.','resort5.jpg','zanzibar.html')])}
{nextp('Next', 'Weddings <em>&amp;</em> Honeymoons', 'weddings.html', 'weddings2.jpg')}'''
page('recreation.html', 'Health & Recreation · Ocean Paradise Zanzibar', rec, side='EXPERIENCES')

# ================================================================ WEDDINGS
wed = f'''{hero('weddings2.jpg', 'Weddings <em>&amp;</em>|Honeymoons', label='Celebrate', sub='Tie the knot on a white-sand beach, with the Indian Ocean behind you.', sublogo='WEDDINGS')}
{intro('Say yes|<em>on</em> the sand', ['Say yes barefoot on the sand, then celebrate as the sun sets over the gardens.','Our sales team looks after everything from the ceremony to the celebrations afterwards, so you can simply enjoy it.','Then slow down: a lounger by the pool, or a hammock under a shady tree.'])}
<section class="sec deep">{chead('Three gifts|<em>for</em> newlyweds', 'Honeymoon extras', 'WITH YOUR WEDDING CERTIFICATE')}
<div class="w">{numgrid([('Waiting in your room on arrival','A basket of fruit &amp; flowers','#'),('With a bottle of sparkling wine','A romantic lobster dinner on the beach','#'),('At the African-themed spa','A couples foot ritual massage','#')])}</div></section>
{split('weddings1.jpg', 'Good to know', 'How <em>the</em> extras work', ['Please bring an official wedding certificate dated no more than six months before your stay. Photos, invitations, social media albums and engraved rings can\'t be accepted as proof.','Without the certificate the resort may decline the extras. They can\'t be exchanged for other services, items, discounts, money or credit.'])}
<section class="sec paper">{chead('Love on|<em>the</em> North East coast', '', 'GALLERY')}{carousel(['weddings2.jpg','weddings1.jpg','mr2s.jpg','mr1s.jpg','recration-4.jpg','Junior-Suite-Interior-Double.-820x600.jpg'])}</section>
<section class="sec rband"><div class="w"><span class="label">Plan your day</span><div style="height:16px"></div><h2 class="rv-lines">{lines('Start planning|<em>your</em> wedding')}</h2><p>Tell us your dates and ideas and our sales team will come back to you.</p><div class="ctas"><a class="btn fill" href="contact.html">Contact our wedding team</a><a class="btn" href="#" data-book>Book your stay</a></div></div></section>
{nextp('Next', 'Conference <em>&amp;</em> Groups', 'conference.html', '2017/12/AMP_9066.jpg')}'''
page('weddings.html', 'Weddings & Honeymoons · Ocean Paradise Zanzibar', wed, side='WEDDINGS')

# ================================================================ CONFERENCE
conf = f'''{hero('meeting-room-1140x469.jpg', 'Conference <em>&amp;</em>|Groups', label='Meetings', sub='A 415 m² round conference room for up to 145, a boardroom for breakouts, and the beach for everything after.', sublogo='MEETINGS')}
{intro('Meet <em>by</em>|the ocean', ['Work in a fully air-conditioned round room with a built-in screen and projector, then take the team to the beach.','Our sales team gives hands-on support with both the conference and the social side of your event, from AV technicians to gala dinners.'])}
<section class="sec paper">{chead('Two rooms,|<em>every</em> layout', '', 'CAPACITIES')}
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Room</th><th>Size</th><th>Theatre</th><th>Dining</th><th>Classroom</th><th>Boardroom</th><th>U-shape</th></tr></thead><tbody>
<tr><td>Conference room</td><td>415 m²</td><td class="num">145</td><td class="num">110</td><td class="num">100</td><td class="num">42</td><td class="num">45</td></tr>
<tr><td>Boardroom</td><td>42 m²</td><td class="num">25</td><td class="num">–</td><td class="num">12</td><td class="num">16</td><td class="num">10</td></tr></tbody></table></div>
<p class="center muted" style="margin-top:20px;font:400 14px var(--sans)">The conference room also seats 100 in a U-shape with chairs only.</p></section>
<section class="sec">{chead('Full day|<em>or</em> half day', '', 'PACKAGES')}<div class="w"><ul class="rows">
<li><div><b>Full-day package</b><span>Conference room &amp; boardroom, AV, Wi-Fi, flip charts, notepads &amp; pens, mints, water, lunch, 2 tea/coffee breaks</span></div><strong>Full day</strong></li>
<li><div><b>Half-day package</b><span>All of the above, with 1 tea/coffee break</span></div><strong>Half day</strong></li></ul>
<div style="height:40px"></div><div class="chips"><span>Additional AV</span><span>Accommodation</span><span>Welcome dinner &amp; cocktail</span><span>Gala dinner</span><span>Team excursions</span><span>Spa treatments</span><span>Coffee bar</span></div></div></section>
<section class="sec deep">{chead('Everything|<em>on</em> hand', '', 'EQUIPMENT')}<div class="w">{numgrid([('Built-in, in the main room','Screen &amp; LCD projector','#'),('With trained technicians','Audio-visual &amp; podium','#'),('Conference room &amp; boardroom','Wi-Fi throughout','#'),('With marker pens','Two flip charts','#'),('For private dinners','Acrobats, DJ, Maasai show','#'),('Or a live band','Local dance group','#')])}</div></section>
<section class="sec paper">{chead('Events', '', 'GALLERY')}{carousel(['2017/12/AMP_9066.jpg','meeting-room-1140x469.jpg','activities3.jpg','restaurant7.jpg','recration-2.jpg'])}</section>
<section class="sec rband"><div class="w"><span class="label">Plan an event</span><div style="height:16px"></div><h2 class="rv-lines">{lines('Bring <em>the</em> team|to Zanzibar')}</h2><p>Send us your dates, group size and ideas, and our sales team will put together a proposal.</p><div class="ctas"><a class="btn fill" href="contact.html">Request a proposal</a></div></div></section>
{nextp('Next', 'Special Offers', 'offers.html', 'beach5.jpg')}'''
page('conference.html', 'Conference & Incentive Groups · Ocean Paradise Zanzibar', conf, side='MEETINGS')

# ================================================================ OFFERS
per = '<div class="periods"><span>1 Jun – 15 Jul 2026</span><span>21 Aug – 22 Dec 2026</span><span>10 Jan – 31 Mar 2027</span></div>'
offers = f'''{hero('beach5.jpg', 'Special|<em>Offers</em>', label='Book direct', sub='We guarantee the best rates all year. Book direct for these offers.', sublogo='OFFERS')}
<div id="start"></div>
<section>
<div class="offer" id="direct"><div class="oi"><img src="{I('resort7.jpg')}" alt=""><span class="big">10%</span></div><div class="ob rv">
  <span class="label">Book direct</span><h3>10% off <em>direct</em> bookings</h3><p>Book through our official website and save 10% on qualifying nights, in every room category.</p>
  <span class="label" style="margin-top:20px">Valid for stays</span>{per}<div><a class="btn fill" href="#" data-book>Book direct</a></div>
  <p class="fine">Direct online bookings only. Not valid on Full Board or All Inclusive upgrades or holiday supplements. Subject to availability. The discount applies to qualifying nights only.</p></div></div>
<div class="offer" id="all-inclusive"><div class="oi"><img src="{I('beach5.jpg')}" alt=""><span class="big">AI</span></div><div class="ob rv">
  <span class="label">All Inclusive</span><h3>All Inclusive, <em>no</em> wristbands</h3><p>An upgrade on top of the Half Board rate. Sign the order docket for everything; included items are 100% discounted.</p>
  <div class="prices"><div><b>USD 46</b><small>Adults (13+), per night</small></div><div><b>USD 23</b><small>Children 3–12, per night</small></div><div><b>Free</b><small>Infants 0–2</small></div></div>
  <ul class="ticks"><li>Buffet breakfast, buffet lunch &amp; themed buffet dinner</li><li>Afternoon coffee or tea with a snack</li><li>Soft drinks, bottled water &amp; fresh juices</li><li>Local beer, house wine &amp; local spirits</li><li>Daily cocktail specials, coffee &amp; tea</li></ul>
  <div><a class="btn fill" href="#" data-book>Book with All Inclusive</a></div>
  <p class="fine">Runs from 12:00 on arrival to 12:00 on departure, with drinks served daily from 10:00 to 23:00. Must cover the whole booking and every night. Valid 6 January 2026 to 5 January 2028.</p></div></div>
<div class="offer" id="long-stay"><div class="oi"><img src="{I('Superior-Seafront-Exterior-820x600.jpg')}" alt=""><span class="big">7=6</span></div><div class="ob rv">
  <span class="label">Long stay</span><h3>Stay 7, <em>save</em> up to 19%</h3><p>Stay seven nights or more and the last night is on us, in the Deluxe, Deluxe Seafront and Junior Suite categories.</p>
  <span class="label" style="margin-top:20px">Valid for stays</span>{per}<div><a class="btn fill" href="#" data-book>Plan a long stay</a></div>
  <p class="fine">Direct website bookings only. Minimum 7 nights within the stay periods. Not valid on Full Board or All Inclusive upgrades or holiday supplements. Subject to availability.</p></div></div>
</section>
{reserve_band()}
{nextp('Next', 'About <em>the</em> Resort', 'about.html', 'resort5.jpg')}'''
page('offers.html', 'Special Offers · Ocean Paradise Zanzibar', offers, side='OFFERS')

# ================================================================ ABOUT
about = f'''{hero('resort5.jpg', 'A touch <em>of</em>|the unconventional', label='About us', sub='A leading five-star resort on Zanzibar\'s North East coast, facing the Indian Ocean.', sublogo='THE RESORT')}
{intro('Impressive,|<em>intimate</em> &amp; inviting', ['Ocean Paradise Resort &amp; Spa is built in the style of a traditional African roundhouse, with modern comforts inside.','Round chalets with thatched makuti roofs sit among landscaped gardens, around a waterfall feature and one of the largest pools on the island.','The resort is partially owned and managed by Gulf Hotels Group.'])}
<section class="sec tight"><div class="stats"><div><b data-count="98">98</b><small>Rooms &amp; suites</small></div><div><b data-count="6.5" data-dec="1">6.5</b><small>Hectares</small></div><div><b data-count="2004">2004</b><small>Year opened</small></div><div><b data-count="45">45</b><small>Minutes from the airport</small></div></div></section>
{bleed('resort3.jpg', 1, 'Arrival', 'About 45 minutes from the airport, through unspoilt scenery and traditional villages')}
<section class="paper" style="padding-bottom:clamp(80px,9vw,130px)">{chead('The first|walk through', 'From reception to the sand')}{carousel(['resort3.jpg','resort1.jpg','Superior-Exterior-3-820x600.jpg','beach4.jpg','beach3.jpg'])}
<div class="cdesc"><p class="rv">You're welcomed at reception with a view of the ocean. Palm-lined paths lead through the gardens and past the makuti-roofed chalets to the great pool, and then the white-sand beach.</p></div></section>
<section class="sec">{chead('Part of|<em>the</em> village', '', 'SINCE 2004')}<div class="w"><ul class="rows">
<li><div><b>The resort opens</b><span>Ocean Paradise welcomes its first guests on the North East coast.</span></div><strong>2004</strong></li>
<li><div><b>A mosque, a school and a dispensary</b><span>The first community projects in Pwani Mchangani.</span></div><strong>The early years</strong></li>
<li><div><b>A maternity clinic</b><span>Built by the project and handed to the Ministry of Health.</span></div><strong>23 Dec 2013</strong></li>
<li><div><b>Local by design</b><span>Seafood from village fishermen, local produce, and neighbours on the team.</span></div><strong>Today</strong></li></ul>
<div class="center" style="margin-top:40px"><a class="btn" href="community.html">Our community project</a></div></div></section>
{reserve_band()}
{nextp('Next', 'About Zanzibar', 'zanzibar.html', 'beach3.jpg')}'''
page('about.html', 'About Us · Ocean Paradise Zanzibar', about, side='THE RESORT')

# ================================================================ ZANZIBAR
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
heights = [80,85,75,35,35,95,100,100,100,95,60,80]
tags = {1:['dive'],2:['dive'],3:['rain'],4:['rain'],5:['kite'],6:['dive','kite'],7:['dive','kite'],8:['kite'],9:['kite'],10:['rain']}
tn = {'dive':'Dive','kite':'Kite','rain':'Rains'}
clim = ''.join(f'<div class="m"><div class="bar"><i style="height:{h}%"></i></div><small>{m}</small><div class="tg">{"".join(f"<span class=tg-{t}>{tn[t]}</span>" for t in tags.get(i,[]))}</div></div>' for i,(m,h) in enumerate(zip(months,heights)))
zan = f'''{hero('beach3.jpg', 'About|<em>Zanzibar</em>', label='The Spice Island', sub='Turquoise water, spice-scented markets and a stone city that has barely changed in 200 years.', sublogo='ZANZIBAR')}
{intro('The island|<em>of</em> spice', ['Zanzibar enjoys holiday weather most of the year, with temperatures of 25 to 28°C and seven to eight hours of sunshine a day.','Kiswahili and English are spoken, and a friendly "Jambo" goes a long way.'])}
{split('resort4.jpg', 'Stone Town', 'The island\'s <em>cultural</em> heart', ['Stone Town, the old city, has stayed largely unchanged for about 200 years. Lose yourself in its winding alleys, bazaars, mosques and grand Arab houses.','Our tour office can arrange a visit for history and shopping.'])}
<section class="sec deep">{chead('When|<em>to</em> come', '', 'THE SEASONS')}
<p class="center muted" style="max-width:600px;margin:0 auto;padding:0 24px">Long rains fall in April and May, and short rains can come in November. June to October is cooler and less humid; December to February is dry but hot.</p>
<div class="climate">{clim}</div>
<div class="legend"><span><i style="background:linear-gradient(#cfe3ee,var(--sky))"></i>Relative conditions (illustrative)</span><span><i class="tg-dive"></i>Best diving</span><span><i class="tg-kite"></i>Kitesurf season</span><span><i class="tg-rain"></i>Rains</span></div></section>
<section class="sec paper">{chead('Before|<em>you</em> go', '', 'GOOD TO KNOW')}<div class="w"><div class="notes">
<div><b>Dress &amp; culture</b><span>Zanzibar is predominantly Muslim. In towns and villages, please cover shoulders and knees. Beach and resort areas are more relaxed. Breaking the dress code can bring fines of US$700 to US$5,000.</span></div>
<div><b>Currency</b><span>The Tanzanian Shilling is the official currency, and US dollars, euros and pounds are widely accepted. Exchange money at a bank or registered bureau, not at hotels.</span></div>
<div><b>Language</b><span>Kiswahili and English.</span></div></div></div></section>
{bleed('activities2.jpg', 1, 'Dive Jul–Aug &amp; Feb–Mar', 'Kitesurf from June to October')}
{reserve_band()}
{nextp('Next', 'Community <em>Project</em>', 'community.html', 'resort2.jpg')}'''
page('zanzibar.html', 'About Zanzibar · Ocean Paradise Zanzibar', zan, side='ZANZIBAR')

# ================================================================ COMMUNITY
com = f'''{hero('resort2.jpg', 'Community|<em>Project</em>', label='Since 2004', sub='A mosque, a school, a dispensary and a maternity clinic, built with the neighbouring village of Pwani Mchangani.', sublogo='COMMUNITY')}
{intro('How|<em>it</em> began', ['The owners visited the village during construction, and after the resort opened in 2004 they began building with it.','The first project was a mosque, then a school, then a shared dispensary, which is still the only health clinic for the people nearby.'])}
<section class="sec deep">{chead('Pwani Mchangani|<em>in</em> numbers', '', 'THE VILLAGE TODAY')}
<div class="stats" style="grid-template-columns:repeat(3,1fr)"><div><b data-count="2500">2,500</b><small>Residents</small></div><div><b data-count="638">638</b><small>Children at school</small></div><div><b><span data-count="35">35</span>%</b><small>Adult literacy</small></div></div>
<div style="height:30px"></div><div class="stats" style="grid-template-columns:repeat(3,1fr)"><div><b>&lt;$3</b><small>Income per person / month</small></div><div><b data-count="6">6</b><small>Average family size</small></div><div><b><span data-count="5">5</span>%</b><small>Go on to further education</small></div></div></section>
{split('photo1.jpg', 'Maternal health', 'A maternity <em>clinic</em>', ['Many women still travel long distances, at real cost, to give birth, and some deliver at home without medical help.','The project built a maternity clinic, which opened on 23 December 2013 and was handed over to the Ministry of Health.'])}
{split('photo.jpg', 'Education', '638 children, <em>one</em> school', ['About 415 primary pupils (ages 6 to 15) and 223 secondary pupils (ages 15 to 20) are enrolled.','The goals are better literacy, computer skills and languages, and long-term scholarship funds for capable students who can\'t afford further study.'], rev=True)}
<section class="sec paper">{chead('Giving back,|<em>every</em> day', '', 'RESPONSIBLE TOURISM')}<div class="w">{numgrid([('Bought daily from the village fishermen','Local seafood &amp; produce','#'),('Gardeners, stewards, cooks, maintenance','Local jobs','#'),('No bathtubs; garden water recycled','Saving water','#'),('Recycling and beach clean-ups with pupils','Less plastic','#')], light=True)}</div></section>
<section class="sec rband"><div class="w"><span class="label">Get involved</span><div style="height:16px"></div><h2 class="rv-lines">{lines('Take a free|<em>village</em> tour')}</h2><p>Ask our staff about the programmes, or speak to Management about donations, which are always welcome.</p><div class="ctas"><a class="btn fill" href="contact.html">Get in touch</a></div></div></section>
{nextp('Next', 'Gallery', 'gallery.html', 'beach4.jpg')}'''
page('community.html', 'Community Project · Ocean Paradise Zanzibar', com, side='COMMUNITY')

# ================================================================ GALLERY
G = {'resort':['resort1.jpg','resort2.jpg','resort3.jpg','resort5.jpg','resort7.jpg','garden6-820x600.jpg','Superior-Exterior-3-820x600.jpg','Superior-Seafront-Exterior-820x600.jpg','Junior-Suite-820x600.jpg','resort6.jpg'],
     'rooms':['rooms1.jpg','rooms2.jpg','rooms3.jpg','Junior-Suite-Lounge-820x600.jpg','Superior-Seafront-Interior-Double.-820x600.jpg','All-Rooms-Interior-Twin.-820x600.jpg','Superior-Interior-Bathroom.-820x600.jpg','garden3-820x600.jpg'],
     'beach':['beach1.jpg','beach2.jpg','beach3.jpg','beach4.jpg','beach5.jpg','beach6.jpg','beach7.jpg','recration-3.jpg','recration-4.jpg'],
     'activities':['activities1.jpg','activities2.jpg','activities3.jpg','activities4.jpg','recration-1.jpg','recration-2.jpg','Spa-Jacuzzi.jpg','Spa-Lounge-Area.jpg','Spa-Reception.jpg'],
     'dining':['restaurant1.jpg','restaurant2.jpg','restaurant4.jpg','restaurant5.jpg','restaurant6.jpg','restaurant7.jpg','mr2s.jpg','oc-rest3s.jpg','bbl2s.jpg','jr1s.jpg']}
inter = []
for n in range(max(len(v) for v in G.values())):
    for k, l in G.items():
        if n < len(l): inter.append((k, l[n]))
figs = ''.join(f'<figure data-cat="{k}" data-lb><img src="{I(x)}" alt="" loading="lazy"></figure>' for k, x in inter)
labels = [('all','All'),('resort','Resort'),('rooms','Rooms'),('beach','Beach &amp; pool'),('activities','Activities &amp; spa'),('dining','Restaurants &amp; bars')]
gal = f'''{hero('recration-3.jpg', 'Gallery', label='Moments', sub='The resort, the rooms, the beach and the pool, the activities and the restaurants.', sublogo='GALLERY')}
<section class="sec" id="start"><div class="filters">{''.join(f'<button data-f="{k}"{" class=on" if k=="all" else ""}>{l}</button>' for k,l in labels)}</div><div class="masonry" data-lb-group>{figs}</div></section>
{reserve_band()}
{nextp('Next', 'Locate <em>us</em>', 'locate.html', 'resort5.jpg')}'''
page('gallery.html', 'Gallery · Ocean Paradise Zanzibar', gal, side='GALLERY')

# ================================================================ LOCATE
loc = f'''{hero('resort5.jpg', 'Find|<em>your</em> way here', label='Locate us', sub='Kiwengwa Road, Pwani Mchangani, on the North East coast of Zanzibar.', sublogo='ACCESS')}
{intro('About|<em>45</em> minutes', ['The road from Zanzibar Airport runs through unspoilt countryside and traditional villages to the North East coast.','Satellite navigation is the easiest way to find us. In Google Maps, enter 5.936632S 39.360688E.'])}
<section class="sec tight"><div class="contacts"><div><small>Address</small><p>Kiwengwa Road,<br>Pwani Mchangani</p></div><div><small>Latitude</small><p>5°56′11.88″ S</p></div><div><small>Longitude</small><p>39°21′38.48″ E</p></div><div><small>Transfers</small><a href="{WA}" target="_blank" rel="noopener">Arrange on WhatsApp</a></div></div>
<div class="center" style="margin-top:40px"><a class="btn fill" href="https://www.google.com/maps/search/?api=1&query=-5.936632,39.360688" target="_blank" rel="noopener">Open in Google Maps</a></div></section>
<section><iframe class="map" loading="lazy" src="https://www.google.com/maps?q=-5.936632,39.360688&z=11&output=embed" title="Map of Ocean Paradise Resort"></iframe></section>
{nextp('Next', 'Contact <em>us</em>', 'contact.html', 'beach2.jpg')}'''
page('locate.html', 'Locate Us · Ocean Paradise Zanzibar', loc, side='ACCESS')

# ================================================================ CONTACT
countries = ['Bahrain','Kuwait','Oman','Qatar','Saudi Arabia','United Arab Emirates','Austria','Belgium','France','Germany','Italy','Netherlands','Spain','Sweden','Switzerland','United Kingdom','Kenya','South Africa','Tanzania','United States','Other']
contact = f'''{hero('beach2.jpg', 'We\'d love|<em>to</em> hear from you', label='Contact', sub='We\'re at your service 24 hours a day, 7 days a week.', sublogo='CONTACT')}
<section class="sec" id="start"><div class="contacts"><div><small>Phone</small><a href="tel:+255245504000">+255 24 550 4000</a></div><div><small>WhatsApp</small><a href="{WA}" target="_blank" rel="noopener">+255 774 440 990</a></div><div><small>Email</small><a href="mailto:info@oceanparadisezanzibar.com" style="font-size:18px">info@ocean&shy;paradisezanzibar.com</a></div><div><small>Reservations</small><a href="#" data-book>Book online</a></div></div></section>
<section class="sec paper">{chead('Send us|<em>a</em> message', '', 'ENQUIRIES')}
<form class="form w"><label>First name *<input required></label><label>Last name *<input required></label><label>Email address *<input type="email" required></label><label>Mobile<input type="tel"></label>
<label>Country<select><option value="">Select…</option>{''.join(f'<option>{c}</option>' for c in countries)}</select></label><label>Address<input></label>
<label class="full">Your message *<textarea required placeholder="Dates, room type, number of guests…"></textarea></label>
<div class="full center"><button class="btn fill" type="submit">Send enquiry</button></div>
<div class="ok">Thank you. Your message has been received and our team will be in touch shortly. (Concept: connect this form to the resort's mail system.)</div></form></section>
<section><iframe class="map" loading="lazy" src="https://www.google.com/maps?q=-5.936632,39.360688&z=11&output=embed" title="Map"></iframe></section>'''
page('contact.html', 'Contact Us · Ocean Paradise Zanzibar', contact, side='CONTACT')

# ================================================================ CAREERS
car = f'''{hero('resort3.jpg', 'Careers', label='Join us', sub='Join the team at one of Zanzibar\'s leading five-star resorts.', sublogo='CAREERS')}
{intro('Work|<em>with</em> us', ['If you\'d like to work at Ocean Paradise, we\'d love to hear from you. Email your CV and tell us which area of the resort interests you.','Many of our team come from the neighbouring village of Pwani Mchangani, working as gardeners, room stewards, cooks and maintenance staff.'])}
<section class="sec paper" style="padding-top:0"><div class="w">{numgrid([('Front office, housekeeping, guest relations','Rooms','mailto:info@oceanparadisezanzibar.com'),('Three restaurants, two bars, the kitchens','Food &amp; beverage','mailto:info@oceanparadisezanzibar.com'),('Therapists, animation, activities','Spa &amp; recreation','mailto:info@oceanparadisezanzibar.com')], light=True)}
<div class="center" style="margin-top:60px"><a class="btn fill" href="mailto:info@oceanparadisezanzibar.com?subject=Careers%20at%20Ocean%20Paradise">Email your CV</a></div></div></section>'''
page('careers.html', 'Careers · Ocean Paradise Zanzibar', car, side='CAREERS')

# ================================================================ LEGAL
for slug, title, src in [('privacy','Privacy Policy','privacy-policy/'),('terms','Terms &amp; Conditions','terms-conditions/')]:
    body = f'''{hero('beach3.jpg', title.replace(' ', '|', 1), label='Legal', sublogo='LEGAL')}
<section class="sec intro" id="start"><div class="w"><div class="copy"><p>The full legal text from the current website will be moved here when the site is built.</p><p><a class="tlink" href="{OLD}{src}" target="_blank" rel="noopener">Read the current version <span class="ci"></span></a></p></div></div></section>'''
    page(f'{slug}.html', f"{html.unescape(title)} · Ocean Paradise Zanzibar", body, side='LEGAL')

print(len(PAGES), 'pages')
