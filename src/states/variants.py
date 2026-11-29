"""Reworded generic Q&As so no two state pages share the same question or answer text.
Facts stay the same as the product page: keep away from children and pets; if swallowed,
rinse mouth, do not induce vomiting, call Poison Control 1-800-222-1222; no shipping
prices or delivery promises; BioOne does not replace pumping."""
from .common import a, LABEL, SDS, FAQ, EPA_FS

P = "1-800-222-1222"
ORDER = [
 ("Can a {S} household order BioOne from you?", "Yes: {S} orders come in by phone or text at @PHONE, though we haven't set {S} shipping rates or delivery dates yet."),
 ("How would I get a jug sent to {S}?", "Text or call @PHONE with your {S} address. Delivery charges and timing for {S} are still open."),
 ("Is there online checkout for {S} addresses?", "Not yet for {S}. Call or text @PHONE to ask about a {S} order; we aren't quoting freight or arrival times there."),
 ("Who do I contact to buy BioOne in {S}?", "Express Septic Tank Pumping takes {S} orders at @PHONE, by call or text. We can't promise a {S} delivery window or price yet."),
 ("Do you deliver BioOne anywhere in {S}?", "For {S}, ask us at @PHONE. Shipping to {S} is not priced or scheduled yet, so we won't guess at either."),
 ("What's the first step to order for my {S} home?", "A text or call to @PHONE starts a {S} order. We'll tell you where things stand; {S} shipping costs and timelines aren't set."),
 ("Can I have BioOne mailed to a {S} address?", "Reach us about {S} mail orders at @PHONE. We have no posted {S} shipping fee or arrival estimate yet."),
 ("Where do {S} buyers place an order?", "{S} buyers order with us directly, at @PHONE by phone or text. We are not quoting {S} transit times or freight costs."),
 ("Will you ship a jug to {S}?", "Call or text @PHONE to ask about a {S} shipment. We haven't committed to {S} delivery timing or charges."),
 ("How can someone in {S} buy the 64 oz jug?", "Someone in {S} can contact Express at @PHONE. Pricing for shipping to {S}, and how long it would take, are not set yet."),
 ("Is BioOne available for delivery in {S}?", "Ask at @PHONE about {S} delivery. We are still working out shipping for {S} and won't quote a price or date until we can."),
 ("Can I order a {S} delivery by text?", "Yes, a text to @PHONE works for {S}. We can't give a {S} delivery date or shipping charge yet."),
]
SAFETY = [
 ("A toddler in our {S} home drank some. What now?", f"Rinse the child's mouth, do not induce vomiting, and call Poison Control right away at {P}. Then store the jug higher. {a(SDS, 'SDS')}"),
 ("What's the {S} household safety rule for this jug?", f"Keep it capped and out of reach of children and pets. If anyone swallows it, rinse their mouth, don't make them vomit, and phone {P}. {a(LABEL, 'Label')}"),
 ("Someone in my {S} house swallowed BioOne. Should I make them throw up?", f"No. Rinse the mouth, do not induce vomiting, and call Poison Control at {P}. {a(SDS, 'SDS')}"),
 ("Is BioOne safe to leave where kids in a {S} home can reach it?", f"No. The label says to keep it out of reach of children. Lock it away; if it's swallowed, rinse the mouth, avoid inducing vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("I splashed BioOne in my eye while dosing my {S} tank. What do I do?", f"Flush the eye with plenty of water for at least 15 minutes. If any was swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("Who do I call in {S} if a family member ingests it?", f"Poison Control, at {P}, after rinsing their mouth. Don't try to make them vomit. {a(SDS, 'SDS')}"),
 ("My dog got into the jug at our {S} place. Any advice?", f"Call your veterinarian. For a person who swallows it: rinse the mouth, do not induce vomiting, and call {P}. Store the jug where pets can't reach. {a(SDS, 'SDS')}"),
 ("What first aid should a {S} family know before using BioOne?", f"Swallowed: rinse the mouth, don't induce vomiting, call {P}. Eyes: rinse for 15 minutes. Skin: soap and water. {a(SDS, 'SDS')}"),
 ("How hazardous is BioOne for a {S} household?", f"The 2021 SDS rates it health 1 on the NFPA and HMIS scales. Still keep it from kids and pets, and if swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("Where's the safest place for the jug in a {S} home?", f"Up high or locked, capped, away from children and pets. If it's ever swallowed, rinse the mouth, skip inducing vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("A grandchild visiting us in {S} tasted it. Is that an emergency?", f"Treat it seriously: rinse the mouth, don't induce vomiting, and call Poison Control at {P} for advice. {a(SDS, 'SDS')}"),
 ("Do I need gloves when pouring BioOne into a {S} tank?", f"Gloves are sensible. If it gets on skin, wash with soap and water; in eyes, rinse 15 minutes; if swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
]
ORDER += [
 ("Can I reserve a jug for my {S} property?", "Call or text @PHONE and we'll note your {S} interest. {S} delivery costs and dates are not set."),
 ("Is BioOne sold in {S} stores through you?", "We have no {S} storefront. Orders go through @PHONE, by call or text, and we haven't priced {S} shipping."),
 ("I'm in rural {S}. Can you still send it?", "Rural {S} addresses can ask at @PHONE. We haven't worked out {S} freight or arrival times, rural or not."),
 ("How do {S} customers pay or order?", "There's no web checkout for {S} yet. Call or text @PHONE; {S} shipping terms are still undecided."),
 ("Can my {S} plumber order through you?", "A {S} plumber can call or text @PHONE. We have no {S} shipping quote or lead time to give yet."),
 ("Does Express pump tanks in {S} too?", "No, our pumping crews work in Southwest Florida only, not {S}. For the product, call or text @PHONE; {S} shipping isn't priced."),
 ("Will BioOne reach {S} quickly if I order?", "We can't promise speed to {S}, because {S} delivery timing isn't set. Call or text @PHONE to ask about {S}."),
 ("Can I get on a list for {S} delivery?", "Yes. Text or call @PHONE to join the {S} list. We'll let you know once {S} shipping costs and timing are settled."),
 ("Who answers questions about a {S} order?", "Our office takes {S} order questions at @PHONE, by call or text. {S} shipping prices and dates are not available yet."),
 ("Can you ship several jugs to one {S} address?", "Ask at @PHONE about a multi-jug {S} order. Those aren't priced for {S}, and we won't guess at a delivery date."),
 ("What will shipping to {S} cost?", "We don't know the {S} rate yet, so we aren't quoting it. Call or text @PHONE to be told when {S} pricing is set."),
 ("Is there a minimum order for {S}?", "Nothing is set for {S} yet, including shipping cost and timing. Call or text @PHONE with {S} questions."),
]
SAFETY += [
 ("Can BioOne sit under the sink in a {S} home with young kids?", f"Only behind a child lock, capped tight. If a child swallows it, rinse the mouth, don't induce vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("What should a {S} babysitter know about this jug?", f"That it stays out of reach of children, and that a swallowed dose means: rinse the mouth, no vomiting, call Poison Control at {P}. {a(SDS, 'SDS')}"),
 ("Our cat knocked the jug over in our {S} garage. Is that dangerous?", f"Wipe it up and keep pets away; call your vet with concerns. People who swallow it should rinse the mouth, not induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("What emergency number goes on the {S} fridge for this product?", f"Poison Control, {P}. If swallowed, rinse the mouth first and do not induce vomiting. {a(SDS, 'SDS')}"),
 ("I got BioOne on my hands working on my {S} system. Problem?", f"Wash with soap and water. In eyes, flush 15 minutes. If swallowed, rinse the mouth, don't induce vomiting, call {P}. {a(SDS, 'SDS')}"),
 ("Is BioOne rated as a hazardous material for {S} homes?", f"Not under OSHA or GHS, per the 2021 SDS. It still belongs out of reach of kids and pets, and swallowing it calls for a mouth rinse and a call to {P}, without inducing vomiting. {a(SDS, 'SDS')}"),
 ("My teenager in {S} drank from the jug by mistake. Next step?", f"Have them rinse their mouth, don't make them vomit, and call Poison Control at {P}. {a(SDS, 'SDS')}"),
 ("Should a {S} renter keep this product at all?", f"Only if it can be stored capped, upright, and away from children and pets. If swallowed: rinse the mouth, no vomiting, call {P}. {a(LABEL, 'Label')}"),
 ("Is the smell or vapor a concern in a small {S} bathroom?", f"The SDS says it's odorless. If someone feels unwell after breathing it, get fresh air. If swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("What if BioOne splashes on a pet while I'm dosing a {S} drain?", f"Rinse the pet with water and call your vet if it seems unwell. For people who swallow it: rinse the mouth, no vomiting, call {P}. {a(SDS, 'SDS')}"),
 ("How should a {S} household child-proof BioOne?", f"Keep the original jug, cap it tightly, and store it up high or locked. If it's ever swallowed, rinse the mouth, avoid vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("Can older adults in a {S} home handle dosing safely?", f"Yes, with care: pour slowly, and wash any splashes with soap and water. Should someone swallow it, they rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
]

SAFETY += [
 ("A neighbor's child in {S} got a mouthful from the jug. What should we do?", f"Rinse the child's mouth with water, don't try to cause vomiting, and phone Poison Control at {P}. {a(SDS, 'SDS')}"),
 ("Is BioOne okay to keep next to food in a {S} pantry?", f"No. Store it apart from food and drink, capped, and out of reach of kids and pets. If swallowed, rinse, don't induce vomiting, call {P}. {a(LABEL, 'Label')}"),
 ("Can I pour BioOne into a {S} toilet with kids nearby?", f"Pour it yourself and put the jug away right after. If a child drinks any, rinse the mouth, no vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("What does the BioOne label tell {S} parents?", f"“NOT FOR HUMAN CONSUMPTION. KEEP OUT OF REACH OF CHILDREN.” If swallowed anyway, rinse the mouth, don't induce vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("BioOne dripped on my arm while servicing a {S} drain. Do I need a doctor?", f"Usually soap and water is enough. Rinse eyes 15 minutes if splashed. Swallowing calls for a mouth rinse and a call to {P}, without inducing vomiting. {a(SDS, 'SDS')}"),
 ("Should I keep the SDS handy in my {S} home?", f"It helps. The 2021 SDS gives first aid: for swallowing, rinse the mouth, don't induce vomiting, and get advice from Poison Control at {P}. {a(SDS, 'SDS')}"),
 ("Is it a problem if BioOne mixes with other cleaners under a {S} sink?", f"Keep it in its own capped jug, apart from other products and away from children and pets. If swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("A preschooler at our {S} daycare touched the jug. Any risk?", f"Wash their hands with soap and water. If any went in the mouth, rinse it, don't induce vomiting, and call {P}. Keep the jug out of reach. {a(SDS, 'SDS')}"),
 ("My {S} household includes a curious puppy. How do I store this?", f"Off the floor, capped, in a cabinet the dog can't open. Call your vet if the pet swallows any; for people, rinse the mouth, no vomiting, call {P}. {a(LABEL, 'Label')}"),
 ("What's the right response if BioOne gets in a {S} child's eyes?", f"Rinse the eyes with plenty of water for at least 15 minutes, then call Poison Control at {P} for advice. {a(SDS, 'SDS')}"),
 ("Do {S} homeowners need special protective gear for BioOne?", f"No special gear is listed; gloves and care when pouring are enough for most. If swallowed: rinse, no vomiting, call {P}. {a(SDS, 'SDS')}"),
 ("I accidentally sipped from a cup used to measure BioOne in {S}. Now what?", f"Rinse your mouth, don't make yourself vomit, and call Poison Control at {P}. Use a dedicated measuring cup from now on. {a(SDS, 'SDS')}"),
 ("Can children help with the monthly dose in a {S} home?", f"Better not. The label says keep it out of reach of children. If one swallows some, rinse the mouth, don't induce vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("Where does BioOne's first-aid advice for {S} buyers come from?", f"The manufacturer's 2021 safety data sheet: swallowed, rinse the mouth, don't induce vomiting, call Poison Control ({P}); eyes, rinse 15 minutes. {a(SDS, 'SDS')}"),
 ("Is it safe to store BioOne in a {S} kid's bathroom?", f"Only if it's locked away. Otherwise put it somewhere children can't reach. If swallowed, rinse the mouth, avoid vomiting, call {P}. {a(LABEL, 'Label')}"),
 ("What if my {S} toddler chews on the cap?", f"Check whether any liquid was swallowed. If so, rinse the mouth, don't induce vomiting, and call Poison Control at {P}. {a(SDS, 'SDS')}"),
 ("Does BioOne need hazmat handling in a {S} house?", f"No. The 2021 SDS says it isn't hazardous under OSHA or GHS. Store it out of reach anyway; if swallowed, rinse the mouth, no vomiting, call {P}. {a(SDS, 'SDS')}"),
 ("Our {S} vacation rental has guests with kids. How should we stock BioOne?", f"Keep it locked in an owner's closet, not in guest areas. If a guest swallows any, rinse the mouth, don't induce vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("How do I clean up a BioOne spill on a {S} floor?", f"Wipe it up with water and keep kids and pets away until it's done. If anyone swallowed some, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("Should a {S} family with an infant use BioOne?", f"If you do, store it locked and away from bottles and food. If swallowed, rinse the mouth, don't induce vomiting, and call {P} at once. {a(LABEL, 'Label')}"),
 ("Can I transfer BioOne into a smaller bottle in my {S} home?", f"Keep it in the original labeled jug so no one mistakes it for a drink. If anyone swallows some, rinse their mouth, don't induce vomiting, and call {P}. {a(LABEL, 'Label')}"),
 ("What should {S} pet owners do if a dog drinks toilet water after dosing?", f"Call your vet if the dog seems unwell, and close the lid after dosing. For people who swallow BioOne: rinse, don't induce vomiting, call {P}. {a(SDS, 'SDS')}"),
 ("Is there a first-aid step for breathing BioOne in a {S} basement?", f"Move to fresh air if anyone feels unwell; the SDS lists it as odorless. If swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(SDS, 'SDS')}"),
 ("Who in a {S} household should handle BioOne?", f"An adult. Keep it out of reach of children and pets, and if it's swallowed, rinse the mouth, don't induce vomiting, and call {P}. {a(LABEL, 'Label')}"),
]

PUMP = [
 ("Could BioOne let me stretch {S} pump-outs?", f"Don't count on it in {{S}}: BioOne's directions start after a pump-out, and EPA says additives don't replace pumping. {a(EPA_FS, 'EPA')}"),
 ("Is BioOne a substitute for pumping a {S} tank?", f"No. In a {{S}} tank it works between pump-outs, and the label puts the first dose in right after one. {a(LABEL, 'Label')}"),
 ("If I dose monthly, can my {S} tank go without pumping?", f"No. Solids keep settling in a {{S}} tank whether or not you dose, and they still have to be pumped out. {a(EPA_FS, 'EPA fact sheet')}"),
 ("Does the label say BioOne replaces pumping in {S} or anywhere?", f"No. The label begins with a dose right after pumping and never claims to replace it, in {{S}} or elsewhere. {a(LABEL, 'Label')}"),
]

def is_order(q):
  ql = q.lower()
  return any(w in ql for w in ("order", "ship", "deliver")) and "@PHONE" not in ql
def is_safety(q, ans):
  ql = q.lower()
  return P in ans and any(w in ql for w in ("swallow", "first aid", "child", "kids", "eye", "skin", "pet", "dog"))
def is_pump(q):
  ql = q.lower().rstrip("?")
  return ql in ("does bioone replace pumping", "does bioone replace the pump-out") or ql.startswith("does bioone replace pumping in")

pump_n = [0]
def diversify(s, idx):
  name = s["name"]
  out = []
  for q, ans in s["faq"]:
    if is_order(q) and "@PHONE" in ans:
      vq, va = ORDER[idx % len(ORDER)]
    elif is_safety(q, ans) and name not in q:
      vq, va = SAFETY[(idx * 5) % len(SAFETY)]
    elif is_pump(q):
      vq, va = PUMP[pump_n[0] % len(PUMP)]; pump_n[0] += 1
    else:
      out.append((q, ans)); continue
    out.append((vq.replace("{S}", name), va.replace("{S}", name)))
  s["faq"] = out
  return s
