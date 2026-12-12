"""Riser pages (three search intents) and the septic pump installation page."""
PAGES={}

PAGES["why"]=dict(
 crumb="Why install a septic tank riser",
 title="Why Install a Septic Tank Riser? Benefits for Southwest Florida Homes | Express Septic",
 desc="What a septic tank riser does, why Southwest Florida lids end up buried, and when a riser is worth adding. 6-inch risers [[RISER]] each, installed. Call (239) 451-3261.",
 h1="Why install a septic tank riser?",
 lead=("<p><strong>A septic tank riser is an access upgrade: it brings the tank's lid up to ground level so the tank can be opened without digging.</strong> It does not change how often the tank needs pumping, and it does not repair anything. What it changes is how every future visit starts: with a lid you can see, not a probe and a shovel.</p>@@RISER@@"),
 sections=[
  ("Why Southwest Florida lids end up buried",
   "<p>Lids sit low, and in Florida's sandy soil, sod, mulch, landscaping and sprinkler lines grow over them. Houses change hands, fences go up, and a pool or paver patio gets added, and the one person who knew where the lid was moves away. Many Southwest Florida tanks have lids buried under soil or grass, and every pump-out then starts with locating the lid and digging down to it. Our <a href='/cant-find-septic-tank-lid/'>guide to finding a septic tank lid</a> explains how that search works.</p>"),
  ("What you get with a riser",
   "<ul><li><strong>No dig step on later visits.</strong> Locating and digging a buried lid is quoted on the call. With a riser in place, the next visit starts with lifting the lid.</li>"
   "<li><strong>Easier access to the effluent filter.</strong> The filter sits in the outlet side of the tank, under the lid. A riser makes it easier to reach for the <a href='/septic-filter-care/'>filter care</a> that belongs at every pump-out.</li>"
   "<li><strong>A visible tank location.</strong> When you can see where the tank is, it is easier to keep vehicles and heavy equipment off it and to tell a pool crew or landscaper where not to dig.</li>"
   "<li><strong>Easier inspections.</strong> Whoever looks at the tank next, a pumper, an inspector or a buyer's contractor, can open it quickly.</li></ul>"),
  ("What a riser does not do",
   "<p>A riser does not pump the tank, clean the filter, or fix a failing drain field. If the yard is wet or drains are slow, start with <a href='/gurgling-and-slow-drains/'>gurgling and slow drains</a> and a pump-out. A riser is also not a substitute for knowing the last pump date. It simply makes the work that follows quicker to start.</p>"),
  ("When a riser makes sense",
   "<ul><li>Every visit so far has started with a shovel.</li>"
   "<li>You are about to add a pool, deck, pavers or landscaping near the tank.</li>"
   "<li>You manage a rental or a seasonal home where the person who answers the door does not know where the lid is. See <a href='/septic-risers-for-rentals-and-property-managers/'>risers for rentals and property managers</a>.</li>"
   "<li>You just bought a house and the seller could not say where the lid is.</li></ul>"),
  ("Price and how it is done",
   "<p>6-inch risers are [[RISER]] each, installed. Many tanks have more than one access opening, and we confirm how many your tank has when we see it. Installation is often done during a pump-out while the lid is already uncovered. See the <a href='/septic-tank-riser-installation-cost/'>riser installation cost guide</a> for what else shows up on the same visit, and our main <a href='/septic-tank-riser-installation/'>septic tank riser installation page</a> for the service itself.</p>"),
 ],
 links=("<ul><li><a href='/septic-tank-riser-installation/'>Septic tank riser installation</a></li>"
        "<li><a href='/septic-tank-riser-installation-cost/'>Septic tank riser installation cost</a></li>"
        "<li><a href='/cant-find-septic-tank-lid/'>Can't find your septic tank lid?</a></li>"
        "<li><a href='/septic-filter-care/'>Septic effluent filter care</a></li></ul>"),
 faq=[
  ("Does a riser make septic pumping cheaper?","A riser removes the locating-and-digging step on later visits, which is quoted separately on the call when a lid is buried. It does not change the pump-out price, which starts at [[STD1]] for a standard 1–3 bedroom home."),
  ("Does a riser change how often I need to pump?","No. The EPA's general range is every 3 to 5 years for household tanks, and your tank size and household size change that. A riser only makes the visit easier to start."),
  ("How many risers does my tank need?","It depends on how many access openings your tank has. Many tanks have more than one. We tell you what we see."),
  ("Can you install a riser when you pump my tank?","Yes. Ask when you call or book. The lid is already uncovered during a pump-out."),
 ])

PAGES["cost"]=dict(
 crumb="Septic tank riser installation cost",
 title="Septic Tank Riser Installation Cost in Southwest Florida | [[RISER]] Each | Express Septic",
 desc="What septic tank riser installation costs in Lee and Collier County: 6-inch risers are [[RISER]] each, installed. What changes the total, and questions to ask any contractor. Call (239) 451-3261.",
 h1="Septic tank riser installation cost in Southwest Florida",
 svc="Septic Tank Riser Installation",
 offer={"@type":"Offer","name":"6-inch septic tank riser, installed (each)","price":299.99,"priceCurrency":"USD"},
 lead=("<div class='price-slot'><p class='pp'>Septic tank riser installation: [[RISER]] per 6-inch riser, installed</p><p>How many risers you need depends on how many access openings your tank has. Call (239) 451-3261 to confirm for your tank.</p></div>"
       "<p><strong>Express installs 6-inch septic tank risers for [[RISER]] each.</strong> This page explains how that price turns into a total for your tank and what else can show up on the same visit.</p>"),
 sections=[
  ("From a per-riser price to a total",
   "<p>The price is per riser, so the total depends on how many access openings your tank has. We confirm the number when we see the tank. For arithmetic only, not a quote:</p>"
   "<ul class='plist'><li><span>1 riser</span> <b>[[RISER1]]</b></li><li><span>2 risers</span> <b>[[RISER2]]</b></li><li><span>3 risers</span> <b>[[RISER3]]</b></li></ul>"
   "<p>Many tanks have more than one opening, so ask us which ones need a riser and which can wait.</p>"),
  ("What else can show up on the same visit",
   "<ul><li><strong>Locating and digging a buried lid</strong> is quoted on the call. It depends on the site.</li>"
   "<li><strong>A pump-out.</strong> Installation is often done during a pump-out while the lid is uncovered. Residential pumping starts at [[STD1]] for a standard 1–3 bedroom home, [[STD4]] for 4 bedrooms and [[STD5]] for 5 bedrooms.</li>"
   "<li><strong>A septic inspection with pump-out</strong> is [[INSPECT]].</li>"
   "<li><strong>A travel fee</strong> of [[TRAVEL]] applies to jobs more than [[TRAVEL_MIN]] minutes from our base in Estero.</li></ul>"),
  ("Questions to ask any riser quote",
   "<ul><li>Is the price per riser or per job?</li><li>What size is the riser, and how high does it bring the lid?</li>"
   "<li>Is the price installed, and does it include the lid?</li><li>Is locating or digging a buried lid included or extra?</li>"
   "<li>How many openings does the tank have, and which need risers?</li></ul>"
   "<p>Ours is a 6-inch riser, installed, [[RISER]] each. Locating and digging a buried lid is quoted separately on the call.</p>"),
  ("Is a riser worth the money?",
   "<p>It depends on how often you open the tank. If every pump-out starts with a shovel, or you are about to build over the area, a riser pays for itself in convenience. If the lid is already at grade, you do not need one. Read <a href='/why-install-a-septic-tank-riser/'>why install a septic tank riser</a> for the benefits and the limits. Managing several properties? See <a href='/septic-risers-for-rentals-and-property-managers/'>risers for rentals and property managers</a>.</p>"),
 ],
 links=("<ul><li><a href='/septic-tank-riser-installation/'>Septic tank riser installation</a></li>"
        "<li><a href='/southwest-florida-septic-cost-guide/'>Southwest Florida septic cost guide</a></li>"
        "<li><a href='/cant-find-septic-tank-lid/'>Can't find your septic tank lid?</a></li></ul>"),
 faq=[
  ("How much does septic riser installation cost?","6-inch risers are [[RISER]] each, installed. The total depends on how many access openings your tank has."),
  ("Is digging up a buried lid extra?","Locating and digging up a buried lid is quoted on the call, because it depends on the site."),
  ("Can I add a riser during a pump-out?","Yes. The lid is already uncovered during a pump-out, and installation is often done then. Ask when you call or book."),
 ])

PAGES["rent"]=dict(
 crumb="Septic risers for rentals and property managers",
 title="Septic Risers for Rentals and Property Managers in SWFL | Express Septic",
 desc="Why landlords, property managers and HOAs add septic tank risers: faster access for vendors, fewer buried-lid delays, and a lid location anyone can find. 6-inch risers [[RISER]] each. (239) 451-3261.",
 h1="Septic risers for rentals and property managers",
 lead=("<p><strong>At a rental, the person who calls about a slow drain is not the person who knows where the lid is.</strong> Tenants and guests turn over, owners live elsewhere, and a manager inherits a portfolio with no drawings. A riser brings the lid up to ground level, so anyone who opens the gate can see it.</p>"),
 sections=[
  ("The problem a riser solves in a managed property",
   "<p>When a drain backs up at a rental, the first part of the visit is often finding the lid, especially if it is buried. A buried lid turns a simple pump-out into a locating-and-digging job, which is quoted on the call. At a vacation rental with a guest waiting, that is a bad place to lose time. A riser removes the search for later visits.</p>"),
  ("A simple plan for a portfolio",
   "<ol><li><strong>Inventory.</strong> For each address, record septic or sewer, last pump date, whether the lid is buried and whether a riser is already in place.</li>"
   "<li><strong>Prioritize.</strong> Start with houses that have buried lids, high turnover, or an owner who is never on site.</li>"
   "<li><strong>Add risers at the next pump-out.</strong> The lid is uncovered anyway, and installation is often done then. 6-inch risers are [[RISER]] each, installed.</li>"
   "<li><strong>Update the file.</strong> Note the riser, the number of openings and the date, and keep it with the pump log.</li></ol>"),
  ("What it helps with after hours",
   "<p>We are open 24 hours, and after-hours pumping is [[AH_RANGE]]. A lid that is already at ground level takes one less thing to search for when you call at night. It does not replace the call: tenants should still stop running water and phone, not use the request form, for an active backup.</p>"),
  ("Guests, tenants and what they should know",
   "<p>Tell guests and tenants where not to park or store things, and what to do if a drain slows. A visible riser helps the maintenance person; it also gives you a spot to show a new tenant. See <a href='/septic-for-landlords-and-short-term-rentals/'>septic care for landlords and Airbnb hosts</a> for house-rule wording.</p>"),
  ("HOAs and shared lots",
   "<p>Where a board manages several lots or common-area systems, a shared log of pump dates and lid locations keeps a change of board from losing the map. A riser at each tank makes that log easier to keep honest. See <a href='/septic-for-property-managers-and-hoas/'>septic service for property managers and HOAs</a>.</p>"),
 ],
 links=("<ul><li><a href='/septic-tank-riser-installation-cost/'>Septic tank riser installation cost</a></li>"
        "<li><a href='/why-install-a-septic-tank-riser/'>Why install a septic tank riser?</a></li>"
        "<li><a href='/septic-for-property-managers-and-rentals-cape-coral-fl/'>Property managers and rental owners in Cape Coral</a></li>"
        "<li><a href='/septic-for-property-managers-and-rentals-lehigh-acres-fl/'>Property managers and rental owners in Lehigh Acres</a></li></ul>"),
 faq=[
  ("Can you add risers to several rental properties?","Yes. Call (239) 451-3261 with the addresses and the last service dates you have, and we can set a schedule."),
  ("Does a riser mean fewer pump-outs?","No. A riser changes access, not how fast the tank fills. Rentals with heavy use can need pumping sooner than the EPA's general 3 to 5 year range."),
  ("What does it cost?","6-inch risers are [[RISER]] each, installed. Locating and digging a buried lid is quoted on the call."),
 ])

PAGES["pump"]=dict(
 crumb="Septic pump installation",
 title="Septic Pump Installation in Lee & Collier County | [[PUMP]] | Express Septic",
 desc="Septic pump installation in Southwest Florida: [[PUMP]] for pump installation. Signs of a failing septic pump and what to have ready when you call. Express Septic Tank Pumping, (239) 451-3261.",
 h1="Septic pump installation in Lee and Collier County",
 svc="Septic Pump Installation",
 offer={"@type":"Offer","name":"Septic pump installation","price":1295,"priceCurrency":"USD"},
 lead=("<div class='quick'><p class='eyebrow'>Quick answer</p><p><strong>Septic pump installation from Express Septic Tank Pumping is [[PUMP]].</strong> We install septic pumps for homes in Lee and Collier County. Call <a href='tel:+12394513261'>(239) 451-3261</a> to schedule, or to ask about your setup. If the tank is also due, residential pumping starts at [[STD1]] (standard 1–3 bed).</p></div>"
       "<p><strong>Some septic systems use a pump to move effluent where gravity cannot, and when that pump stops, the system backs up or sounds an alarm.</strong> Express installs septic pumps for homes in Lee and Collier County. Pump installation is [[PUMP]].</p>"),
 sections=[
  ("Which systems have a pump",
   "<p>A pump is used when the tank sits lower than the drain field or the field is built up, for example in a raised mound system, so effluent has to be lifted and delivered. Southwest Florida's low, flat ground and high summer water table mean some drain fields are built up as raised mounds, and systems like that often use a pump to reach the field. If your system has a control panel or an alarm box on the wall or a post, it very likely has one.</p>"),
  ("Signs a septic pump may be failing",
   "<ul><li>The alarm light or horn on the control panel is on. See <a href='/septic-alarm-going-off/'>septic alarm going off</a>.</li>"
   "<li>Drains are slow or backing up and the tank is not full.</li>"
   "<li>The ground over the drain field is wet or smells.</li>"
   "<li>The pump runs constantly, or never seems to run.</li></ul>"
   "<p>These can also be signs of a full tank, a dirty outlet filter or a failing drain field, so a pump is not always the problem. Start with <a href='/gurgling-and-slow-drains/'>gurgling and slow drains</a>.</p>"),
  ("Before you call",
   "<ul><li>Do not open a tank or pump chamber and do not lean into it. Sewer gases are dangerous.</li>"
   "<li>Limit water use: skip laundry and long showers until we have looked.</li>"
   "<li>Take a photo of the alarm panel and any label on the pump or panel.</li>"
   "<li>Tell us when the system was last pumped, and whether the lids are buried. Locating and digging a buried lid is quoted on the call.</li></ul>"),
  ("Pump installation and pump-outs",
   "<p>A pump is a different job from pumping the tank. If your tank is also due, residential pumping starts at [[STD1]] for a standard 1–3 bedroom home. A <a href='/septic-tank-riser-installation/'>riser</a> ([[RISER]] each) makes the lid easy to reach for later work. For repairs beyond the pump, see <a href='/septic-repair/'>septic repair</a>; the work is quoted after we look at the system.</p>"),
  ("Not the same as lift station pumping",
   "<p>Pump installation is putting a pump in. <a href='/lift-station-pumping/'>Lift station pumping</a> is emptying a lift station. If you are not sure which you need, call (239) 451-3261 and describe what you see.</p>"),
 ],
 links=("<ul><li><a href='/septic-repair/'>Septic repair</a></li><li><a href='/septic-alarm-going-off/'>Septic alarm going off</a></li>"
        "<li><a href='/lift-station-pumping/'>Lift station pumping</a></li><li><a href='/septic-tank-riser-installation/'>Septic tank riser installation</a></li></ul>"),
 faq=[
  ("How much does septic pump installation cost?","Pump installation is [[PUMP]]. Call (239) 451-3261 to schedule or to ask about your setup."),
  ("How do I know if my septic pump has failed?","An alarm on the control panel, slow drains with a tank that is not full, a wet drain field area, or a pump that runs constantly or not at all are common signs. They can also be signs of another problem, so call and describe what you see."),
  ("Can I use my plumbing while the pump is down?","Limit water use until the system is looked at. Skip laundry and long showers. Do not open the tank or pump chamber."),
 ])
