"""Preview-only BioOne shop pages. Called from build.py on the shop branch.

Content is limited to official BioOne materials (FAQ, 64 oz label, application
guide, manufacturer site) and cited Florida agency sources. No prices, buy
buttons, reviews, ratings, or invented results. Do not mention a plumbing license.
"""

PRODUCT_PATH = "/shop/bioone-drain-septic-maintainer/"
SHOP_PATH = "/shop/"
FL_PATH = "/shop/bioone/florida/"

PRODUCT_NAME = "BioOne Drain and Septic System Maintainer"
PRODUCT_DESC = (
  "BioOne is a live-bacteria drain and septic system maintainer in a 64 oz jug. "
  "It contains no added enzymes, emulsifiers, or caustics, and it carries the EPA Safer Choice label. "
  "It is a maintainer, not a drain opener, and it does not replace pumping."
)

def _notify(PHONE, TEL):
  return (
    f'<div class="shop-cta" id="notify">'
    f'<p class="eyebrow">Get notified</p>'
    f'<h2>Pricing and online ordering are not available yet</h2>'
    f'<p>We are still setting up wholesale supply of the 64 oz jug. There is no price on this page and no way to buy it here yet. '
    f'Call <a href="tel:{TEL}">{PHONE}</a> if you want to be notified when it is in stock, or if you have a question about using it after a pump-out.</p>'
    f'<p class="cta"><a class="btn primary" href="tel:{TEL}">Get notified / call {PHONE}</a></p>'
    f'</div>'
  )

def _placeholder():
  return (
    '<figure class="hphoto shop-ph">'
    '<img src="/assets/img/shop/bioone-64oz-placeholder.svg" width="1200" height="1500" '
    'alt="Placeholder for a BioOne 64 ounce jug. Official product photography has not been licensed yet.">'
    '<figcaption>Product photo needed. This is a labeled placeholder, not a photograph of the bottle. '
    'An official image will be added once a licensable photo is available.</figcaption>'
    '</figure>'
  )

def _sources_product():
  return (
    '<h2 id="sources">Sources</h2>'
    '<p>The product description on this page is limited to what BioOne publishes. We have not added performance claims, reviews, or results of our own.</p>'
    '<ul class="srcs">'
    '<li><a href="https://bioonesolutions.com/faq" rel="noopener">BioOne, Frequently Asked Questions</a></li>'
    '<li><a href="https://bioonesolutions.com/BioOne%20Label_64oz_Jug_no%20bleed.pdf" rel="noopener">BioOne, 64 oz label (PDF)</a></li>'
    '<li><a href="https://bioonesolutions.com/BioOne_Application%20Sheet.pdf" rel="noopener">BioOne, Product Application Guide (PDF)</a></li>'
    '<li><a href="https://bioonesolutions.com/" rel="noopener">BioOne, manufacturer site, including the EPA Safer Choice notice</a></li>'
    '</ul>'
    '<p class="tm">BioOne is a trademark owned by or licensed to Phibro Animal Health Corporation or its affiliates. '
    'The 64 oz label lists the manufacturer as PhibroChem, Teaneck, NJ.</p>'
  )

def product_body(PHONE, TEL):
  return f'''
<p class="lede">BioOne is a ready-to-use liquid treatment for drains, septic tanks, grease traps, and drain fields. It uses live, vegetative bacteria to break down fats, oils, grease, and other organic waste. It is a maintainer. It is not a drain opener, and it does not replace pumping.</p>
<div class="limits">
  <h2>Two limits to read first</h2>
  <ul>
    <li><strong>It is a drain line maintainer, not a drain line opener.</strong> BioOne's own FAQ says it will not open a clogged drain immediately.</li>
    <li><strong>It does not replace pumping.</strong> Solids still collect in a septic tank and have to be pumped out. The label doses BioOne after a pump-out and for monthly upkeep, not as a substitute for emptying the tank.</li>
  </ul>
</div>
<h2>What it is</h2>
<p>Unlike many drain products that rely on spores or added enzymes, BioOne is a 100% live, vegetative, bacteria-based product. The manufacturer says it contains no added enzymes, no emulsifiers, no surfactants, and no caustic chemicals. The bacteria consume, degrade, and digest fats, oils, and grease (FOGs) and other organic wastes, turning them into carbon dioxide and water, rather than liquefying grease so it can move downstream and solidify again.</p>
<p>The 64 fl oz (½ gal / 1.9 L) jug is a ready-to-use liquid. The bottle has a tip-and-pour measuring cup, so there is no mixing. BioOne also sells a 2.5 gallon bottle and a commercial auto-dispensing system; this shop page is for the 64 oz jug.</p>
<p>In a standard 2 oz application, BioOne says it deploys 6 billion live bacteria, which form a biofilm on the inside of the drain line. That figure comes from the manufacturer. We are not adding test results of our own.</p>

<h2 id="how-it-works">How it works, step by step</h2>
<p>This is the path BioOne describes, in plain language, from the drain line to the tank and then the drain field. The numbers and the chemistry come from BioOne's own FAQ. The tank and drain-field steps are written as “helps” and “designed to,” not as guarantees.</p>
<ol class="how-steps">
<li>
<figure>
<img src="/assets/img/shop/how-1-pour.svg" width="800" height="500" alt="Diagram 1: Pour 2 to 4 ounces of BioOne into a sink drain or toilet. This is an illustrated diagram, not a photograph.">
<figcaption>Diagram 1 of 4. Illustrated, not a photo.</figcaption>
</figure>
<div>
<h3>1. Pour 2 to 4 ounces into a drain or toilet</h3>
<p>For monthly upkeep, the label says 2 oz per household drain, or 4 oz into the septic tank. After a pump-out, the labeled dose is half a gallon (32 oz) flushed down a toilet or poured into the tank. Apply it when little water is running, so the bacteria have time to stay in the line.</p>
</div>
</li>
<li>
<figure>
<img src="/assets/img/shop/how-2-biofilm.svg" width="800" height="500" alt="Diagram 2: A cutaway drain pipe with a biofilm coating the walls. Fats, oils and grease are shown turning into carbon dioxide and water. This is an illustrated diagram, not a photograph.">
<figcaption>Diagram 2 of 4. Illustrated, not a photo.</figcaption>
</figure>
<div>
<h3>2. Live bacteria coat the pipe walls and digest buildup</h3>
<p>BioOne says a 2 oz application deploys 6 billion live, vegetative bacteria. With air, food, and water, those bacteria begin to grow and can double about every 20 minutes. They form a biofilm that coats the inside of the drain line. The bacteria consume fats, oils, grease, and other organic waste and turn them into carbon dioxide and water, instead of just pushing grease farther down the pipe. They work best in water with a pH between 5 and 9.</p>
</div>
</li>
<li>
<figure>
<img src="/assets/img/shop/how-3-tank.svg" width="800" height="500" alt="Diagram 3: A cutaway septic tank with scum, liquid, and sludge layers. A label says the bacteria help break down organic waste and scum. This is an illustrated diagram, not a photograph.">
<figcaption>Diagram 3 of 4. Illustrated, not a photo.</figcaption>
</figure>
<div>
<h3>3. In the septic tank, they help break down organic waste and scum</h3>
<p>BioOne lists septic tanks among the places it can be used, and the label includes a dose for the tank after pumping and a monthly maintenance dose. In the tank, the same live bacteria are designed to help break down organic waste and the greasy scum layer. That is a help, not a cleanup of the solids that settle as sludge. Those solids still have to be pumped out.</p>
</div>
</li>
<li>
<figure>
<img src="/assets/img/shop/how-4-field.svg" width="800" height="500" alt="Diagram 4: A septic tank connected to a drain field. A label says the water is designed to carry less grease and film, which can help the field soak it in. This is an illustrated diagram, not a photograph.">
<figcaption>Diagram 4 of 4. Illustrated, not a photo.</figcaption>
</figure>
<div>
<h3>4. Water heading to the drain field carries less grease and film</h3>
<p>BioOne also lists drain fields as a place the product can be used. If fats, oils, grease, and organic film are digested in the pipes and tank, as the manufacturer describes, the water leaving the tank is designed to carry less of that greasy film toward the drain field, which can help the field soak it in. That is the intended path, not a guaranteed result. It will not repair a drain field that has already failed.</p>
</div>
</li>
</ol>
<div class="limits" id="what-it-does-not-do">
<h3>What it does not do</h3>
<ul>
<li>It is a maintainer, not a drain opener. BioOne says it will not open a clogged drain immediately.</li>
<li>It does not replace pumping. Solids still collect in the tank and have to be pumped out.</li>
<li>It does not break down hair, though it can digest the grease that binds hair in a line.</li>
</ul>
</div>
<h2>How to use the 64 oz jug</h2>
<p>These amounts are taken from the 64 oz label and the product application guide. For the best chance the bacteria stay in the line, apply BioOne when water use is low — for a home, that often means before bed or before you leave the house.</p>
<div class="tw"><table class="dose">
  <caption>Labeled doses for BioOne</caption>
  <thead><tr><th scope="col">Use</th><th scope="col">Residential</th><th scope="col">Commercial</th></tr></thead>
  <tbody>
    <tr><th scope="row">Preventative drain maintenance</th><td>2 oz per month, per drain</td><td>4 oz per week, per drain</td></tr>
    <tr><th scope="row">Slow drains</th><td>2 oz per day for 5 days</td><td>4 oz per day for 5 days</td></tr>
    <tr><th scope="row">Septic system, immediately after pumping</th><td>Flush ½ gal (32 oz) down a toilet, or pour it directly into the tank</td><td>—</td></tr>
    <tr><th scope="row">Septic system maintenance</th><td>4 oz per month</td><td>—</td></tr>
    <tr><th scope="row">Grease traps</th><td>—</td><td>1 gal per month</td></tr>
  </tbody>
</table></div>
<p>A few amounts follow from those labeled doses, not from any extra claim:</p>
<ul>
  <li>One 64 oz bottle holds 32 two-ounce applications. BioOne says that is enough for eight drains or toilets over four months at the monthly drain dose.</li>
  <li>After a pump-out, half the bottle (32 oz) is the labeled septic dose. The other half, used at 4 oz a month, lasts about eight months of septic maintenance.</li>
  <li>Used only for monthly septic maintenance, a full bottle lasts 16 months at 4 oz a month.</li>
  <li>A grease trap that takes 1 gallon a month would use a 64 oz bottle in about two weeks.</li>
</ul>
<p>BioOne does not break down hair. It does break down the fats, oils, and grease that can bind hair in a drain, which the manufacturer says can let hair pass through.</p>
<h2>EPA Safer Choice</h2>
<p>BioOne carries the EPA Safer Choice label. The manufacturer says it has partnered with the Safer Choice program since 2003 and was named an EPA Safer Choice Partner of the Year in 2015, 2016, and 2017. The label means the formula, as Phibro Animal Health Corporation has represented it to the EPA and as verified by audit, meets the Safer Choice and Design for the Environment Standard.</p>
<p>EPA certification does not constitute endorsement of this product. EPA has not independently verified the ingredients by chemical analysis, and it has not evaluated Phibro's non-ingredient claims. EPA's evaluation is limited to the product's human health and environmental characteristics under that standard.</p>
<h2>Handling and storage</h2>
<ul>
  <li>Store in a cool, dry place, out of direct sunlight.</li>
  <li>Do not freeze it. Freezing reduces bacteria viability and effectiveness.</li>
  <li>The live bacteria can survive temperatures up to 105°F. BioOne says a biofilm on the pipe wall can remain even when hot water or chemicals pass through the center of the line.</li>
  <li>It works optimally in a water pH range of 5 to 9, so a pH neutralizer is not required before use.</li>
  <li>Not for human consumption. Keep out of reach of children. For eyes, flush with water; for skin, wash with soap and water; if swallowed, the label says to induce vomiting and contact a physician.</li>
</ul>
<p>According to BioOne, the product is a non-regulated, non-classified material under the Globally Harmonized System (GHS), and it has “0” ratings from the National Fire Protection Association (NFPA) and on the Hazardous Materials Identification System (HMIS).</p>

<h2 id="experts">What experts say about septic additives</h2>
<p>You should hear the official caution, not only the product description. The U.S. EPA does not recommend bacterial or chemical septic-tank additives for a typical home system. EPA’s position is that a tank already has the microorganisms it needs from household wastewater, that third-party proof of manufacturer claims is limited, and that some additives can even cause harm. EPA also notes that some biological additives can reduce scum and sludge, but that the long-term effect on the soil in the drain field is unknown.</p>
<p>University extension services in Florida, North Carolina, and elsewhere give the same basic advice: additives are not a substitute for pumping, and a state listing or a Safer Choice label is not a finding that every home needs an additive. We agree with that framing. BioOne is offered here as an optional maintainer, described in the manufacturer’s terms, not as something that takes the place of a pump-out.</p>
<p class="srcs">Sources: <a href="https://www.epa.gov/system/files/documents/2024-09/septictankadditivesfactsheet.pdf" rel="noopener">EPA, Septic Tank Additives Fact Sheet (PDF, 2024)</a>; <a href="https://www.epa.gov/septic/frequent-questions-septic-systems" rel="noopener">EPA, Frequent Questions on Septic Systems</a>; <a href="https://programs.ifas.ufl.edu/septic-systems/your-septic-system/" rel="noopener">UF/IFAS, Your Septic System</a>.</p>

<h2 id="buyers">What buyers say</h2>
<p>These are not Express customers. The ratings below were read from public retailer pages on November 29, 2026 (America/New_York). They are included so you can see how other buyers describe the 64 oz liquid jug, including the complaints.</p>
<ul class="ratings">
<li><a href="https://www.walmart.com/reviews/product/5397410868" rel="noopener">Walmart</a>: 4.5 out of 5 stars from 195 ratings (61 written reviews), including global ratings. 17 of those ratings (9%) are one star.</li>
<li><a href="https://www.aquaprosolutions.com/products/bioone-64-oz-liquid-drain-septic-treatment/" rel="noopener">Aqua Pro Solutions</a> (a reseller): 4.92 out of 5 from 102 customer reviews for the single 64 oz bottle. Reseller review averages can run high.</li>
<li><a href="https://www.ebay.com/itm/256777845917" rel="noopener">eBay</a>: 4.8 out of 5 from 6 product ratings (a small sample; the same six reviews appear on more than one listing).</li>
</ul>
<p>A readable Amazon listing found the same day was for BioOne’s <em>dry</em> powder, not this 64 oz liquid, so those ratings are not included here.</p>
<p><strong>Common praise, in our words:</strong> People who like it usually use it every month, often after a plumber recommended it. They report freer-flowing sinks and showers, less odor, and fewer return visits for snaking. Many prefer it to a caustic cleaner on a septic system, and they like the measuring bottle.</p>
<p><strong>Common complaints, in our words:</strong> It is often called expensive. It works slowly, and some buyers cannot tell whether it is doing anything. It has not cleared every slow drain, and some people used a lot of product. Bottles have leaked in shipping or at the foil seal. A 9% share of Walmart ratings are one star.</p>
<figure class="quotes">
<blockquote>
<p>“This product has solved a problem drain I have dealt with for years.”</p>
<footer>— A verified eBay buyer, May 7, 2020, on an <a href="https://www.ebay.com/itm/256777845917" rel="noopener">eBay listing</a>. Not an Express customer.</footer>
</blockquote>
<blockquote>
<p>“It is pricey and a little messy, but gets the job done.”</p>
<footer>— A verified Walmart buyer, November 20, 2026, on <a href="https://www.walmart.com/reviews/product/5397410868" rel="noopener">Walmart’s review page</a>. Not an Express customer.</footer>
</blockquote>
<blockquote>
<p>“Worked great on the shower but somehow wasn’t enough for the sink.”</p>
<footer>— Natalie D, August 29, 2023, on the <a href="https://www.aquaprosolutions.com/products/bioone-64-oz-liquid-drain-septic-treatment/" rel="noopener">Aqua Pro Solutions product page</a>. Not an Express customer.</footer>
</blockquote>
</figure>
<h2>Who this page is for</h2>
<p>This is a national product section on the Express Septic Tank Pumping website. Express is a pumping company based in Estero, Florida. The shop is being built so homeowners can order the 64 oz jug once wholesale supply is in place. Pumping, inspections, and other field work remain local to our Southwest Florida service area.</p>
<p>BioOne states that the product is sold through wholesale plumbing distributors to plumbers. We have asked the manufacturer about a distributor and about the rules for selling it online. Until that is settled, we are not taking orders.</p>
<p>If you are in Florida, read the <a href="/shop/bioone/florida/">Florida notes on septic additives, pumping, sandy soils, and a high water table</a>. That page is a sample of the state-specific guidance we plan to add if this shop goes forward.</p>
{_notify(PHONE, TEL)}
{_sources_product()}
'''

def florida_body(PHONE, TEL):
  return f'''
<p class="lede">Florida is unusual in that it reviews septic additives before they may be sold or used in an onsite system. BioOne appears on the state's current no-objection list. That listing is not an endorsement, and it does not change the need to pump a tank or to keep a drain field above the wet-season water table.</p>
<div class="limits">
  <p><strong>Florida restriction:</strong> only additive products that the Florida Department of Environmental Protection (DEP) has reviewed and found in compliance with state law may be sold or used with an onsite sewage treatment and disposal system (OSTDS) in Florida. A no-objection letter is not approval, and it is not a finding that the product works.</p>
</div>
<h2>Who regulates septic systems and additives</h2>
<p>DEP's Onsite Sewage Program reviews biological additives, chemical additives, and other products used in OSTDS. Florida law requires that a product sold for use in these systems cannot contain substances in amounts that would interfere with successful operation, or that would cause the system's discharges to violate water quality standards. Rule 62-6.0151 of the Florida Administrative Code is the rule DEP uses to review compliance. DEP's product-composition page cites that requirement as section 381.0065(4)(m) of the Florida Statutes.</p>
<p>If DEP finds a product out of compliance, the manufacturer has a limited window to demonstrate that it meets the law. Otherwise DEP can stop the sale and use of the product in Florida.</p>
<h2>Where BioOne stands on Florida's list</h2>
<p>BioOne®, listed under the manufacturer Osprey Biotechnics of Sarasota, appears on DEP's published no-objection list dated April 27, 2026. The list records a no-objection date of August 23, 2001, for BioOne. Several other Osprey Biotechnics products appear on the same list with the same date.</p>
<p>DEP says it does not assess or investigate the validity of manufacturers' performance claims. A letter of no-objection is not an endorsement or a recommendation to use the product, and it does not certify that the product is effective. DEP can withdraw a listing if the formula changes or if the product is later found not to comply. On this page we describe BioOne as listed, not as “Florida-approved.”</p>
<p>University of Florida IFAS materials also note that a product's presence on the DEP list is not an endorsement, and they point to U.S. EPA guidance that commercial bacterial or chemical additives are not necessary for a typical home septic system, because the tank already receives bacteria from household wastewater. That is the state's educational position. It is separate from DEP's compliance review, and it is why this shop page does not treat the listing as proof that every Florida home needs an additive.</p>
<h2>Pumping guidance in Florida</h2>
<p>UF/IFAS advises that septic tanks should be pumped every three to five years, with the interval depending on tank size, household size, and how the system is used. Pumping has to be done by a professional. BioOne's 64 oz label fits that cycle rather than replacing it: immediately after a pump-out the labeled dose is ½ gallon (32 oz) flushed down a toilet or poured into the tank, then 4 oz a month for maintenance. Nothing on the label, and nothing in Florida's rules, makes an additive a substitute for having the solids pumped out.</p>
<p>For how the product itself is used, including slow-drain and grease-trap doses, see the <a href="/shop/bioone-drain-septic-maintainer/">BioOne product page</a>. The limits there still apply in Florida: it is a maintainer, not a drain opener.</p>
<h2>Sandy soils, a high water table, and storms</h2>
<p>UF/IFAS estimates that Florida has more than two million septic systems. Many of them sit in sandy soils with a shallow wet-season water table. Treatment in a drain field depends on unsaturated soil. Florida permitting requires at least 24 inches (about 60 centimeters) between the bottom of the drain field and the wet-season high water table so wastewater can be filtered before it reaches groundwater.</p>
<p>That separation is a siting and seasonal-water problem, not something an additive changes. When hurricanes, heavy rain, or a rising water table saturate the drain field, the soil cannot treat effluent the way it should. Disease-causing bacteria and viruses are especially hard to remove from a waterlogged drain field. Coastal areas facing higher groundwater from sea-level rise can have even less unsaturated soil under the field.</p>
<p>UF/IFAS guidance before and after a flood is practical and specific to Florida's storm pattern:</p>
<ul>
  <li>Cut household water use when a hurricane or flood is forecast, and stop using toilets and faucets if the drain field is flooded and likely to stay that way for days.</li>
  <li>Do not dump floodwater into sinks or toilets, and do not drive on a saturated drain field, which compacts the soil.</li>
  <li>Do not open or pump the tank while the soil is still saturated. Pumping then can let mud into the tank, and it can allow a tank to float out of the ground.</li>
  <li>Wait until the water has receded, then look for damage and call a professional if needed.</li>
</ul>
<p>A maintainer added to the tank does not make it safe to pump during a flood, and it does not restore a waterlogged drain field.</p>
<h2>Shipping to Florida</h2>
<p>Shipping details coming soon. Express is based in Estero and is still setting up wholesale supply, so we are not quoting delivery times, shipping charges, or a ship-from location for Florida addresses yet.</p>
{_notify(PHONE, TEL)}
<h2 id="sources">Sources</h2>
<ul class="srcs">
  <li><a href="https://floridadep.gov/water/onsite-sewage/content/product-compositionadditives" rel="noopener">Florida DEP, Product Composition / Additives</a></li>
  <li><a href="https://floridadep.gov/sites/default/files/20260427-%20Product%20Composition%20-%20No-Objection%20List.pdf" rel="noopener">Florida DEP, OSTDS products in compliance with s. 381.0065, no-objection list (PDF, dated April 27, 2026)</a></li>
  <li><a href="https://programs.ifas.ufl.edu/septic-systems/your-septic-system/" rel="noopener">UF/IFAS, Your Septic System (pump every three to five years)</a></li>
  <li><a href="https://ask.ifas.ufl.edu/publication/SS693" rel="noopener">UF/IFAS, Septic Systems and Springs Water Quality (24-inch separation to the wet-season high water table)</a></li>
  <li><a href="https://ask.ifas.ufl.edu/publication/AE591" rel="noopener">UF/IFAS, What to Do When Septic Systems Are Impacted by Flooding from Storms or Groundwater Rise</a></li>
  <li><a href="https://ask.ifas.ufl.edu/publication/SS739" rel="noopener">UF/IFAS, How to Check and Maintain Your Septic System Before and Immediately After Hurricanes</a></li>
  <li><a href="https://bioonesolutions.com/faq" rel="noopener">BioOne, Frequently Asked Questions</a></li>
  <li><a href="https://bioonesolutions.com/BioOne%20Label_64oz_Jug_no%20bleed.pdf" rel="noopener">BioOne, 64 oz label (PDF)</a></li>
</ul>
'''

def product_schema(BASE):
  url = BASE + PRODUCT_PATH
  return {
    "@context": "https://schema.org",
    "@type": "Product",
    "name": PRODUCT_NAME,
    "description": PRODUCT_DESC,
    "brand": {"@type": "Brand", "name": "BioOne"},
    "manufacturer": {"@type": "Organization", "name": "Phibro Animal Health Corporation"},
    "size": "64 fl oz (1.9 L)",
    "url": url,
    "mainEntityOfPage": url,
    "isConsumableFor": "Drain, septic, grease trap, and drain field maintenance",
  }

def product_faq():
  return [
    ("Is BioOne a drain opener?",
     "No. BioOne's FAQ says it is a drain line maintainer, not a drain line opener, and that it will not open a drain line immediately."),
    ("Does BioOne replace septic tank pumping?",
     "No. It does not replace pumping. Solids still collect in the tank. The 64 oz label gives a dose to use immediately after pumping (½ gallon) and a monthly maintenance dose (4 oz), not a substitute for emptying the tank."),
    ("What is in BioOne?",
     "BioOne says it is a 100% live, vegetative, bacteria-based product with no added enzymes. The manufacturer also describes it as free of caustic chemicals, emulsifiers, and surfactants. It carries the EPA Safer Choice label. EPA certification is not an endorsement of the product."),
    ("How much of a 64 oz bottle do I use after a pump-out?",
     "The label says to flush ½ gallon (32 oz) down a toilet, or apply it directly into the septic tank, immediately after pumping. After that, the labeled septic maintenance dose is 4 oz per month."),
  ]

def _hero(crumb, eyebrow, h1, lede, PHONE, TEL, with_photo=True):
  photo = _placeholder() if with_photo else ""
  cls = "hero shop-hero" + ("" if with_photo else " shop-hero-text")
  return f'''<section class="{cls}"><div class="hcopy">{crumb}
<p class="eyebrow">{eyebrow}</p>
<h1>{h1}</h1>
<p class="avail">{lede}</p>
<div class="cta"><a class="callbtn" href="tel:{TEL}"><span class="k">Get notified / call</span><span class="n">{PHONE}</span></a></div>
<p class="hnote">No price and no buy button yet. Wholesale sourcing is still pending.</p>
</div>{photo}</section>'''

def build(page, crumbs_html, crumbs_ld, faq_ld, BASE, PHONE, TEL):
  product_html = product_body(PHONE, TEL)
  trail_p = [("Home", "/"), ("Shop", SHOP_PATH), ("BioOne 64 oz", PRODUCT_PATH)]
  trail_s = [("Home", "/"), ("Shop", SHOP_PATH)]
  trail_fl = [("Home", "/"), ("Shop", SHOP_PATH), ("BioOne 64 oz", PRODUCT_PATH), ("Florida", FL_PATH)]
  product_extra = [
    product_schema(BASE),
    faq_ld(product_faq()),
    crumbs_ld([(n, BASE+u) for n,u in trail_p]),
  ]
  shop_extra = [
    product_schema(BASE),
    crumbs_ld([(n, BASE+u) for n,u in trail_s]),
  ]
  fl_extra = [
    crumbs_ld([(n, BASE+u) for n,u in trail_fl]),
  ]

  # Canonical product URL.
  page(
    PRODUCT_PATH,
    "BioOne Drain and Septic Maintainer (64 oz) | Express Septic",
    PRODUCT_DESC,
    PRODUCT_NAME,
    '<div class="wrap prose shop-prose">'+product_html+'</div>',
    extra=product_extra,
    hero=_hero(crumbs_html(trail_p), "Shop · 64 oz jug", PRODUCT_NAME,
               "A live-bacteria maintainer for drains, septic tanks, grease traps, and drain fields. It is not a drain opener, and it does not replace pumping.",
               PHONE, TEL, True),
  )

  # /shop/ is the same product page for this preview, canonicalized to the product URL.
  page(
    SHOP_PATH,
    "Shop BioOne Drain and Septic Maintainer | Express Septic",
    PRODUCT_DESC,
    PRODUCT_NAME,
    '<div class="wrap prose shop-prose">'+product_html+'</div>',
    extra=shop_extra,
    hero=_hero(crumbs_html(trail_s), "Shop · 64 oz jug", PRODUCT_NAME,
               "A live-bacteria maintainer for drains, septic tanks, grease traps, and drain fields. It is not a drain opener, and it does not replace pumping.",
               PHONE, TEL, True),
    canonical=BASE+PRODUCT_PATH,
  )

  page(
    FL_PATH,
    "BioOne for Florida Septic Systems | Express Septic",
    "Florida reviews septic additives before they may be sold or used. BioOne is on DEP's no-objection list. That listing is not an endorsement, and it does not replace pumping.",
    "BioOne for Florida septic systems",
    '<div class="wrap prose shop-prose">'+florida_body(PHONE, TEL)+'</div>',
    extra=fl_extra,
    hero=_hero(crumbs_html(trail_fl), "Shop · Florida", "BioOne for Florida septic systems",
               "Florida reviews septic additives before they may be sold or used in an onsite system. Here is where BioOne stands, and what DEP and UF/IFAS say about pumping, sandy soils, and a high water table.",
               PHONE, TEL, False),
  )
