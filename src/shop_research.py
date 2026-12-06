"""Research sections and buyer Q&A for the BioOne product page (preview only).

Every statement is tied to a source listed in SOURCES. Research notes with full
quotes live in /workspace/five-sites-audit/shop/bioone-research.md (sections 1-15).
No invented stats, studies, reviews, or results. Prices come from shop_buy_box.
No Review/AggregateRating schema. Express never claims a license here.
"""

import shop_buy_box as BUY

def A(href, text):
  return f'<a href="{href}" rel="noopener">{text}</a>'

FAQ_U = "https://bioonesolutions.com/faq"
LABEL_U = "https://bioonesolutions.com/BioOne%20Label_64oz_Jug_no%20bleed.pdf"
GUIDE_U = "https://bioonesolutions.com/BioOne_Application%20Sheet.pdf"
SDS20_U = "https://bioonesolutions.com/BioOne%20Safety%20Data%20Sheet%20SDS.pdf"
SB258_U = "https://bioonesolutions.com/wp-content/uploads/2023/03/BioOne-CA-SB-258.pdf"
OSPREY_U = "https://www.pahc.com/wp-content/uploads/2020/06/Osprey-Biotechnics.pdf"
PHIBRO_BIO_U = "https://www.pahc.com/product_services/phibro-biotechnics/"
PHIBRO_PR_U = "https://investors.pahc.com/press-releases/press-release-details/2019/Phibro-Animal-Health-Corporation-Acquires-Business-of-Osprey-Biotechnics-Inc/default.aspx"
PATENT_U = "https://patents.google.com/patent/US5980747A/en"
EPA_FS_U = "https://www.epa.gov/system/files/documents/2024-09/septictankadditivesfactsheet.pdf"
EPA_SC_U = "https://www.epa.gov/saferchoice/products"
FL_LIST_U = "https://floridadep.gov/sites/default/files/20260427-%20Product%20Composition%20-%20No-Objection%20List.pdf"
FL_PAGE_U = "https://floridadep.gov/water/onsite-sewage/content/product-compositionadditives"
MA_U = "https://www.mass.gov/guides/septic-system-additives-allowed-for-use-under-title-5"
ME_U = "https://www.maine.gov/dhhs/mecdc/services/business-services/hydrology-and-wastewater/a-b-c-d-resources"
GA_U = "https://dph.georgia.gov/document/document/envhealthonsitesepticadditivesadvisory/download"
GA_RULE_U = "https://rules.sos.ga.gov/GAC/511-3-1"
MI_U = "https://www.michigan.gov/egle/faqs/drinking-water/septic-systems"
NC_U = "https://content.ces.ncsu.edu/septic-systems-and-their-maintenance"
PA_U = "https://www.pa.gov/agencies/dep/programs-and-services/water/clean-water/wastewater-management/act-537-sewage-facilities-program/onlot-disposal-system/on-lot-system-operation-and-maintenance"
IFAS_U = "https://programs.ifas.ufl.edu/septic-systems/your-septic-system/"
RCAP_U = "https://www.rcap.org/wp-content/uploads/2025/12/Onsite-Wastewater-User-Guidebook-2023-RCAP-NOWRA.pdf"
NORWECO_U = "https://www.norweco.com/wp-content/uploads/2023/07/Singulair-Operational-Guidelines-Pamphlet-1.pdf"
HDS_U = "https://hdsupplysolutions.com/wcsstore/ExtendedSitesCatalogAssetStore/product/hdpro/additional/PR/PRO_2498358_ProductBrochure_2498358_Brochure.pdf"
AQUA_FAQ_U = "https://www.aquaprosolutions.com/liquid-bioone-faqs/"
AQUA_U = "https://www.aquaprosolutions.com/products/bioone-64-oz-liquid-drain-septic-treatment/"
WM_U = "https://www.walmart.com/reviews/product/5397410868"
EBAY_U = "https://www.ebay.com/itm/376232556783"
OLD_SHEET_U = "https://img1.wsimg.com/blobby/go/79fed5fc-293c-4def-a213-cb07a7b6c756/downloads/BioOne%20with%20EPA%20PDF.pdf?ver=1711042911928"

def toc():
  items = [
    ("how-it-works", "How it works"),
    ("research", "Research file: what the documents say"),
    ("ingredients", "What is in the jug"),
    ("systems", "Which systems it fits"),
    ("states", "State rules on additives"),
    ("experts", "What experts say"),
    ("buyers", "What buyers say"),
    ("questions", "Questions and answers"),
    ("sources", "Sources"),
  ]
  li = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
  return f'<nav class="shop-toc" aria-label="On this page"><p class="eyebrow">On this page</p><ol>{li}</ol></nav>'

def research_sections():
  return f'''
<h2 id="research">Research file: what the documents say</h2>
<p>We read the manufacturer's FAQ, the 64 oz label, the application guide, two safety data sheets, the California ingredient disclosure, Phibro's product sheet, EPA's septic additive fact sheet, and state agency pages. This table is the short version. Each line links to where it came from.</p>
<div class="tw"><table class="dose spec">
  <caption>BioOne 64 oz liquid, fact sheet</caption>
  <tbody>
    <tr><th scope="row">Product</th><td>BioOne Drain and Septic System Maintainer, liquid. 64 fl oz (½ gal, 1.9 L). SKU B164, UPC 785355700033. {A(LABEL_U, "Label")}</td></tr>
    <tr><th scope="row">Made by</th><td>Fermented in Sarasota, Florida, at the former Osprey Biotechnics plant, now Phibro Biotechnics, a division of Phibro Animal Health Corporation. The label says “Manufactured For: PhibroChem, Teaneck, NJ.” {A(PHIBRO_BIO_U, "Phibro")} · {A(SDS20_U, "SDS")}</td></tr>
    <tr><th scope="row">Active ingredient</th><td>“Pseudomonas culture.” No species or strain number is published. {A(SB258_U, "California ingredient disclosure")}</td></tr>
    <tr><th scope="row">Type</th><td>Live, vegetative bacteria. Not spore-based. No added enzymes, surfactants, emulsifiers, or caustics. {A(FAQ_U, "FAQ")} · {A(OSPREY_U, "Phibro product sheet")}</td></tr>
    <tr><th scope="row">Bacteria per dose</th><td>6 billion live bacteria per 2 oz, according to the manufacturer. They double about every 20 minutes when they have air, food, and water. {A(FAQ_U, "FAQ")}</td></tr>
    <tr><th scope="row">Look and smell</th><td>Light blue liquid, low viscosity. Odorless, with no added fragrance. {A(SB258_U, "SDS")}</td></tr>
    <tr><th scope="row">pH</th><td>Works best in water between pH 5 and 9. The 2021 SDS lists the product itself at pH 6.8 to 8.0. {A(FAQ_U, "FAQ")} · {A(SB258_U, "2021 SDS")}</td></tr>
    <tr><th scope="row">Temperature</th><td>Don't let it freeze. The bacteria survive up to 105°F. Store it tightly closed, cool, dry, and out of direct sunlight. {A(FAQ_U, "FAQ")} · {A(SB258_U, "SDS")}</td></tr>
    <tr><th scope="row">Hazard rating</th><td>Not hazardous under OSHA or GHS. NFPA and HMIS health 1, flammability 0. Not regulated for DOT, air, or sea shipping. Keep out of reach of children and pets. See <a href=\"#first-aid\">first aid</a>. {A(SB258_U, "SDS (2021)")}</td></tr>
    <tr><th scope="row">EPA Safer Choice</th><td>Certified. EPA says certification is not an endorsement. {A(EPA_SC_U, "EPA Safer Choice")}</td></tr>
    <tr><th scope="row">Florida</th><td>On Florida DEP's no-objection list (listed August 23, 2001). That means it's listed. It does not mean approved or proven effective. {A(FL_LIST_U, "DEP list, April 27, 2026")}</td></tr>
    <tr><th scope="row">Massachusetts</th><td>On MassDEP's list of additives allowed under Title 5, as “Bio One.” Some towns ban all additives. {A(MA_U, "Mass.gov")}</td></tr>
    <tr><th scope="row">Storage</th><td>Store as the label directs: cool, dry, out of direct sunlight, and never frozen. The SDS says it is stable under recommended storage conditions. {A(LABEL_U, "Label")} · {A(SB258_U, "SDS")}</td></tr>
    <tr><th scope="row">Independent tests</th><td>We found no independent, peer-reviewed test of BioOne itself. The field studies EPA cites tested other brands. {A(EPA_FS_U, "EPA fact sheet")}</td></tr>
  </tbody>
</table></div>

<h3>Who makes it</h3>
<p>BioOne's liquid is fermented in Sarasota. Osprey Biotechnics grew beneficial bacteria there starting in 1990. Phibro Animal Health Corporation bought Osprey's business on August 1, 2019, and the plant now runs as Phibro Biotechnics, which says it specializes in Pseudomonas and Bacillus. BioOne says its microbes are produced by controlled fermentation under Good Manufacturing Practice (GMP) conditions. It also says each batch is tested for activity, contaminants, and bacteria count. Phibro describes the plant as GMP and HACCP certified. These are the manufacturer's own statements. We have not audited the plant.</p>
<p class="srcs">Sources: {A(PHIBRO_PR_U, "Phibro press release, August 1, 2019")}; {A(PHIBRO_BIO_U, "Phibro Biotechnics")}; {A(FAQ_U, "BioOne FAQ")}; {A(OSPREY_U, "Osprey/Phibro product sheet (PDF)")}.</p>

<h3 id="ingredients">What is in the jug</h3>
<p>California requires cleaning-product makers to disclose ingredients. BioOne's disclosure lists these:</p>
<div class="tw"><table class="dose">
  <caption>Ingredients, from BioOne's California SB-258 disclosure</caption>
  <thead><tr><th scope="col">Ingredient</th><th scope="col">Listed purpose</th></tr></thead>
  <tbody>
    <tr><th scope="row">Water</th><td>Diluent. The 2020 SDS lists 90 to 99%.</td></tr>
    <tr><th scope="row">Pseudomonas culture</th><td>Active ingredient (the live bacteria)</td></tr>
    <tr><th scope="row">Sodium nitrate</th><td>Stabilizer</td></tr>
    <tr><th scope="row">Ammonium dihydrogen phosphate</th><td>Stabilizer</td></tr>
    <tr><th scope="row">Sodium thiosulfate pentahydrate</th><td>De-chlorinator</td></tr>
    <tr><th scope="row">FD&amp;C Blue #1</th><td>Colorant</td></tr>
  </tbody>
</table></div>
<p>BioOne also sells a <em>dry</em> 2 lb powder. It's a different product: Phibro's sheet lists it as Bacillus bacteria with enzymes, mixed with water before use. Everything on this page is about the liquid.</p>
<p class="srcs">Sources: {A(SB258_U, "BioOne California SB-258 disclosure and 2021 SDS (PDF)")}; {A(SDS20_U, "BioOne SDS, 2020 (PDF)")}; {A(OSPREY_U, "Osprey/Phibro product sheet (PDF)")}.</p>

<h2 id="systems">Which systems it fits</h2>
<div class="sys-grid">
  <div class="sys">
    <h3>Conventional septic tank</h3>
    <p class="fit">Labeled use</p>
    <p>The label gives a ½ gallon dose right after a pump-out, then 4 oz a month. The solids still have to be pumped. UF/IFAS advises pumping every three to five years.</p>
  </div>
  <div class="sys">
    <h3>Household drains</h3>
    <p class="fit">Labeled use</p>
    <p>Use 2 oz per drain each month, or 2 oz a day for five days on a slow drain. It's a maintainer, not an opener, so a fully stopped drain needs a plumber or a snake first.</p>
  </div>
  <div class="sys">
    <h3>Restaurant grease interceptors</h3>
    <p class="fit">Labeled use (commercial)</p>
    <p>The label says 1 gallon a month for grease traps. A 64 oz jug covers about two weeks at that rate. Pumping schedules and any local grease rules still apply. We make no compliance claims.</p>
  </div>
  <div class="sys">
    <h3>Drain field</h3>
    <p class="fit">Listed use, with limits</p>
    <p>BioOne lists drain fields among its uses. No additive repairs a drain field that has failed. EPA says the long-term effect of biological additives on drain-field soil is unknown.</p>
  </div>
  <div class="sys warn">
    <h3>Aerobic treatment unit (ATU)</h3>
    <p class="fit">Only if your unit's maker allows it</p>
    <p>BioOne's documents don't cover aerobic units, and at least one ATU maker, Norweco, tells owners: “Do not use septic tank additives. These products may be harmful to your system.” Don't use BioOne in an aerobic unit unless the unit's manufacturer says additives are allowed.</p>
  </div>
</div>
<p class="srcs">Sources: {A(LABEL_U, "64 oz label")}; {A(FAQ_U, "BioOne FAQ")}; {A(IFAS_U, "UF/IFAS")}; {A(EPA_FS_U, "EPA fact sheet")}; {A(NORWECO_U, "Norweco Singulair operational guidelines (PDF)")}.</p>

<h2 id="states">State rules on additives</h2>
<p>Most states don't publish an additive list. A few do, and several advise against additives entirely. This is a summary, not legal advice. Check with your county or state before you use any septic additive. Every state where we offer BioOne has its own page in the <a href="/shop/#by-state">BioOne by state index</a>.</p>
<div class="tw"><table class="dose">
  <caption>Where some states stand</caption>
  <thead><tr><th scope="col">State</th><th scope="col">What the agency says</th></tr></thead>
  <tbody>
    <tr><th scope="row">Florida</th><td>Only products DEP has reviewed may be sold or used in a septic system. BioOne is on the no-objection list, which DEP says is not an endorsement. See the <a href="/shop/bioone/florida/">Florida page</a>. {A(FL_PAGE_U, "DEP")}</td></tr>
    <tr><th scope="row">Massachusetts</th><td>Title 5 bans additives MassDEP hasn't allowed. “Bio One” is on the allowed list. Some towns don't allow any additives. {A(MA_U, "Mass.gov")}</td></tr>
    <tr><th scope="row">Maine</th><td>Maine CDC: “Do not put special additives into your septic system.” {A(ME_U, "Maine CDC")}</td></tr>
    <tr><th scope="row">Georgia</th><td>The rules ban strong acids, bases, and organic solvents in a system. Georgia DPH advises against additives, including biological ones. {A(GA_RULE_U, "Rule 511-3-1")} · {A(GA_U, "DPH advisory")}</td></tr>
    <tr><th scope="row">Michigan</th><td>EGLE: additives with bacteria or chemicals are not recommended or necessary. {A(MI_U, "EGLE")}</td></tr>
    <tr><th scope="row">North Carolina</th><td>NC State Extension: research on bacterial additives hasn't shown that they reduce the need for pumping. {A(NC_U, "NC State Extension")}</td></tr>
    <tr><th scope="row">Washington</th><td>Additives may be used or sold only if the Department of Health has reviewed their ingredients. “BIO ONE” is on the state list. See the <a href="/shop/bioone/washington/">Washington page</a>.</td></tr>
    <tr><th scope="row">Connecticut, Delaware, Wisconsin</th><td>We do not offer BioOne in these states. Connecticut requires state registration, Delaware prohibits septic additives, and Wisconsin requires state product approval; we found none for BioOne. We also don't sell into Suffolk County, New York.</td></tr>
    <tr><th scope="row">Pennsylvania</th><td>PA DEP: pump on a regular schedule and keep chemicals out. The tank already has living bacteria. {A(PA_U, "PA DEP")}</td></tr>
  </tbody>
</table></div>
'''

def faq_items(PHONE):
  return [
    ("Is BioOne a drain opener?",
     f"No. BioOne's FAQ says it is “a drain line maintainer, not a drain line opener” and that “it will not open a drain line immediately.” A fully stopped drain needs to be cleared first, by snaking or a plumber. Then BioOne can be used for upkeep. {A(FAQ_U, 'Source')}"),
    ("Does BioOne replace septic tank pumping?",
     f"No. Solids settle in the tank as sludge, and they have to be pumped out. The label doses BioOne right after a pump-out and monthly between pump-outs, not instead of one. UF/IFAS advises pumping every three to five years, depending on tank size, household size, and use. {A(LABEL_U, 'Label')} · {A(IFAS_U, 'UF/IFAS')}"),
    ("Will using it mean I can pump less often?",
     f"Don't plan on it. NC State Extension says research on bacterial additives has not shown a reduced need for pumping. EPA does not recommend septic additives for typical home systems. Keep your normal pumping schedule. {A(NC_U, 'NC State Extension')} · {A(EPA_FS_U, 'EPA')}"),
    ("What is in BioOne?",
     f"BioOne's California ingredient disclosure lists water, a Pseudomonas culture (the active ingredient), sodium nitrate and ammonium dihydrogen phosphate (stabilizers), sodium thiosulfate (a de-chlorinator), and FD&amp;C Blue #1 (color). The manufacturer says there are no added enzymes, surfactants, emulsifiers, or caustic chemicals. {A(SB258_U, 'Disclosure')} · {A(FAQ_U, 'FAQ')}"),
    ("What kind of bacteria are in it?",
     f"The disclosure names a “Pseudomonas culture,” and Phibro's product sheet lists the liquid's microbial type as Pseudomonas. BioOne doesn't publish a species or strain number, and we won't guess one. {A(SB258_U, 'Disclosure')} · {A(OSPREY_U, 'Product sheet')}"),
    ("Does it contain enzymes? How is it different from enzyme drain cleaners?",
     f"The liquid has no added enzymes. BioOne argues that products with surfactants only loosen grease, which then moves downstream and hardens again. It says its bacteria digest grease into carbon dioxide and water and coat the pipe in a biofilm. That's the manufacturer's comparison, not an independent head-to-head test. {A(FAQ_U, 'FAQ')}"),
    ("How does it work?",
     f"According to BioOne, a 2 oz dose puts about 6 billion live bacteria into the line. With air, food, and water, they multiply, doubling about every 20 minutes. They form a film on the inside of the pipe and digest fats, oils, grease, and other organic buildup. Regular doses replace bacteria as they die off. {A(FAQ_U, 'FAQ')}"),
    ("How long until I notice a difference?",
     f"BioOne doesn't publish a timeframe. For a slow drain, the FAQ says to dose daily for five days “or until the drain line begins to flow freely.” Buyers who stick with monthly doses report freer drains over time. Others said one bottle wasn't enough for a stubborn drain, or that it took a while to tell. See <a href=\"#buyers\">what buyers report</a>. {A(FAQ_U, 'FAQ')}"),
    ("How much do I use for regular drain maintenance?",
     f"Residential: 2 oz per drain or toilet, once a month. Commercial: 4 oz per drain, once a week. One 64 oz bottle holds 32 two-ounce doses, which BioOne says covers eight drains or toilets for four months. {A(LABEL_U, 'Label')} · {A(FAQ_U, 'FAQ')}"),
    ("What about a slow drain?",
     f"Residential: 2 oz a day for five days. Commercial: 4 oz a day for five days. Apply it when the drain won't be used for a while, so the bacteria stay in the line. {A(LABEL_U, 'Label')}"),
    ("How much do I use after my septic tank is pumped?",
     f"Right after pumping, the label says to flush ½ gallon (32 oz) down a toilet or pour it directly into the tank. That's half of a 64 oz bottle. {A(LABEL_U, 'Label')}"),
    ("How much for monthly septic maintenance, and how long does a bottle last?",
     f"The label says 4 oz a month. Used only for septic maintenance, a 64 oz bottle lasts 16 months. If you used half of it after a pump-out, the other half lasts about eight months. These figures are simple math from the label doses. {A(LABEL_U, 'Label')}"),
    ("Can it be used in a restaurant grease trap or interceptor?",
     f"Yes, it's a labeled commercial use. The label dose is 1 gallon a month for grease traps, so a 64 oz jug lasts about two weeks at that rate. BioOne also offers a commercial auto-dispenser. It doesn't replace pumping the interceptor, and we make no compliance claims. Follow your local requirements. {A(LABEL_U, 'Label')} · {A(FAQ_U, 'FAQ')}"),
    ("When is the best time to pour it in?",
     f"When water won't be running for a while. BioOne suggests “before bed, on your way out the door for work, in the evening, or before leaving for vacation.” For businesses, after closing. {A(FAQ_U, 'FAQ')}"),
    ("Can I use it with an aerobic treatment unit (ATU)?",
     f"Only if your unit's manufacturer says additives are allowed. Otherwise, don't use it. BioOne's documents don't address aerobic units, and Norweco's Singulair guidelines say: “Do not use septic tank additives. These products may be harmful to your system.” {A(NORWECO_U, 'Norweco (PDF)')}"),
    ("Will BioOne fix a failing drain field?",
     f"No product fixes a failed drain field, and we don't claim BioOne does. BioOne lists drain fields as a place it can be used. Some distributor brochures describe a professional procedure with 2.5-gallon bottles, but it isn't on the 64 oz label. EPA says the long-term effect of biological additives on drain-field soil is unknown. If your field is wet, smelly, or backing up, call {PHONE} to have it looked at. {A(EPA_FS_U, 'EPA')} · {A(HDS_U, 'Distributor brochure (PDF)')}"),
    ("Is it safe for PVC, cast iron, and older pipes?",
     f"BioOne says it contains no caustic chemicals and is “unlikely to cause cast iron corrosion, exothermic reactions, or other dangerous scenarios.” It doesn't heat up the way caustic drain openers do. That's the manufacturer's statement, not a guarantee for every pipe. {A(FAQ_U, 'FAQ')}"),
    ("Is it safe around kids and pets?",
     f"Keep it away from them. Store the jug tightly closed, up high or locked away, out of reach of children and pets. The label says “NOT FOR HUMAN CONSUMPTION. KEEP OUT OF REACH OF CHILDREN.” If anyone swallows it, rinse the mouth, do not induce vomiting, and call Poison Control right away at 1-800-222-1222. If it gets in the eyes, rinse with plenty of water for at least 15 minutes. {A(LABEL_U, 'Label')} · {A(SB258_U, 'SDS')}"),
    ("Can I still use bleach, cleaners, or drain openers?",
     f"BioOne says its biofilm lets many bacteria survive hot water and chemicals, because those flow through the middle and bottom of the pipe. Septic guidance still says to go easy on harsh chemicals. The RCAP/NOWRA homeowner guide says that if bacterial activity is low, “figure out what is killing them, e.g. household cleaners, and correct it.” {A(FAQ_U, 'FAQ')} · {A(RCAP_U, 'RCAP/NOWRA guide (PDF)')}"),
    ("Does it break down hair?",
     f"No. BioOne says it doesn't digest hair, but it does digest the grease that binds hair in a pipe, which can let the hair pass through. {A(FAQ_U, 'FAQ')}"),
    ("Does it smell?",
     f"No. The safety data sheet lists it as odorless, and it has no added fragrance. {A(SB258_U, 'SDS')}"),
    ("How should I store it? What if it freezes?",
     f"Keep it tightly closed and upright in the original container, somewhere cool and dry, out of direct sunlight, and out of reach of children and pets. Don't let it freeze. BioOne says freezing reduces bacteria viability and effectiveness. That matters for jugs left in a garage or a cold truck. {A(LABEL_U, 'Label')} · {A(FAQ_U, 'FAQ')} · {A(SB258_U, 'SDS')}"),
    ("What is the shelf life?",
     f"BioOne doesn't publish a shelf-life date. Store it as the label directs: cool, dry, out of direct sunlight, and never frozen. The safety data sheet says it's stable under recommended storage conditions. {A(LABEL_U, 'Label')} · {A(SB258_U, 'SDS')}"),
    ("Is BioOne “EPA approved”?",
     f"It carries the EPA Safer Choice label, which covers human health and environmental characteristics. EPA says certification is not an endorsement. Separately, EPA's septic fact sheet does not recommend bacterial or chemical additives for typical home septic systems. {A(EPA_SC_U, 'Safer Choice')} · {A(EPA_FS_U, 'EPA fact sheet')}"),
    ("Is it allowed in Florida?",
     f"BioOne is listed on Florida DEP's no-objection list for septic products, with a date of August 23, 2001. DEP says a no-objection letter is not an endorsement and does not certify effectiveness. So it's listed, not “approved.” {A(FL_LIST_U, 'DEP list (PDF)')} · <a href=\"/shop/bioone/florida/\">Florida page</a>"),
    ("Can I use it in other states?",
     f"Rules vary. Massachusetts allows only listed additives, and “Bio One” is on the list, but some towns ban additives entirely. Maine CDC tells homeowners not to use additives. Georgia bans strong chemicals in systems and advises against additives. Michigan, North Carolina, and Pennsylvania discourage relying on them. We don't offer it in Connecticut, Delaware, Wisconsin, or Suffolk County, New York. Each state where we do offer it has its own page. Check locally. {A(MA_U, 'Mass.gov')} · {A(ME_U, 'Maine CDC')} · {A(GA_U, 'Georgia DPH')}"),
    ("Is it hazardous to ship or store in a truck?",
     f"The safety data sheet lists it as “Not regulated” for DOT, IATA (air), IMDG (sea), and TDG transport, and says to keep the container closed and upright. Don't let it freeze, and keep it out of the sun. {A(SB258_U, 'SDS')} · {A(LABEL_U, 'Label')}"),
    ("Who makes BioOne?",
     f"It's made in Sarasota, Florida, at the plant Osprey Biotechnics ran from 1990. Phibro Animal Health Corporation bought Osprey's business in 2019, and BioOne is a Phibro trademark. {A(PHIBRO_PR_U, 'Phibro')}"),
    ("What is the difference between the liquid and the dry powder?",
     f"They're different formulas. The liquid is ready to use, with Pseudomonas bacteria and no added enzymes. The 2 lb dry powder is listed as Bacillus with enzymes and has to be mixed with water. {A(OSPREY_U, 'Product sheet')}"),
    ("Does it actually work? What do buyers say?",
     "No independent test of BioOne has been published, so buyer reports are the best evidence there is. Most reviewers rate it highly. They describe drains that stay clear with monthly use, often after a plumber recommended it. The honest complaints are that it's slow and that one bottle doesn't fix every stubborn drain. See <a href=\"#buyers\">what buyers report</a>."),
    ("Can I buy it from Express?",
     f"Yes. The 64 oz jug is {BUY.PRICE}. {BUY.SHIP_RULE[0].upper()+BUY.SHIP_RULE[1:]}. {BUY.order_how(PHONE)} We don't ship to Connecticut, Delaware, Wisconsin, or Suffolk County, New York. In Southwest Florida, you can also add it to your next pump-out."),
  ]

def faq_html(items):
  rows = "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items)
  return (f'<h2 id="questions">Questions and answers</h2>'
          f'<p>These are {len(items)} questions buyers commonly ask. Answers are based on the label, the SDS, the manufacturer\'s FAQ, agency guidance, and, where noted, retailer reviews. Sources are linked at the end of each answer.</p>'
          f'<div class="faq shop-faq">{rows}</div>')

def extra_sources():
  items = [
    (SDS20_U, "BioOne Safety Data Sheet, 2020 (PDF)"),
    (SB258_U, "BioOne Safety Data Sheet, Phibro, revised March 31, 2021, with California SB-258 ingredient disclosure (PDF)"),
    (OSPREY_U, "Osprey Biotechnics / Phibro biological solutions product sheet (PDF)"),
    (PHIBRO_BIO_U, "Phibro Biotechnics"),
    (PHIBRO_PR_U, "Phibro press release on the Osprey acquisition, August 1, 2019"),
    (HDS_U, "Distributor BioOne brochure, HD Supply-hosted (PDF)"),
    (EPA_FS_U, "U.S. EPA, Septic Tank Additives Fact Sheet (PDF, 2024)"),
    (EPA_SC_U, "U.S. EPA, Safer Choice product catalog"),
    (FL_PAGE_U, "Florida DEP, Product Composition / Additives"),
    (FL_LIST_U, "Florida DEP, no-objection list (PDF, April 27, 2026)"),
    (MA_U, "MassDEP, Septic System Additives Allowed Under Title 5"),
    (ME_U, "Maine CDC, Tips for Maintaining Your Septic System"),
    (GA_U, "Georgia DPH, septic additives advisory (PDF)"),
    (GA_RULE_U, "Georgia Rule 511-3-1"),
    (MI_U, "Michigan EGLE, septic systems FAQ"),
    (NC_U, "NC State Extension, Septic Systems and Their Maintenance"),
    (PA_U, "Pennsylvania DEP, On-lot System Operation and Maintenance"),
    (IFAS_U, "UF/IFAS, Your Septic System"),
    (RCAP_U, "RCAP and NOWRA, Onsite Wastewater Treatment System user guidebook, 2023 (PDF)"),
    (NORWECO_U, "Norweco, Singulair System Operational Guidelines (PDF)"),
    (AQUA_U, "Aqua Pro Solutions (reseller), BioOne 64 oz reviews"),
    (WM_U, "Walmart.com, BioOne 64 oz reviews"),
    (EBAY2_U, "eBay, BioOne 64 oz listing and reviews (second listing)"),
    (EBAY_U, "eBay, BioOne 64 oz listing and reviews"),
  ]
  return "".join(f'<li>{A(u, t)}</li>' for u, t in items)

EBAY2_U = "https://www.ebay.com/itm/256777845917"

def _q(text, cite):
  return f'<blockquote><p>“{text}”</p><footer>— {cite}. Not an Express customer.</footer></blockquote>'

def buyers_section(PHONE, TEL):
  sms = "sms:" + TEL.replace("tel:", "")
  quotes = "".join([
    _q("Before I started using BioOne the pipes would clog every two to three years. The last plumber told us to use BioOne every two months. It works. We haven't had a clog since.", "Walmart.com review, February 2025"),
    _q("This product has solved a problem drain I have dealt with for years.", "eBay review, verified purchase, May 2020"),
    _q("We were paying $350 to $500 a year to snake our kitchen drain. Our plumber recommended BioOne and we’ve been using it for about three years. Haven’t had to snake our drains once since we started using it.", "Penny, Aqua Pro Solutions review, October 2026"),
    _q("Regular maintenance with this product has been keeping our drains and old pipes clear.", "eBay review, verified purchase, February 2021"),
    _q("It is pricey and a little messy, but gets the job done.", "Walmart.com review, verified purchase, November 2026"),
    _q("Worked great on the shower but somehow wasn’t enough for the sink.", "Natalie D, Aqua Pro Solutions review, August 2023"),
  ])
  if BUY.CHECKOUT_ENABLED:
    nat_li="Order online, or call or text "+PHONE
    nat_cta=f'<a class="btn primary" href="#order">Order online</a><p class="wb-alt">or <a href="tel:{TEL}">call {PHONE}</a> · <a href="{sms}">text {PHONE}</a></p>'
  else:
    nat_li="Call or text "+PHONE+" to order"
    nat_cta=f'<a class="btn primary" href="tel:{TEL}">Call or text {PHONE} to order</a><p class="wb-alt">or <a href="{sms}">text {PHONE}</a></p>'
  return f'''
<h2 id="buyers">Does it work? What buyers report</h2>
<p>We don't have test results of our own, so here is what people who used the 64 oz liquid wrote. None of them are Express customers. We read their reviews on November 29, 2026. Review links are in the <a href="#sources">sources</a> at the bottom of the page.</p>
<ul class="ratings">
<li>Walmart.com: 4.5 out of 5 stars from 195 ratings (61 written reviews).</li>
<li>Aqua Pro Solutions: 4.92 out of 5 from 102 reviews.</li>
<li>eBay: 4.8 out of 5 from 6 ratings (a small sample).</li>
</ul>
<p><strong>What works for people, in our words:</strong> Buyers who are happy with it use it every month as upkeep, often because a plumber recommended it after clearing a line. They describe sinks and showers that drain freely, less odor, and going years without needing to have a drain snaked again.</p>
<p><strong>The honest limits, in our words:</strong> It's slow. Some people can't tell at first whether it's working, and one bottle hasn't cleared every slow drain. A few called it pricey. That fits what BioOne itself says: it's a maintainer, not a drain opener.</p>
<div class="buy-wrap">
  <figure class="quotes buy-quotes">{quotes}</figure>
  <aside class="why-buy" aria-labelledby="why-buy-h">
    <p class="eyebrow">Why buy from Express</p>
    <h3 id="why-buy-h">Get it from a septic company that pumps tanks every day</h3>
    <div class="wb-cards">
      <div class="wb-card">
        <p class="wb-tag">Local · Southwest Florida</p>
        <ul>
          <li>Comes from your local septic crew</li>
          <li>Dosing matched to your tank size</li>
          <li>Add it to your next pump-out</li>
          <li>No shipping wait</li>
        </ul>
        <a class="btn primary" href="tel:{TEL}">Call {PHONE}</a>
      </div>
      <div class="wb-card">
        <p class="wb-tag">National · Anywhere in the US</p>
        <ul>
          <li>{nat_li}</li>
          <li>Ships to you; {BUY.SHIP_RULE}</li>
          <li>Dosing help by phone from a working septic company</li>
        </ul>
        {nat_cta}
      </div>
    </div>
  </aside>
</div>
<p>We left out reviews that say BioOne fixed a failing drain field or leach bed. Those are individual stories, some describe off-label doses, and they aren't proof that it repairs a field.</p>
'''

SS693_U = "https://ask.ifas.ufl.edu/publication/SS693"
AE591_U = "https://ask.ifas.ufl.edu/publication/AE591"
SS739_U = "https://ask.ifas.ufl.edu/publication/SS739"

def florida_faq(PHONE):
  """Florida-only Q&A. Worded so no question or answer repeats the product page."""
  return [
    ("Can BioOne legally be used in a Florida septic system?",
     f"Yes. Florida only allows additives that DEP has reviewed, and BioOne® (Osprey Biotechnics, Sarasota) is on DEP's no-objection list, with an August 23, 2001 date on the April 27, 2026 list. In Florida terms, it's listed, not “approved.” {A(FL_LIST_U, 'DEP no-objection list (PDF)')}"),
    ("Which Florida agency reviews septic additives, and under what law?",
     f"The Florida Department of Environmental Protection's Onsite Sewage Program. It checks products against section 381.0065(4)(m) of the Florida Statutes and Rule 62-6.0151 of the Florida Administrative Code. {A(FL_PAGE_U, 'Florida DEP')}"),
    ("Does being on Florida's list prove BioOne works?",
     f"No. DEP says it doesn't evaluate manufacturers' performance claims. A no-objection letter isn't an endorsement, and it doesn't certify effectiveness. UF/IFAS makes the same point. {A(FL_PAGE_U, 'Florida DEP')} · {A(IFAS_U, 'UF/IFAS')}"),
    ("Could Florida take BioOne off the list?",
     f"Yes. DEP can withdraw a listing if a product's formula changes or if it's later found out of compliance. It can then stop the product's sale and use in Florida. {A(FL_PAGE_U, 'Florida DEP')}"),
    ("How often should a Florida household have its tank pumped?",
     f"UF/IFAS says every three to five years. The right interval depends on tank size, how many people live in the home, and how the system is used. A licensed professional should do the pumping. {A(IFAS_U, 'UF/IFAS')}"),
    ("I'm on the Gulf Coast with a shallow water table. Will BioOne help my drain field?",
     f"It can't fix a water-table problem. Florida requires at least 24 inches between the bottom of a drain field and the wet-season high water table, so the soil can treat wastewater. If groundwater rises into that zone, no additive can bring that treatment back. {A(SS693_U, 'UF/IFAS SS693')}"),
    ("My yard flooded in a storm. Should I pour BioOne in or have the tank pumped right away?",
     f"Neither, yet. UF/IFAS advises against opening or pumping a tank while the ground is saturated, because mud can get in and the tank can float. Cut back on water use, wait for the water to recede, then have the system checked. An additive won't restore a waterlogged drain field. {A(AE591_U, 'UF/IFAS AE591')} · {A(SS739_U, 'UF/IFAS SS739')}"),
    ("I'm getting my tank pumped in Southwest Florida. Can BioOne go in at the same visit?",
     f"Call Express at {PHONE} and ask to add it to your next pump-out. The label dose right after pumping is half a gallon, poured into the clean tank or flushed down a toilet. After that, it's 4 ounces a month. {A(LABEL_U, 'BioOne label')}"),
    ("Can you send BioOne to a Florida address outside your service area?",
     f"Yes. {BUY.order_how(PHONE)} The jug is {BUY.PRICE}. {BUY.SHIP_RULE[0].upper()+BUY.SHIP_RULE[1:]}. We're not quoting delivery times or a ship-from location yet."),
    ("Where should I keep the jug in a Florida home?",
     f"Somewhere cool and dry, out of direct sun, with the cap tight. That means not on a sunny lanai or in a truck bed. BioOne says its bacteria survive up to 105°F. Keep the jug out of reach of children and pets. {A(LABEL_U, 'Label')} · {A(FAQ_U, 'BioOne FAQ')}"),
  ]

def state_faq_html(items, state):
  rows = "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items)
  return (f'<h2 id="questions">{state} questions and answers</h2>'
          f'<p>These cover {state} rules, conditions, and ordering. For general dosing and safety, see the <a href="/shop/bioone-drain-septic-maintainer/#questions">product page Q&amp;A</a>.</p>'
          f'<div class="faq shop-faq">{rows}</div>')
