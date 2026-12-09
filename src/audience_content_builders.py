"""Builder / contractor city pages. Express pumps tanks, locates lids and installs risers; it does not design or permit new systems."""
def _links(slug, city, extra=""):
  return ("<ul>"
   "<li><a href='/septic-service-for-builders-and-contractors/'>Septic service for builders and contractors</a></li>"
   "<li><a href='/septic-for-construction-sites/'>Septic pumping for construction sites</a></li>"
   f"<li><a href='/septic-for-property-managers-and-rentals-{slug}-fl/'>Property managers and rental owners in {city}</a></li>"
   f"<li><a href='/septic-tank-pumping-{slug}-fl/'>Septic tank pumping in {city}</a></li>"
   "<li><a href='/septic-tank-riser-installation-cost/'>What septic tank riser installation costs</a></li>"
   +extra+"</ul>")
PAGES={}

PAGES["Cape Coral"]=dict(
 title="Septic Pumping for Builders & Contractors in Cape Coral, FL | Express Septic",
 desc="Septic pumping and lid access for Cape Coral builders, remodelers and plumbers: North Cape lots still on septic, UEP sewer connections and tank abandonment, and turnover pump-outs. Call (239) 451-3261.",
 h1="Septic service for builders and contractors in Cape Coral, FL",
 svc="Septic pumping for builders and contractors in Cape Coral",
 lead=("<p><strong>Cape Coral issued 1,768 single-family home permits in the year ending June 2026 @lsi@, and the first question on every lot is whether the house will be on city sewer or on a tank.</strong> South of Pine Island Road the City's Utilities Extension Project has largely finished the job, and to the north it is still working @uep@. Express pumps tanks, finds lids and installs risers. This page is about where that work meets a builder's schedule.</p>"),
 sections=[
  ("Check sewer availability before you price the job",
   "<p>Florida's septic statute ties septic permits to whether a public sewer is \"available\", which it defines in part by whether a sewer line sits in a public easement or right-of-way that abuts the property line @stat@. In a city mid-rollout, two lots on the same block can answer differently depending on the project phase. The City's North 1 East construction is expected to finish around the end of 2027 @uepn1@. Confirm with the City before you promise a client a septic design or a sewer tap.</p>"),
  ("Additions and remodels on North Cape septic lots",
   "<p>The statute defines a \"bedroom\" by size, closet, exterior wall and egress @stat@, and a remodel that creates one is a conversation to have with the Department of Health before framing, not after. If your scope touches the tank or field, find them first. Locating the tank before demolition or a slab pour is safer than finding it with an excavator, and we can locate and open the lids so the plumber and the designer can see what is there. Locating and digging a buried lid is quoted on the call.</p>"),
  ("UEP connections and tank abandonment",
   "<p>Plumbers connecting a house to city sewer leave an old tank behind. Florida requires the tank to be abandoned within 90 days of connecting, and the Department of Health's process starts with a pump-out by a licensed septage hauler and goes on to crushing or collapsing and filling the tank @dohab@. We handle the pump-out and can note on the paperwork that it is for an abandonment if you tell us when you book. The rest is plumber or installer work.</p>"),
  ("Canal-front and low lots",
   "<p>Many Cape lots sit low beside canals that double as the city's drainage @fw@. A vacuum truck on soft ground is no joke in the rainy season, so tell us about swales, fences, culvert driveways and anything else that affects where we can set up. Keep fill, block and equipment off the area over the tank and field.</p>"),
  ("Turnover pump-outs",
   "<p>Florida does not allow a building on a septic system to be occupied until the Department of Health approves the final installation of the system @stat@. We are not part of that approval. Some builders, buyers and inspectors still ask for a clean tank at turnover, or want one pumped after a job where mud or debris could have reached it. Call with the date and we will schedule it. Ask about a <a href='/septic-tank-riser-installation-cost/'>riser</a> ([[RISER]] each) while the lid is open so the owner's first pump-out does not start with a shovel.</p>"),
 ],
 links=_links("cape-coral","Cape Coral"),
 srcs=["lsi","uep","uepn1","stat","dohab","fw"],
 faq=[
  ("Do you pump a new Cape Coral tank before the certificate of occupancy?","We are not aware of a state requirement to do so. The state requires Department of Health approval of the final septic installation before occupancy. Some builders and buyers ask for a pump-out at turnover, and we can schedule one. Call (239) 451-3261 with the date."),
  ("Can you locate the tank before we start an addition on a North Cape lot?","Yes. Give us the address and any permit drawing you have. Locating and digging a buried lid is quoted on the call."),
  ("We just connected a house to city sewer. Do you handle the old tank?","We pump it. The pump-out receipt goes to the health department as part of the abandonment, and crushing and filling the tank is done by a licensed installer or plumber."),
 ])

PAGES["Lehigh Acres"]=dict(
 title="Septic Pumping for Builders & Contractors in Lehigh Acres, FL | Express Septic",
 desc="Septic pumping, lid location and risers for Lehigh Acres builders and remodelers: well-and-septic lots, heavy new-home permitting, older 1960s-80s houses and rainy-season site access. Call (239) 451-3261.",
 h1="Septic service for builders and contractors in Lehigh Acres, FL",
 svc="Septic pumping for builders and contractors in Lehigh Acres",
 lead=("<p><strong>Lehigh Acres is where much of Lee County's new-home permitting lands: 3,155 single-family detached permits in the year ending June 2026, after more than 9,500 over 2022 through 2024 @lsi@.</strong> Most of those lots do not have sewer at the street, so a typical job here is a house, a well and a septic tank on the same lot. Express pumps tanks, finds lids and installs risers; the design and permit belong to your engineer and installer.</p>"),
 sections=[
  ("A tank and a well on every lot",
   "<p>FGUA reports about 10,420 wastewater customers in the community, against 32,879 permitted septic tanks counted by Lee County @fgua@ @leelehigh@. For new homes in unincorporated Lee County, the Department of Health requires the septic application to be designed by a Florida-licensed professional engineer, and nitrogen-reducing systems are required in mapped basin areas on lots of one acre or less where sewer is not available @dohnew@. Tell us what kind of system you have if it is anything other than a conventional tank.</p>"),
  ("Protect the field before the first delivery",
   "<p>Flat ground and the summer rainy season mean the drain field area stays soft longer than you expect. Mark the tank and field before fill, block and framing packages arrive, keep trucks and stockpiles off them, and do not cut a temporary road across the field. If you need the lids located before the crew starts, call us. Our <a href='/septic-for-construction-sites/'>construction sites page</a> covers job-site pumping.</p>"),
  ("Remodels and additions on 1960s to early 1980s houses",
   "<p>Lee County notes that many Lehigh Acres homes were built from the 1960s through the early 1980s @leelehigh@. Those houses have older tanks, often with buried lids and no drawing. Before you add a bath or a bedroom, find the tank, get it pumped and let the owner know what is under the yard. We can then look at the tank while it is open.</p>"),
  ("Hand the buyer a tank they can find",
   "<p>On spec and builder-owned houses, the buyer's first pump-out is usually years away, and by then the lid may be under sod. Ask us about <a href='/septic-tank-riser-installation-cost/'>6-inch risers</a> at [[RISER]] each at final, and give the buyer a sketch of the tank and field location with the closing documents.</p>"),
  ("Getting the truck to the lid in the rainy season",
   "<p>We pump with a 4,200-gallon vacuum truck, so the access path matters. Tell us about mud, fences, overhead work and any gate when you book, and have a contact who knows the lot. Soft ground is a reason to call before the visit, not after.</p>"),
 ],
 links=_links("lehigh-acres","Lehigh Acres"),
 srcs=["lsi","fgua","leelehigh","dohnew"],
 faq=[
  ("Do you design or permit new septic systems in Lehigh Acres?","No. We pump tanks, locate lids and install risers. Design and permitting go through your engineer and the Department of Health. Ask them first, then call us when the tank needs service."),
  ("Can you pump a tank on a lot where the house has been sitting finished?","Yes. Tell us the address and the situation when you call, and we will schedule it. Pricing starts at [[STD1]] for a standard 1–3 bedroom home."),
  ("How soon can you reach a Lehigh Acres job site?","It depends on the day's schedule. For a backup call (239) 451-3261 any hour. Lehigh Acres is east of Fort Myers, and a travel fee of [[TRAVEL]] applies for jobs more than [[TRAVEL_MIN]] minutes from our base in Estero."),
 ])

PAGES["Fort Myers"]=dict(
 title="Septic Pumping for Builders & Contractors in Fort Myers, FL | Express Septic",
 desc="Septic pumping and lid location for Fort Myers builders, remodelers and plumbers: older South Fort Myers lots, post-Ian repairs and rebuilds, and city vs. county jurisdiction. Call (239) 451-3261.",
 h1="Septic service for builders and contractors in Fort Myers, FL",
 svc="Septic pumping for builders and contractors in Fort Myers",
 lead=("<p><strong>Inside the City of Fort Myers, new single-family permitting is modest: 141 permits in the year ending June 2026, compared with 5,021 in unincorporated Lee County @lsi@.</strong> A lot of Fort Myers work is infill, rebuilding and remodeling, often on older properties where the septic tank is somewhere under the yard and nobody has a drawing.</p>"),
 sections=[
  ("Know which jurisdiction you are in",
   "<p>A Fort Myers address can be in the city or in unincorporated Lee County. The City of Fort Myers runs utilities inside city limits @fmcity@, while some areas outside are on Lee County Utilities @lcu@ and many homes still use septic. Your permit path and the sewer question both follow from that. For a new septic system in unincorporated Lee County, the Department of Health requires an engineer-designed application @dohnew@.</p>"),
  ("Teardowns, rebuilds and raised houses",
   "<p>Hurricane Ian in September 2022 flooded many Lee County neighborhoods, and rebuilding and repair work has followed. On a rebuild, the old tank and field are still on the lot. Locate them before demolition and before the equipment arrives. A tank that took flood water is worth pumping and looking at; our <a href='/hurricane-and-flood-septic-prep/'>hurricane and flood septic guide</a> lists what to check.</p>"),
  ("McGregor, Iona and Cypress Lake lots",
   "<p>South Fort Myers grew over several decades, and sewer service is a patchwork. Many older homes off McGregor Boulevard, Iona and Cypress Lake still use septic, with tanks that can be small by today's standards. If your addition adds a bedroom or a lot of fixtures, ask the Department of Health how that interacts with the existing system before you frame. The statute defines a bedroom by size, closet, exterior wall and egress @stat@.</p>"),
  ("Riverside and creekside sites",
   "<p>Near the Caloosahatchee, Hendry Creek and Estero Bay the ground is sandy with a shallow water table. Heavy equipment on saturated ground damages fields and drive lines, so keep it off the area above the tank and field and pump before a long wet stretch if the system will see heavy use during construction.</p>"),
  ("Pump-outs for plumbers and GCs",
   "<p>If a plumber needs a tank pumped to work on a line, or an owner wants one cleaned out at turnover, call (239) 451-3261 with the address and the date. If the lid is buried, locating and digging is quoted on the call, and a <a href='/septic-tank-riser-installation-cost/'>riser</a> ([[RISER]] each) makes it easier next time.</p>"),
 ],
 links=_links("fort-myers","Fort Myers"),
 srcs=["lsi","fmcity","lcu","dohnew","stat"],
 faq=[
  ("Do you serve unincorporated areas with a Fort Myers address?","Yes, including South Fort Myers, Tice and Fort Myers Shores, plus the city itself."),
  ("Can you find the tank on an older Fort Myers lot before demolition?","Yes. Give us the address and any drawing, invoice or permit record you have. Locating and digging a buried lid is quoted on the call."),
  ("What does pumping cost for a job-site tank?","Residential pumping starts at [[STD1]] for a standard 1–3 bedroom home. Other sizes and conditions are quoted on the call. After-hours service is [[AH_RANGE]]."),
 ])

PAGES["Naples"]=dict(
 title="Septic Pumping for Builders & Contractors in Naples, FL | Express Septic",
 desc="Septic pumping, lid location and risers for Naples builders and contractors: Golden Gate Estates new construction, acreage access, raised mound drain fields and rainy-season staging. Call (239) 451-3261.",
 h1="Septic service for builders and contractors in Naples, FL",
 svc="Septic pumping for builders and contractors in Naples",
 lead=("<p><strong>Golden Gate Estates was the top Collier County community for new single-family permits in the year ending June 2026, with 481 @lsi@.</strong> There is no central sewer in most of the Estates, so each of those homes is a well and a septic tank on its own acreage. If you build or remodel in the Naples area outside the sewer lines, the tank is part of the job.</p>"),
 sections=[
  ("Building in the Estates means a tank on every lot",
   "<p>Every Estates home's tank and drain field carry the full load. The area is low and flat, and the water table rises close to the surface in the summer rainy season, which is why many Estates drain fields are built up as raised mounds. If you are framing a house here, the mound and the tank location are fixed constraints for the rest of the site: pool, driveway, outbuildings and landscaping. Mark them before anyone mobilizes.</p>"),
  ("Big lots, long driveways, lids far from the house",
   "<p>Large lots mean long runs for a vacuum hose, and lids can be a long way from the house. Tell us about gates, soft ground, culverts and overhead lines when you book, and give us a sketch of where the lid is. If the lid is buried, locating and digging it is quoted on the call.</p>"),
  ("The occupancy rule",
   "<p>Under Florida law, a building on a septic system cannot be occupied until the Department of Health approves the final installation of the system @stat@. We are not part of that approval, but it is the reason a tank should be in working order, with its lids accessible, by the time the house is finished. If your inspector or buyer asks for a clean tank at turnover, call us with the date.</p>"),
  ("Give the owner a lid they can find",
   "<p>On a multi-acre lot, a buried lid is easy to lose. At turnover, a <a href='/septic-tank-riser-installation-cost/'>6-inch riser</a> ([[RISER]] each) brings the lid up to ground level and gives the next pumper something to see. Leave the owner a sketch with the closing documents.</p>"),
  ("Remodels in Naples and North Naples",
   "<p>Where a Naples-area property is on sewer, city sewer and Collier County sewer are different programs, so confirm which utility serves the address. Where a home outside the sewer lines is being added to, find the tank first, get it pumped and let the designer see the lids. See also <a href='/septic-tank-pumping-north-naples-fl/'>North Naples</a>.</p>"),
 ],
 links=_links("naples","Naples"),
 srcs=["lsi","stat"],
 faq=[
  ("Do you pump new-construction tanks in Golden Gate Estates?","Yes. Call (239) 451-3261 with the address and the date you need. Pricing starts at [[STD1]] for a standard 1–3 bedroom home, and larger tanks and conditions are quoted on the call."),
  ("Is there a travel fee for jobs in the Estates?","A travel fee of [[TRAVEL]] applies for jobs more than [[TRAVEL_MIN]] minutes from our base in Estero. Tell us the address and we will tell you whether it applies before we schedule."),
  ("Can you help locate a lid before the pool crew starts?","Yes. Call before excavation begins. Locating and digging is quoted on the call, and our <a href='/septic-for-landscapers-and-pool-builders/'>landscapers and pool builders page</a> covers the same ground."),
 ])

PAGES["Bonita Springs"]=dict(
 title="Septic Pumping for Builders & Contractors in Bonita Springs, FL | Express Septic",
 desc="Septic pumping for Bonita Springs plumbers, builders and remodelers: Bonita Springs Utilities sewer conversions and the tank abandonment steps, plus older lots east of I-75. Call (239) 451-3261.",
 h1="Septic service for builders and contractors in Bonita Springs, FL",
 svc="Septic pumping for builders and contractors in Bonita Springs",
 lead=("<p><strong>For contractors in Bonita Springs, the busiest septic job is often the one that makes a tank obsolete: the sewer hookup.</strong> The City issued 202 single-family permits in the year ending June 2026 @lsi@, and Bonita Springs Utilities is converting whole neighborhoods from septic to sewer. A plumber who connects a house leaves a tank behind, and that tank has a legal end-of-life process.</p>"),
 sections=[
  ("Where conversions are happening",
   "<p>The City and Bonita Springs Utilities (BSU) are converting neighborhoods including Sun Village Estates and the Lake of Sans Souci, partly to cut nutrients reaching groundwater and the Imperial River @bsu@. Once sewer is available, BSU says connection is required within one year @bsufaq@. Those hookups are the work this page is for.</p>"),
  ("The abandonment sequence, step by step",
   "<p>The Department of Health in Lee County lays it out @dohab@, and the rule is Florida Administrative Code 64E-6.011 @fac@:</p>"
   "<ol><li>Apply for the abandonment permit (listed at $100 at the time of writing).</li>"
   "<li>Have the tank pumped out by a licensed septage hauler and keep the receipt.</li>"
   "<li>Crush or collapse the tank so it cannot hold water. Only the owner (if living there), a licensed septic installer or a licensed plumbing contractor may do this.</li>"
   "<li>Fill the remaining hole with clean sand or other suitable material, then grade and stake the site.</li>"
   "<li>Send the receipt to the health department and request the inspection.</li></ol>"
   "<p>The whole thing has to be done within 90 days of connecting to sewer. We do step 2. Tell us it is for an abandonment when you book so the paperwork matches.</p>"),
  ("Older homes and larger lots east of I-75",
   "<p>Not all of Bonita Springs is in a conversion area. Older neighborhoods and larger lots east of I-75 still use septic tanks. Remodels there are ordinary septic jobs: find the tank before demolition, pump it before heavy work nearby and keep trucks off the field.</p>"),
  ("Schedule the pump-out into the plumber's job",
   "<p>The cleanest way to avoid a missed deadline is to book the pump-out while the connection is scheduled. Call (239) 451-3261 with the address and the target date. We are based next door in Estero, so Bonita Springs addresses are close to base.</p>"),
 ],
 links=_links("bonita-springs","Bonita Springs",
   "<li><a href='/septic-for-landscapers-and-pool-builders/'>Septic for landscapers and pool builders</a></li>"),
 srcs=["lsi","bsu","bsufaq","dohab","fac"],
 faq=[
  ("Who can crush and fill the old tank?","According to the Department of Health in Lee County, only the owner (if living in the residence), a licensed septic installer or a licensed plumbing contractor can crush or collapse the tank. Express does the pump-out."),
  ("How long do we have to abandon the tank after connecting to sewer?","Within 90 days of connecting, per the Department of Health and Florida Administrative Code 64E-6.011."),
  ("Do you give a receipt for the pump-out?","Ask when you book and say it is for an abandonment. The health department asks for the pump-out receipt as part of its process."),
 ])

PAGES["Estero"]=dict(
 title="Septic Pumping for Builders & Contractors in Estero, FL | Express Septic",
 desc="Septic pumping for Estero builders, remodelers and plumbers from a company based in Estero: Village sewer conversions, infill and remodels east of I-75, and tank abandonment pump-outs. Call (239) 451-3261.",
 h1="Septic service for builders and contractors in Estero, FL",
 svc="Septic pumping for builders and contractors in Estero",
 lead=("<p><strong>New single-family building in the Village of Estero has slowed sharply: 32 permits in the year ending June 2026, down about 73 percent from the year before @lsi@.</strong> The septic work for contractors here is mostly infill, remodels and the conversion of existing homes from tanks to sewer, and Express is based in Estero, so we are close to most of it.</p>"),
 sections=[
  ("The Village's sewer program creates the work",
   "<p>The Village of Estero is moving properties from septic to Lee County Utilities sewer through its septic-to-sewer program, aimed in part at protecting the Estero River @estero@. Early phases include package-plant communities and the Broadway Avenue areas, and the Village treats connection as mandatory once sewer reaches a property @esterotoday@. Plumbers and utility contractors connecting those houses finish with a tank that needs to be pumped and taken out of service.</p>"),
  ("What we do on an abandonment",
   "<p>We pump the tank, which is the step that must be done by a licensed septage hauler before the tank is crushed and filled @dohab@. The rest is for the owner, a licensed septic installer or a licensed plumbing contractor. Tell us at booking that it is an abandonment. The details are on our <a href='/septic-service-for-builders-and-contractors-bonita-springs-fl/'>Bonita Springs contractor page</a>, where the same process is laid out step by step.</p>"),
  ("Remodels east of I-75",
   "<p>East of I-75 and out toward Corkscrew Road, lots are larger and many homes are on wells and septic. When a remodel or addition goes in there, locate the tank first, pump it if it is due and keep staging off the field. Long driveways and gates are common; tell us about them at booking.</p>"),
  ("Close to base",
   "<p>The truck starts its day in Estero, so contractors working in the Village are within our normal service area with no travel fee. If a plumber has a connection scheduled for Monday morning, call ahead with the address and the date, and we will see what the schedule allows.</p>"),
  ("Risers for homeowners who stay on septic",
   "<p>Plenty of Estero homes will remain on septic for years. A <a href='/septic-tank-riser-installation-cost/'>6-inch riser</a> ([[RISER]] each) installed during a remodel makes the next pump-out easier, because the lid is already at ground level.</p>"),
 ],
 links=_links("estero","Estero"),
 srcs=["lsi","estero","esterotoday","dohab"],
 faq=[
  ("Do you design or install new septic systems?","No. We pump tanks, locate lids and install risers. For new systems, contact an engineer and the Department of Health."),
  ("Is there a travel fee for jobs inside the Village of Estero?","No. The [[TRAVEL]] travel fee only applies to jobs more than [[TRAVEL_MIN]] minutes from our base, and our base is in Estero."),
  ("When the Village connects a house, who handles the old tank?","The owner is responsible for abandoning the old tank within 90 days of connection. We pump it; a licensed installer or plumber crushes and fills it."),
 ])
