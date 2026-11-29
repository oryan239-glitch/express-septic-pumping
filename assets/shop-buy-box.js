/* BioOne buy box: quantity, state check, start Stripe Checkout. */
(function () {
  const boxes = document.querySelectorAll("[data-shop-buy]");
  if (!boxes.length) return;

  boxes.forEach(setup);

  function setup(form) {
    const qty = form.querySelector('[name="quantity"]');
    const state = form.querySelector('[name="state"]');
    const suffolk = form.querySelector("[data-suffolk]");
    const check = form.querySelector('[name="notSuffolk"]');
    const err = form.querySelector("[data-buy-error]");
    const total = form.querySelector("[data-total]");
    const unit = Number(form.dataset.unitCents || 0);
    const ship = Number(form.dataset.shipCents || 0);

    const update = () => {
      const q = clamp(qty);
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
    state.addEventListener("change", update);
    update();

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      hideErr();
      const mode = (e.submitter && e.submitter.value) || form.getAttribute("data-mode") || "payment";
      const blocked = (form.dataset.blockedStates || "").split(",").filter(Boolean);
      const st = (state.value || "").toUpperCase();
      if (!st) return showErr("Choose the US state we should ship to.");
      if (blocked.includes(st)) {
        const name = (state.options[state.selectedIndex] && state.options[state.selectedIndex].text) || st;
        return showErr("We cannot sell or ship BioOne to " + name + ". That state's rules do not allow it.");
      }
      if (st === "NY" && !(check && check.checked)) {
        return showErr("Please confirm this order is not going to Suffolk County, New York.");
      }
      const buttons = form.querySelectorAll(".actions button");
      buttons.forEach((b) => { b.disabled = true; });
      try {
        const res = await fetch("/api/shop/checkout", {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({
            mode,
            quantity: clamp(qty),
            state: st,
            notSuffolk: !!(check && check.checked),
            source: location.pathname,
          }),
        });
        const data = await res.json().catch(() => ({}));
        if (data.url) { location.href = data.url; return; }
        showErr(data.message || "Checkout is not available yet. Call (239) 451-3261 to order.");
      } catch {
        showErr("We could not start checkout. Check your connection, or call (239) 451-3261.");
      } finally {
        buttons.forEach((b) => { b.disabled = false; });
      }
    });

    function showErr(msg) { if (!err) return; err.textContent = msg; err.classList.add("show"); }
    function hideErr() { if (!err) return; err.textContent = ""; err.classList.remove("show"); }
  }

  function clamp(input, next) {
    const min = Number(input.min || 1);
    const max = Number(input.max || 12);
    const n = parseInt(String(next !== undefined ? next : input.value), 10);
    const v = Number.isFinite(n) ? Math.min(max, Math.max(min, n)) : min;
    input.value = String(v);
    return v;
  }

  function money(cents) {
    return new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format((Number(cents) || 0) / 100);
  }
})();
