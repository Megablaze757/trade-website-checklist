"""Builds index.html from the checklist below. Run: python3 build.py"""
from html import escape
from pathlib import Path

from guides import GUIDES

BASE = "https://megablaze757.github.io/trade-website-checklist/"
CONTACT = "https://github.com/Megablaze757/trade-website-checklist/issues/new"
PRODUCT = ""  # paste the Payhip product link here; the workbook mention stays hidden until then
S = [
 ("Can people reach you?", [
  ("Phone number at the top of every page", "Tap it on your own phone. It should start a call, not just sit there as text."),
  ("A second way to get in touch", "Some people won't ring. Offer WhatsApp, email or a short form."),
  ("You've tested the form this month", "Send yourself an enquiry and check it arrives, including in your junk folder."),
  ("It says when you'll reply", "Only promise what you can keep, such as “by the end of the next working day”."),
 ]),
 ("Is it clear what you do, and where?", [
  ("The first screen names your trade and area", "“Painter and decorator in Hastings” beats “Quality you can trust”."),
  ("Each main service has its own page", "Say what's included, how long it usually takes and what affects the price."),
  ("The towns you cover are listed", "List only places you'd really travel to. Avoid copies of one page with the town name swapped."),
 ]),
 ("Would a stranger trust it?", [
  ("Photos of your own jobs", "Stock photos are easy to spot. Ask the customer before showing their home."),
  ("Real reviews, linked to where they were left", "Never write or buy reviews. Fake reviews are banned in the UK."),
  ("Memberships and insurance are current", "Show only the badges you hold today, and link to your entry on the register."),
 ]),
 ("Does it work on a phone?", [
  ("Text is readable without zooming", "Try it outdoors, with one hand, on mobile data."),
  ("Photos are resized before upload", "Pictures straight from a phone are often several megabytes each. Around 1,600 pixels wide is usually plenty."),
  ("You've run a free speed test", "Google's PageSpeed Insights lists the slowest parts first."),
 ]),
 ("Can Google find it?", [
  ("Every page has its own title", "Put the service and the area in it, such as “Kitchen fitting in Lewes”."),
  ("Your Google Business Profile matches the site", "Use the same name, phone number and opening hours in both."),
  ("The site is in Google Search Console", "It's free, and shows which searches bring people to you."),
 ]),
 ("Are the legal basics there?", [
  ("Your business details are shown", "Limited companies must show their registered name, number, registered office and where they're registered. Sole traders should show who they are and how to contact them."),
  ("There's a privacy notice if you collect details", "A contact form counts. The ICO has free templates for small businesses."),
  ("Cookies are handled properly", "Analytics and advertising cookies may need consent. Check the ICO's current guidance."),
 ]),
]
n, body = 0, ""
for title, items in S:
    body += f"<section><h2>{escape(title)}</h2><ul>"
    for head, tip in items:
        n += 1
        body += (f'<li><input type="checkbox" id="c{n}" aria-describedby="t{n}"><div><label for="c{n}">{escape(head)}</label>'
                 f'<p id="t{n}">{escape(tip)}</p></div></li>')
    body += "</ul></section>"

CSS = """:root{--bg:#fff;--ink:#1b2a33;--soft:#50616b;--line:#d5dde1;--mark:#a63d12}
@media(prefers-color-scheme:dark){:root{--bg:#142027;--ink:#edf2f4;--soft:#acbac2;--line:#34454f;--mark:#ff9d70}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:1.0625rem/1.55 system-ui,sans-serif}
main{max-width:42rem;margin:auto;padding:3rem 1.25rem}
h1{font-size:clamp(2rem,7vw,3rem);line-height:1.1;margin:0 0 1rem;text-wrap:balance}
h2{font-size:1.35rem;margin:2.5rem 0 .25rem}
a{color:var(--mark)}
#score{position:sticky;top:0;background:var(--bg);border-bottom:2px solid var(--ink);padding:.75rem 0;margin:1.5rem 0 0;font-weight:600}
ul{list-style:none;margin:0;padding:0}
li{display:flex;gap:.9rem;padding:1rem 0;border-bottom:1px solid var(--line)}
input{flex:none;width:1.5rem;height:1.5rem;margin:.1rem 0;accent-color:var(--mark)}
label{font-weight:600;cursor:pointer}
li p{margin:.2rem 0 0;color:var(--soft)}
footer{margin-top:3rem;color:var(--soft)}
@media print{#score{position:static}main{padding:0}li{break-inside:avoid}}
section>p,article p,article li{max-width:65ch}
article ul{list-style:disc;padding-left:1.25rem}article li{display:list-item;padding:.2rem 0;border:0}
table{width:100%;border-collapse:collapse;margin:1rem 0}td,th{padding:.5rem 0;border-bottom:1px solid var(--line);text-align:left}td:last-child,th:last-child{text-align:right;font-variant-numeric:tabular-nums}
nav{margin-bottom:2rem}"""
SCRIPT = """const boxes=[...document.querySelectorAll("input")],key="trade-checklist";
let saved=[];try{saved=JSON.parse(localStorage.getItem(key))||[]}catch{}
const show=()=>{const d=boxes.filter(b=>b.checked).length;document.getElementById("score").textContent=d+" of "+boxes.length+" done"};
boxes.forEach(b=>{b.checked=saved.includes(b.id);b.onchange=()=>{show();try{localStorage.setItem(key,JSON.stringify(boxes.filter(x=>x.checked).map(x=>x.id)))}catch{}}});show();"""
ROOT = Path(__file__).parent
ad = (f'<section><h2>Want this worked out for you?</h2><p>We sell an <a href="{escape(PRODUCT)}">Excel quote and invoice workbook</a> for UK trades. '
      'It costs £9.99 and handles VAT, the reverse charge and CIS estimates.</p></section>') if PRODUCT else ""

def page(name, title, desc, main, script=""):
    url = BASE + ("" if name == "index.html" else name)
    (ROOT / name).write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<style>{CSS}</style></head><body><main>
{main}
{ad}
<footer><h2>Spotted a mistake, or have a question?</h2>
<p><a href="{CONTACT}">Ask on GitHub</a>. You'll need a free account, and posts are public, so leave out personal details.</p>
<p>General information, not tax or legal advice. Drafted with AI help.</p></footer>
</main>{f"<script>{script}</script>" if script else ""}</body></html>
""", encoding="utf-8")

links = "".join(f'<li><a href="{g["file"]}">{escape(g["title"])}</a></li>' for g in GUIDES)
page("index.html", "Website checklist for UK tradespeople",
     f"{n} free checks for a tradesperson's website, with no sign-up. Covers contact details, trust, phones, Google and legal basics.",
     f"""<h1>Website checklist for UK tradespeople</h1>
<p>{n} things to check on your own site. It's free, there's no sign-up, and your ticks stay on this device.</p>
<p id="score" role="status">{n} checks to go through</p>
{body}
<article><h2>Free invoicing guides</h2><ul>{links}</ul></article>""", SCRIPT)
for g in GUIDES:
    more = "".join(f'<li><a href="{o["file"]}">{escape(o["title"])}</a></li>' for o in GUIDES if o is not g)
    page(g["file"], g["title"], g["desc"], f"""<nav><a href="./">Trades checklist and guides</a></nav>
<article><h1>{escape(g["title"])}</h1>
{g["html"]}
<h2>More guides</h2><ul>{more}</ul></article>""")
urls = "".join(f"<url><loc>{BASE}{f}</loc></url>" for f in ["", *(g["file"] for g in GUIDES)])
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
print(n, "checks and", len(GUIDES), "guides written")
