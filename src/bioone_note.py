"""Short BioOne mention for non-shop site pages, linking to the order page.
Rules: no prices; additives don't replace pumping; Florida wording is "on the Florida DEP list", never "approved".
City pages put the city name in every sentence so no two city pages share a sentence."""
import re
URL = "/shop/bioone-drain-septic-maintainer/"
SKIP = ("/privacy/", "/privacy-policy/", "/terms/", "/accessibility/", "/404/")

H = ["Keep your system healthy between pump-outs", "Between pump-outs", "An optional maintainer",
     "After the pump-out", "Monthly upkeep, if you want it", "A maintainer we sell",
     "Between visits from our truck", "For the months between pumpings"]
# Generic pages: (sentence 1, sentence 2 with {L} link)
G = [
 ("Some customers like to add a live-bacteria maintainer once the tank is clean.", "We sell {L}, a 64 oz jug you can order online; it doesn't replace pumping."),
 ("A clean tank is the best starting point for any monthly treatment.", "If you want one, you can order {L} from us. Pumping on schedule still comes first."),
 ("BioOne is on the Florida DEP list of septic additives.", "You can order {L} online. Like any additive, it doesn't take the place of regular pumping."),
 ("Want something to pour in each month after we pump?", "Express sells {L}. It's optional, and it doesn't replace pump-outs."),
 ("Additives are optional, and none of them replace a pump-out.", "If you'd still like one, {L} ships to your door; order it on our shop page."),
 ("BioOne's label starts its dosing right after a pump-out.", "Order {L} online if you want a maintainer for the months between visits; keep pumping on schedule."),
 ("We carry one septic and drain maintainer.", "{L} can be ordered online whenever you need a jug. It does not replace pumping."),
 ("Homeowners often ask us what to use between pumpings.", "We sell {L} for those who want it; regular pumping is still what keeps the tank working."),
 ("BioOne is a live-bacteria drain and septic maintainer.", "Order {L} on our shop page if you'd like it, and keep your pumping schedule."),
 ("You can ask us to add a jug of BioOne at your next pump-out.", "Or order {L} online. Either way, it doesn't stand in for pumping."),
]
# City pages: every sentence names {C}.
C = [
 ("Some {C} homeowners add a live-bacteria maintainer once the tank is clean.", "{C} customers can order {L} online; it doesn't replace a {C} pump-out."),
 ("A freshly pumped {C} tank is the right time to start a monthly maintainer.", "If you want one in {C}, order {L} from us, and keep your {C} pumping schedule."),
 ("BioOne is on the Florida DEP list of septic additives, and we ship it to {C}.", "Order {L} online for your {C} home; it doesn't take the place of pumping in {C}."),
 ("Want something to pour in monthly after we pump your {C} tank?", "Express sells {L} to {C} homes. It's optional and doesn't replace {C} pump-outs."),
 ("In {C}, additives are optional and none replace a pump-out.", "If a {C} homeowner still wants one, {L} can be ordered online."),
 ("BioOne's label starts dosing right after a pump-out, so a fresh {C} pump-out is a natural starting point.", "Order {L} for the months between {C} visits, and keep pumping on time."),
 ("For {C} customers we carry one septic and drain maintainer.", "{C} homes can order {L} online whenever they need a jug; it doesn't replace pumping in {C}."),
 ("{C} homeowners often ask what to use between pumpings.", "We sell {L} to {C} customers who want it; regular {C} pumping still keeps the tank working."),
 ("BioOne is a live-bacteria maintainer some {C} customers use between visits.", "Order {L} on our shop page for a {C} address, and stay on your {C} pumping schedule."),
 ("At your next {C} pump-out, you can ask us to add a jug of BioOne.", "Or order {L} online to {C}; either way it doesn't stand in for a {C} pump-out."),
 ("Between {C} pump-outs, a monthly maintainer is an option, not a requirement.", "{L} is the one we sell in {C}; order it online, and keep pumping your {C} tank on schedule."),
 ("If your {C} tank was just pumped, you may want a maintainer for the months ahead.", "Express sells {L} to {C}; it supports, but doesn't replace, {C} pump-outs."),
]
ES = [
 ("Entre bombeos", "Si desea un mantenedor opcional después del bombeo, vendemos {L} (página en inglés). No reemplaza el bombeo regular."),
 ("Un mantenedor opcional", "BioOne está en la lista de aditivos sépticos del Florida DEP. Puede pedir {L} en línea (página en inglés); el bombeo sigue siendo necesario."),
 ("Después del bombeo", "Algunos clientes agregan un mantenedor con bacterias vivas cuando el tanque está limpio. Pida {L} en línea (página en inglés); no sustituye el bombeo."),
]
_n = [0]
_used = {}
def city_name(path, cities):
  if not path.endswith("-fl/"): return None
  best = None
  for c in cities:
    sl = "-" + c.lower().replace(" ", "-") + "-fl/"
    if path.endswith(sl) and (best is None or len(c) > len(best)): best = c
  return best

def html(path, cities):
  if path.startswith("/shop") or path in SKIP: return ""
  i = _n[0]; _n[0] += 1
  if path.startswith("/es/") or path == "/es/":
    h, t = ES[i % len(ES)]
    link = f'<a href="{URL}" hreflang="en">BioOne Drain &amp; Septic System Maintainer</a>'
    return f'<aside class="bioone-note" lang="es"><p class="eyebrow">{h}</p><p>{t.replace("{L}", link)}</p></aside>'
  link = f'<a href="{URL}">BioOne Drain &amp; Septic System Maintainer</a>'
  c = city_name(path, cities)
  if c:
    used = _used.setdefault(c, set())
    k = next(j % len(C) for j in range(i, i + len(C)) if j % len(C) not in used)
    used.add(k)
    s1, s2 = C[k]
    t = (s1 + " " + s2).replace("{C}", c)
    h = H[(i // len(C) + i) % len(H)]
  else:
    s1, s2 = G[i % len(G)]; t = s1 + " " + s2
    h = H[i % len(H)]
  t = t.replace("{L}", link)
  return f'<aside class="bioone-note"><p class="eyebrow">{h}</p><p>{t}</p></aside>'
