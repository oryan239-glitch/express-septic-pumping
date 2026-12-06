"""BioOne buy box + price config. Single source: functions/_lib/bioone-product.json."""
import json
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent.parent / "functions" / "_lib" / "bioone-product.json"
CFG = json.loads(CONFIG_PATH.read_text())

UNIT_CENTS = CFG["unitPriceCents"]
SHIP_CENTS = CFG["shippingCents"]
SHIP_ADDITIONAL_CENTS = CFG.get("shippingAdditionalCents", 0)
MIN_QTY = CFG["minQty"]
MAX_QTY = CFG["maxQty"]
BLOCKED = CFG["blockedStates"]
BLOCKED_NAMES = CFG["blockedStateNames"]
STATES = CFG["states"]
SKU = CFG["sku"]
PRODUCT_NAME = CFG["name"]
SIZE = CFG["size"]
CURRENCY = CFG["currency"]
SUFFOLK = CFG["suffolkNotice"]
CHECKOUT_ENABLED = bool(CFG.get("checkoutEnabled"))
PAYMENT_LINKS = {str(k): v for k, v in (CFG.get("paymentLinks") or {}).items()}

def money(cents):
  return f"${cents / 100:.2f}"

PRICE = money(UNIT_CENTS)
SHIP = money(SHIP_CENTS)
SHIP_EXTRA = money(SHIP_ADDITIONAL_CENTS)
SHIP_RULE = "$20 shipping & handling, +$5 each additional jug"

def shipping_cents(qty):
  q = max(int(qty), 0)
  if q <= 0:
    return 0
  return SHIP_CENTS + max(0, q - 1) * SHIP_ADDITIONAL_CENTS

def _state_options():
  blocked = set(BLOCKED)
  out = ['<option value="">Choose state</option>']
  for abbr, name in STATES:
    label = f"{name} (not available)" if abbr in blocked else name
    out.append(f'<option value="{abbr}">{label}</option>')
  return "".join(out)

def _blocked_sentence():
  names = [BLOCKED_NAMES[s] for s in BLOCKED]
  if len(names) == 1:
    listed = names[0]
  elif len(names) == 2:
    listed = f"{names[0]} or {names[1]}"
  else:
    listed = ", ".join(names[:-1]) + ", or " + names[-1]
  return f"We cannot ship to {listed}. {SUFFOLK}"

def assets():
  return (
    '<link rel="stylesheet" href="/assets/shop-buy-box.css">'
    '<script src="/assets/shop-buy-box.js" defer></script>'
  )

def _price_block():
  return (
    f'<div class="price-row"><p class="price">{PRICE}</p><p class="each">each, {SIZE} jug</p></div>'
    f'<p class="ship-rule">{SHIP_RULE.replace("&", "&amp;")}</p>'
  )

def _stripe_form(PHONE, TEL):
  """Used when checkoutEnabled is true. Buy now goes to the matching Stripe payment link."""
  blocked = ",".join(BLOCKED)
  links = json.dumps(PAYMENT_LINKS, separators=(",", ":"))
  return f'''
  <form data-shop-buy data-unit-cents="{UNIT_CENTS}" data-ship-cents="{SHIP_CENTS}" data-ship-additional-cents="{SHIP_ADDITIONAL_CENTS}" data-blocked-states="{blocked}" data-payment-links='{links}'>
    {_price_block()}
    <p class="price-break">Price: <span data-product-total>{money(UNIT_CENTS * MIN_QTY)}</span></p>
    <p class="ship">Shipping &amp; handling: <span data-ship-total>{money(shipping_cents(MIN_QTY))}</span></p>
    <div class="row">
      <label class="qty">Quantity
        <span class="qty-ctrl">
          <button type="button" data-qty-step="-1" aria-label="Decrease quantity">&minus;</button>
          <input type="number" name="quantity" value="{MIN_QTY}" min="{MIN_QTY}" max="{MAX_QTY}" inputmode="numeric" required>
          <button type="button" data-qty-step="1" aria-label="Increase quantity">+</button>
        </span>
      </label>
      <label>Ship to
        <select name="state" required>{_state_options()}</select>
      </label>
    </div>
    <p class="total">Order total: <span data-total>{money(UNIT_CENTS + SHIP_CENTS)}</span></p>
    <label class="suffolk" data-suffolk>
      <input type="checkbox" name="notSuffolk" value="yes">
      <span>I confirm this order is not shipping to Suffolk County, New York.</span>
    </label>
    <p class="err" data-buy-error role="alert"></p>
    <div class="actions">
      <button class="btn primary" type="submit" name="mode" value="payment">Buy now</button>
    </div>
    <p class="limits-note">{_blocked_sentence()} Shipping is inside the United States only.</p>
    <p class="call-alt">Or call or text <a href="tel:{TEL}">{PHONE}</a>. In Southwest Florida, you can add a jug to your next pump-out.</p>
    <noscript><p class="call-alt">JavaScript is off, so open the <a href="{PAYMENT_LINKS.get("1", "#order")}">one-jug checkout</a> or call or text <a href="tel:{TEL}">{PHONE}</a>.</p></noscript>
  </form>
'''

def _call_fallback(PHONE, TEL):
  """Shown while online checkout is not ready (Stripe bank pending). Flip checkoutEnabled to true to restore the Buy button."""
  return f'''
  {_price_block()}
  <p class="ship">Shipping &amp; handling: {SHIP} for the first jug, +{SHIP_EXTRA} each additional jug.</p>
  <div class="actions shop-buy-fallback">
    <a class="btn primary" href="tel:{TEL}">Call or text {PHONE} to order</a>
    <a class="btn ghost" href="sms:{TEL}?&amp;body=BIOONE">Text to order</a>
  </div>
  <p class="limits-note">{_blocked_sentence()} Shipping is inside the United States only.</p>
  <p class="call-alt">In Southwest Florida, you can also add a jug to your next pump-out.</p>
'''

def box(PHONE, TEL, variant="section"):
  """variant: 'hero' (compact, next to the product photo) or 'section' (full-width order block)."""
  cls = "shop-buy" + (" shop-buy-section" if variant == "section" else "")
  heading = (
    f'<p class="eyebrow" id="order">Order</p><h2>Order {PRODUCT_NAME}, {SIZE}</h2>'
    if variant == "section" else ""
  )
  inner = _stripe_form(PHONE, TEL) if CHECKOUT_ENABLED else _call_fallback(PHONE, TEL)
  return f'''
<div class="{cls}">
  {heading}
  {inner}
</div>
'''


def order_how(PHONE):
  """Short how-to-order line, swaps with checkoutEnabled."""
  if CHECKOUT_ENABLED:
    return f"Use Buy now in the order box for a one-time purchase, or call or text {PHONE}."
  return f"Call or text {PHONE} to order."

def hero_note():
  return f'<p class="hnote hnote-buy">{PRICE} per jug. {SHIP_RULE}.</p>'

def offer_schema(url):
  return {
    "@type": "Offer",
    "url": url,
    "price": f"{UNIT_CENTS / 100:.2f}",
    "priceCurrency": CURRENCY.upper(),
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {"@type": "MonetaryAmount", "value": f"{SHIP_CENTS / 100:.2f}", "currency": CURRENCY.upper()},
      "description": SHIP_RULE,
      "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"},
    },
  }

def success_body(PHONE, TEL):
  return f'''
<p class="lede">Thank you. Your order was received. We will ship to the address you gave at checkout.</p>
<p>Questions about the order? Call or text <a href="tel:{TEL}">{PHONE}</a>.</p>
<p class="cta"><a class="btn primary" href="/shop/">Back to the shop</a> <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></p>
'''

def cancel_body(PHONE, TEL):
  return f'''
<p class="lede">Checkout was canceled. Nothing was charged. You can start again from the product page, or call us and we will take the order by phone.</p>
<p class="cta"><a class="btn primary" href="/shop/bioone-drain-septic-maintainer/#order">Return to the order form</a> <a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></p>
'''
