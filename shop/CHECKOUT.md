# BioOne checkout (preview / test mode)

This documents the shop buy box and Stripe Checkout work on the `shop` branch. Nothing here is live on production or `main`.

## Price (one config)

All prices live in `functions/_lib/bioone-product.json`:

- Unit price: `unitPriceCents` = 6999 ($69.99 per 64 oz jug)
- Shipping & handling: `shippingCents` = 2000 ($20 for the first jug) plus `shippingAdditionalCents` = 500 ($5 for each additional jug). Quantity 1 = $20, 2 = $25, 3 = $30, and so on.
- Yearly subscription: the same unit price and the same tiered S&H for the subscribed quantity, billed once a year until canceled

Change those two cent values to change every page, the Checkout session, and the order-email amounts. Do not hard-code $69.99 elsewhere.

## What was built

- Buy box (product photo stays in the hero): $69.99, “$20 shipping & handling, +$5 each additional jug”, a live shipping total as quantity changes, ship-to state, **Buy now**, **Subscribe yearly**. Shown on `/shop/`, `/shop/bioone-drain-septic-maintainer/`, `/shop/order/success/`, `/shop/order/cancel/` is confirmation only, and every allowed state page (47 states + DC, plus the existing Florida page).
- `POST /api/shop/checkout` — Cloudflare Pages Function that creates a Stripe Checkout Session (payment or yearly subscription). Collects billing address, **shipping address** (US only), and **phone**.
- `POST /api/shop/webhook` — handles `checkout.session.completed` (new one-time and first yearly payment) and `invoice.paid` with `billing_reason=subscription_cycle` (later yearly renewals). Emails **oryan239@gmail.com** with customer name, shipping address, phone, email, quantity, one-time vs yearly (or yearly renewal), amount paid, and Stripe session / payment / invoice / subscription ids.
- Success and cancel pages at `/shop/order/success/` and `/shop/order/cancel/`.

## Stripe access — what is missing

No API key was found for the **Express Septic Tank Pumping** Stripe account that ServiceM8 uses. Searched: box env, `~/.config/stripe`, Pages project env vars (preview and production are empty), `/workspace` notes, ServiceTechHub / Revitalize / All-Pro Stripe work (those are other businesses), and the ServiceM8 API key on the box (it did not authenticate, and ServiceM8 Pay uses a Stripe Connect managed-account wizard). 1Password was not available. **No new Stripe account was created.**

To turn checkout on in **test mode on the preview environment only**, add these as **encrypted Pages environment variables on Preview, not Production** (Workers & Pages → express-septic-pumping → Settings → Environment variables → Preview):

| Variable | What it is |
| --- | --- |
| `STRIPE_SECRET_KEY` | Restricted **test** key (`sk_test_...`) from the Express Stripe account. Permissions: Products (write), Prices (write), Checkout Sessions (write), Customers (write), Payment Intents (read/write), Subscriptions (write), Refunds (write), Invoices (read). Payment Links are not required (this flow uses Checkout Sessions). |
| `STRIPE_WEBHOOK_SECRET` | Signing secret (`whsec_...`) for an endpoint pointing at `https://shop.express-septic-pumping.pages.dev/api/shop/webhook` that listens for `checkout.session.completed` and `invoice.paid`. Use the test-mode webhook. |

Do **not** put a live (`sk_live_`) key on preview. Do **not** add these to Production until ORyan approves going live.

If ServiceM8 Pay is only a Stripe Connect *managed* account, ORyan may need to open the Express Stripe Dashboard (the one that receives Express card payouts) and create a restricted key there. A ServiceTechHub, Revitalize, Luxury, or All-Pro key must not be reused.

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
2. **Owner / merchant notice:** Settings → Business settings → Notifications (or Account → Notification emails) → enable emails for **Successful payments** (and, if listed, invoices / subscriptions). This is the backup if Resend is down.

## Shipping restrictions

Stripe `shipping_address_collection.allowed_countries` can only limit **countries**, not US states. Approach:

1. The buy box requires a ship-to state. The Pages Function **refuses** checkout for **CT, DE, and WI** before a session is created.
2. Checkout still collects a US shipping address (and phone) on Stripe's page, and shows a notice about the blocked states and Suffolk County.
3. The webhook **re-checks** the paid shipping state. If it is CT, DE, or WI, the email is flagged **DO NOT SHIP**, and the function attempts a refund (and cancels a subscription) in test mode.
4. **Suffolk County, NY:** shown as a notice on every buy box. If the state is New York, the customer must check “I confirm this order is not shipping to Suffolk County.” County cannot be reliably blocked in Stripe; the owner email includes the full address so a Suffolk order can be caught by hand.

## Decisions still needed from ORyan

- **Tax collection:** not enabled. Florida (and other states) may need Stripe Tax or a manual tax rate. Confirm before going live.
- **Refund / return policy text** to show at checkout or on the success page.
- **Fulfillment:** the webhook email is the notification. No packing-slip flow, inventory count, or ServiceM8 job is created yet.
- **Yearly cancellation:** customers are told to call (239) 451-3261. A Stripe Customer Portal can be added later.
- **Price changes:** edit `unitPriceCents` / `shippingCents` / `shippingAdditionalCents` in the JSON config. Existing yearly subscribers keep the Stripe price they started with unless those subscriptions are updated.
- **Shipping:** $20 for the first jug, +$5 for each additional jug, on one-time orders and on each yearly renewal for the subscribed quantity.
