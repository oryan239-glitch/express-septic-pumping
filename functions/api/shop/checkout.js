/**
 * POST /api/shop/checkout
 * Body: { quantity, state, notSuffolk, source }
 * Creates a one-time Stripe Checkout Session. Requires STRIPE_SECRET_KEY (test mode on preview).
 * Yearly subscriptions are not offered.
 */
import {
  PRODUCT, json, parseQty, normalizeState, isBlockedState, blockedMessage,
  stripeRequest, originFrom, sessionParams,
} from "../../_lib/shop-checkout.js";

export async function onRequest(context) {
  const { request, env } = context;
  if (request.method === "OPTIONS") {
    return new Response(null, { status: 204, headers: { "cache-control": "no-store", allow: "POST, OPTIONS" } });
  }
  if (request.method !== "POST") return json({ error: "Method not allowed" }, 405);

  if (!env.STRIPE_SECRET_KEY) {
    return json({
      error: "checkout_not_configured",
      message: "Online checkout is not connected yet. Call or text (239) 451-3261 to order.",
    }, 503);
  }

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
  const mode = "payment";
  const quantity = parseQty(body.quantity);
  const state = normalizeState(body.state);
  const notSuffolk = Boolean(body.notSuffolk);
  const source = String(body.source || new URL(request.url).pathname);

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

  const origin = originFrom(request);
  const params = sessionParams({ mode, quantity, state, origin, source, notSuffolk });

  try {
    const session = await stripeRequest(env, "POST", "checkout/sessions", params);
    if (!session.url) return json({ error: "no_session_url", message: "Stripe did not return a checkout URL." }, 502);
    return json({ url: session.url, id: session.id, livemode: session.livemode });
  } catch (err) {
    if (err.code === "missing_key") {
      return json({ error: "checkout_not_configured", message: "Online checkout is not connected yet. Call or text (239) 451-3261 to order." }, 503);
    }
    const msg = err.message || "Could not start checkout.";
    return json({ error: "stripe_error", message: msg }, err.status && err.status < 500 ? err.status : 502);
  }
}
