# BioOne checkout (preview)

This documents the shop buy box on the `shop-live-preview` branch. Nothing here is live on production or `main` until ORyan approves a production deploy.

## Price (one config)

All prices live in `functions/_lib/bioone-product.json`:

- Unit price: `unitPriceCents` = 6999 ($69.99 per 64 oz jug)
- Shipping & handling: `shippingCents` = 2000 ($20 for the first jug) plus `shippingAdditionalCents` = 500 ($5 for each additional jug). Quantity 1 = $20, 2 = $25, 3 = $30, 4 = $35.
- `maxQty` is 4. Checkout is one-time only. There is no yearly or recurring subscription.
- `checkoutEnabled` turns the Buy now form on or off. When false, the box shows a call-or-text fallback.
- `paymentLinks` holds the four live Stripe Payment Links (1–4 jugs) for the standalone Express Septic Shop account. Buy now goes to the matching link. No Stripe secret key is required for checkout.

## What was built

- Buy box: $69.99, “$20 shipping & handling, +$5 each additional jug”, live price / S&H / total as quantity changes, ship-to state, and **Buy now**. Shown on `/shop/`, `/shop/bioone-drain-septic-maintainer/`, and every allowed state page. Phone remains a secondary option.
- Buy now sends the customer to the payment link for that quantity. The link collects US shipping and a phone number, then redirects to `/shop/order/success/?session_id={CHECKOUT_SESSION_ID}`.
- `POST /api/shop/checkout` is a fallback that returns the same payment-link URL after the state / Suffolk checks. It does not call the Stripe API and does not need a secret key.
- Success and cancel pages at `/shop/order/success/` and `/shop/order/cancel/` are static HTML. The success page does not call Stripe and still renders if `session_id` is missing or invalid (including `?session_id=test`).
- `POST /api/shop/webhook` is optional, for owner email after payment. It is the only path that would use `STRIPE_SECRET_KEY` / `STRIPE_WEBHOOK_SECRET`. Those keys are not required for customers to check out or to see the thank-you page.

## Stripe access

Checkout uses public payment links, not a secret key in the repo or in the buy box. Do **not** commit secret keys. The webhook and owner-email path still need Preview-only env vars if we want automatic order mail; until those are set, Stripe's own payment emails are the backup.

## Order notification email — what is missing

The webhook is written to send mail through [Resend](https://resend.com). The connected Resend account has verified domains for **send.revitalizehc.com**, **servicetechhub.com**, and **allprorestroomtrailers.com** only. There is **no** Express domain and no Express Resend key on the box. Those other domains were not used.

Also set on Preview only, after a domain is verified:

| Variable | What it is |
| --- | --- |
| `RESEND_API_KEY` | Resend API key with permission to send |
| `ORDER_NOTIFY_FROM` | A from-address on a verified Express domain, e.g. `Express Shop <orders@expresssepticpumping.com>` |
| `ORDER_NOTIFY_TO` | Optional; defaults to `oryan239@gmail.com` |

Until those are set, the webhook still records the event but cannot send the owner email.

### Stripe's own emails (backup)

This cannot be turned on without Dashboard access. In the **Express** Stripe Dashboard (test mode first):

1. **Customer receipts:** Settings → Business settings → Customer emails (or Settings → Payments → Customer emails) → enable **Successful payments** so the buyer gets a receipt.
2. **Owner / merchant notice:** Settings → Business settings → Notifications (or Account → Notification emails) → enable emails for **Successful payments**. This is the backup if Resend is down.

## Shipping restrictions

Stripe `shipping_address_collection.allowed_countries` can only limit **countries**, not US states. Approach:

1. The buy box requires a ship-to state. The Pages Function **refuses** checkout for **CT, DE, and WI** before a session is created.
2. Checkout still collects a US shipping address (and phone) on Stripe's page, and shows a notice about the blocked states and Suffolk County.
3. The webhook **re-checks** the paid shipping state. If it is CT, DE, or WI, the email is flagged **DO NOT SHIP**, and the function attempts a refund in test mode.
4. **Suffolk County, NY:** shown as a notice on every buy box. If the state is New York, the customer must check “I confirm this order is not shipping to Suffolk County.” County cannot be reliably blocked in Stripe; the owner email includes the full address so a Suffolk order can be caught by hand.

## Decisions still needed from ORyan

- **Tax collection:** not enabled. Florida (and other states) may need Stripe Tax or a manual tax rate. Confirm before going live.
- **Refund / return policy text** to show at checkout or on the success page.
- **Fulfillment:** the webhook email is the notification. No packing-slip flow, inventory count, or ServiceM8 job is created yet.
- **Price changes:** edit `unitPriceCents` / `shippingCents` / `shippingAdditionalCents` in the JSON config.
- **Shipping:** $20 for the first jug, +$5 for each additional jug, on each one-time order.
