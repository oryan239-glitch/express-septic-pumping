from .common import a, LABEL, FAQ, SDS, EPA_FS, PRODUCT, POISON

NC_D = "https://www.dph.ncdhhs.gov/programs/environmental-health/site-water-protection-branch/site-wastewater-program/nc-homeowners-caring-your-septic-system"
NC_X = "https://content.ces.ncsu.edu/septic-systems-and-their-maintenance"
ND_G = "https://deq.nd.gov/publications/WQ/3_WM/NPS/SWCBinder/SepticSys/Homeowner_SepticSystemGuide.pdf"
ND_F = "https://www.ag.ndsu.edu/news/newsreleases/2010/sept-20-2010/precautions-can-prevent-frozen-septic-systems"
OH_H = "https://odh.ohio.gov/know-our-programs/sewage-treatment-systems/INFORMATION-FOR-HOMEOWNERS/sts-systems-and-maintenance"
OH_R = "https://codes.ohio.gov/ohio-administrative-code/rule-3701-29-19"
OH_E = "https://epa.ohio.gov/divisions-and-offices/surface-water/permitting/discharging-household-sewage-treatment-systems-general-permits"
OH_N = "https://dam.assets.ohio.gov/image/upload/epa.ohio.gov/Portals/35/permits/Household_Sewage_Treatment_Systems/Draft_Public_Notice.pdf"
OH_STARK = "https://www.starkcountyohio.gov/Stark%20County%20Health%20Department/Our%20Programs/Online%20Forms/Sewage/Homeowner%20Education%20and%20Maintenance/Understanding-and-Caring-for-Your-Septic-System-2.pdf"
OH_PHDMC = "https://www.phdmc.org/programs-a-to-z/household-sewage-treatment-system-program"
OH_BEL = "https://belmontcountyhealth.com/sewage-treatment-systems"
OH_X745 = "https://ohioline.osu.edu/factsheet/aex-745"
OH_X743 = "https://ohioline.osu.edu/factsheet/aex-743"
OK_S = "https://oklahoma.gov/content/dam/ok/en/deq/documents/environmental-complaints/Subsurface.pdf"
OK_L = "https://oklahoma.gov/content/dam/ok/en/deq/documents/environmental-complaints/Lagoon-.pdf"
OR_S = "https://www.oregon.gov/deq/FilterDocs/septicowner.pdf"
OR_D = "https://www.oregon.gov/deq/FilterDocs/SepticDoDont.pdf"
OR_C = "https://www.oregon.gov/deq/residential/pages/onsite-contacts.aspx"
PA_O = "https://www.pa.gov/agencies/dep/programs-and-services/water/clean-water/wastewater-management/act-537-sewage-facilities-program/onlot-disposal-system/on-lot-system-operation-and-maintenance"
PA_F = "https://greenport.pa.gov/elibrary/PDFProvider.ashx?PromptToSave=False&Size=240364&ViewerMode=2&action=PDFStream&chksum=&docID=6866&docName=ACT+537%3A+SEWAGE+MANAGEMENT+PROGRAMS+-+TREATMENT+TANK+PUMPING+IS+FUNDAMENTAL&nativeExt=pdf&overlay=0&revision=2"

STATES = [
dict(slug="north-carolina", name="North Carolina", abbr="NC",
 title="BioOne and North Carolina Septic Systems | Express Septic",
 desc="About half of North Carolina homes use septic systems. NCDHHS says to pump every three to five years; NC State Extension says additives haven't been shown to cut pumping.",
 hero="About half of North Carolina homes are on septic. Here is what NCDHHS and NC State Extension say about pumping and additives.",
 intro="North Carolina has one of the highest shares of septic systems in the country; NCDHHS says about half of the state's homes use one. The On-Site Water Protection Branch sets the rules, and county health departments issue permits.",
 status=f"<strong>North Carolina status:</strong> we checked North Carolina guidance and found no rule against selling a bacterial additive. NC State Extension says research has not shown that bacterial additives reduce the need for pumping. {a(NC_X, 'NC State Extension')}",
 sections=[
  ("NCDHHS on care and pumping", f"<p>NCDHHS's homeowner page says to pump the septic tank every three to five years to remove built-up solids, which helps prevent a clogged drain field or a sewage backup. Your county health department is the local contact. {a(NC_D, 'NCDHHS, Caring for Your Septic System')}</p>"),
  ("NC State Extension on additives", f"<p>NC State Extension's septic maintenance publication says research on bacterial additives has not shown that they reduce the need for pumping, and that systems don't need them to work. {a(NC_X, 'NC State Extension, Septic Systems and Their Maintenance')}</p><p>BioOne's directions agree on the pumping point: the first dose goes in after a pump-out.</p>"),
 ],
 faq_intro="North Carolina questions. Dosing and safety details are on the BioOne product page.",
 faq=[
  ("How many North Carolina homes use septic systems?", f"About half, according to NCDHHS. The 1990 census put it at 48.5%. {a(NC_D, 'NCDHHS')}"),
  ("How often should a North Carolina tank be pumped?", f"Every three to five years, NCDHHS says. {a(NC_D, 'NCDHHS')}"),
  ("What does NC State Extension say about additives?", f"That research hasn't shown bacterial additives reduce pumping needs. {a(NC_X, 'NC State')}"),
  ("Is BioOne legal in North Carolina?", "We found no North Carolina rule against it. Your county health department can confirm for your system."),
  ("Who issues septic permits in North Carolina?", "County health departments, under the state's On-Site Water Protection Branch."),
  ("Can it go in a North Carolina system with a pump tank or advanced treatment?", "For an advanced or aerobic unit, only if the maker allows it."),
  ("What if a child swallows it?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to North Carolina?", "Call or text @PHONE. We haven't set North Carolina shipping costs or delivery times."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering to North Carolina. Delivery dates and shipping prices aren't set there.",
 sources=[(NC_D, "NCDHHS, NC Homeowners: Caring for Your Septic System"), (NC_X, "NC State Extension, Septic Systems and Their Maintenance")],
),
dict(slug="north-dakota", name="North Dakota", abbr="ND",
 title="BioOne and North Dakota Septic Systems | Express Septic",
 desc="North Dakota DEQ says additives don't remove the need to pump. NDSU Extension explains how to keep a septic system from freezing.",
 hero="Frozen systems are a real risk in North Dakota. Here is NDSU's freeze advice and what the state DEQ says about additives.",
 intro="North Dakota's Department of Environmental Quality (DEQ) publishes a homeowner's guide to septic systems, and NDSU Extension has written about preventing frozen systems. Both matter more in a North Dakota winter than any additive.",
 status="<strong>North Dakota status:</strong> we found no North Dakota rule against selling a bacterial septic additive in our search, which was not a legal review. DEQ's guide says additives don't eliminate the need for pumping. Check with your local health unit before using one.",
 sections=[
  ("DEQ's homeowner guide", f"<p>DEQ's guide recommends having a typical tank inspected about every three years and pumped every three to five years, with yearly checks for systems with pumps or other mechanical parts. It says additives do not eliminate the need for pumping and can harm the system. {a(ND_G, 'ND DEQ, Homeowner’s Guide to Septic Systems (PDF)')}</p>"),
  ("Preventing a frozen system", f"<p>NDSU Extension advises leaving snow cover over the tank, pipes, and drain field as insulation, insulating exposed lines, and keeping vehicles and foot traffic off the area so snow isn't compacted. {a(ND_F, 'NDSU Extension')}</p><p>The jug itself must not freeze either. BioOne says freezing reduces bacteria viability. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="North Dakota-specific answers. See the product page for doses.",
 faq=[
  ("How do I keep my North Dakota septic system from freezing?", f"NDSU says to leave snow on the tank, pipes, and field, insulate exposed lines, and avoid compacting snow with traffic. {a(ND_F, 'NDSU')}"),
  ("Will BioOne prevent a frozen system?", "No. Freezing is about insulation and flow. An additive doesn't change that."),
  ("What does ND DEQ say about additives?", f"That they don't eliminate the need to pump and can harm the system. {a(ND_G, 'ND DEQ')}"),
  ("How often should a North Dakota tank be pumped?", f"Every three to five years, with an inspection about every three. {a(ND_G, 'ND DEQ')}"),
  ("Is BioOne legal in North Dakota?", f"Our search turned up no North Dakota rule against it, though it fell short of a full legal review."),
  ("Where should I store the jug in winter?", f"Inside a heated home. Never in a garage, porch, or vehicle that freezes. {a(FAQ, 'BioOne FAQ')}"),
  ("What's the first aid if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to North Dakota?", "Call or text @PHONE. North Dakota shipping costs and delivery times aren't set, and the jug can't freeze in transit."),
 ],
 order="North Dakota orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We aren't quoting shipping charges or delivery times for North Dakota.",
 sources=[(ND_G, "North Dakota DEQ, Homeowner's Guide to Septic Systems (PDF)"), (ND_F, "NDSU Extension, Precautions Can Prevent Frozen Septic Systems (2010)")],
),
dict(slug="ohio", name="Ohio", abbr="OH",
 title="BioOne and Ohio Sewage Treatment Systems | Express Septic",
 desc="Ohio health districts track septic O&M under OAC 3701-29, discharging systems need an Ohio EPA permit, and several districts discourage additives.",
 hero="Ohio tracks septic maintenance through local health district O&M programs, and some systems also need an Ohio EPA discharge permit. Here is how that works.",
 intro="The Ohio Department of Health (ODH) writes the household sewage treatment system (HSTS) rules, and local health districts run the programs. Under those rules, each district operates an operation and maintenance (O&M) tracking program for the systems in its area.",
 status=f"<strong>Ohio status:</strong> we checked Ohio's sewage treatment system rules (OAC 3701-29) and found no rule on additives. Several county health districts advise against them in their homeowner guidance (examples below). Ask your district before using one.",
 sections=[
  ("O&M tracking in Ohio", f"<p>OAC 3701-29-19 requires local health districts to keep an operation and maintenance program: tracking permits, inspections, service contracts, and sampling, and educating owners. Service providers report their work to the district within 60 days. {a(OH_R, 'OAC 3701-29-19')}</p><p>ODH's homeowner page explains system types and maintenance. {a(OH_H, 'ODH, Information for Homeowners')}</p>"),
  ("Discharging and non-discharging systems", f"<p>Ohio separates systems that keep treated effluent in the soil on the lot from systems that discharge off the lot, for example to a stream or ditch. A discharge from a home system is lawful only with a National Pollutant Discharge Elimination System (NPDES) permit, and only Ohio EPA issues those. Ohio EPA's general permit OHK000004 covers new and replacement home systems that discharge off the lot when the local health district's soil evaluation finds a non-discharging system isn't feasible. {a(OH_E, 'Ohio EPA, HSTS general permit')}</p><p>OHK000004 expires December 31, 2026. Ohio EPA issued a draft renewal, OHK000005, on September 24, 2026, and says more than 28,000 household systems are covered under the general permit. Design, installation, operation, and maintenance of these systems stay with the local health district under OAC 3701-29. {a(OH_N, 'Ohio EPA, draft OHK000005 public notice (PDF)')}</p>"),
  ("What Ohio health districts say about additives", f"<p>Stark County Health Department's homeowner guide says to avoid \u201cany type of chemical or biological septic tank additive,\u201d and that such products don't reduce the need for routine pumping. It also says to inspect the tank once a year and to keep water-softener backflush out of the system. {a(OH_STARK, 'Stark County Health Department (PDF)')}</p><p>Public Health\u2013Dayton &amp; Montgomery County's FAQ says added yeast, enzymes, and bacteria \u201cdo no harm, but are usually not beneficial.\u201d Belmont County Health Department's list of do's and don'ts says additives usually don't help and can be harmful. {a(OH_PHDMC, 'Public Health\u2013Dayton &amp; Montgomery County')} \u00b7 {a(OH_BEL, 'Belmont County Health Department')}</p>"),
  ("Ohio soils and wet seasons", f"<p>Ohio State University Extension reports that only 16% of Ohio's land area has soil deeper than three feet to a limiting layer, and that very shallow or seasonally wet soils cover 31%. Many Ohio soils have a shallow water table in some seasons, especially winter and spring, and saturated soil can't treat wastewater. OSU Extension adds that lots with shallow soils may need a mound, drip, or spray irrigation system instead of a standard leach field. {a(OH_X745, 'OSU Extension AEX-745')} \u00b7 {a(OH_X743, 'OSU Extension AEX-743')}</p><p>A bacterial product poured into the tank doesn't change the soil under the field. If the yard over your system stays soggy in spring, call your health district or a registered contractor.</p>"),
 ],
 faq_intro="Questions from Ohio owners. The product page covers dosing and the full ingredient list.",
 faq=[
  ("Does Ohio regulate septic additives?", f"Not by name: we found no additive rule in OAC 3701-29. Some county health districts discourage them, including Stark County, which tells owners to avoid chemical and biological additives. {a(OH_STARK, 'Stark County (PDF)')}"),
  ("What is an O&M program in Ohio?", f"A local health district program that tracks permits, inspections, service contracts, and sampling for septic systems. {a(OH_R, 'OAC 3701-29-19')}"),
  ("How quickly must service providers report in Ohio?", f"Within 60 days of the service, under OAC 3701-29-19. {a(OH_R, 'Rule')}"),
  ("My Ohio system discharges to a ditch. Who oversees it?", f"Both agencies. The discharge needs coverage under Ohio EPA's general NPDES permit, and the health district still oversees design, operation, and maintenance. Ask the district before adding any product. {a(OH_E, 'Ohio EPA')}"),
  ("Does adding BioOne count toward my Ohio O&M requirements?", "No. It isn't one of the inspections, service visits, or sampling the district tracks."),
  ("Why do Ohio leach fields struggle in spring?", f"OSU Extension says many Ohio soils have a shallow water table in winter and spring, and saturated soil can't treat effluent. An additive doesn't fix that. {a(OH_X745, 'AEX-745')}"),
  ("My Ohio home has an aerobic unit on a service contract. Can BioOne go in?", "Ask your service provider and read the maker's manual first. If either says no additives, skip it."),
  ("How should I store it through an Ohio winter?", f"Indoors and above freezing through an Ohio winter, capped, away from children and pets. If anyone swallows it, rinse their mouth, don't make them vomit, and call Poison Control at {POISON}. {a(FAQ, 'BioOne FAQ')}"),
  ("How do I order to Ohio?", "Call or text @PHONE. We are not quoting Ohio shipping costs or delivery times."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> about ordering to Ohio. Shipping charges and delivery dates for Ohio aren't set.",
 sources=[(OH_H, "Ohio Department of Health, STS systems and maintenance"), (OH_R, "Ohio Adm. Code 3701-29-19"), (OH_E, "Ohio EPA, Household Sewage Treatment Systems general permit"), (OH_N, "Ohio EPA, public notice of draft general permit OHK000005 (PDF, 2026)"), (OH_STARK, "Stark County Health Department, Understanding and Caring for Your Septic System (PDF)"), (OH_PHDMC, "Public Health\u2013Dayton & Montgomery County, Sewage Treatment Systems FAQ"), (OH_BEL, "Belmont County Health Department, Sewage Treatment Systems"), (OH_X745, "OSU Extension AEX-745, Using Soil to Remove Pollutants From Wastewater"), (OH_X743, "OSU Extension AEX-743, Septic Tank: Soil Treatment System")],
),
dict(slug="oklahoma", name="Oklahoma", abbr="OK",
 title="BioOne and Oklahoma Septic Systems | Express Septic",
 desc="Oklahoma DEQ says to inspect septic systems yearly, pump every three to five years, and skip additives. Notes on lagoons and BioOne.",
 hero="Oklahoma DEQ regulates septic tanks, lagoons, and other onsite systems. Here is its maintenance advice.",
 intro="The Oklahoma Department of Environmental Quality (DEQ) regulates onsite sewage systems, including conventional subsurface systems, lagoons, and evapotranspiration/absorption systems. DEQ's fact sheets give specific maintenance triggers and a position on additives.",
 status="<strong>Oklahoma status:</strong> our search found no Oklahoma rule against selling a bacterial septic additive. It wasn't a full legal review. DEQ says additives are not needed. Contact DEQ's local office before using one.",
 sections=[
  ("DEQ's subsurface system advice", f"<p>DEQ's fact sheet on subsurface sewage disposal systems advises inspecting the tank and system every year and pumping every three to five years under average conditions, or sooner if sludge reaches 40% of the tank depth or sludge and scum together take up a third or more of the liquid depth. It says additives are not needed. {a(OK_S, 'Oklahoma DEQ fact sheet (PDF)')}</p>"),
  ("Lagoons", f"<p>DEQ also regulates sewage lagoons and covers them in a separate fact sheet. BioOne's directions don't cover lagoons. {a(OK_L, 'DEQ lagoon fact sheet (PDF)')}</p>"),
 ],
 faq_intro="Oklahoma-specific questions. See the product page for dosing and first aid.",
 faq=[
  ("How often should an Oklahoma septic system be inspected?", f"Every year, according to DEQ. {a(OK_S, 'DEQ')}"),
  ("When should an Oklahoma tank be pumped?", f"Every three to five years, or sooner if sludge hits 40% of tank depth or sludge plus scum reach a third of the liquid. {a(OK_S, 'DEQ')}"),
  ("What does Oklahoma DEQ say about additives?", f"That they're not needed. {a(OK_S, 'DEQ')}"),
  ("Is BioOne legal in Oklahoma?", "We found no Oklahoma rule against it, in a search that wasn't a full legal review."),
  ("Can I put BioOne in my lagoon?", f"BioOne's label doesn't address lagoons. Follow DEQ's lagoon guidance. {a(OK_L, 'DEQ')}"),
  ("Does Oklahoma summer heat matter?", f"Yes. Keep the jug below 105°F, the limit BioOne gives for its bacteria, and out of the sun. {a(FAQ, 'BioOne FAQ')}"),
  ("What if a child swallows some?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to Oklahoma?", "Call or text @PHONE. We haven't set Oklahoma delivery times or shipping costs."),
 ],
 order="For an Oklahoma address, call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering. Delivery dates and shipping prices aren't set.",
 sources=[(OK_S, "Oklahoma DEQ, Subsurface Sewage Disposal Systems (PDF)"), (OK_L, "Oklahoma DEQ, Lagoon Sewage Disposal Systems (PDF)")],
),
dict(slug="oregon", name="Oregon", abbr="OR",
 title="BioOne and Oregon Septic Systems | Express Septic",
 desc="Oregon DEQ advises against septic additives and recommends inspections every three years. Advanced systems need a service contract.",
 hero="Oregon DEQ's Septic Smart program covers inspections, service contracts, and additives. Here is what it says.",
 intro="The Oregon Department of Environmental Quality (DEQ) runs the state's onsite septic program, and in many counties a county office acts as DEQ's agent. DEQ's Septic Smart materials advise against additives.",
 status=f"<strong>Oregon status:</strong> we checked Oregon guidance and found no rule against selling a bacterial additive. DEQ advises against using additives. Contact your county onsite office or DEQ before using one. {a(OR_D, 'Oregon DEQ do’s and don’ts (PDF)')}",
 sections=[
  ("Inspections and service contracts", f"<p>DEQ's Be Septic Smart guide says a typical gravity system should be inspected at least every three years, and alternative treatment technologies and sand filters every year. Those advanced systems installed after January 1, 2014 must have a continuous service contract with a DEQ-certified maintenance provider. {a(OR_S, 'DEQ, Be Septic Smart (PDF)')}</p>"),
  ("DEQ on additives, and county agents", f"<p>DEQ's do's and don'ts list advises against septic additives. {a(OR_D, 'DEQ (PDF)')} DEQ has agreements with some counties to act as its onsite agents for permits and enforcement. {a(OR_C, 'DEQ onsite contacts')}</p>"),
 ],
 faq_intro="Oregon questions. Dosing and first aid are on the BioOne product page.",
 faq=[
  ("Does Oregon DEQ recommend septic additives?", f"No. Its do's and don'ts advise against them. {a(OR_D, 'DEQ')}"),
  ("How often should an Oregon gravity system be inspected?", f"At least every three years, DEQ says. {a(OR_S, 'DEQ')}"),
  ("My Oregon system is an ATT or sand filter. What's required?", f"Yearly inspection, and a continuous service contract if installed after January 1, 2014. Add BioOne only if the maker allows it. {a(OR_S, 'DEQ')}"),
  ("Is BioOne legal in Oregon?", "We found no Oregon rule against it."),
  ("Who handles septic permits in my Oregon county?", f"Either DEQ or a county office acting as DEQ's agent. DEQ lists contacts. {a(OR_C, 'DEQ contacts')}"),
  ("Does BioOne replace an Oregon inspection or pump-out?", "No. It's a maintainer only."),
  ("What's the first aid for skin contact?", f"Wash with soap and water. If swallowed, rinse the mouth, don't induce vomiting, and call {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to Oregon?", "Call or text @PHONE. Oregon shipping costs and delivery times aren't set."),
 ],
 order="Oregon orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We aren't quoting delivery times or shipping charges for Oregon.",
 sources=[(OR_S, "Oregon DEQ, Be Septic Smart (PDF)"), (OR_D, "Oregon DEQ, Septic do's and don'ts (PDF)"), (OR_C, "Oregon DEQ, Onsite septic staff and county agent contacts")],
),
dict(slug="pennsylvania", name="Pennsylvania", abbr="PA",
 title="BioOne and Pennsylvania On-lot Septic Systems | Express Septic",
 desc="Pennsylvania DEP calls tank pumping fundamental, and many municipal sewage management programs require it every three years. Where BioOne fits.",
 hero="Pennsylvania runs on-lot septic oversight through Act 537 and local sewage enforcement officers. Here is what DEP says about pumping.",
 intro="Pennsylvania calls septic systems on-lot sewage systems. Under Act 537, municipalities plan for sewage, and Sewage Enforcement Officers handle permits. Pennsylvania's Department of Environmental Protection (DEP) puts pumping at the center of maintenance.",
 status=f"<strong>Pennsylvania status:</strong> we checked Pennsylvania DEP guidance and found no rule against selling a bacterial additive. DEP says to pump on a regular schedule and keep chemicals out, because the tank already has living bacteria. {a(PA_O, 'PA DEP')}",
 sections=[
  ("Pumping is fundamental", f"<p>A DEP Act 537 fact sheet is titled “Treatment Tank Pumping Is Fundamental.” It describes municipal sewage management programs that require tank pumping on a schedule, commonly every three years, with proof sent to the municipality. {a(PA_F, 'PA DEP fact sheet (PDF)')}</p><p>DEP's on-lot operation and maintenance page adds that the tank already contains living bacteria and that chemicals should be kept out. {a(PA_O, 'PA DEP, On-lot System O&M')}</p>"),
  ("BioOne and a municipal pumping notice", f"<p>If your township sends a pumping notice, an additive doesn't satisfy it. BioOne's label dose goes in after the pump-out. {a(LABEL, 'BioOne label')}</p>"),
 ],
 faq_intro="Pennsylvania questions. See the product page for dosing and first aid.",
 faq=[
  ("Does my Pennsylvania township require pumping?", f"Many municipal sewage management programs do, commonly every three years. Check with your municipality. {a(PA_F, 'PA DEP')}"),
  ("Will BioOne satisfy a township pumping notice?", "No. The notice requires the tank to be pumped."),
  ("What does PA DEP say about additives and chemicals?", f"Pump regularly and keep chemicals out; the tank already has living bacteria. {a(PA_O, 'PA DEP')}"),
  ("Who handles septic permits in Pennsylvania?", "Sewage Enforcement Officers, under Act 537."),
  ("Is BioOne legal in Pennsylvania?", "We found no Pennsylvania rule against it."),
  ("Can it go in an aerobic unit?", f"That depends on the unit's maker; follow its manual."),
  ("How should I store it in a Pennsylvania winter?", f"Somewhere indoors that stays above freezing, capped, away from children and pets. Swallowed by mistake? Rinse the mouth, do not induce vomiting, and phone Poison Control, {POISON}. {a(FAQ, 'BioOne FAQ')}"),
  ("How do I order to Pennsylvania?", "Call or text @PHONE. We haven't set Pennsylvania shipping costs or delivery times."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering to Pennsylvania. Delivery dates and shipping prices aren't set there.",
 sources=[(PA_O, "Pennsylvania DEP, On-lot System Operation and Maintenance"), (PA_F, "Pennsylvania DEP, Act 537: Treatment Tank Pumping Is Fundamental (PDF)")],
),
]
