"""Per-state ordering paragraph. Points to the on-page buy box (#order) and phone.
S&H amounts appear in the order box (from config). No yearly plan. Orders are by call or text until checkoutEnabled is true.
Every sentence carries the state name so no two pages share a sentence."""
B = '<a href="#order">order box</a>'
OPEN = [
 "{S} customers can order BioOne by calling or texting @PHONE; the {B} on this page shows the price and shipping.",
 "To order the 64 oz jug for a {S} address, call or text @PHONE. The {B} lists the price and shipping and handling.",
 "Ordering to {S} is by phone or text at @PHONE. Check the {B} below for the {S} price and shipping.",
 "For a {S} delivery, call or text @PHONE to place the order. The {B} on this page shows what shipping and handling will be.",
 "Buying for a {S} home? Call or text @PHONE to order, and use the {B} on this page to see the total.",
 "We ship BioOne to {S} addresses. Call or text @PHONE to order; the {B} shows price and shipping.",
 "To get a jug sent to {S}, call or text @PHONE. The {B} has the {S} price and shipping and handling.",
 "{S} orders are taken by call or text at @PHONE. The {B} further down this page shows the price.",
 "Shopping from {S}? Call or text @PHONE to order. The {B} here shows shipping and handling.",
 "Call or text @PHONE to order BioOne to {S}. The {B} on this page shows the jug price and shipping.",
 "For a {S} order, call or text @PHONE. The {B} lists price and shipping and handling before you decide.",
 "A {S} order starts with a call or text to @PHONE. The {B} on this page shows the cost.",
 "The quickest way to buy for {S} is to call or text @PHONE; the {B} on this page shows the price.",
 "{S} buyers can call or text @PHONE to order. The {B} below shows shipping and handling.",
 "To ship to {S}, call or text @PHONE. The {B} shows the price and the {S} shipping and handling.",
 "Order for your {S} property by calling or texting @PHONE; the {B} on this page shows the totals.",
]
OPTS = [
 "Each {S} order is a one-time shipment; ask for another jug when you need one.",
 "A {S} order is a single purchase, not a repeating subscription.",
 "We'll ship that {S} order after you call or text, and you can order again when you need another jug.",
 "There is no yearly plan for {S}; order the quantity you need now.",
 "{S} customers can order one jug or several at a time.",
 "A {S} order is a one-time shipment to your {S} address.",
 "Tell us how many jugs to send to {S} when you call or text.",
 "When a {S} home needs another jug later, call or text again to place a new {S} order.",
 "For {S}, you choose the quantity on the call, and we ship that one-time order.",
 "You can buy BioOne for your {S} home as a one-time order.",
 "{S} orders are one-time purchases, paid when you call or text @PHONE.",
 "Order once to {S} now, and order again from this page whenever you need more.",
]
CLOSE = [
 "Shipping and handling to {S} is shown in the box, and you order by calling or texting @PHONE.",
 "The box shows shipping and handling for {S}; to order, call or text @PHONE.",
 "You'll see shipping and handling for a {S} address in the order box, or reach us at @PHONE by call or text.",
 "{S} shipping and handling appears in the box. Prefer to talk it through? Call or text @PHONE.",
 "Shipping and handling for {S} is listed in the order box. Questions about a {S} order go to @PHONE, by call or text.",
 "The box shows the shipping and handling charge for {S}; place a {S} order by calling or texting @PHONE.",
 "Before you order, the box lists {S} shipping and handling. Call or text @PHONE to order to {S}.",
 "{S} shipping and handling is listed in the order box. Phone or text orders: @PHONE.",
 "The order total for {S}, shipping and handling included, appears in the box; call or text @PHONE to place the order.",
 "Shipping and handling to a {S} address shows up in the box. To order by phone or text in {S}, use @PHONE.",
 "You'll see {S} shipping and handling in the order box. For help with a {S} order, call or text @PHONE.",
 "Shipping and handling for {S} is shown in the box, and orders by call or text to @PHONE work today.",
]
SPECIAL = {
 "NY": " We do not sell or ship BioOne to Suffolk County, so tell us the New York address is outside Suffolk when you order.",
}
def paragraph(st, idx):
  name = "DC" if st["abbr"] == "DC" else st["name"]
  tel = '<a href="tel:@TEL">@PHONE</a>'
  # Chosen so no two pages share more than one of the three sentences.
  parts = [OPEN[idx % 16], OPTS[idx % 12], CLOSE[(idx + idx // 12) % 12]]
  t = " ".join(p.replace("{B}", B).replace("{S}", name).replace("@PHONE", tel) for p in parts)
  t = t[0].upper() + t[1:]
  return t + SPECIAL.get(st["abbr"], "")
