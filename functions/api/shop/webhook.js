/**
 * POST /api/shop/webhook
 * Stripe webhook: checkout.session.completed (one-time orders).
 * Emails oryan239@gmail.com with shipping and payment details.
 * invoice.paid is ignored: yearly subscriptions are not offered.
 */
import { json, stripeRequest, isBlockedState, blockedMessage } from "../../_lib/shop-checkout.js";
import { buildOrderNotice, sendOrderEmail, fromSession, fromInvoice } from "../../_lib/shop-notify.js";

export async function onRequest(context) {
  const { request, env } = context;
  if (request.method !== "POST") return json({ error: "Method not allowed" }, 405);

  const raw = await request.text();
  const sig = request.headers.get("stripe-signature") || "";
  const secret = env.STRIPE_WEBHOOK_SECRET;
  if (!secret) return json({ error: "webhook_not_configured" }, 503);
  if (!env.STRIPE_SECRET_KEY) return json({ error: "checkout_not_configured" }, 503);

  let event;
  try {
    event = await verifyStripeSignature(raw, sig, secret);
  } catch (err) {
    return json({ error: "invalid_signature", message: err.message }, 400);
  }

  try {
    if (event.type === "checkout.session.completed") {
      const result = await handleSessionCompleted(env, event.data.object);
      return json({ ok: true, ...result });
    }
    if (event.type === "invoice.paid") {
      const result = await handleInvoicePaid(env, event.data.object);
      return json({ ok: true, ...result });
    }
    return json({ ok: true, ignored: event.type });
  } catch (err) {
    return json({ error: "handler_failed", message: err.message }, 500);
  }
}

async function handleSessionCompleted(env, sessionIn) {
  const session = await stripeRequest(env, "GET", `checkout/sessions/${sessionIn.id}`, {
    "expand[0]": "customer",
    "expand[1]": "payment_intent",
    "expand[2]": "subscription",
  }).catch(() => sessionIn);

  const info = fromSession(session);
  if (typeof session.payment_intent === "object") info.paymentId = session.payment_intent.id || info.paymentId;
  if (isBlockedState(info.shipState)) {
    info.blocked = true;
    await tryRefundBlocked(env, session, info);
  }
  const notice = buildOrderNotice(info);
  const email = await sendOrderEmail(env, notice);
  return { kind: info.kind, email, blocked: info.blocked, session: session.id };
}

async function handleInvoicePaid(env, invoiceIn) {
  // First subscription invoice is already emailed from checkout.session.completed.
  const reason = invoiceIn.billing_reason || invoiceIn.parent?.subscription_details?.billing_reason;
  if (reason !== "subscription_cycle") {
    return { skipped: reason || "not_renewal" };
  }

  let customer = null;
  const custId = typeof invoiceIn.customer === "string" ? invoiceIn.customer : invoiceIn.customer?.id;
  if (custId) {
    customer = await stripeRequest(env, "GET", `customers/${custId}`, {}).catch(() => null);
  }
  const info = fromInvoice(invoiceIn, customer);
  if (isBlockedState(info.shipState)) info.blocked = true;
  const notice = buildOrderNotice(info);
  const email = await sendOrderEmail(env, notice);
  return { kind: info.kind, email, blocked: info.blocked, invoice: invoiceIn.id };
}

async function tryRefundBlocked(env, session, info) {
  try {
    const pi = typeof session.payment_intent === "string" ? session.payment_intent : session.payment_intent?.id;
    if (pi) await stripeRequest(env, "POST", "refunds", { payment_intent: pi, reason: "requested_by_customer", metadata: { reason: "blocked_state", state: info.shipState } });
    const sub = typeof session.subscription === "string" ? session.subscription : session.subscription?.id;
    if (sub) await stripeRequest(env, "DELETE", `subscriptions/${sub}`, {});
  } catch {
    // Email still goes out with the DO NOT SHIP flag so the owner can refund by hand.
  }
}

/** Verify Stripe-Signature: t=timestamp, v1=HMAC-SHA256 hex of `${t}.${rawBody}`. */
async function verifyStripeSignature(raw, header, secret) {
  const parts = Object.fromEntries(
    header.split(",").map((p) => {
      const i = p.indexOf("=");
      return [p.slice(0, i).trim(), p.slice(i + 1).trim()];
    })
  );
  const timestamp = parts.t;
  const sig = parts.v1;
  if (!timestamp || !sig) throw new Error("Missing Stripe-Signature fields");
  const age = Math.abs(Date.now() / 1000 - Number(timestamp));
  if (!Number.isFinite(Number(timestamp)) || age > 300) throw new Error("Signature timestamp is stale");
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = await crypto.subtle.sign("HMAC", key, enc.encode(`${timestamp}.${raw}`));
  const hex = [...new Uint8Array(mac)].map((b) => b.toString(16).padStart(2, "0")).join("");
  if (!timingSafeEqual(hex, sig)) throw new Error("Signature mismatch");
  return JSON.parse(raw);
}

function timingSafeEqual(a, b) {
  const aa = String(a);
  const bb = String(b);
  const len = Math.max(aa.length, bb.length);
  let out = aa.length === bb.length ? 0 : 1;
  for (let i = 0; i < len; i++) out |= (aa.charCodeAt(i % aa.length) || 0) ^ (bb.charCodeAt(i % bb.length) || 0);
  return out === 0;
}
