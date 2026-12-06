"""Per-state ordering paragraph. Points to the on-page buy box (#order) and phone.
S&H amounts appear in the order box (from config). No yearly plan.
Buy now in the order box is the primary path; phone or text is secondary.
Every sentence carries the state name so no two pages share a sentence."""
B = '<a href="#order">order box</a>'
OPEN = [
 "{S} customers can use Buy now in the {B} on this page, or call or text @PHONE.",
 "To order the 64 oz jug for a {S} address, use Buy now in the {B}, or call or text @PHONE.",
 "Ordering to {S} starts in the {B} below, where Buy now opens checkout; you can also call or text @PHONE.",
 "For a {S} delivery, choose a quantity in the {B} and use Buy now, or call or text @PHONE.",
 "Buying for a {S} home? Use Buy now in the {B} on this page, or call or text @PHONE.",
 "We ship BioOne to {S} addresses. Use Buy now in the {B}, or call or text @PHONE.",
 "To get a jug sent to {S}, use Buy now in the {B}, or call or text @PHONE.",
 "{S} orders can be placed with Buy now in the {B}, or by call or text at @PHONE.",
 "Shopping from {S}? Use Buy now in the {B} here, or call or text @PHONE.",
 "Use Buy now in the {B} to order BioOne to {S}, or call or text @PHONE.",
 "For a {S} order, use Buy now in the {B}, or call or text @PHONE if you would rather talk it through.",
 "A {S} order starts with Buy now in the {B} on this page, or a call or text to @PHONE.",
 "The quickest way to buy for {S} is Buy now in the {B}; you can also call or text @PHONE.",
 "{S} buyers can use Buy now in the {B} below, or call or text @PHONE.",
 "To ship to {S}, use Buy now in the {B}, or call or text @PHONE.",
 "Order for your {S} property with Buy now in the {B}, or by calling or texting @PHONE.",
]
OPTS = [
 "Each {S} order is a one-time shipment; use the box again when you need another jug.",
 "A {S} order is a single purchase, not a repeating subscription.",
 "We'll ship that {S} order after checkout, and you can order again when you need another jug.",
 "There is no yearly plan for {S}; order the quantity you need now.",
 "{S} customers can order one jug or several at a time, up to four in the box.",
 "A {S} order is a one-time shipment to your {S} address.",
 "Choose how many jugs to send to {S} in the order box, or tell us when you call or text.",
 "When a {S} home needs another jug later, place a new {S} order from this page.",
 "For {S}, you choose the quantity in the box, and we ship that one-time order.",
 "You can buy BioOne for your {S} home as a one-time order.",
 "{S} orders are one-time purchases, paid in the order box or when you call or text @PHONE.",
 "Order once to {S} now, and order again from this page whenever you need more.",
]
CLOSE = [
 "Shipping and handling to {S} is shown in the box; use Buy now there, or call or text @PHONE.",
 "The box shows shipping and handling for {S}; use Buy now, or call or text @PHONE.",
 "You'll see shipping and handling for a {S} address in the order box, or reach us at @PHONE by call or text.",
 "{S} shipping and handling appears in the box. Prefer to talk it through? Call or text @PHONE.",
 "Shipping and handling for {S} is listed in the order box. Questions about a {S} order go to @PHONE, by call or text.",
 "The box shows the shipping and handling charge for {S}; place a {S} order with Buy now, or by calling or texting @PHONE.",
 "Before you order, the box lists {S} shipping and handling. Use Buy now, or call or text @PHONE to order to {S}.",
 "{S} shipping and handling is listed in the order box. Phone or text orders: @PHONE.",
 "The order total for {S}, shipping and handling included, appears in the box; use Buy now, or call or text @PHONE.",
 "Shipping and handling to a {S} address shows up in the box. To order by phone or text in {S}, use @PHONE.",
 "You'll see {S} shipping and handling in the order box. For help with a {S} order, call or text @PHONE.",
 "Shipping and handling for {S} is shown in the box, and Buy now or a call or text to @PHONE both work today.",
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
