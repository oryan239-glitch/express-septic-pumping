/**
 * POST /api/shop/checkout
 * Body: { quantity, state, notSuffolk, source }
 * Returns the Stripe payment link for the chosen quantity (1-4).
 * Does not require a Stripe secret key.
 * Yearly subscriptions are not offered.
 */
import {
  PRODUCT, json, parseQty, normalizeState, isBlockedState, blockedMessage,
} from "../../_lib/shop-checkout.js";

function paymentLinkFor(quantity) {
  const links = PRODUCT.paymentLinks || {};
  return links[String(quantity)] || links[quantity] || null;
}

export async function onRequest(context) {
  const { request } = context;
  if (request.method === "OPTIONS") {
    return new Response(null, { status: 204, headers: { "cache-control": "no-store", allow: "POST, OPTIONS" } });
  }
  if (request.method !== "POST") return json({ error: "Method not allowed" }, 405);

  let body = {};
  try {
    body = await request.json();
  } catch {
    return json({ error: "invalid_json", message: "Send a JSON body." }, 400);
  }

  if (body.mode === "subscription") {
    return json({
      error: "subscription_not_offered",
      message: "Yearly subscriptions are not available. Use Buy now for a one-time order.",
    }, 400);
  }
  const quantity = parseQty(body.quantity);
  const state = normalizeState(body.state);
  const notSuffolk = Boolean(body.notSuffolk);

  if (!state || !PRODUCT.states.some(([abbr]) => abbr === state)) {
    return json({ error: "state_required", message: "Choose the US state we should ship to." }, 400);
  }
  if (isBlockedState(state)) {
    return json({ error: "state_blocked", message: blockedMessage(state), state }, 400);
  }
  if (state === "NY" && !notSuffolk) {
    return json({
      error: "suffolk_confirm",
      message: `${PRODUCT.suffolkNotice} Please confirm the order is not going to Suffolk County.`,
    }, 400);
  }

  const url = paymentLinkFor(quantity);
  if (!url) {
    return json({
      error: "checkout_not_configured",
      message: "Checkout is not available for that quantity. Call or text (239) 451-3261 to order, or choose 1 to 4 jugs.",
    }, 503);
  }
  return json({ url, quantity });
}
