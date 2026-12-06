"""Targeted BioOne mentions on Express service and tips pages.
Links to /shop/. No prices. Does not replace pumping. Florida wording: listed, never approved.
Skip emergency/after-hours and grease-trap pages.
"""
import re

SHOP = "/shop/"
LINK = f'<a href="{SHOP}">BioOne Drain &amp; Septic System Maintainer</a>'
LINK_ES = f'<a href="{SHOP}" hreflang="en">BioOne Drain &amp; Septic System Maintainer</a>'

# Exact or prefix paths we never decorate.
SKIP_RE = re.compile(
  r"^/(emergency|privacy|privacy-policy|terms|accessibility|404|shop)(/|$)"
  r"|^/es/emergencia"
  r"|grease-trap"
  r"|trampa-de-grasa"
  r"|after-hours",
  re.I,
)

PUMP_RE = re.compile(
  r"^/residential-septic-tank-pumping/$"
  r"|^/septic-tank-pumping/$"
  r"|^/septic-tank-pumping-[a-z0-9-]+-fl/$"
  r"|^/es/bombeo-residencial-de-tanque-septico/$"
)

MONTHLY_RE = re.compile(
  r"^/(septic-system-maintenance|septic-maintenance-checklist|how-often-to-pump-septic-tank|"
  r"septic-filter-care|first-time-septic-owner|septic-myths|faq|how-it-works|"
  r"sewage-smell-in-yard-or-house|gurgling-and-slow-drains|drain-field-not-draining|"
  r"wet-spots-green-grass-over-drain-field|cant-find-septic-tank-lid|"
  r"hurricane-and-flood-septic-prep|rainy-season-septic|holiday-and-guest-septic|"
  r"snowbird-seasonal-septic|septic-bacteria-drain-field|"
  r"garbage-disposal-and-water-softener-septic|pools-and-septic-systems|"
  r"older-homes-septic-systems|septic-backup-after-heavy-rain|"
  r"buying-or-selling-a-home-with-septic|signs-septic-tank-too-small)/$"
  r"|^/septic-filter-cleaning-"
  r"|^/drain-field-dos-and-donts-"
  r"|^/why-we-pump-both-tanks-"
  r"|^/es/(cuidado-filtro-septico|guia-primeros-duenos-tanque-septico)/$"
)

PUMP_CITY = [
  ("Right after a {C} pump-out, the BioOne label calls for a 32 oz dose (half the 64 oz jug).",
   "That first dose goes in once the tank is empty, not in place of pumping. Order {L} from our shop, or ask us to add a jug on your next {C} visit."),
  ("The BioOne label starts with 32 oz poured in right after a pump-out, which is a natural next step after we empty a {C} tank.",
   "It is a maintainer, not a drain opener, and it does not replace pumping in {C}. See {L} in the shop."),
  ("After we pump a {C} septic tank, some homeowners add the label's first BioOne dose: 32 oz, right after pumping.",
   "Keep your regular {C} pump-out schedule; the additive does not replace it. {L} is in our shop."),
  ("BioOne's label calls for 32 oz immediately after pumping, including after a {C} pump-out.",
   "Use it only as a maintainer between {C} visits — it does not replace pumping. Order {L} online or ask us at the job."),
  ("If you want a maintainer after your {C} pump-out, the BioOne label says to pour in 32 oz once the tank is clean.",
   "That does not replace future {C} pump-outs. Details and ordering are on the {L} shop page."),
  ("A freshly pumped {C} tank is when the BioOne label starts: 32 oz right after pumping.",
   "{C} customers can find {L} in our shop. It does not take the place of pumping."),
]

PUMP_GENERIC = (
  "Keep your tank healthy between pump-outs",
  "The BioOne label calls for a 32 oz dose right after pumping (half of the 64 oz jug). "
  "It is a drain and septic maintainer, not a drain opener, and it does not replace pumping. "
  "Order {L} from our shop, or ask us to add a jug at your next pump-out.",
)
PUMP_ES = (
  "Después del bombeo",
  "La etiqueta de BioOne indica una dosis de 32 oz justo después del bombeo (la mitad del envase de 64 oz). "
  "Es un mantenedor, no un destapa caños, y no reemplaza el bombeo. Pida {L} en la tienda (página en inglés).",
)

MONTHLY_CITY = [
  ("Between {C} pump-outs, the BioOne label calls for 4 oz once a month.",
   "That monthly upkeep does not replace pumping in {C}. {L} is in our shop."),
  ("If a {C} homeowner uses BioOne, the label dose after the first application is 4 oz a month.",
   "Keep pumping your {C} tank on schedule; the additive does not replace a pump-out. See {L}."),
  ("BioOne is a maintainer some {C} customers use between visits: 4 oz a month, per the label.",
   "It is not a drain opener and it does not replace {C} pumping. Order {L} from the shop."),
  ("For monthly upkeep in {C}, the BioOne label is 4 oz, not a substitute for pumping.",
   "{C} residents can order {L} from our shop when they want it."),
  ("A 4 oz monthly dose is what the BioOne label lists for upkeep after the first application.",
   "In {C}, that still means pumping on schedule. Details are on the {L} shop page."),
  ("Want something for the months between {C} pump-outs? The BioOne label says 4 oz a month.",
   "It does not replace pumping in {C}. {L} is sold in our shop."),
]

MONTHLY_GENERIC = [
  ("Between pump-outs",
   "If you use BioOne, the label calls for 4 oz a month after the first dose. It is a maintainer, not a drain opener, and it does not replace pumping. Order {L} from our shop."),
  ("Monthly upkeep is optional",
   "The BioOne label lists 4 oz once a month for upkeep. That does not replace regular pumping. See {L} in the shop."),
  ("An optional maintainer",
   "BioOne is a live-bacteria drain and septic maintainer. The label dose for monthly upkeep is 4 oz, and it does not take the place of pumping. Order {L} online."),
  ("Keep pumping on schedule",
   "Additives do not replace a pump-out. If you still want a monthly maintainer, the BioOne label is 4 oz a month. {L} is in our shop."),
]

MONTHLY_ES = [
  ("Entre bombeos",
   "Si usa BioOne, la etiqueta indica 4 oz al mes después de la primera dosis. No reemplaza el bombeo. Pida {L} en la tienda (página en inglés)."),
  ("Mantenimiento mensual opcional",
   "BioOne es un mantenedor, no un destapa caños. La dosis mensual de la etiqueta es 4 oz y no sustituye el bombeo. {L} está en nuestra tienda (en inglés)."),
]

HOME = (
  "Keep your tank healthy between pump-outs",
  "BioOne is a live-bacteria drain and septic maintainer, not a drain opener. "
  "The label calls for 32 oz right after a pump-out, then 4 oz a month. It does not replace pumping. "
  "BioOne is on the Florida DEP list of septic additives (listed, not a state approval). "
  f"See {LINK} in our shop, or ask us to add a jug at your next pump-out.",
)

def _city_from_path(path, cities):
  if not path.endswith("-fl/"):
    return None
  best = None
  for c in cities or ():
    sl = "-" + c.lower().replace(" ", "-") + "-fl/"
    if path.endswith(sl) and (best is None or len(c) > len(best)):
      best = c
  return best

def _wrap(eyebrow, html, es=False):
  lang = ' lang="es"' if es else ""
  return f'<aside class="bioone-note"{lang}><p class="eyebrow">{eyebrow}</p><p>{html}</p></aside>'

def skip(path):
  return bool(SKIP_RE.search(path or ""))

def is_pump(path):
  return (not skip(path)) and bool(PUMP_RE.search(path or ""))

def is_monthly(path):
  return (not skip(path)) and (not is_pump(path)) and bool(MONTHLY_RE.search(path or ""))

def after_pricing(path, city=None, idx=0):
  """Short note for the pump-out service page and city pumping pages, after the price table."""
  if skip(path) or not is_pump(path):
    return ""
  if path.startswith("/es/"):
    h, t = PUMP_ES
    return _wrap(h, t.replace("{L}", LINK_ES), es=True)
  if city:
    s1, s2 = PUMP_CITY[idx % len(PUMP_CITY)]
    text = (s1 + " " + s2).replace("{C}", city).replace("{L}", LINK)
    return _wrap("After the pump-out", text)
  h, t = PUMP_GENERIC
  return _wrap(h, t.replace("{L}", LINK))

def monthly(path, city=None, idx=0):
  if not is_monthly(path):
    return ""
  if path.startswith("/es/"):
    h, t = MONTHLY_ES[idx % len(MONTHLY_ES)]
    return _wrap(h, t.replace("{L}", LINK_ES), es=True)
  if city:
    s1, s2 = MONTHLY_CITY[idx % len(MONTHLY_CITY)]
    text = (s1 + " " + s2).replace("{C}", city).replace("{L}", LINK)
    return _wrap("Between pump-outs", text)
  h, t = MONTHLY_GENERIC[idx % len(MONTHLY_GENERIC)]
  return _wrap(h, t.replace("{L}", LINK))

def home():
  h, t = HOME
  return _wrap(h, t)

def page_append(path, cities):
  """Appended by page() for tips/FAQ/maintenance articles only (not pump or home)."""
  if path == "/" or is_pump(path):
    return ""
  return monthly(path, city=_city_from_path(path, cities), idx=abs(hash(path)) % 10)
