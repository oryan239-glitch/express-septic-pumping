"""Per-state ordering paragraph. Points to the on-page buy box (#order) and phone.
No shipping amount in prose: S&H is shown in the buy box and at checkout (ORyan may change it).
Every sentence carries the state name so no two pages share a sentence."""
B = '<a href="#order">order box</a>'
OPEN = [
 "{S} customers can buy BioOne online in the {B} on this page.",
 "You can order the 64 oz jug for a {S} address right here, using the {B}.",
 "Ordering to {S} works online through the {B} below.",
 "For a {S} delivery, the {B} on this page takes your order and payment.",
 "Buying for a {S} home? Use the {B} on this page.",
 "The {B} on this page ships BioOne to {S} addresses.",
 "To get a jug sent to {S}, place the order in the {B}.",
 "{S} orders can be placed online with the {B} further down this page.",
 "Shopping from {S}? The {B} here handles the whole order.",
 "Use the {B} on this page to order BioOne to {S}.",
 "Online ordering is open for {S}: choose your quantity in the {B}.",
 "A {S} order starts in the {B} on this page.",
 "The quickest way to buy for {S} is the {B} on this page.",
 "{S} buyers can check out online from the {B} below.",
 "Pick {S} as the ship-to state in the {B} to order online.",
 "Order for your {S} property in the {B} on this page.",
]
OPTS = [
 "Choose Buy now for a single order, or Subscribe yearly to have a fresh jug shipped to {S} once a year until you cancel.",
 "Buy now is a one-time {S} order; Subscribe yearly sends a new jug to {S} every year until you cancel.",
 "Pay once with Buy now, or pick Subscribe yearly and a jug goes to your {S} address each year until you cancel.",
 "There are two options for {S}: a one-time purchase, or a yearly reorder that repeats until you cancel.",
 "{S} customers can order one time, or subscribe so a jug arrives once a year until they cancel.",
 "A one-time {S} order and a yearly {S} subscription (cancel anytime) are both in the box.",
 "Select Buy now for one {S} shipment, or Subscribe yearly for an annual jug until you cancel.",
 "If you want BioOne every year in {S}, choose Subscribe yearly; otherwise Buy now is a single order.",
 "For {S}, Buy now covers a one-time order and Subscribe yearly covers a jug every twelve months until you cancel.",
 "You can buy once for your {S} home or set up a yearly reorder you can cancel any time.",
 "{S} orders can be one-time, or yearly through Subscribe yearly, which runs until you cancel.",
 "Order a single time to {S}, or let Subscribe yearly reorder for your {S} address once a year until you stop it.",
]
CLOSE = [
 "Shipping and handling to {S} is shown in the box before you pay, and you can also call or text @PHONE.",
 "The box shows shipping and handling for {S} at checkout; to order by phone instead, call or text @PHONE.",
 "You'll see shipping and handling for a {S} address in the order box and at checkout, or reach us at @PHONE by call or text.",
 "{S} shipping and handling appears in the box and at checkout. Prefer to order by phone? Call or text @PHONE.",
 "Shipping and handling for {S} is listed at checkout. Questions about a {S} order go to @PHONE, by call or text.",
 "Checkout shows the shipping and handling charge for {S}; you can also place a {S} order by calling or texting @PHONE.",
 "Before you pay, the box lists {S} shipping and handling. Or call or text @PHONE to order to {S}.",
 "{S} shipping and handling is added in the order box, and checkout shows the total. Phone or text orders: @PHONE.",
 "The order total for {S}, shipping and handling included, appears before checkout; call or text @PHONE if you'd rather order that way.",
 "Shipping and handling to a {S} address shows up in the box. To order by phone or text in {S}, use @PHONE.",
 "You'll see {S} shipping and handling at checkout. For help with a {S} order, call or text @PHONE.",
 "Shipping and handling for {S} is shown before payment, and orders by call or text to @PHONE work too.",
]
SPECIAL = {
 "NY": " We do not sell or ship BioOne to Suffolk County, and the order box asks you to confirm that an order isn't headed there.",
}
def paragraph(st, idx):
  name = "DC" if st["abbr"] == "DC" else st["name"]
  tel = '<a href="tel:@TEL">@PHONE</a>'
  # Chosen so no two pages share more than one of the three sentences.
  parts = [OPEN[idx % 16], OPTS[idx % 12], CLOSE[(idx + idx // 12) % 12]]
  t = " ".join(p.replace("{B}", B).replace("{S}", name).replace("@PHONE", tel) for p in parts)
  t = t[0].upper() + t[1:]
  return t + SPECIAL.get(st["abbr"], "")
