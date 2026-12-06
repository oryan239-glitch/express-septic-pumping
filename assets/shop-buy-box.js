/* BioOne buy box: quantity, state check, go to the matching Stripe payment link.
   Shipping is $20 for the first jug + $5 for each additional jug. */
(function () {
  const boxes = document.querySelectorAll("[data-shop-buy]");
  if (!boxes.length) return;

  const SHIP_RULE = "$20 shipping & handling, +$5 each additional jug";
  const SHIP_RULE_HTML = "$20 shipping &amp; handling, +$5 each additional jug";

  boxes.forEach(setup);

  function shipCentsForQty(first, extra, qty) {
    if (qty <= 0) return 0;
    return first + Math.max(0, qty - 1) * extra;
  }

  function paymentLinksFrom(form) {
    try {
      const raw = form.getAttribute("data-payment-links") || form.dataset.paymentLinks || "{}";
      const parsed = JSON.parse(raw);
      const out = {};
      Object.keys(parsed || {}).forEach((k) => { out[String(k)] = parsed[k]; });
      return out;
    } catch {
      return {};
    }
  }

  function setup(form) {
    ensureOneTimeUI(form);
    const qty = form.querySelector('[name="quantity"]');
    const state = form.querySelector('[name="state"]');
    const suffolk = form.querySelector("[data-suffolk]");
    const check = form.querySelector('[name="notSuffolk"]');
    const err = form.querySelector("[data-buy-error]");
    const total = form.querySelector("[data-total]");
    const unit = Number(form.dataset.unitCents || 0);
    const first = Number(form.dataset.shipCents || 0);
    const extra = Number(form.dataset.shipAdditionalCents != null ? form.dataset.shipAdditionalCents : 500);
    const links = paymentLinksFrom(form);

    ensureShipUI(form);

    const update = () => {
      const q = clamp(qty);
      const ship = shipCentsForQty(first, extra, q);
      const live = form.querySelector("[data-ship-total]");
      const product = form.querySelector("[data-product-total]");
      if (product) product.textContent = money(q * unit);
      if (live) live.textContent = money(ship);
      if (total) total.textContent = money(q * unit + ship);
      if (suffolk) suffolk.classList.toggle("show", (state.value || "") === "NY");
    };
    form.querySelectorAll("[data-qty-step]").forEach((btn) => {
      btn.addEventListener("click", () => {
        qty.value = clamp(qty, Number(qty.value || 1) + Number(btn.dataset.qtyStep));
        update();
      });
    });
    qty.addEventListener("change", update);
    qty.addEventListener("input", update);
    if (state) state.addEventListener("change", update);
    update();

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      hideErr();
      const blocked = (form.dataset.blockedStates || "").split(",").filter(Boolean);
      const st = ((state && state.value) || "").toUpperCase();
      if (!st) return showErr("Choose the US state we should ship to.");
      if (blocked.includes(st)) {
        const name = (state.options[state.selectedIndex] && state.options[state.selectedIndex].text) || st;
        return showErr("We cannot sell or ship BioOne to " + name + ". That state's rules do not allow it.");
      }
      if (st === "NY" && !(check && check.checked)) {
        return showErr("Please confirm this order is not going to Suffolk County, New York.");
      }
      const q = clamp(qty);
      const url = links[String(q)];
      if (!url) {
        return showErr("Checkout is not available for that quantity. Call (239) 451-3261 to order, or choose 1 to 4 jugs.");
      }
      const buttons = form.querySelectorAll(".actions button");
      buttons.forEach((b) => { b.disabled = true; });
      window.location.href = url;
    });

    function showErr(msg) { if (!err) return; err.textContent = msg; err.classList.add("show"); }
    function hideErr() { if (!err) return; err.textContent = ""; err.classList.remove("show"); }
  }

  function ensureOneTimeUI(form) {
    form.querySelectorAll('button[value="subscription"]').forEach((b) => b.remove());
    form.querySelectorAll(".sub-note").forEach((el) => el.remove());
  }

  function ensureShipUI(form) {
    if (!form.dataset.shipAdditionalCents) form.dataset.shipAdditionalCents = "500";
    let rule = form.querySelector(".ship-rule");
    let shipP = form.querySelector(".ship");
    if (!rule) {
      rule = document.createElement("p");
      rule.className = "ship-rule";
      if (shipP && shipP.parentNode) shipP.parentNode.insertBefore(rule, shipP);
      else {
        const priceRow = form.querySelector(".price-row");
        if (priceRow && priceRow.parentNode) priceRow.parentNode.insertBefore(rule, priceRow.nextSibling);
        else form.insertBefore(rule, form.firstChild);
      }
    }
    rule.innerHTML = SHIP_RULE_HTML;
    if (!form.querySelector("[data-product-total]")) {
      const productP = document.createElement("p");
      productP.className = "price-break";
      productP.innerHTML = "Price: <span data-product-total></span>";
      if (shipP && shipP.parentNode) shipP.parentNode.insertBefore(productP, shipP);
      else rule.parentNode.insertBefore(productP, rule.nextSibling);
    }
    if (!shipP) {
      shipP = document.createElement("p");
      shipP.className = "ship";
      const productP = form.querySelector(".price-break") || rule;
      productP.parentNode.insertBefore(shipP, productP.nextSibling);
    }
    if (!form.querySelector("[data-ship-total]")) {
      shipP.innerHTML = "Shipping &amp; handling: <span data-ship-total></span>";
    }
  }

  function clamp(input, next) {
    const min = Number(input.min || 1);
    const max = Number(input.max || 4);
    const n = parseInt(String(next !== undefined ? next : input.value), 10);
    const v = Number.isFinite(n) ? Math.min(max, Math.max(min, n)) : min;
    input.value = String(v);
    return v;
  }

  function money(cents) {
    return new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format((Number(cents) || 0) / 100);
  }
})();
