from .common import a, LABEL, FAQ, SDS, EPA_FS, PRODUCT, POISON

RI_D = "https://dem.ecms.ri.gov/environmental-protection-bureau/water-resources/permitting/septic-onsite-wastewater-treatment-owts"
RI_S = "https://webserver.rilegislature.gov/Statutes/TITLE23/23-24.3/23-24.3-3.htm"
RI_R = "https://rules.sos.ri.gov/regulations/part/250-150-10-6"
RI_C = "https://dem.ri.gov/sites/g/files/xkgbur861/files/programs/benviron/water/permits/isds/pdfs/cessfaqs.pdf"
SC_M = "https://www.des.sc.gov/permits-regulations/septic-tanks/homeowner-resources/septic-tanks-preventative-routine-maintenance"
SC_R = "https://www.des.sc.gov/sites/des/files/Library/Regulations/R.61-56.pdf"
SC_C = "https://www.clemson.edu/extension/water/resources/be-septic-safe.html"
SD_R = "https://sdlegislature.gov/Rules/Administrative/74:53:01"
SD_X = "https://openprairie.sdstate.edu/extension_extra/27"
TN_R = "https://www.law.cornell.edu/regulations/tennessee/Tenn-Comp-R-Regs-0400-48-01-.13"
TN_ATS = "https://www.law.cornell.edu/regulations/tennessee/Tenn-Comp-R-Regs-0400-48-01-.10"
TN_C = "https://www.tn.gov/environment/permits/water/septic-systems-permits/ssp/wr-sds-contacts-by-region.html"
TN_P = "https://www.tn.gov/environment/permits/water/septic-systems-permits/ssp/wr-sds-active-installers-pumpers.html"
TX_M = "https://www.tceq.texas.gov/permitting/ossf/ossfmaintenance.html"
TX_R = "https://greggcounty.texas.gov/assets/main/septic-systems-info/30_tac_chapter_285_section_285_39.pdf"
UT_P = "https://deq.utah.gov/dwq/onsite-wastewater"
UT_R = "https://regulations.justia.com/states/utah/environmental-quality/title-r317/rule-r317-4/section-r317-4-11/"

STATES = [
dict(slug="rhode-island", name="Rhode Island", abbr="RI",
 title="BioOne and Rhode Island Septic Systems | Express Septic",
 desc="Rhode Island bans septic cleaners with restricted chemicals and acid or solvent cleaners. DEM does not recognize any additive as beneficial. Cesspool notes.",
 hero="Rhode Island DEM says it doesn't recognize any septic additive as beneficial. Here is what Rhode Island law bans and what DEM says about cesspools.",
 intro="The Rhode Island Department of Environmental Management (DEM) regulates onsite wastewater treatment systems (OWTS). Rhode Island bans certain chemical septic cleaners outright, and DEM's statement on additives is one of the plainest of any state agency.",
 status=f"<strong>Rhode Island status:</strong> we checked Rhode Island law. R.I. Gen. Laws 23-24.3-3 bans restricted chemical materials as sewer system cleaners, and DEM rules ban acid and organic chemical solvent cleaners. BioOne contains none of those. DEM also states that it “does not recognize any additive product as being beneficial.” {a(RI_S, 'R.I.G.L. 23-24.3-3')} · {a(RI_R, '250-RICR-150-10-6')}",
 sections=[
  ("What Rhode Island bans", f"<p>State law prohibits restricted chemical materials in sewer system cleaners, and DEM's OWTS rules prohibit acids and organic chemical solvents as system cleaners. A live-bacteria product with BioOne's disclosed ingredients isn't in those categories. {a(RI_S, 'R.I.G.L. 23-24.3-3')} · {a(RI_R, '250-RICR-150-10-6')}</p><p>DEM's position that no additive is beneficial is the state's view, and we repeat it here. {a(RI_D, 'RI DEM, OWTS')}</p>"),
  ("Cesspools", f"<p>DEM's Cesspool Act FAQ explains when cesspools must be replaced, including that a cesspool needing pumping more than twice a year is considered failed. An additive is not a substitute for replacing a failed cesspool. {a(RI_C, 'RI DEM, Cesspool Act FAQ (PDF)')}</p>"),
 ],
 faq_intro="Rhode Island-specific questions. Dosing and safety are on the BioOne product page.",
 faq=[
  ("What does Rhode Island DEM say about septic additives?", f"That it doesn't recognize any additive product as beneficial. {a(RI_D, 'RI DEM')}"),
  ("Is BioOne banned in Rhode Island?", f"No. The bans cover restricted chemical materials, acids, and organic solvents. BioOne contains none of those. {a(RI_R, '250-RICR-150-10-6')}"),
  ("Can BioOne keep my Rhode Island cesspool from failing?", f"No. DEM treats a cesspool that needs pumping more than twice a year as failed, and the fix is replacement. {a(RI_C, 'Cesspool Act FAQ')}"),
  ("Which agency regulates septic systems in Rhode Island?", f"The Department of Environmental Management. {a(RI_D, 'RI DEM')}"),
  ("Does my town have its own wastewater program?", "Some Rhode Island towns run wastewater management districts with their own inspection schedules. Check with your town."),
  ("Can I add BioOne to an advanced treatment system?", f"Ask the system's maker and your service provider first."),
  ("What first aid applies if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it away from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Rhode Island?", "Call or text @PHONE. Rhode Island shipping costs and delivery times aren't set."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about a Rhode Island order. We aren't quoting delivery dates or shipping charges there.",
 sources=[(RI_D, "Rhode Island DEM, Septic & Onsite Wastewater Treatment Systems"), (RI_S, "R.I. Gen. Laws § 23-24.3-3"), (RI_R, "250-RICR-150-10-6"), (RI_C, "Rhode Island DEM, Cesspool Act FAQ (PDF)")],
),
dict(slug="south-carolina", name="South Carolina", abbr="SC",
 title="BioOne and South Carolina Septic Systems | Express Septic",
 desc="SCDES says to inspect septic systems every one to two years, pump every three to five, and skip additives. Where BioOne fits in South Carolina.",
 hero="South Carolina's Department of Environmental Services gives specific septic maintenance advice. Here is what it says about additives.",
 intro="The South Carolina Department of Environmental Services (SCDES) regulates onsite wastewater systems under Regulation 61-56. Its homeowner guidance is specific about inspections and pumping, and it advises against additives.",
 status="<strong>South Carolina status:</strong> our search found no South Carolina rule against selling a bacterial septic additive. It was not a legal review. SCDES advises against additives. Ask SCDES before using one.",
 sections=[
  ("SCDES maintenance advice", f"<p>SCDES recommends inspecting a standard septic system every one to two years and pumping every three to five years, more often depending on tank size and household use. Alternative systems with mechanical parts should be inspected at least once a year. SCDES also says not to use additives, treatments, yeast, or sugar, because they aren't needed and can harm the system. {a(SC_M, 'SCDES, Preventative Routine Maintenance')}</p><p>Regulation 61-56 sets the state's onsite rules, and Clemson Extension's Be Septic Safe program offers homeowner education. {a(SC_R, 'R.61-56 (PDF)')} · {a(SC_C, 'Clemson Extension')}</p>"),
 ],
 faq_intro="South Carolina questions. The product page covers dosing and first aid.",
 faq=[
  ("What does SCDES say about additives?", f"Not to use additives, treatments, yeast, or sugar. {a(SC_M, 'SCDES')}"),
  ("How often should a South Carolina system be inspected?", f"Every one to two years for a standard system, yearly for systems with mechanical parts. {a(SC_M, 'SCDES')}"),
  ("How often should I pump in South Carolina?", f"Every three to five years, SCDES says. {a(SC_M, 'SCDES')}"),
  ("Is BioOne legal in South Carolina?", "We found no South Carolina rule against it, though our search wasn't a full legal review."),
  ("Which regulation covers South Carolina septic systems?", f"Regulation 61-56. {a(SC_R, 'R.61-56')}"),
  ("Is there homeowner education in South Carolina?", f"Clemson Extension's Be Septic Safe program. {a(SC_C, 'Clemson')}"),
  ("Where should the jug go during a South Carolina summer?", f"Inside the house, not a hot shed or car. BioOne gives 105\u00b0F as the most its bacteria can take, and a closed car in summer can get hotter than that. {a(FAQ, 'BioOne FAQ')}"),
  ("What if a child swallows some?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to South Carolina?", "Call or text @PHONE. We haven't set South Carolina shipping costs or delivery times."),
 ],
 order="South Carolina orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. Shipping charges and delivery dates aren't set for South Carolina.",
 sources=[(SC_M, "SCDES, Septic Tanks: Preventative Routine Maintenance"), (SC_R, "SC Regulation 61-56 (PDF)"), (SC_C, "Clemson Extension, Be Septic Safe")],
),
dict(slug="south-dakota", name="South Dakota", abbr="SD",
 title="BioOne and South Dakota Septic Systems | Express Septic",
 desc="SDSU Extension says to pump every three to five years, or every one to two with a garbage disposal. South Dakota's onsite rules are in ARSD 74:53.",
 hero="South Dakota's onsite rules are in ARSD 74:53, and SDSU Extension gives the maintenance advice. Here it is.",
 intro="South Dakota's Department of Agriculture and Natural Resources (DANR) writes the onsite wastewater rules in chapter 74:53 of the state's administrative rules. SDSU Extension publishes homeowner maintenance guidance.",
 status="<strong>South Dakota status:</strong> we found no South Dakota rule against selling a bacterial septic additive in our search, which wasn't a legal review. Ask DANR or your county before using one.",
 sections=[
  ("SDSU Extension's maintenance advice", f"<p>SDSU Extension recommends pumping every three to five years, or every one to two years with a garbage disposal, and pumping when sludge reaches a third of the tank or scum is 12 inches thick. {a(SD_X, 'SDSU Extension, Periodic Maintenance')}</p><p>The state rules are in ARSD 74:53:01. {a(SD_R, 'ARSD 74:53:01')}</p>"),
 ],
 faq_intro="South Dakota questions. See the product page for dosing.",
 faq=[
  ("How often should a South Dakota tank be pumped?", f"Every three to five years, or every one to two with a disposal, per SDSU Extension. {a(SD_X, 'SDSU')}"),
  ("What triggers a pump-out?", f"Sludge at a third of the tank, or a 12-inch scum layer. {a(SD_X, 'SDSU')}"),
  ("Where are South Dakota's septic rules?", f"ARSD chapter 74:53. {a(SD_R, 'ARSD 74:53:01')}"),
  ("Is BioOne legal in South Dakota?", f"No South Dakota rule against it came up in our search, which wasn't a full legal review."),
  ("Does BioOne replace pumping?", f"No. Its first dose follows a pump-out. {a(LABEL, 'Label')}"),
  ("Where should I store it in a South Dakota winter?", f"In a heated room, capped, away from children and pets. {a(FAQ, 'BioOne FAQ')}"),
  ("What's the first aid if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to South Dakota?", "Call or text @PHONE. South Dakota shipping costs and delivery times aren't set."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> about ordering to South Dakota. We aren't quoting shipping prices or delivery times there.",
 sources=[(SD_X, "SDSU Extension, Periodic Maintenance for On-Site Wastewater Treatment Systems"), (SD_R, "ARSD 74:53:01")],
),
dict(slug="tennessee", name="Tennessee", abbr="TN",
 title="BioOne and Tennessee Septic Systems | Express Septic",
 desc="Tennessee's subsurface sewage rules make owners keep systems safe and sanitary, require approved providers for advanced systems, and leave nine counties to run their own programs.",
 hero="Tennessee's Department of Environment and Conservation sets subsurface sewage rules. Here is what they require of owners.",
 intro="The Tennessee Department of Environment and Conservation (TDEC) regulates subsurface sewage disposal systems through its Division of Water Resources. TDEC's maintenance rule puts responsibility on owners and requires approved providers for advanced systems.",
 status="<strong>Tennessee status:</strong> our search found no Tennessee rule against selling a bacterial septic additive. It wasn't a full legal review. Ask your TDEC field office, or your county program in a contract county, before using one.",
 sections=[
  ("TDEC's maintenance rule", f"<p>Rule 0400-48-01-.13 makes it the property owner's responsibility to maintain a subsurface sewage disposal system in a safe and sanitary manner. If a system malfunctions, the Commissioner issues the owner a written notice, with no more than 30 days, to repair, replace, or improve it. The rule sets no routine pumping schedule for a conventional tank and field. {a(TN_R, 'Tenn. Comp. R. & Regs. 0400-48-01-.13')}</p>"),
  ("Advanced treatment systems under Tennessee rules", f"<p>Rule 0400-48-01-.10(2) covers advanced treatment systems (ATS). Only units tested to NSF Standard 40 can be considered for approval. Once one is installed, the owner must operate and maintain it for good, and that duty runs with the land to every later owner. An approved maintenance provider does the work, routine visits come every three months unless the Commissioner adjusts them, and the manufacturer must sign a four-year operation and maintenance contract with each owner. After that, owners must keep a contract with an approved provider for the life of the system; failing to is a Class C misdemeanor. {a(TN_ATS, 'Tenn. Comp. R. & Regs. 0400-48-01-.10')}</p><p>On a system like that, the maker's instructions and your provider decide whether any additive goes in.</p>"),
  ("Who answers for your county", f"<p>TDEC's environmental field offices handle septic questions in most counties. Nine contract counties run their own septic programs: Blount, Davidson, Hamilton, Jefferson, Knox, Madison, Sevier, Shelby, and Williamson. {a(TN_C, 'TDEC, Division of Water Resources contacts')} TDEC also publishes a list of licensed septic installers and pumpers. {a(TN_P, 'TDEC, licensed installers and pumpers')}</p>"),
 ],
 faq_intro="Tennessee-specific answers. Product dosing and first aid are on the product page.",
 faq=[
  ("Who regulates septic systems in Tennessee?", f"TDEC's Division of Water Resources, except in the nine contract counties that run their own programs. {a(TN_C, 'TDEC contacts')}"),
  ("What does Tennessee require of septic owners?", f"To keep the system safe and sanitary, under Rule 0400-48-01-.13. {a(TN_R, 'Rule')}"),
  ("What happens if my Tennessee system malfunctions?", f"TDEC's Commissioner issues a written notice giving up to 30 days to repair, replace, or improve it. {a(TN_R, 'Rule .13')}"),
  ("How often is a Tennessee ATS serviced?", f"Every three months by an approved maintenance provider, unless the Commissioner adjusts the interval. {a(TN_ATS, 'Rule .10')}"),
  ("Is BioOne legal in Tennessee?", "We found no Tennessee rule against it, in a search that wasn't a full legal review."),
  ("Will BioOne keep a Tennessee tank from needing a pump-out?", f"No. Upkeep stays with the owner under TDEC's rule, and BioOne's label starts dosing right after a pump-out, so pumping stays on your calendar. {a(LABEL, 'Label')}"),
  ("Can it go in my Tennessee advanced treatment unit?", "Ask your approved maintenance provider and check the maker's manual. If either says no, leave it out."),
  ("What if someone swallows it?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. Keep it from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Tennessee?", "Call or text @PHONE. We haven't set Tennessee shipping costs or delivery times."),
 ],
 order="Tennessee orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. Delivery dates and shipping charges aren't set for Tennessee.",
 sources=[(TN_R, "Tenn. Comp. R. & Regs. 0400-48-01-.13 (Cornell LII)"), (TN_ATS, "Tenn. Comp. R. & Regs. 0400-48-01-.10, Effluent treatment devices/systems (Cornell LII)"), (TN_C, "TDEC, Division of Water Resources contacts for subsurface sewage disposal systems"), (TN_P, "TDEC, Licensed septic system installers and septic tank pumpers")],
),
dict(slug="texas", name="Texas", abbr="TX",
 title="BioOne and Texas Septic (OSSF) and Aerobic Systems | Express Septic",
 desc="Texas rules call septic additives unnecessary, and aerobic units need a maintenance contract with inspections every four months. Where BioOne fits.",
 hero="Texas regulates on-site sewage facilities through TCEQ. Aerobic units need regular contracted service, and the rules call additives unnecessary.",
 intro="Texas calls septic systems on-site sewage facilities (OSSFs). The Texas Commission on Environmental Quality (TCEQ) writes the rules, and many counties and cities act as authorized agents for permits. TCEQ also sets specific service requirements for aerobic treatment units.",
 status=f"<strong>Texas status:</strong> we checked TCEQ's OSSF rules. 30 TAC 285.39 says additives are not necessary for a system to work, but it does not ban them. For an aerobic unit, follow the maker's instructions and your maintenance contract. {a(TX_R, '30 TAC 285.39 (PDF)')}",
 sections=[
  ("Aerobic unit maintenance in Texas", f"<p>TCEQ says an aerobic unit needs a maintenance contract with a licensed provider after the initial two-year contract ends. The provider inspects, tests, and reports at least every four months, or every six months with qualifying electronic monitoring. {a(TX_M, 'TCEQ, Maintenance of OSSFs')}</p><p>In an aerobic unit, use BioOne only if the manufacturer allows it, and tell your maintenance provider.</p>"),
  ("What the rule says about additives", f"<p>30 TAC 285.39 states that additives are not necessary for an OSSF to work properly. That matches EPA's guidance and our framing of BioOne as an optional maintainer, not a fix. {a(TX_R, '30 TAC 285.39')}</p><p>Texas summers can push a garage or truck past 105°F, the limit BioOne gives for its bacteria, so store the jug indoors. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="Texas questions. See the product page for dosing and first aid.",
 faq=[
  ("Does Texas law ban septic additives?", f"No. 30 TAC 285.39 says they aren't necessary, but doesn't ban them. {a(TX_R, '30 TAC 285.39')}"),
  ("How often must a Texas aerobic unit be inspected?", f"At least every four months under a maintenance contract, or every six months with qualifying electronic monitoring. {a(TX_M, 'TCEQ')}"),
  ("Can I add BioOne to my Texas aerobic unit?", f"Let your maintenance provider know, and use it only if the aerobic unit's manufacturer allows additives."),
  ("What happens when the two-year aerobic contract ends?", f"You need a new maintenance contract with a licensed provider. {a(TX_M, 'TCEQ')}"),
  ("Who issues OSSF permits in Texas?", "TCEQ or a local authorized agent, often the county."),
  ("Can I keep BioOne in my garage in a Texas summer?", f"Not if it gets above 105°F. Keep it inside and out of the sun. {a(FAQ, 'BioOne FAQ')}"),
  ("What if a child swallows some?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to Texas?", "Call or text @PHONE. We haven't set Texas shipping costs or delivery times."),
 ],
 order="For a Texas address, call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering. We aren't quoting Texas delivery dates or shipping prices.",
 sources=[(TX_M, "TCEQ, Maintenance of On-Site Sewage Facilities"), (TX_R, "30 TAC 285.39 (PDF)")],
),
dict(slug="utah", name="Utah", abbr="UT",
 title="BioOne and Utah Onsite Wastewater Systems | Express Septic",
 desc="Utah's R317-4 makes owners responsible for onsite system upkeep and sets assessment intervals. Where BioOne fits in Utah.",
 hero="Utah's onsite rule, R317-4, sets when conventional systems should be assessed. Here is what it says.",
 intro="The Utah Department of Environmental Quality (DEQ) runs the state's onsite wastewater program, and local health departments administer it. Utah's rule R317-4 makes owners responsible for operating and maintaining their systems.",
 status="<strong>Utah status:</strong> we found no Utah rule against selling a bacterial septic additive in our search. It was not a legal review. Ask your local health department before using one.",
 sections=[
  ("Assessments under R317-4", f"<p>R317-4-11 requires owners to operate, maintain, and service their onsite systems. For conventional systems handling up to 3,000 gallons a day, it calls for an assessment after the first year and then every three years. {a(UT_R, 'R317-4-11')} · {a(UT_P, 'Utah DEQ, Onsite Wastewater Program')}</p>"),
  ("Where BioOne fits", f"<p>BioOne doesn't replace those assessments or a pump-out. Its label dose follows pumping. Utah winters can freeze a garage, so store the jug inside. {a(LABEL, 'Label')} · {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="Utah-specific questions. The product page has dosing and first aid.",
 faq=[
  ("How often should a Utah conventional system be assessed?", f"After the first year, then every three years for systems up to 3,000 gallons a day. {a(UT_R, 'R317-4-11')}"),
  ("Who is responsible for a Utah onsite system?", f"The owner, under R317-4-11. {a(UT_R, 'R317-4')}"),
  ("Who runs Utah's onsite program?", f"Utah DEQ, administered through local health departments. {a(UT_P, 'Utah DEQ')}"),
  ("Is BioOne legal in Utah?", "We found no Utah rule against it, but our search wasn't a full legal review."),
  ("Does BioOne replace an assessment?", "No. It's a maintainer and doesn't substitute for any required check."),
  ("Can I use it in an advanced Utah system?", f"Check the system manufacturer's instructions; they decide."),
  ("What's the first aid if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it away from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Utah?", "Call or text @PHONE. Utah shipping costs and delivery times aren't set."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering to Utah. We haven't set shipping charges or delivery times for Utah.",
 sources=[(UT_P, "Utah DEQ, Onsite Wastewater Program"), (UT_R, "Utah Admin. Code R317-4-11 (Justia)")],
),
]
