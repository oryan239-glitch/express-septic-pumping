"""BioOne state pages (preview only). One page per state where we found no bar on sale.

Not built: Connecticut (registration required, none shown), Delaware (additives
prohibited), Wisconsin (DSPS product approval required, none found). New York page
excludes Suffolk County. Facts come from the official sources linked on each page;
research notes live in /workspace/five-sites-audit/shop/state-notes/notes.md and
state-additive-rules.md. Never call BioOne "approved" on FL/MA/WA pages.
"""
import html as _html
import shop_research as R
from states.variants import diversify
from states import ordering as ORD
from states import data_1, data_2, data_3, data_4, data_5, data_6, data_7, data_8

A = R.A
CENSUS_U = "https://www2.census.gov/programs-surveys/decennial/tables/time-series/coh-sewage/sewage1990.txt"
EPA_CARE_U = "https://www.epa.gov/septic/how-care-your-septic-system"

# 1990 Census of Housing, sewage disposal: units on septic tank or cesspool, percent.
CENSUS = {
 "AL":(728690,43.6),"AK":(59886,25.7),"AZ":(282897,17.0),"AR":(382467,38.2),"CA":(1092174,9.8),
 "CO":(183817,12.4),"DC":(575,0.2),"FL":(1559113,25.6),"GA":(970686,36.8),"HI":(72940,18.7),
 "ID":(142879,34.6),"IL":(598125,13.3),"IN":(703032,31.3),"IA":(264889,23.2),"KS":(187398,17.9),
 "KY":(600182,39.8),"LA":(442758,25.8),"ME":(301373,51.3),"MD":(342523,18.1),"MA":(659120,26.7),
 "MI":(1090481,28.3),"MN":(467936,25.3),"MS":(387406,38.3),"MO":(532844,24.2),"MT":(135371,37.5),
 "NE":(117460,17.8),"NV":(60508,11.7),"NH":(246692,49.0),"NJ":(357890,11.6),"NM":(161068,25.5),
 "NY":(1460873,20.2),"NC":(1365632,48.5),"ND":(66479,24.1),"OH":(940943,21.5),"OK":(367197,26.1),
 "OR":(349122,29.3),"PA":(1210054,24.5),"RI":(118410,28.6),"SC":(578129,40.6),"SD":(78435,26.8),
 "TN":(781616,38.6),"TX":(1266713,18.1),"UT":(65403,10.9),"VT":(149125,55.0),"VA":(707409,28.3),
 "WA":(630646,31.0),"WV":(318697,40.8),"WY":(49055,24.1),
}

NOT_AVAILABLE = [
 ("Connecticut", "State rules require a sewage system additive to be registered with DEEP, with a registration statement on the container, before it is sold or used. We found no registration for BioOne."),
 ("Delaware", "Delaware's onsite rules prohibit the use of additives in septic systems."),
 ("Wisconsin", "Wisconsin requires state product approval for chemical or biochemical treatments for private sewage systems before sale. We found no approval for BioOne."),
]
NOT_AVAILABLE_LOCAL = ("Suffolk County, New York", "County code requires Health Commissioner approval before a cesspool additive is sold. We found none, so we do not sell or ship BioOne to Suffolk County addresses.")

def census_line(abbr, name, v):
  n, p = CENSUS[abbr]
  forms = [
    f"The 1990 census was the last to ask how homes handled sewage. It counted {n:,} {name} housing units on a septic tank or cesspool, {p}% of the total.",
    f"For scale: {p}% of {name} homes ({n:,} units) reported a septic tank or cesspool in the 1990 census, the final census with that question.",
    f"Census figures are old but official. In 1990, {n:,} housing units in {name}, or {p}%, drained to a septic tank or cesspool rather than a sewer.",
    f"{name} had {n:,} homes using a septic tank or cesspool when the Census Bureau last asked, in 1990. That was {p}% of its housing units.",
    f"How common are septic systems here? The most recent statewide count is from the 1990 census: {p}% of {name} housing units, {n:,} in all, used a septic tank or cesspool.",
    f"Septic share, 1990 census (the last one to collect it): {p}% of housing units in {name}, which was {n:,} homes.",
    f"Back in 1990, {name} counted {n:,} septic or cesspool homes, about {p}% of all housing units, according to the Census Bureau.",
    f"The Census Bureau stopped asking about sewage after 1990. That year, {p}% of {name} homes ({n:,}) were not on a public sewer but on a septic tank or cesspool.",
    f"In {name}, the 1990 census found {n:,} housing units relying on a septic tank or cesspool, a {p}% share.",
    f"One official benchmark: {name}'s 1990 census count of {n:,} septic tank or cesspool homes, equal to {p}% of housing units.",
    f"A {p}% share of {name} housing units used septic tanks or cesspools in the 1990 census, or {n:,} homes. No later census has measured it.",
    f"By the 1990 census, {n:,} {name} homes ({p}%) disposed of sewage through a septic tank or cesspool.",
  ]
  return f'<p>{forms[(v * 7) % len(forms)]} {A(CENSUS_U, "Census Bureau table")}</p>'

NEIGHBORS = {"SD": ["ND", "MN", "IA", "NE", "WY", "MT"], "UT": ["ID", "WY", "CO", "AZ", "NV"], "MT": ["ID", "WY", "SD", "ND"],
             "NV": ["CA", "OR", "ID", "UT", "AZ"], "OK": ["TX", "KS", "MO", "AR", "NM", "CO"]}
ABBR_NAME = {"ND": "North Dakota", "MN": "Minnesota", "IA": "Iowa", "NE": "Nebraska", "WY": "Wyoming", "MT": "Montana", "ID": "Idaho",
             "CO": "Colorado", "AZ": "Arizona", "NV": "Nevada", "SD": "South Dakota", "CA": "California", "OR": "Oregon", "UT": "Utah",
             "TX": "Texas", "KS": "Kansas", "MO": "Missouri", "AR": "Arkansas", "NM": "New Mexico"}

def neighbor_line(abbr, name):
  me = CENSUS[abbr][1]
  ns = sorted(NEIGHBORS[abbr], key=lambda x: -CENSUS[x][1])
  lst = ", ".join(f"{ABBR_NAME[x]} {CENSUS[x][1]}%" for x in ns)
  higher = [ABBR_NAME[x] for x in ns if CENSUS[x][1] > me]
  rank = len(higher) + 1
  t = {
    "SD": f"South Dakota sat at {me}% in 1990, ranking {rank} of {len(ns)+1} in its region, where the bordering states read: {lst}.",
    "UT": f"Utah's {me}% was the lowest septic share in its corner of the West. For comparison, its neighbors in that census: {lst}.",
    "MT": f"Of the four states bordering Montana, only Idaho came close to its {me}%. The full 1990 list: {lst}.",
    "NV": f"Nevada ({me}%) placed {rank} of {len(ns)+1} against the states around it, whose 1990 shares were {lst}.",
    "OK": f"Of Oklahoma's six neighbors, only Arkansas reported a higher septic share than Oklahoma's {me}%. The shares from the same table: {lst}.",
  }[abbr]
  return f"<p>{t} {A(CENSUS_U, 'Census Bureau table')}</p>"

# "a Ohio" -> "an Ohio". Utah keeps "a" (it starts with a "you" sound).
_VOWEL_STATES = "Alabama|Alaska|Arizona|Arkansas|Idaho|Illinois|Indiana|Iowa|Ohio|Oklahoma|Oregon"
def fix_articles(t):
  import re
  return re.sub(r"\b([Aa]) (?=(?:" + _VOWEL_STATES + r")\b)", lambda m: m.group(1) + "n ", t)

def _fix_state(st):
  for k in ("title", "desc", "hero", "intro", "status", "faq_intro", "order"):
    if k in st: st[k] = fix_articles(st[k])
  st["sections"] = [(fix_articles(h), fix_articles(p)) for h, p in st["sections"]]
  st["faq"] = [(fix_articles(q), fix_articles(a)) for q, a in st["faq"]]

def all_states():
  out = []
  for m in (data_1, data_2, data_3, data_4, data_5, data_6, data_7, data_8):
    out.extend(m.STATES)
  out = sorted(out, key=lambda s: s["name"])
  if not getattr(all_states, "_done", False):
    for i, st in enumerate(out):
      diversify(st, i)
      _fix_state(st)
    all_states._done = True
  return out

def path(s):
  return f"/shop/bioone/{s['slug']}/"

def body(s, PHONE, TEL, notify_html, idx):
  sub = lambda t: t.replace("@PHONE", PHONE).replace("@TEL", TEL)
  parts = [f'<p class="lede">{s["intro"]}</p>',
           f'<div class="callout"><p>{s["status"]}</p></div>']
  for h, para in s["sections"]:
    parts.append(f'<h2>{h}</h2>{para}')
  parts.append(census_line(s["abbr"], s["name"], idx))
  if s["abbr"] in NEIGHBORS:
    parts.append(neighbor_line(s["abbr"], s["name"]))
  faq = [(q, sub(a)) for q, a in s["faq"]]
  rows = "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in faq)
  parts.append(f'<h2 id="questions">{s["name"]} questions and answers</h2><p>{s["faq_intro"]}</p><div class="faq shop-faq">{rows}</div>')
  parts.append(f'<h2>{s.get("order_h", "Ordering to " + s["name"])}</h2><p>{sub(ORD.paragraph(s, idx))}</p>')
  parts.append(notify_html)
  srcs = "".join(f'<li>{A(u, t)}</li>' for u, t in s["sources"])
  srcs += f'<li>{A(CENSUS_U, "U.S. Census Bureau, Historical Census of Housing Tables: Sewage Disposal, 1990")}</li>'
  srcs += f'<li>{A(R.LABEL_U, "BioOne, 64 oz label (PDF)")}</li><li>{A(R.FAQ_U, "BioOne, Frequently Asked Questions")}</li>'
  parts.append(f'<h2 id="sources">Sources</h2><p>Sources were read on November 29, 2026. This page summarizes them; it is not legal advice.</p><ul class="srcs">{srcs}</ul>')
  return fix_articles("\n".join(parts))

def _strip(t):
  import re
  return re.sub(r"<[^>]+>", "", t)

def faq_pairs(s, PHONE, TEL):
  return [(q, _html.unescape(_strip(a.replace("@PHONE", PHONE).replace("@TEL", TEL)))) for q, a in s["faq"]]

def index_html():
  states = all_states()
  fl = {"name": "Florida", "slug": "florida"}
  allp = sorted(states + [fl], key=lambda s: s["name"])
  lis = "".join(f'<li><a href="{path(s)}">{s["name"]}</a></li>' for s in allp)
  na = "".join(f'<li><strong>{n}:</strong> {why}</li>' for n, why in NOT_AVAILABLE + [NOT_AVAILABLE_LOCAL])
  return (f'<h2 id="by-state">BioOne by state</h2>'
          f'<p>Each state page covers that state\'s septic regulator, what its agencies say about additives and pumping, local conditions, and its own questions and answers. There are {len(allp)} pages: {len(allp)-1} states plus the District of Columbia.</p>'
          f'<ul class="state-index">{lis}</ul>'
          f'<h3>Where we do not offer BioOne</h3><ul>{na}</ul>')
