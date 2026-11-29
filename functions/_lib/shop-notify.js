/**
 * Email ORyan when a BioOne order is paid (one-time or yearly renewal).
 * Uses Resend when RESEND_API_KEY and ORDER_NOTIFY_FROM are set.
 */
import { PRODUCT, money } from "./shop-checkout.js";

const DEFAULT_TO = PRODUCT.notifyEmail;

export function notifyAddress(env) {
  return (env.ORDER_NOTIFY_TO || DEFAULT_TO).trim();
}

function fmtAddress(addr, name) {
  if (!addr && !name) return "(not provided)";
  const lines = [
    name || [addr?.name, [addr?.first_name, addr?.last_name].filter(Boolean).join(" ")].find(Boolean),
    addr?.line1 || addr?.address?.line1,
    addr?.line2 || addr?.address?.line2,
    [[addr?.city || addr?.address?.city, addr?.state || addr?.address?.state, addr?.postal_code || addr?.address?.postal_code].filter(Boolean).join(" "), addr?.country || addr?.address?.country].filter(Boolean).join(" "),
  ].filter(Boolean);
  return lines.join("\n") || "(not provided)";
}

export function buildOrderNotice(info) {
  const kind = info.kind; // 'one-time' | 'yearly' | 'yearly renewal'
  const paid = money(info.amountCents, info.currency);
  const lines = [
    kind === "yearly renewal" ? "A yearly BioOne order renewed." : "A BioOne order was paid.",
    "",
    `Type: ${kind}`,
    `Quantity: ${info.quantity}`,
    `Amount paid: ${paid}`,
    `Customer name: ${info.name || "(not provided)"}`,
    `Email: ${info.email || "(not provided)"}`,
    `Phone: ${info.phone || "(not provided)"}`,
    "Shipping address:",
    info.addressText || "(not provided)",
    "",
    `Stripe checkout session: ${info.sessionId || "(none)"}`,
    `Stripe payment: ${info.paymentId || "(none)"}`,
    info.invoiceId ? `Stripe invoice: ${info.invoiceId}` : null,
    info.subscriptionId ? `Stripe subscription: ${info.subscriptionId}` : null,
    info.blocked ? `ATTENTION: shipping state ${info.shipState} is blocked. Do not ship. Refund this payment.` : null,
  ].filter((x) => x !== null);
  const text = lines.join("\n");
  const subject = info.blocked
    ? `DO NOT SHIP — blocked state ${info.shipState} — BioOne order ${paid}`
    : `${kind === "yearly renewal" ? "Yearly renewal" : "New BioOne order"} — ${info.quantity} jug(s), ${paid}`;
  const html = `<pre style="font:14px/1.45 ui-monospace,monospace;white-space:pre-wrap">${escapeHtml(text)}</pre>`;
  return { subject, text, html };
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

export async function sendOrderEmail(env, notice) {
  const key = env.RESEND_API_KEY;
  const from = (env.ORDER_NOTIFY_FROM || "").trim();
  const to = notifyAddress(env);
  if (!key || !from) {
    return { sent: false, reason: !key ? "missing_resend_key" : "missing_from_address" };
  }
  const res = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { authorization: `Bearer ${key}`, "content-type": "application/json" },
    body: JSON.stringify({ from, to: [to], subject: notice.subject, text: notice.text, html: notice.html }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    return { sent: false, reason: data?.message || `resend_${res.status}` };
  }
  return { sent: true, id: data.id };
}

export function fromSession(session) {
  const ship = session.shipping_details || session.collected_information?.shipping_details || {};
  const addr = ship.address || {};
  const name = ship.name || session.customer_details?.name || "";
  const meta = session.metadata || {};
  return {
    kind: (meta.mode === "subscription" || session.mode === "subscription") ? "yearly" : "one-time",
    quantity: meta.quantity || "1",
    amountCents: session.amount_total,
    currency: session.currency || PRODUCT.currency,
    name,
    email: session.customer_details?.email || session.customer_email || "",
    phone: session.customer_details?.phone || session.customer_details?.customer_phone || "",
    addressText: fmtAddress(addr, name),
    shipState: (addr.state || meta.ship_state || "").toUpperCase(),
    sessionId: session.id,
    paymentId: session.payment_intent || session.invoice || "",
    invoiceId: typeof session.invoice === "string" ? session.invoice : "",
    subscriptionId: typeof session.subscription === "string" ? session.subscription : "",
    blocked: false,
  };
}

export function fromInvoice(invoice, customer) {
  const ship = invoice.customer_shipping || customer?.shipping || {};
  const addr = ship.address || {};
  const name = ship.name || customer?.name || invoice.customer_name || "";
  const meta = invoice.subscription_details?.metadata || invoice.metadata || customer?.metadata || {};
  const lines = invoice.lines?.data || [];
  const qtyLine = lines.find((l) => /bioone/i.test(l.description || l.price?.product?.name || "")) || lines[0];
  return {
    kind: "yearly renewal",
    quantity: meta.quantity || String(qtyLine?.quantity || "1"),
    amountCents: invoice.amount_paid,
    currency: invoice.currency || PRODUCT.currency,
    name,
    email: invoice.customer_email || customer?.email || "",
    phone: customer?.phone || invoice.customer_phone || "",
    addressText: fmtAddress(addr, name),
    shipState: (addr.state || meta.ship_state || "").toUpperCase(),
    sessionId: invoice.subscription_details?.metadata?.checkout_session || "",
    paymentId: invoice.payment_intent || invoice.charge || "",
    invoiceId: invoice.id,
    subscriptionId: typeof invoice.subscription === "string" ? invoice.subscription : invoice.parent?.subscription_details?.subscription || "",
    blocked: false,
  };
}
