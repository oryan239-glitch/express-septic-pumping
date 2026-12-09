"""Property manager / rental owner city pages. Each city has its own facts and angle."""
def _links(slug, city, extra=""):
  return ("<ul>"
   "<li><a href='/septic-for-property-managers-and-hoas/'>Septic service for property managers and HOAs</a></li>"
   "<li><a href='/septic-for-landlords-and-short-term-rentals/'>Septic care for landlords and Airbnb hosts</a></li>"
   f"<li><a href='/septic-service-for-builders-and-contractors-{slug}-fl/'>Builders and contractors in {city}</a></li>"
   f"<li><a href='/septic-tank-pumping-{slug}-fl/'>Septic tank pumping in {city}</a></li>"
   "<li><a href='/septic-risers-for-rentals-and-property-managers/'>Septic risers for rentals and property managers</a></li>"
   +extra+"</ul>")
PAGES={}

PAGES["Cape Coral"]=dict(
 title="Septic Service for Property Managers & Rental Owners in Cape Coral, FL | Express Septic",
 desc="Septic pumping for Cape Coral rental owners and property managers: North Cape tanks, canal-front vacation rentals, the 2026 city rental registration and the UEP sewer rollout. Pumping from [[STD1]]. (239) 451-3261.",
 h1="Septic service for property managers and rental owners in Cape Coral, FL",
 svc="Septic pumping for property managers and rental owners in Cape Coral",
 lead=("<p><strong>Cape Coral was laid out as a grid of lots and canals, and much of the North Cape still runs on septic tanks while the City's Utilities Extension Project works north @uep@.</strong> "
       "If you manage or own rentals here, the first job is simple to say and easy to skip: know which of your addresses are on a tank, and when each one was last pumped. Residential pumping starts at [[STD1]] (standard 1–3 bed).</p>"),
 sections=[
  ("Which of your Cape Coral rentals are on septic?",
   "<p>The City reports that it has extended water and sewer to nearly all of Cape Coral south of Pine Island Road and is now working north, with North 1 East construction expected to finish around the end of 2027 @uepn1@. For a manager with a mixed portfolio, the street is the first sorting tool: a rental in the south Cape is likely on city sewer, while a North Cape rental may still have a tank and drain field.</p>"
   "<p>Do not guess from the map in your head. Check the utility account, or call the City's Customer Billing Services at (239) 242-3853 @uepn1@, and write the answer into the property file next to the unit.</p>"),
  ("The 2026 rental registration is a good moment to build the septic file",
   "<p>Since January 1, 2026, every residential rental in Cape Coral has to be registered with the City each year: $35 per property for long-term rentals and $350 per property for short-term rentals (six months or less). The City also lists a six-night minimum stay for short-term rentals @ccrent@. Registration is its own process and not a septic rule, but you are already gathering an address, an owner contact and a manager contact for every unit.</p>"
   "<p>Put four septic lines beside them: tank on septic or sewer, last pump-out date, where the lid is, and whether a riser is installed. A manager who changes, or an owner who sells, then hands over a file that answers the first question a pumper asks.</p>"),
  ("Vacation-rental weeks on a canal-front tank",
   "<p>A house that sleeps a full group for a week puts more water through its tank than the bedroom count suggests. The EPA's general range for household tanks is every 3 to 5 years @epa@, and that is a starting point, not a promise. Track how busy the rental really is and shorten the interval if it stays full.</p>"
   "<p>On canal lots the stakes are not only the yard. The City notes that failed septic effluent can flow into groundwater and canals @uep@. A guest rule card with three lines (no wipes, no grease, call the host if a drain slows) costs nothing and keeps the tank out of trouble.</p>"),
  ("Low, flat ground and the summer rains",
   "<p>Cape Coral's canals double as its drainage system, and the city sits low enough that the canal network is built around moving rainwater @fw@. After a heavy summer storm, a slow drain at a North Cape rental can mean a full tank sitting in saturated ground. Pumping before the rainy season gives the tank more room, which is why we suggest putting the pump date on the spring checklist for every septic address.</p>"),
  ("When a North Cape rental connects to city sewer",
   "<p>Once a property connects, the old tank has to be taken out of service within 90 days, and the Department of Health's abandonment steps begin with a pump-out by a licensed septage hauler @dohab@. If you are managing that switch for an owner, tell us it is for an abandonment when you book, because the health department asks for the pump-out receipt. Crushing or collapsing the tank and filling it is separate work done by the owner (if living there), a licensed septic installer or a licensed plumbing contractor.</p>"),
 ],
 links=_links("cape-coral","Cape Coral"),
 srcs=["uep","uepn1","ccrent","fw","dohab","epa"],
 faq=[
  ("How do I tell whether a Cape Coral rental is on septic or city sewer?","Look at the utility bills for a sewer charge. If you do not pay one, or the property is in the North Cape, ask the City's Customer Billing Services at (239) 242-3853 about the Utilities Extension Project status of that street. Many North Cape homes still use septic tanks."),
  ("A guest reported a backup at a North Cape vacation rental. What now?","Ask them to stop running water and call (239) 451-3261. We are open 24 hours, and after-hours pumping is [[AH_RANGE]]. Use the phone, not the request form, for an active backup."),
  ("There is no pump record for a Cape Coral rental I just took over. Where do I start?","Schedule a pump-out so you have a date. If you want a written look at the system as well, a septic inspection with pump-out is [[INSPECT]]."),
 ])

PAGES["Lehigh Acres"]=dict(
 title="Septic Service for Property Managers & Rental Owners in Lehigh Acres, FL | Express Septic",
 desc="Septic pumping for Lehigh Acres landlords and property managers: well-and-septic rentals, older tanks, and a community where most homes are not on sewer. Pumping from [[STD1]]. Call (239) 451-3261.",
 h1="Septic service for property managers and rental owners in Lehigh Acres, FL",
 svc="Septic pumping for property managers and rental owners in Lehigh Acres",
 lead=("<p><strong>In Lehigh Acres, a rental on septic is the normal case, not the exception.</strong> FGUA reports about 10,420 wastewater customers here, while Lee County has counted 32,879 permitted septic tanks @fgua@ @leelehigh@. If you collect rent on houses in Lehigh, plan on the tank being part of what you maintain.</p>"),
 sections=[
  ("Older houses, older tanks, unknown history",
   "<p>Lee County notes that many Lehigh Acres homes were built from the 1960s through the early 1980s @leelehigh@. A rental that old may have changed hands several times with nothing in the file about the tank. Treat a missing pump date as overdue. A pump-out gives you a date, and a septic inspection with pump-out ([[INSPECT]]) gives you a written look at what is down there.</p>"),
  ("Well on one side, tank on the other",
   "<p>Most Lehigh lots have a private well and a septic tank on the same piece of ground, so tenants who run laundry all day or leave a leaking toilet running are loading the tank and the drain field together. Ask tenants to keep vehicles, sheds and storage off the area over the tank and field, and to report slow drains the first time they notice one.</p>"),
  ("Sewer is not coming to every street",
   "<p>FGUA serves part of the community, and the rest relies on tanks @fgua@. Do not tell an owner that sewer is on the way because a neighbor heard it. Ask FGUA about the specific street, and until a connection date is in writing, keep the tank on a pumping schedule.</p>"),
  ("New houses are going up on septic here too",
   "<p>Lee County permitted 3,155 new single-family detached homes in Lehigh Acres in the year ending June 2026 @lsi@. If you buy or build a rental in Lehigh, the tank may be new, but the maintenance clock starts on day one. Ask for the tank location and the permit paperwork at closing, and put the first pump date on the calendar from the start.</p>"),
  ("Turnover checklist for a long-term lease",
   "<p>At move-out, note the date of the last pump-out, whether any tenant reported gurgling or slow drains, and whether the lid is buried. If every service call starts with a shovel, a <a href='/septic-tank-riser-installation/'>6-inch riser</a> ([[RISER]] each) is a simple fix to schedule between tenants.</p>"),
 ],
 links=_links("lehigh-acres","Lehigh Acres"),
 srcs=["fgua","leelehigh","lsi","epa"],
 faq=[
  ("How often should a Lehigh Acres rental be pumped?","The EPA's general range is every 3 to 5 years for household tanks. A rental with more occupants than the home was sized for can need it sooner, and a house with no pump record should be pumped first so you have a date."),
  ("Can you set up a pump schedule for several Lehigh Acres rentals?","Yes. Call (239) 451-3261 with the addresses and the last service dates you have, and we can set a schedule that you track."),
  ("My tenant says the yard is soggy near the tank. Is that a drain field failure?","Not necessarily. A full tank or a dirty outlet filter can leave a yard wet. We start by looking at the tank, and any drain field work is quoted only after we inspect. See <a href='/wet-spots-green-grass-over-drain-field/'>wet spots and green grass</a>."),
 ])

PAGES["Fort Myers"]=dict(
 title="Septic Service for Property Managers & Rental Owners in Fort Myers, FL | Express Septic",
 desc="Septic pumping for Fort Myers property managers and rental owners: city vs. county addresses, older rentals off McGregor and Iona, riverside units and post-Ian properties. Pumping from [[STD1]]. (239) 451-3261.",
 h1="Septic service for property managers and rental owners in Fort Myers, FL",
 svc="Septic pumping for property managers and rental owners in Fort Myers",
 lead=("<p><strong>A Fort Myers mailing address does not tell you whether a rental is on sewer or a tank.</strong> It can mean the City of Fort Myers or unincorporated Lee County, and the answer can change from one street to the next. For a manager, the first step with every Fort Myers unit is to find out which side of that line it is on.</p>"),
 sections=[
  ("Sort your Fort Myers units by utility, not by address",
   "<p>The City of Fort Myers runs utilities inside city limits @fmcity@. Outside them, some areas are on Lee County Utilities @lcu@, and many homes still use septic. The quick check is the bill: if a unit gets no sewer charge from the city or the county, it very likely has a tank. Do that once for the whole portfolio, then put the result in the file.</p>"),
  ("Older rentals off McGregor, Iona and Cypress Lake",
   "<p>South Fort Myers grew over several decades, so sewer service is a patchwork, and many older homes off McGregor Boulevard, Iona and Cypress Lake still use septic. Tanks from that era can be small by today's standards, which means they fill faster when a rental has more people in it than the original owners had. Our <a href='/septic-tank-pumping-south-fort-myers-fl/'>South Fort Myers page</a> has more on the area.</p>"),
  ("Riverside and creekside units",
   "<p>Units near the Caloosahatchee, Hendry Creek and Estero Bay sit on sandy soil with a shallow water table. After heavy summer rain or high water on the river, slow drains are a common sign that the system is struggling, so tenants in those units should know to report them early. Pumping before the rainy season gives the tank more room.</p>"),
  ("After Hurricane Ian, ask about the tank",
   "<p>Hurricane Ian in September 2022 flooded neighborhoods across Lee County, and many houses have since been repaired, rebuilt or sold. If you are taking over a rental that went through a flood, ask what happened to the tank and field, and pump and look at it before the next tenant moves in. Our <a href='/hurricane-and-flood-septic-prep/'>hurricane and flood septic guide</a> covers what to check.</p>"),
  ("Duplexes and small multi-unit buildings",
   "<p>Some small multi-unit buildings share one tank, and others have more than one. Tell us the unit count and what you can see on the lot when you call, and we will work out the tank layout when we open the lids. Put every lid location in your file the first time.</p>"),
 ],
 links=_links("fort-myers","Fort Myers"),
 srcs=["fmcity","lcu","epa"],
 faq=[
  ("Which Fort Myers rentals do you serve?","Homes and businesses in the city and in the unincorporated Lee County areas that use a Fort Myers address, including South Fort Myers, Tice and Fort Myers Shores."),
  ("What does a pump-out cost for a Fort Myers rental?","Residential pumping starts at [[STD1]] (standard 1–3 bed). An after-hours backup is [[AH_RANGE]]. A travel fee of [[TRAVEL]] applies more than [[TRAVEL_MIN]] minutes from our base in Estero."),
  ("A tenant reports gurgling drains and a smell outside. Who do I call?","Call (239) 451-3261 any time. We are open 24 hours. Ask the tenant to limit water use until we arrive, and see <a href='/sewage-smell-in-yard-or-house/'>sewage smell in the yard or house</a> for what to look for."),
 ])

PAGES["Naples"]=dict(
 title="Septic Service for Property Managers & Rental Owners in Naples, FL | Express Septic",
 desc="Septic pumping for Naples-area rental owners and property managers: winter-season rentals, snowbird owners, Golden Gate Estates acreage and city vs. county sewer. Pumping from [[STD1]]. Call (239) 451-3261.",
 h1="Septic service for property managers and rental owners in Naples, FL",
 svc="Septic pumping for property managers and rental owners in Naples",
 lead=("<p><strong>Naples rentals run on a seasonal calendar, and the tank has to be ready before the season starts.</strong> Many Naples-area homes outside central sewer, including Golden Gate Estates and other larger-lot areas, use septic systems. If you manage winter-season rentals or look after a snowbird owner's house, the best time to find out the state of the tank is before the guests arrive.</p>"),
 sections=[
  ("Pump before the season, not during it",
   "<p>Winter is the busy stretch for Naples rentals, and a backup in the middle of a booked month is the most expensive time to learn the tank was overdue. Put a pump-date check on your fall calendar for every septic address. A house that sat empty all summer is also worth a look before a full house of guests arrives; our <a href='/snowbird-seasonal-septic/'>snowbird and seasonal septic page</a> explains why.</p>"),
  ("Golden Gate Estates and other acreage rentals",
   "<p>There is no central sewer in most of Golden Gate Estates, so every home's tank and drain field carry the full load, and the area is low and flat enough that many Estates drain fields are built up as raised mounds. For a manager, the practical points are access: long driveways, gates, soft ground and lids that can be a long way from the house. Put gate codes and a lid sketch in the file, and tell us when you book if the lot has a guest house or other second dwelling.</p>"),
  ("City sewer and county sewer are not the same thing",
   "<p>Inside Naples, the question is which utility serves the address. City sewer and Collier County sewer are different programs, so ask the owner or the utility rather than assuming. If a unit pays no sewer bill, treat it as a septic address and schedule accordingly.</p>"),
  ("Absentee owners and local contacts",
   "<p>Many Naples owners live elsewhere for part of the year. Whoever is the local contact needs to be able to meet the truck, or leave access, and to authorize the visit. Decide in advance who that is for each address and keep the number in the same file as the pump date.</p>"),
  ("What to tell guests",
   "<p>Short-stay guests do not know the house is on a tank. Three lines on a card by the toilet cover it: no wipes, no grease down the sink, and text the host if a drain runs slow. Our <a href='/septic-for-landlords-and-short-term-rentals/'>landlords and Airbnb hosts page</a> has the longer version.</p>"),
 ],
 links=_links("naples","Naples"),
 srcs=["epa"],
 faq=[
  ("Do you pump Naples rentals before the winter season?","Yes. Call (239) 451-3261 with the address and, if you know it, the last pump date. For routine pumping you can also <a href='/contact/#quote'>send a request</a>, and we confirm the time."),
  ("Where are the lids on a Golden Gate Estates lot?","They vary, and on a large lot they can be far from the house. An old invoice, a permit drawing or a photo helps. If the lid is buried, locating and digging it is quoted on the call, and a riser ([[RISER]] each) keeps the next visit from starting with a shovel."),
  ("Do you serve North Naples as well?","Yes. See <a href='/septic-tank-pumping-north-naples-fl/'>septic tank pumping in North Naples</a> and <a href='/septic-tank-pumping-naples-fl/'>septic tank pumping in Naples</a>."),
 ])

PAGES["Bonita Springs"]=dict(
 title="Septic Service for Property Managers & Rental Owners in Bonita Springs, FL | Express Septic",
 desc="Septic pumping for Bonita Springs rental owners and property managers: neighborhoods converting to Bonita Springs Utilities sewer, tank abandonment after hookup, and older homes east of I-75. From [[STD1]]. (239) 451-3261.",
 h1="Septic service for property managers and rental owners in Bonita Springs, FL",
 svc="Septic pumping for property managers and rental owners in Bonita Springs",
 lead=("<p><strong>In Bonita Springs, the useful question for a rental owner is not just \"septic or sewer?\" but \"is sewer coming to this street, and what happens to the tank when it does?\"</strong> Bonita Springs Utilities (BSU) is converting some neighborhoods from septic to sewer, so two rentals in the same city can be in very different situations. We are based next door in Estero.</p>"),
 sections=[
  ("Conversion is happening street by street",
   "<p>The City and BSU are converting neighborhoods from septic to sewer, including Sun Village Estates and the Lake of Sans Souci, partly to cut nutrients reaching groundwater and the Imperial River @bsu@. Once sewer is available, BSU's FAQ says connection is required within one year @bsufaq@. If you own a rental in one of those areas, expect a notice, a cost and a deadline, and keep pumping the tank until the day you connect.</p>"),
  ("What happens to the old tank after hookup",
   "<p>The Department of Health requires the old system to be taken out of service within 90 days of connecting to sewer. The process starts with an abandonment permit, then a pump-out by a licensed septage hauler, with the receipt going to the health department, then the tank is crushed or collapsed and filled @dohab@. Pumping is the step we do. The crush-and-fill step is done by the owner (if living there), a licensed septic installer or a licensed plumbing contractor. Tell us it is for an abandonment when you book so the receipt works for you.</p>"),
  ("Homes still on tanks: older neighborhoods and larger lots east of I-75",
   "<p>Plenty of Bonita Springs rentals are not in a conversion area and still depend on a tank. Older neighborhoods and larger lots east of I-75 are the usual places. For those, the plan is ordinary: a pump date on the calendar, a lid location in the file, and a call at the first slow drain.</p>"),
  ("Short distance, quick response",
   "<p>Bonita Springs borders Estero to the south, so most addresses are close to our base. If a tenant calls at night with a backup, you can call (239) 451-3261 any hour; after-hours pumping is [[AH_RANGE]]. Keep that number where your tenant or guest can find it, ideally with the house rules.</p>"),
 ],
 links=_links("bonita-springs","Bonita Springs",
   "<li><a href='/grease-trap-pumping-bonita-springs-fl/'>Grease trap pumping in Bonita Springs</a></li>"),
 srcs=["bsu","bsufaq","dohab","fac"],
 faq=[
  ("My rental's neighborhood is getting sewer. Do I still need pumping?","Until the property is connected, yes. The tank keeps working until the switch, so keep it pumped. After connection, the old tank has to be abandoned within 90 days, and a pump-out is the first step."),
  ("Who handles the sewer connection in Bonita Springs?","Bonita Springs Utilities handles sewer service and connection. Contact BSU about your street, then the health department about the abandonment permit."),
  ("Can I use the pump-out receipt for the county abandonment paperwork?","The health department asks for the receipt from a licensed septage hauler as part of the abandonment. Tell us the pump-out is for an abandonment when you book so it is documented that way."),
 ])

PAGES["Estero"]=dict(
 title="Septic Service for Property Managers & Rental Owners in Estero, FL | Express Septic",
 desc="Septic pumping for Estero rental owners and property managers from a company based in Estero: Village septic-to-sewer program, rural lots east of I-75 and seasonal owners. Pumping from [[STD1]]. (239) 451-3261.",
 h1="Septic service for property managers and rental owners in Estero, FL",
 svc="Septic pumping for property managers and rental owners in Estero",
 lead=("<p><strong>Express is based in Estero, at 23357 Olde Meadowbrook Circle, so this is the market where a rental owner can reach us fastest.</strong> Estero is not uniformly on septic or on sewer, and the Village is moving properties from tanks to Lee County Utilities sewer in phases, so the status of each rental matters.</p>"),
 sections=[
  ("The Village's septic-to-sewer program and your rental",
   "<p>The Village of Estero is converting properties to Lee County Utilities sewer, aimed in part at protecting the Estero River @estero@. Early phases include package-plant communities and the Broadway Avenue areas, and the Village treats connection as mandatory once sewer reaches a property @esterotoday@. An owner who gets a notice should read it right away, since the connection and the old tank are the owner's responsibility, not the tenant's.</p>"),
  ("Until sewer reaches the street, the tank still works",
   "<p>Keep pumping on schedule until the property is connected. When it is, the tank has to be taken out of service, and that begins with a pump-out by a licensed septage hauler @dohab@. We pump; tell us it is for an abandonment when you book.</p>"),
  ("Rural lots east of I-75",
   "<p>East of I-75 and out along Corkscrew Road, lots get larger, driveways get longer and lids can be far from the house. Homes in that area are on private wells and septic in many cases, so the drain field and the water supply share ground. Give the truck gate codes, tell us about animals and fences, and leave a contact who can meet us if the tenant is not home.</p>"),
  ("Seasonal tenants, seasonal owners",
   "<p>Estero fills up in winter and thins out in summer. A rental that sits quiet for months and then gets a full house deserves a pump-date check before the first guests land. See the <a href='/snowbird-seasonal-septic/'>seasonal septic page</a> for the reasoning.</p>"),
  ("Why a local base matters to a manager",
   "<p>Our crew starts from Estero, so most Estero rentals are well inside the 30-minute travel range, with no travel fee. For a backup, the tenant or you can call (239) 451-3261 any hour, and we can often reach a routine job the same day when the schedule allows.</p>"),
 ],
 links=_links("estero","Estero"),
 srcs=["estero","esterotoday","dohab"],
 faq=[
  ("Is Estero switching from septic to sewer?","In parts of Estero, yes, over time. The Village of Estero is converting properties in phases. Until sewer reaches your street and you connect, keep the tank pumped on schedule."),
  ("Do you charge a travel fee in Estero?","No. The travel fee of [[TRAVEL]] applies only to jobs more than [[TRAVEL_MIN]] minutes from our base, and our base is in Estero."),
  ("I own a rental east of I-75 and cannot find the lid. What should I do?","Call us with what you know. Locating and digging a buried lid is quoted on the call. Once it is open, ask about a riser ([[RISER]] each) so the next visit does not start with a shovel."),
 ])
