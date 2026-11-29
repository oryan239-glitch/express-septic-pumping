/**
 * Shared Stripe Checkout helpers for the BioOne shop (preview / test mode).
 * Prices come from ./bioone-product.json only. No keys are stored here.
 */
import product from "./bioone-product.json" with { type: "json" };

export const PRODUCT = product;
export const BLOCKED = new Set(product.blockedStates);

export function money(cents, currency = product.currency) {
  const n = (Number(cents) || 0) / 100;
  return new Intl.NumberFormat("en-US", { style: "currency", currency: currency.toUpperCase() }).format(n);
}

export function json(body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...extra },
  });
}

export function parseQty(raw) {
  const n = parseInt(String(raw ?? "1"), 10);
  if (!Number.isFinite(n)) return product.minQty;
  return Math.min(product.maxQty, Math.max(product.minQty, n));
}


export function shippingCentsForQty(quantity) {
  const qty = parseQty(quantity);
  const first = Number(product.shippingCents) || 0;
  const extra = Number(product.shippingAdditionalCents) || 0;
  if (qty <= 0) return 0;
  return first + Math.max(0, qty - 1) * extra;
}

export function normalizeState(raw) {
  return String(raw || "").trim().toUpperCase();
}

export function isBlockedState(state) {
  return BLOCKED.has(normalizeState(state));
}

/** Stripe Checkout cannot restrict US states via allowed_countries. We pre-check the state
 *  the customer picks on the buy box, then re-check shipping_details in the webhook. */
export function blockedMessage(state) {
  const st = normalizeState(state);
  const name = product.blockedStateNames[st] || st;
  return `We cannot sell or ship BioOne to ${name}. That state's rules do not allow it.`;
}

export async function stripeForm(env, method, path, params) {
  const key = env.STRIPE_SECRET_KEY;
  if (!key) {
    const err = new Error("STRIPE_SECRET_KEY is not set");
    err.code = "missing_key";
    throw err;
  }
  const body = new URLSearchParams();
  const add = (k, v) => {
    if (v === undefined || v === null) return;
    if (typeof v === "object" && !Array.isArray(v)) {
      Object.entries(v).forEach(([ck, cv]) => add(`${k}[${ck}]`, cv));
    } else {
      body.append(k, String(v));
    }
  };
  Object.entries(params || {}).forEach(([k, v]) => add(k, v));
  const res = await fetch(`https://api.stripe.com/v1/${path}`, {
    method,
    headers: {
      authorization: `Bearer ${key}`,
      "content-type": "application/x-www-form-urlencoded",
      "stripe-version": "2024-06-20",
    },
    body,
  });
  const data = await res.json();
  if (!res.ok) {
    const err = new Error(data?.error?.message || `Stripe ${path} failed`);
    err.status = res.status;
    err.payload = data;
    throw err;
  }
  return data;
}

/** Flatten a nested object into Stripe's form encoding: a[b][c]=d */
export function flatten(obj, prefix = "", out = {}) {
  if (obj === undefined || obj === null) return out;
  if (Array.isArray(obj)) {
    obj.forEach((v, i) => flatten(v, prefix ? `${prefix}[${i}]` : String(i), out));
    return out;
  }
  if (typeof obj === "object") {
    Object.entries(obj).forEach(([k, v]) => flatten(v, prefix ? `${prefix}[${k}]` : k, out));
    return out;
  }
  out[prefix] = obj;
  return out;
}

export async function stripeRequest(env, method, path, obj) {
  return stripeForm(env, method, path, flatten(obj));
}

export function originFrom(request) {
  const url = new URL(request.url);
  return `${url.protocol}//${url.host}`;
}

export function sessionParams({ mode, quantity, state, origin, source, notSuffolk }) {
  const qty = parseQty(quantity);
  const unit = product.unitPriceCents;
  const ship = shippingCentsForQty(qty);
  const name = `${product.name}, ${product.size}`;
  const image = `${origin}/assets/img/shop/bioone-64oz.png`;
  const success = `${origin}/shop/order/success/?session_id={CHECKOUT_SESSION_ID}`;
  const cancel = `${origin}/shop/order/cancel/`;
  const meta = {
    sku: product.sku,
    mode,
    quantity: String(qty),
    shipping_cents: String(ship),
    ship_state: normalizeState(state),
    source: String(source || "").slice(0, 200),
    not_suffolk: notSuffolk ? "yes" : "no",
  };

  const productItem = {
    quantity: qty,
    price_data: {
      currency: product.currency,
      unit_amount: unit,
      product_data: { name, images: [image], metadata: { sku: product.sku } },
    },
  };
  const shippingItem = {
    quantity: 1,
    price_data: {
      currency: product.currency,
      unit_amount: ship,
      product_data: {
        name: "Shipping & handling",
        description: "$20 shipping & handling, +$5 each additional jug",
        metadata: { first_cents: String(product.shippingCents), additional_cents: String(product.shippingAdditionalCents || 0), qty: String(qty) },
      },
    },
  };
  if (mode === "subscription") {
    productItem.price_data.recurring = { interval: "year" };
    shippingItem.price_data.recurring = { interval: "year" };
  }

  const params = {
    mode: mode === "subscription" ? "subscription" : "payment",
    success_url: success,
    cancel_url: cancel,
    billing_address_collection: "required",
    phone_number_collection: { enabled: "true" },
    shipping_address_collection: { allowed_countries: ["US"] },
    allow_promotion_codes: "false",
    metadata: meta,
    line_items: [productItem, shippingItem],
    custom_text: {
      shipping_address: {
        message: `${product.suffolkNotice} We also cannot ship to Connecticut, Delaware, or Wisconsin.`,
      },
    },
  };
  if (mode === "subscription") {
    params.subscription_data = { metadata: meta };
    params.payment_method_collection = "always";
  } else {
    params.payment_intent_data = { metadata: meta };
    params.customer_creation = "always";
  }
  return params;
}
