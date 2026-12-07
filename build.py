# Builds the 4 pages of the Asli Founder site from shared parts.
# Run: python build.py   (writes index.html, learn.html, shopnomics.html, founders.html)
import json, pathlib, hashlib
HERE = pathlib.Path(__file__).parent
def ver(f):  # cache-buster: changes whenever the file changes
    return hashlib.md5((HERE / f).read_bytes()).hexdigest()[:8]
DM = "https://ig.me/m/aslifounder"
IG = "https://www.instagram.com/aslifounder/"
DEMO = "https://danishhfz99.github.io/shopnomics/"

TICK = '<path d="M5 21 l10 11 l20 -26" fill="none" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
def mark(label):
    return f'''<a class="mark" href="index.html" aria-label="{label}"><span class="mark__row"><span class="mark__asli">asli</span><svg class="mark__tick" viewBox="0 0 40 40" aria-hidden="true">{TICK}</svg></span><span class="mark__founder">founder</span></a>'''
GO = '<svg aria-hidden="true"><use href="#i-go"/></svg>'
PLAY = '<svg aria-hidden="true"><use href="#i-play"/></svg>'
SPRITE = f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-tick" viewBox="0 0 40 40"><path d="M5 21 l10 11 l20 -26" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-cross" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></symbol>
<symbol id="i-go" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4.5v15l12-7.5z" fill="currentColor"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 8h16M4 16h16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></symbol>
</svg>'''
PAGES = [("index.html", "Home"), ("learn.html", "Learn"), ("shopnomics.html", "Shopnomics"), ("services.html", "For startups"), ("founders.html", "Why founders")]

def nav(cur):
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a></li>' for h, t in PAGES[1:])
    mlinks = "".join(f'<li><a href="{h}" style="--i:{i}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a></li>' for i, (h, t) in enumerate(PAGES))
    return f'''<header class="nav"><div class="wrap nav__in">
{mark("Asli Founder, home")}
<ul class="nav__links">{links}</ul>
<div class="nav__end"><a class="btn btn--line" href="{DM}" target="_blank" rel="noopener">Message us</a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><svg><use href="#i-menu"/></svg></button></div>
</div></header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
<div class="menu__top">{mark("Asli Founder, home")}<button class="burger" type="button" aria-label="Close menu"><svg><use href="#i-x"/></svg></button></div>
<ul>{mlinks}</ul>
<a class="btn" href="{DM}" target="_blank" rel="noopener">Message @aslifounder {GO}</a>
</div>'''

def foot(h2="Send WEBINAR on Instagram.", p="Ask for the next date and how to join. We reply in your DMs."):
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in PAGES[1:])
    return f'''<footer class="foot on-blue"><div class="wrap">
<div class="foot__cta"><h2 data-reveal>{h2}</h2><div data-reveal style="--i:1"><p>{p}</p><a class="btn" href="{DM}" target="_blank" rel="noopener">Message @aslifounder {GO}</a></div></div>
<div class="foot__mast">{mark("Asli Founder, home")}<div>
<ul class="foot__links">{links}<li><a href="{IG}" target="_blank" rel="noopener">Instagram</a></li></ul>
<p class="foot__small">© 2026 Asli Founder, Kolkata. Shopnomics is made by Asli Founder.</p></div></div>
</div></footer>'''

PLAYER = '''<dialog class="player" aria-label="Video player"><span class="visually-hidden">Video</span>
<button class="player__close" type="button" aria-label="Close video"><svg><use href="#i-x"/></svg></button>
<video controls playsinline preload="none" poster="media/saree.jpg"></video></dialog>'''

def page(file, title, desc, body, extra_head=""):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anek+Latin:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v={ver('site.css')}{ver('tokens.css')}{ver('base.css')}">
<script>document.documentElement.classList.add('js');</script>{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
{nav(file)}
<main id="main">
{body}
</main>
{foot(*FOOTS.get(file, ()))}
{PLAYER}
<div class="wipe" aria-hidden="true"><svg viewBox="0 0 40 40">{TICK}</svg></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="site.js?v={ver('site.js')}"></script>
</body>
</html>
'''
    (HERE / file).write_text(html, encoding="utf-8")

FOOTS = {"shopnomics.html": ("Send SHOP on Instagram.", "Ask for early access, and we will help you set it up for your shop.")}

def reel_tile(name, title, loop=False, label="Play"):
    v = (f'<video src="media/{name}.mp4" poster="media/{name}.jpg" muted loop playsinline preload="metadata" aria-hidden="true"></video>' if loop
         else f'<img src="media/{name}.jpg" width="540" height="960" alt="" loading="lazy">')
    return f'''<button class="reel" type="button" data-play="media/{name}.mp4" data-poster="media/{name}.jpg" data-title="{title}" aria-label="Play video: {title}">{v}<span class="reel__play"><i>{PLAY}</i>{label}</span></button>'''

def hero_reel(name, title):
    return f'''<div class="hero__reel rise" data-loop>
{reel_tile(name, title, loop=True, label="Watch with sound")}
<button class="btn btn--line" type="button" data-loop-toggle style="margin-top: var(--space-md); min-height: 44px; font-size: var(--text-md)">Pause preview</button>
</div>'''

def hero(h1, lede, acts, right, long=False, tick=False):
    bt = f'<svg class="bigtick" viewBox="0 0 40 40" aria-hidden="true"><path pathLength="100" d="M5 21 l10 11 l20 -26" fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>' if tick else ""
    return f'''<section class="hero on-blue" aria-labelledby="hero-h">{bt}
<div class="wrap hero__grid"><div>
<h1 id="hero-h" data-split{' class="long"' if long else ''}>{h1}</h1>
<p class="hero__lede rise">{lede}</p>
<div class="hero__acts rise">{acts}</div>
</div>{right}</div></section>'''

def play_btn(name, title, text):
    return f'<button class="btn btn--line btn--play" type="button" data-play="media/{name}.mp4" data-poster="media/{name}.jpg" data-title="{title}"><span class="ring">{PLAY}</span>{text}</button>'

def marquee(words):
    item = "".join(f'<span>{w}</span><svg viewBox="0 0 40 40" aria-hidden="true">{TICK}</svg>' for w in words)
    return f'''<div class="marquee" aria-label="{', '.join(words)}"><div class="marquee__track"><div class="marquee__group">{item}</div><div class="marquee__group" aria-hidden="true">{item}</div></div>
<button class="marquee__toggle" type="button">Pause</button></div>'''

REELS = [("saree", "₹500 saree, ₹5 profit"), ("costing", "₹299 product, ₹10 profit"),
         ("china", "Buying from China, step by step"), ("shopnomics", "Ravi’s shop"), ("webinar", "What the live class covers")]
def rail(head="Lessons in sixty seconds.", items=REELS):
    lis = "".join(f'<li>{reel_tile(n, t)}<h3>{t}</h3></li>' for n, t in items)
    return f'''<section class="rail-sec" aria-labelledby="rail-h" data-rail>
<div class="wrap rail-sec__head"><h2 class="h2" id="rail-h" data-reveal>{head}</h2>
<div class="rail-btns"><button type="button" data-dir="-1" aria-label="Previous videos"><svg><use href="#i-go"/></svg></button><button type="button" data-dir="1" aria-label="Next videos"><svg><use href="#i-go"/></svg></button></div></div>
<ul class="rail" tabindex="0" aria-label="Short lesson videos">{lis}</ul></section>'''

# ---------------- HOME ----------------
STATS = [
    ('', "Numbers", "Real costs, margins and profit, never round guesses.", ""),
    ('', "Mistakes", "What failed, what it cost, and why.", ""),
    ('', "Wins", "What worked, and how you can repeat it.", ""),
    ('', "Steps", "Things you can do in your business on Monday.", ""),
    ('', "Live", "Ask your own question, get a straight answer.", ""),
]
stats = "".join(f'<li class="stat"><b {a}>{v}</b><div><p>{p}</p>{f"<small>{s}</small>" if s else ""}</div></li>' for a, v, p, s in STATS)
TRIES = [("fail", "Just follow your passion", "Gyaan"), ("win", "Know your margin before you start", "Asli"),
         ("fail", "Scale fast, profit later", "Gyaan"), ("win", "Grow only as fast as your cash allows", "Asli"),
         ("fail", "Be everywhere at once", "Gyaan"), ("win", "Win one channel, then add the next", "Asli")]
tries = "".join(f'<li class="try try--{k}" style="--i:{i}"><span class="try__dot" aria-hidden="true"><svg><use href="#i-{"cross" if k == "fail" else "tick"}"/></svg></span><h3>{t}</h3><span>{s}</span></li>' for i, (k, t, s) in enumerate(TRIES))
COSTS = [("Shop rent", 60), ("Staff salary", 50), ("Discount after bargaining", 30), ("Credit never paid back", 20), ("Electricity", 15), ("Transport", 15), ("Carry bag", 5)]
costs = "".join(f'<li><button class="cost" type="button" aria-pressed="false" data-amt="{a}"><span class="cost__name"><span class="cost__sw" aria-hidden="true"></span>{n}</span><span class="cost__amt">− ₹{a}</span></button></li>' for n, a in COSTS)

home = hero("Learn business from real founders.", "Live classes from working founders, and tools built for real shops.",
            f'<a class="btn" href="{DM}" target="_blank" rel="noopener">Ask for the next class {GO}</a>' + play_btn("saree", "₹500 saree, ₹5 profit", "Watch a lesson"),
            hero_reel("saree", "₹500 saree, ₹5 profit"), tick=True)
home += marquee(["Real founders", "Real numbers", "Real mistakes", "Real wins", "No gyaan"])
home += f'''
<section class="score" aria-labelledby="score-h">
<div class="wrap score__head"><h2 class="h2" id="score-h" data-reveal>What a real founder brings.</h2><p class="lede" data-reveal style="--i:1">Not theory from a stage. What happened, with real money on the line.</p></div>
<div class="score__pin" data-hpin><ul class="score__track" style="list-style:none;margin:0">{stats}</ul></div>
<div class="progress" aria-hidden="true"><i></i></div>
</section>
<section class="doors wrap" aria-labelledby="doors-h">
<div class="doors__head"><h2 class="h2" id="doors-h" data-reveal>Two ways we can help you.</h2><p class="lede" data-reveal style="--i:1">Learn what works from people doing it, or use tools built for real problems.</p></div>
<div class="doors__grid">
<a class="door door--learn" href="learn.html" data-reveal><video src="media/webinar.mp4" poster="media/webinar.jpg" muted loop playsinline preload="none" aria-hidden="true"></video><span class="door__go" aria-hidden="true"><svg><use href="#i-go"/></svg></span><span class="door__verb">Learn</span><span class="door__body"><h3>Live classes in Hinglish and English</h3><p>Business basics first, then e-commerce, then quick commerce.</p></span></a>
<a class="door door--build" href="shopnomics.html" data-reveal style="--i:1"><video src="media/shopnomics.mp4" poster="media/shopnomics.jpg" muted loop playsinline preload="none" aria-hidden="true"></video><span class="door__go" aria-hidden="true"><svg><use href="#i-go"/></svg></span><span class="door__verb">Build</span><span class="door__body"><h3>Tools for people who run a business</h3><p>First up: Shopnomics, the hisaab app for shops.</p></span></a>
</div></section>
<section class="lesson wrap" aria-labelledby="lesson-h">
<div class="lesson__grid"><div><h2 class="h2" id="lesson-h" data-reveal>Try a lesson in ten seconds.</h2><p class="lede" data-reveal style="--i:1; margin-top: var(--space-md)">It is easy to count only the supplier price. Switch on the costs that hide behind it.</p></div>
<div class="slip" id="slip" role="group" aria-labelledby="slip-h" data-reveal>
<div class="slip__head"><h3 id="slip-h">You sold a ₹500 saree.</h3><span>Example numbers</span></div>
<ul class="slip__rows"><li class="slip__fixed"><span>Sale</span><span>₹500</span></li><li class="slip__fixed"><span>Saree from the supplier</span><span>− ₹300</span></li>{costs}</ul>
<div class="slip__total"><p>What you keep</p><output class="slip__keep" id="keep" aria-live="polite">₹200</output></div>
<p class="slip__note" id="note">Tap a cost to add it.</p>
<div class="slip__acts"><button class="chip" type="button" id="countAll">Count every cost</button><button class="chip chip--quiet" type="button" id="reset">Start over</button></div>
</div></div></section>
{rail()}'''
page("index.html", "Asli Founder", "Learn business from real founders. Live classes, and Shopnomics, the hisaab app for shops.", home)

# ---------------- LEARN ----------------
TOPICS = [
    ("How a business really makes money", ["Revenue, gross margin and net margin, in plain words", "Why a busy business can still lose money", "The three numbers to check every month"]),
    ("Fixed costs and variable costs", ["Rent, salaries and bills, against costs that grow with every sale", "How fixed costs quietly sink small businesses", "Turning a fixed cost into a variable one"]),
    ("Break-even", ["How many sales before you start earning", "Working out your own break-even, live", "What moves it: price, cost or volume"]),
    ("Pricing that leaves profit", ["Every cost that hides between price and profit", "What discounts and bargaining really cost you", "A price your customer accepts and you can live on"]),
    ("Cash flow", ["Profit and cash are not the same thing", "Credit given, credit taken, and stock that sits", "Keeping enough cash to stay in business"]),
    ("Growth", ["Good growth and expensive growth", "When to add a product, a channel or a city", "Growing without running out of money"]),
    ("Choosing your first channel", ["General trade, modern trade, retail and online, compared", "What each channel costs you to enter", "Picking the first one for your product"]),
]
topics = "".join(f'<li><button class="topic" type="button" data-topic="{i}" aria-haspopup="dialog"><span class="topic__n">{i+1:02d}</span><span class="topic__open" aria-hidden="true"><svg><use href="#i-plus"/></svg></span><span class="topic__t">{t}</span></button></li>' for i, (t, _) in enumerate(TOPICS))
tdata = json.dumps([{"title": t, "points": p} for t, p in TOPICS], ensure_ascii=False)
learn = hero("Learn business from the inside.", "Live classes from founders still selling online and offline, every day.",
             f'<a class="btn" href="{DM}" target="_blank" rel="noopener">Ask for the next date {GO}</a>' + play_btn("webinar", "What the live class covers", "Watch the trailer"),
             hero_reel("webinar", "What the live class covers"), long=True)
learn += f'''
<section class="facts wrap" aria-label="The live class at a glance"><div class="facts__row" data-reveal>
<div><b>1 hour</b><span>one topic list, start to end</span></div><div><b>Live</b><span>on video, not recorded</span></div><div><b>Small</b><span>batches, so you can ask</span></div><div><b>2 languages</b><span>Hinglish or English</span></div>
</div></section>
<section class="path-sec wrap" aria-labelledby="path-h">
<div class="topics-sec__head"><h2 class="h2" id="path-h" data-reveal>Three levels, in the right order.</h2><p class="lede" data-reveal style="--i:1">Channels change every year. How money works does not, so we start there.</p></div>
<ol class="path">
<li class="level level--1" style="--i:0"><div class="level__top"><span>Level 1, start here</span><em>Live class now</em></div><h3>Business basics</h3><p>Margins, fixed costs, break-even, pricing, cash flow and growth.</p><ul><li>Margins</li><li>Fixed costs</li><li>Break-even</li><li>Pricing</li><li>Cash flow</li><li>Growth</li></ul></li>
<li class="level level--2" style="--i:1"><div class="level__top"><span>Level 2</span><em>Coming next</em></div><h3>Selling online</h3><p>Marketplaces, your own website, and what each one really costs per order.</p><ul><li>Marketplaces</li><li>Commissions and returns</li><li>Listings that sell</li><li>Ads</li><li>D2C website</li></ul></li>
<li class="level level--3" style="--i:2"><div class="level__top"><span>Level 3</span><em>After that</em></div><h3>Quick commerce</h3><p>How dark stores work, getting listed, and planning stock that sells in minutes.</p><ul><li>Dark stores</li><li>Getting listed</li><li>Stock planning</li><li>Ads</li></ul></li>
</ol></section>
<section class="topics-sec wrap" aria-labelledby="topics-h">
<div class="topics-sec__head"><h2 class="h2" id="topics-h" data-reveal>What the first class covers.</h2><p class="lede" data-reveal style="--i:1">Seven business basics, learned by doing. Tap one to see what is inside.</p></div>
<ul class="topics">{topics}</ul></section>
<section class="join wrap" aria-labelledby="join-h">
<h2 class="h2" id="join-h" data-reveal style="margin-bottom: var(--space-2xl)">How to join.</h2>
<ol class="flow">
<li><span class="flow__k">1</span><h3>Send WEBINAR</h3><p>DM @aslifounder on Instagram.</p></li>
<li><span class="flow__k">2</span><h3>Get the details</h3><p>We reply with the next date, the timing and how to book.</p></li>
<li><span class="flow__k">3</span><h3>Join live</h3><p>Come on video and bring your questions.</p></li>
</ol></section>
<section class="next wrap" aria-labelledby="next-h">
<h2 class="h2" id="next-h" data-reveal style="margin-bottom: var(--space-2xl)">Deep dives, later.</h2>
<div class="next__grid">
<div class="course" data-reveal><div><span>Deep dive</span><h3>China to India: buying on Alibaba</h3><p>Finding suppliers, samples, shipping and customs.</p></div>{reel_tile("china", "Buying from China, step by step", label="Preview")}</div>
<div class="course course--text" data-reveal style="--i:1"><div><span>Deep dive</span><h3>Getting investor-ready</h3><p>Pitch decks, the numbers investors ask for, and how a fundraise really runs.</p></div></div>
</div></section>
<dialog class="drawer" aria-labelledby="drawer-h"><button class="drawer__close" type="button" aria-label="Close topic"><svg><use href="#i-x"/></svg></button>
<div class="drawer__in"><span class="drawer__n"></span><h2 id="drawer-h"></h2><ul></ul><a class="btn" href="{DM}" target="_blank" rel="noopener">Ask about the next class {GO}</a></div></dialog>
<script type="application/json" id="topic-data">{tdata}</script>'''
page("learn.html", "Learn with Asli Founder", "Live business classes in Hinglish and English, from real founders.", learn)

# ---------------- SHOPNOMICS ----------------
shop = f'''<section class="prod-hero on-blue" aria-labelledby="hero-h"><div class="wrap">
<div class="prod-hero__text"><div><h1 id="hero-h" data-split class="long" style="font: 800 clamp(2.75rem, 5vw + 0.5rem, 5.25rem)/0.95 var(--font-display); letter-spacing: -0.045em; max-width: 13ch">Your shop’s hisaab, done for you.</h1></div>
<div><p class="hero__lede rise" style="margin-top:0">Profit on every item, what to reorder, and who owes you money.</p>
<div class="hero__acts rise"><a class="btn" href="{DEMO}" target="_blank" rel="noopener">Try the free demo {GO}</a>{play_btn("shopnomics", "Ravi’s shop", "Watch Ravi’s story")}</div></div></div>
<div class="prod-hero__shot"><figure class="shot" data-tilt><img src="images/shop-overview.webp" width="1600" height="1025" alt="Shopnomics overview screen for a sample shoe shop: profit on sales, money to collect and to pay, and where every ₹100 goes" fetchpriority="high"></figure></div>
</div></section>
<section class="tour wrap" aria-labelledby="tour-h">
<h2 class="h2" id="tour-h" data-reveal style="max-width: 16ch">Three screens a shop owner opens every day.</h2>
<div class="tour__grid">
<ol class="tour__steps" style="list-style:none">
<li class="tour__step"><span>Screen 01</span><h3>Where every ₹100 goes</h3><p>Sales, profit, money to collect and money to pay, on one screen, with a to-do list for today.</p></li>
<li class="tour__step"><span>Screen 02</span><h3>Profit on every item</h3><p>Cost, running cost and selling price give the real profit per piece, so you know which items carry the shop.</p></li>
<li class="tour__step"><span>Screen 03</span><h3>What to reorder, and when</h3><p>Sales per day, the run-out date and how many to buy, worked out before the shelf goes empty.</p></li>
</ol>
<div class="tour__stage"><div class="tour__frame">
<img src="images/shop-overview.webp" width="1600" height="1025" alt="Overview screen of the sample shop">
<img src="images/shop-costing.webp" width="1600" height="1025" alt="Profit on every article for the sample shop">
<img src="images/shop-stock.webp" width="1600" height="1025" alt="Inventory planner with run-out and order-by dates">
</div><p class="tour__cap">The real app, showing a sample shop with made-up numbers.</p></div>
</div></section>
<section class="ravi wrap" aria-labelledby="ravi-h"><div class="ravi__grid">
<div data-reveal style="max-width: 320px">{reel_tile("shopnomics", "Ravi’s shop", label="Watch the story")}</div>
<div><h2 class="h2" id="ravi-h" data-reveal>Busy shop, empty cash box.</h2><p class="lede" data-reveal style="--i:1; margin-top: var(--space-md)">Twelve years behind the counter, busy every day, and still short of cash. A character story about why Shopnomics exists.</p></div>
</div></section>
<section class="for wrap" aria-labelledby="for-h">
<h2 class="h2" id="for-h" data-reveal style="max-width: 18ch">Made for the person behind the counter.</h2>
<p class="lede" data-reveal style="--i:1; margin-top: var(--space-md)">Plain English, full rupee figures, works on a phone. In the demo, your entries stay in your own browser.</p>
<ul class="for__list" data-reveal style="--i:2"><li>Footwear</li><li>Clothing</li><li>Kirana</li><li>Electronics</li><li>Gifts</li><li>Hardware</li><li>Any shop</li></ul>
</section>'''
page("shopnomics.html", "Shopnomics by Asli Founder", "Shopnomics keeps a shop's hisaab: profit on every item, what to reorder, and who owes you money.", shop)

# ---------------- SERVICES ----------------
OFFERS = [
    ("Website design & development", "A site that sells, not just looks. Fast, mobile-first, built for conversion. We design the journey, write the copy, and ship it live.", "web", ["Landing pages that convert", "Multi-page sites with CMS", "Shopify and WooCommerce stores", "Web apps and dashboards"]),
    ("Social media marketing", "Content that gets seen, and ads that pay back. From reels to carousels to paid campaigns, we run the whole loop.", "social", ["Instagram and Meta ads", "Reels and short-form video", "Content calendar and creation", "Influencer and creator tie-ups"]),
    ("Branding & design language", "A visual system you can use everywhere. Logo, colours, type, motion, templates — one kit that makes every touchpoint feel like you.", "brand", ["Brand strategy and positioning", "Logo, palette, typography", "Motion and interaction rules", "Templates for posts, decks, packaging"]),
    ("Custom software solutions", "Tools that fit your workflow, not the other way. Internal dashboards, customer portals, automation — built once, used daily.", "code", ["Internal tools and admin panels", "Customer-facing portals", "Automation and integrations", "Data pipelines and reporting"]),
]
ICONS = {
    "web": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16v16H4zM8 12h8M8 16h8M12 8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    "social": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z" fill="currentColor"/></svg>',
    "brand": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    "code": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 18l6-6-6-6M8 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
}

offers_html = ""
for name, desc, icon_key, bullets in OFFERS:
    icon = ICONS[icon_key]
    bullets_html = "".join(f'<li>{b}</li>' for b in bullets)
    offers_html += f'''<article class="offer" data-reveal><div class="offer__icon">{icon}</div><h3>{name}</h3><p>{desc}</p><ul>{bullets_html}</ul></article>'''

services = hero("For startups and small businesses.", "We have built and grown our own brands — Savera, Riga, Brandkeel. Now we build for you.",
             f'<a class="btn" href="{DM}" target="_blank" rel="noopener">Start a project {GO}</a>',
             f'<div class="hero__reel" style="width: min(100%, 420px);">{reel_tile("webinar", "What the live class covers", loop=True, label="Watch us work")}</div>')

services += f'''
<section class="offers-wrap" aria-labelledby="offers-h">
<div class="wrap offers__head"><h2 class="h2" id="offers-h" data-reveal>Four things we do, end to end.</h2><p class="lede" data-reveal style="--i:1">No agencies in between. The founders who teach the classes are the ones who ship the work.</p></div>
<div class="offers__grid">{offers_html}</div>
</section>
<section class="how wrap" aria-labelledby="how-h">
<h2 class="h2" id="how-h" data-reveal style="margin-bottom: var(--space-2xl)">How we work together.</h2>
<ol class="flow" style="list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:var(--gap-columns)">
<li data-reveal><span class="flow__k">1</span><h3>You tell us the goal</h3><p>Revenue target, launch date, or the problem you are stuck on.</p></li>
<li data-reveal><span class="flow__k">2</span><h3>We scope and quote</h3><p>Fixed scope, fixed price, clear timeline. No hourly surprises.</p></li>
<li data-reveal><span class="flow__k">3</span><h3>We build, you approve</h3><p>Weekly demos, direct access to the builder. Changes welcome.</p></li>
<li data-reveal><span class="flow__k">4</span><h3>Launch and hand over</h3><p>Docs, training, and 30 days of support included.</p></li>
</ol>
</section>
<section class="proof wrap" aria-labelledby="proof-h">
<h2 class="h2" id="proof-h" data-reveal style="margin-bottom: var(--space-2xl)">What we have built for ourselves.</h2>
<div class="proof__grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:var(--gap-columns)">
<div class="proof__card" data-reveal><div class="proof__thumb" style="aspect-ratio:9/16;background:var(--color-ink);border-radius:var(--radius-card);overflow:hidden"><video src="media/saree.mp4" poster="media/saree.jpg" muted loop playsinline preload="none" style="width:100%;height:100%;object-fit:cover"></video></div><h3>Asli Founder</h3><p>This site, the webinar programme, and the teaching framework.</p></div>
<div class="proof__card" data-reveal><div class="proof__thumb" style="aspect-ratio:9/16;background:var(--color-ink);border-radius:var(--radius-card);overflow:hidden"><video src="media/shopnomics.mp4" poster="media/shopnomics.jpg" muted loop playsinline preload="none" style="width:100%;height:100%;object-fit:cover"></video></div><h3>Shopnomics</h3><p>The hisaab app for shops. Built from our own retail pain.</p></div>
<div class="proof__card" data-reveal><div class="proof__thumb" style="aspect-ratio:9/16;background:var(--color-ink);border-radius:var(--radius-card);overflow:hidden"><video src="media/costing.mp4" poster="media/costing.jpg" muted loop playsinline preload="none" style="width:100%;height:100%;object-fit:cover"></video></div><h3>Savera</h3><p>Lab-grown diamond jewellery on Blinkit. From zero to recurring revenue.</p></div>
<div class="proof__card" data-reveal><div class="proof__thumb" style="aspect-ratio:9/16;background:var(--color-ink);border-radius:var(--radius-card);overflow:hidden"><video src="media/china.mp4" poster="media/china.jpg" muted loop playsinline preload="none" style="width:100%;height:100%;object-fit:cover"></video></div><h3>Riga</h3><p>Fashion jewellery on Meesho, Amazon, Flipkart, Myntra. Multi-channel.</p></div>
</div>
</section>
<section class="cta-sec" style="background:var(--color-accent);color:var(--color-accent-ink);padding-block:var(--section-gap);text-align:center" data-reveal>
<h2 style="font:800 clamp(2.5rem,4vw,3.5rem)/1 var(--font-display);letter-spacing:-0.04em;margin-bottom:var(--space-md)">Ready to build something real?</h2>
<p class="lede" style="max-width:40ch;margin:0 auto var(--space-xl)">Message us on Instagram. We reply with a plan and a price.</p>
<a class="btn" href="{DM}" target="_blank" rel="noopener">Start a conversation {GO}</a>
</section>
'''

page("services.html", "For startups and small businesses, Asli Founder", "Website design, social media marketing, branding and custom software — built by founders who run their own brands.", services)

# ---------------- STORY ----------------
ARENAS = [
    ("E-commerce", ["How marketplaces charge you, order by order", "Listings, returns and ads that pay back"], "gold"),
    ("Supply chain", ["Moving stock without losing money on the way", "Stock turnover, and spotting dead stock early"], ""),
    ("Distribution", ["How goods reach shops, district by district", "Choosing and managing distributors"], ""),
    ("General trade", ["Dealers, retailers and the credit between them", "Sales targets that match payment recovery"], ""),
    ("Modern trade", ["Getting your product into retail chains", "Margins, terms and what chains expect"], "gold"),
    ("Retail", ["Running a store that pays its own rent", "Why stores shut, and the early warning signs"], ""),
    ("D2C", ["Selling direct under your own brand", "What selling direct really costs"], ""),
    ("Quick commerce", ["How dark stores work", "Listings, stock and ads for ten-minute delivery"], ""),
    ("Marketing", ["Local campaigns on a small budget", "Working with regional creators"], ""),
    ("Sourcing", ["Buying from China, step by step", "Suppliers, samples, shipping and customs"], ""),
    ("Investor outreach", ["Pitch decks and investor calls", "The numbers investors ask for"], ""),
    ("Corporate fundraising", ["How a fundraise really runs", "Stake sales and acquisitions, explained"], "gold"),
    ("Starting up", ["Starting with little money", "What to do when a try fails"], "now"),
]
roles = "".join(f'''<li class="role{" role--" + k if k else ""}" data-year="{i+1:02d}" data-name="{t}" data-reveal><time>{i+1:02d}</time><h3>{t}</h3><ul>{"".join(f'<li><svg viewBox="0 0 40 40" aria-hidden="true">{TICK}</svg><span>{x}</span></li>' for x in ps)}</ul></li>''' for i, (t, ps, k) in enumerate(ARENAS))
why = hero("Learn from people who have done it.", "Every class is taught by someone running a business right now.",
           f'<a class="btn" href="{DM}" target="_blank" rel="noopener">Ask for the next class {GO}</a>' + play_btn("webinar", "What the live class covers", "Watch the trailer"),
           hero_reel("costing", "₹299 product, ₹10 profit"), long=True)
why += f'''
<section class="career wrap" aria-labelledby="career-h">
<div class="career__grid"><div class="career__year"><h2 class="h2" id="career-h" data-reveal>Every side of business, covered.</h2><b aria-hidden="true"><span>01</span></b><strong class="career__name" aria-hidden="true">E-commerce</strong><p>Each one taught from experience, not from a book.</p></div>
<ol class="career__list">{roles}</ol></div>
</section>
<section class="honest wrap" aria-labelledby="honest-h">
<div class="honest__grid"><div><h2 class="h2" id="honest-h" data-reveal>Gyaan out. Asli in.</h2><p class="lede" data-reveal style="--i:1; margin-top: var(--space-md)">The advice you hear everywhere, against what founders actually do.</p></div>
<ul class="tries">{tries}</ul></div></section>
<section class="rules wrap" aria-labelledby="rules-h">
<h2 class="h2" id="rules-h" data-reveal style="margin-bottom: var(--space-2xl)">How every class works.</h2>
<ol>
<li data-reveal><strong>Only what has been done.</strong><p>If it has not been tried with real money, it is not taught.</p></li>
<li data-reveal><strong>The wins and the losses.</strong><p>What worked and what shut down are both part of the lesson.</p></li>
<li data-reveal><strong>Steps, not speeches.</strong><p>You leave with something you can do in your business on Monday.</p></li>
</ol></section>'''
page("founders.html", "Why learn from real founders, Asli Founder", "Asli Founder classes are taught by people running real businesses: e-commerce, distribution, retail, quick commerce and fundraising.", why)
print("built 4 pages")
