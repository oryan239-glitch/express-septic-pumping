from .common import a, LABEL, FAQ, SDS, EPA_FS, PRODUCT, POISON

NE_H = "https://dwee.nebraska.gov/surface-water/wastewater/just-homeowners"
NE_F = "https://dwee.nebraska.gov/sites/default/files/publications/WAT056-Frequently%20Asked%20Questions.pdf"
NE_M = "https://dwee.nebraska.gov/sites/default/files/publications/12-031_Maint_of_Septic_Systems_and_Lagoons_fact_sheet.pdf"
NV_F = "https://ndep.nv.gov/uploads/water-wpc-resources-publications-docs/domestseptics-fs-2015.pdf"
NV_S = "https://www.southernnevadahealthdistrict.org/download/eh/isds/septic-maintenance-isds.pdf"
NH_P = "https://www.des.nh.gov/land/septic-systems/get-pumped-new-hampshire"
NH_S = "https://www.des.nh.gov/land/septic-systems"
NH_R = "https://www.gc.nh.gov/rsa/html/L/485-A/485-A-56.htm"
NH_T = "https://sunapeenh2.civicpluswebopen.com/health/page/town-sunapee-septic-regulations"
NJ_M = "https://dep.nj.gov/wp-content/uploads/dwq/pdf/septicmn.pdf"
NJ_P = "https://www.nj.gov/pinelands/landuse/recent/septic/"
NJ_R = "https://www.law.cornell.edu/regulations/new-jersey/N-J-A-C-7-50-6-85"
NM_H = "https://www.env.nm.gov/septic/information-for-homeowners/"
NM_X = "https://pubs.nmsu.edu/_m/M113.pdf"
NY_D = "https://health.ny.gov/publications/3208/"
NY_E = "https://www.nysenate.gov/legislation/laws/ENV/39-0105"
NY_S = "https://ecode360.com/14944836"

STATES = [
dict(slug="nebraska", name="Nebraska", abbr="NE",
 title="BioOne and Nebraska Septic Systems | Express Septic",
 desc="In Nebraska, homeowners may not pump or repair their own septic systems; certified professionals must. What Title 124 means for BioOne buyers.",
 hero="Nebraska requires certified professionals for septic pumping and repair, even on your own property. Here is what that means.",
 intro="Nebraska regulates onsite wastewater systems under Title 124, administered by the state Department of Water, Energy, and Environment (DWEE). One Nebraska rule surprises many homeowners: you can't pump or repair your own system.",
 status="<strong>Nebraska status:</strong> our search found no Nebraska rule against selling a bacterial septic additive. It was not a full legal review. Questions about your system go to DWEE or a Nebraska-certified professional.",
 sections=[
  ("Certified professionals only", f"<p>DWEE's homeowner FAQ says a homeowner may not pump or repair their own septic system, including replacing a pump or an electrical switch. A certified professional, a professional engineer, or a registered environmental health specialist must do or directly supervise the work. {a(NE_F, 'DWEE FAQ (PDF)')} · {a(NE_H, 'DWEE, Just for Homeowners')}</p><p>Adding BioOne isn't pumping or repair, but it also doesn't replace either. Its first dose follows a professional pump-out.</p>"),
  ("Septic tanks and lagoons", f"<p>Nebraska's fact sheet on maintaining septic systems and lagoons covers both system types. BioOne's directions are written for drains, septic tanks, grease traps, and drain fields, not lagoons. {a(NE_M, 'DWEE fact sheet (PDF)')}</p>"),
 ],
 faq_intro="Questions for Nebraska owners. The product page covers dosing and safety.",
 faq=[
  ("Can I pump my own septic tank in Nebraska?", f"No. DWEE says a certified professional, professional engineer, or registered environmental health specialist must do or supervise it. {a(NE_F, 'DWEE FAQ')}"),
  ("Can I replace my own effluent pump in Nebraska?", f"No. DWEE counts that as a repair requiring a certified professional. {a(NE_F, 'DWEE')}"),
  ("Is BioOne legal in Nebraska?", "Our search found no Nebraska rule against it, though it wasn't a full legal review."),
  ("Which rules govern Nebraska septic systems?", f"Title 124, administered by DWEE. {a(NE_H, 'DWEE')}"),
  ("Does BioOne work in a Nebraska lagoon?", "Its directions don't cover lagoons. Follow DWEE's lagoon maintenance guidance instead."),
  ("Where should I store the jug in a Nebraska winter?", f"In a heated space. BioOne says freezing reduces its bacteria's viability. Keep it away from children and pets. {a(FAQ, 'BioOne FAQ')}"),
  ("What's the first aid for swallowing?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to Nebraska?", "Call or text @PHONE. We are not quoting Nebraska shipping costs or delivery times."),
 ],
 order="To ask about ordering to Nebraska, call or text <a href=\"tel:@TEL\">@PHONE</a>. We haven't set Nebraska delivery dates or shipping prices.",
 sources=[(NE_H, "Nebraska DWEE, Just for Homeowners"), (NE_F, "Nebraska DWEE, Frequently Asked Questions (PDF)"), (NE_M, "Nebraska DWEE, Maintenance of Septic Systems and Lagoons (PDF)")],
),
dict(slug="nevada", name="Nevada", abbr="NV",
 title="BioOne and Nevada Septic Systems | Express Septic",
 desc="Nevada's NDEP and the Southern Nevada Health District give pumping guidance for individual sewage disposal systems. Heat and storage notes for BioOne.",
 hero="Nevada calls them individual sewage disposal systems. Here is NDEP's and Southern Nevada's pumping guidance, plus a desert storage note.",
 intro="In Nevada, septic systems are called individual sewage disposal systems (ISDS). The Nevada Division of Environmental Protection (NDEP) publishes homeowner guidance, and in the Las Vegas area the Southern Nevada Health District (SNHD) regulates these systems.",
 status="<strong>Nevada status:</strong> we found no Nevada rule against selling a bacterial septic additive. That's a search result, not a legal review. Ask NDEP or your local health district before using one.",
 sections=[
  ("Pumping guidance in Nevada", f"<p>NDEP's fact sheet on domestic septic systems recommends pumping a conventional tank about every three years, and more often for large households or heavy garbage-disposal use. {a(NV_F, 'NDEP fact sheet (PDF)')} SNHD's preventive maintenance sheet gives its own schedule for Southern Nevada systems. {a(NV_S, 'SNHD (PDF)')}</p>"),
  ("Desert heat", f"<p>BioOne says its bacteria survive up to 105°F. A Nevada garage, shed, or vehicle can exceed that in summer, so store the jug indoors, out of direct sun, with the cap tight. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="Nevada-specific questions. See the BioOne product page for dosing.",
 faq=[
  ("What does Nevada call a septic system?", "An individual sewage disposal system, or ISDS."),
  ("How often should a Nevada tank be pumped?", f"NDEP's fact sheet says about every three years for a conventional tank, sooner with more people or a disposal. {a(NV_F, 'NDEP')}"),
  ("Who regulates septic systems around Las Vegas?", f"The Southern Nevada Health District. {a(NV_S, 'SNHD')}"),
  ("Is BioOne allowed in Nevada?", "Our search found no Nevada rule against it. It wasn't a full legal review."),
  ("Can I keep BioOne in my Henderson garage?", f"Not in summer heat over 105°F. Store it inside, cool and shaded. {a(FAQ, 'BioOne FAQ')}"),
  ("Does BioOne mean I can pump less often?", f"No. EPA says additives don't replace pumping, and BioOne's label starts after a pump-out. {a(EPA_FS, 'EPA')}"),
  ("What if a child drinks some?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to Nevada?", "Call or text @PHONE. Nevada shipping costs and delivery times aren't set."),
 ],
 order="Nevada orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We aren't quoting delivery times or shipping charges for Nevada.",
 sources=[(NV_F, "Nevada Division of Environmental Protection, Domestic septic systems fact sheet (PDF)"), (NV_S, "Southern Nevada Health District, Preventive Maintenance for ISDS (PDF)")],
),
dict(slug="new-hampshire", name="New Hampshire", abbr="NH",
 title="BioOne and New Hampshire Septic Systems | Express Septic",
 desc="Nearly half of New Hampshire homes were on septic in 1990. NHDES encourages regular pumping, and some towns require it near shorelines. Where BioOne fits.",
 hero="NHDES runs a “Get Pumped!” campaign, and some lake towns require pumping every three years. Here is the New Hampshire picture.",
 intro="New Hampshire relies on septic systems more than almost any other state. The Department of Environmental Services (NHDES) oversees subsurface systems and runs a campaign called “Get Pumped! New Hampshire” to encourage regular pumping. Some towns add their own requirements near lakes.",
 status=f"<strong>New Hampshire status:</strong> we checked New Hampshire law. RSA 485-A:56 restricts phosphorus in household cleansers, which BioOne doesn't contain, and we found no rule on septic additives in the state's subsurface rules. Town rules can differ. {a(NH_R, 'RSA 485-A:56')}",
 sections=[
  ("Get Pumped! and town rules", f"<p>NHDES's Get Pumped! New Hampshire campaign encourages owners to pump on a regular schedule. {a(NH_P, 'NHDES, Get Pumped! NH')} · {a(NH_S, 'NHDES, Septic Systems')}</p><p>Some towns go further. Sunapee, for example, has septic regulations that require pumping at least every three years for properties in its shoreline overlay district, with limited waivers. {a(NH_T, 'Town of Sunapee septic regulations')} An additive does not satisfy a town pumping requirement.</p>"),
  ("Winter storage", f"<p>BioOne should never freeze. In a New Hampshire winter, keep it indoors in a heated room. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="Questions for New Hampshire homeowners. Dosing and safety are on the BioOne product page.",
 faq=[
  ("Does New Hampshire law restrict septic additives?", f"We found no additive rule in the state's subsurface rules. RSA 485-A:56 limits phosphorus in cleansers, which doesn't apply to BioOne. {a(NH_R, 'RSA 485-A:56')}"),
  ("What is Get Pumped! New Hampshire?", f"An NHDES campaign encouraging regular septic pumping. {a(NH_P, 'NHDES')}"),
  ("Does my lake town require pumping?", f"Some do. Sunapee requires pumping at least every three years in its shoreline overlay district. Check your town's health regulations. {a(NH_T, 'Sunapee')}"),
  ("Will using BioOne satisfy a town pumping rule?", "No. A pumping requirement means having the tank pumped."),
  ("How common are septic systems in New Hampshire?", "In the 1990 census, 49% of New Hampshire housing units used a septic tank or cesspool, one of the highest shares in the country."),
  ("Can I keep the jug at a seasonal camp?", f"Not over winter if it might freeze. BioOne says freezing reduces bacteria viability. {a(FAQ, 'BioOne FAQ')}"),
  ("What first aid applies if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it away from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to New Hampshire?", "Call or text @PHONE. We haven't set New Hampshire shipping costs or delivery times."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> about ordering to New Hampshire. Delivery times and shipping prices aren't set there.",
 sources=[(NH_P, "NHDES, Get Pumped! New Hampshire"), (NH_S, "NHDES, Septic Systems"), (NH_R, "RSA 485-A:56"), (NH_T, "Town of Sunapee, Septic Regulations")],
),
dict(slug="new-jersey", name="New Jersey", abbr="NJ",
 title="BioOne and New Jersey Septic Systems | Express Septic",
 desc="New Jersey bans septic cleaners with restricted chemical materials, and NJDEP advises against additives. Pinelands systems need three-year certification.",
 hero="New Jersey bans septic cleaners with restricted chemicals, and the Pinelands has its own three-year rule. Here is how BioOne fits.",
 intro="The New Jersey Department of Environmental Protection (NJDEP) writes the state's septic standards, and local health departments enforce them. New Jersey bans septic cleaners containing restricted chemical materials, and NJDEP's homeowner manual advises against additives in general.",
 status=f"<strong>New Jersey status:</strong> we checked New Jersey's rules. The sale or use of septic cleaners containing restricted chemical materials is illegal, and BioOne's disclosed ingredients include none. NJDEP advises against additives and says to check with your local health department. {a(NJ_M, 'NJDEP homeowner manual (PDF)')}",
 sections=[
  ("NJDEP's position", f"<p>NJDEP's homeowner manual says septic cleaners containing restricted chemical materials may not be sold or used in New Jersey, and it recommends against relying on additives. It points homeowners to their local health department for questions. {a(NJ_M, 'NJDEP, The Homeowner’s Manual for Septic Systems (PDF)')}</p>"),
  ("The Pinelands rule", f"<p>In the Pinelands, conventional septic systems must be inspected, cleaned, and certified as functioning to the local board of health every three years. Advanced treatment systems there need a continuous service contract instead. {a(NJ_P, 'NJ Pinelands Commission')} · {a(NJ_R, 'N.J.A.C. 7:50-6.85')}</p><p>BioOne doesn't change either requirement. In an advanced unit, use it only if the maker allows it.</p>"),
 ],
 faq_intro="New Jersey-specific answers. See the product page for doses and first aid.",
 faq=[
  ("Is BioOne legal in New Jersey?", f"Yes, as far as we found. New Jersey bans cleaners with restricted chemical materials, and BioOne has none. {a(NJ_M, 'NJDEP')}"),
  ("Does NJDEP recommend additives?", f"No. Its homeowner manual advises against them. {a(NJ_M, 'NJDEP manual')}"),
  ("I live in the Pinelands. What's required?", f"Conventional systems must be inspected, cleaned, and certified to the local board of health every three years. {a(NJ_P, 'Pinelands Commission')}"),
  ("My Pinelands system has advanced treatment. Can I add BioOne?", f"Only if the unit's maker allows it. Those systems need a continuous service contract. {a(NJ_R, 'N.J.A.C. 7:50-6.85')}"),
  ("Who enforces septic rules in New Jersey?", "Local health departments, under NJDEP standards."),
  ("Does BioOne count toward a Pinelands cleaning?", "No. The rule requires the tank to be cleaned and the system certified."),
  ("What if someone swallows it?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to New Jersey?", "Call or text @PHONE. New Jersey shipping costs and delivery times aren't set."),
 ],
 order="New Jersey orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We aren't quoting New Jersey delivery dates or shipping charges.",
 sources=[(NJ_M, "NJDEP, The Homeowner's Manual for Septic Systems (PDF)"), (NJ_P, "New Jersey Pinelands Commission, Septic System Management"), (NJ_R, "N.J.A.C. 7:50-6.85 (Cornell LII)")],
),
dict(slug="new-mexico", name="New Mexico", abbr="NM",
 title="BioOne and New Mexico Septic Systems | Express Septic",
 desc="NMED's liquid waste program says to inspect septic systems every one to two years and that additives are unnecessary. Where BioOne fits in New Mexico.",
 hero="The New Mexico Environment Department oversees liquid waste systems. Here is what it says about inspections and additives.",
 intro="The New Mexico Environment Department (NMED) regulates septic systems through its liquid waste program. NMED's homeowner information and New Mexico State University's guidance both cover maintenance, and NMED's position on additives is that they are unnecessary.",
 status="<strong>New Mexico status:</strong> our search found no New Mexico rule against selling a bacterial septic additive. It was not a full legal review. NMED says additives are unnecessary. Ask NMED's field office before using one.",
 sections=[
  ("NMED's homeowner guidance", f"<p>NMED advises having a conventional system inspected about every one to two years, pumping when solids and scum fill roughly a quarter to a third of the tank, and inspecting pumps and other mechanical parts at least yearly. Its homeowner material says biological and chemical additives are unnecessary and do not replace pumping. {a(NM_H, 'NMED, Information for Homeowners')}</p><p>NMSU's guide M-113 covers septic tank maintenance for New Mexico households. {a(NM_X, 'NMSU M-113 (PDF)')}</p>"),
  ("Heat and cold", f"<p>New Mexico sees both hot summers and freezing winters. BioOne should stay below 105°F and should never freeze, so a climate-controlled room is the right place for it. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="New Mexico questions. The product page covers dosing and safety.",
 faq=[
  ("What does NMED say about septic additives?", f"That they're unnecessary and don't replace pumping. {a(NM_H, 'NMED')}"),
  ("How often should a New Mexico system be inspected?", f"About every one to two years for a conventional system, according to NMED. {a(NM_H, 'NMED')}"),
  ("Is BioOne legal in New Mexico?", "We didn't find a rule against it, but our search wasn't a full legal review."),
  ("Where can I read New Mexico maintenance guidance?", f"NMSU's M-113, Septic Tank Maintenance. {a(NM_X, 'NMSU')}"),
  ("Can I store the jug in a shed in Albuquerque?", f"Not if it gets above 105°F in summer or freezes in winter. Keep it indoors. {a(FAQ, 'BioOne FAQ')}"),
  ("Can I use it in an advanced treatment unit?", "Only if the unit's manufacturer allows it."),
  ("What's the first aid if it gets in eyes?", f"Rinse with water for at least 15 minutes. If swallowed, rinse the mouth, don't induce vomiting, and call {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to New Mexico?", "Call or text @PHONE. We are not quoting New Mexico delivery times or shipping costs."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about a New Mexico order. Shipping charges and delivery dates aren't set for New Mexico.",
 sources=[(NM_H, "New Mexico Environment Department, Information for Homeowners"), (NM_X, "New Mexico State University, M-113 Septic Tank Maintenance (PDF)")],
),
dict(slug="new-york", name="New York", abbr="NY",
 title="BioOne and New York Septic Systems (Not Suffolk County) | Express Septic",
 desc="NYSDOH says to pump every two to three years and to avoid additives. Long Island has extra rules; we do not sell or ship BioOne to Suffolk County.",
 hero="New York's health department says to pump every two to three years. Long Island has its own additive rules, and we don't sell into Suffolk County.",
 intro="The New York State Department of Health (NYSDOH) publishes the state's homeowner guidance for septic systems, and county health departments handle permits. Long Island has extra layers: a state law on restricted chemicals in Nassau and Suffolk, and a Suffolk County approval requirement for cesspool additives.",
 status=f"<strong>New York status:</strong> outside Suffolk County, we found no rule that bars selling BioOne. New York's ECL 39-0105 bans additives with more than 1% restricted chemical material in Nassau and Suffolk, and BioOne contains none. <strong>We do not sell or ship BioOne to Suffolk County,</strong> because county code requires Health Commissioner approval before a cesspool additive is sold, and we found no approval. {a(NY_E, 'ECL 39-0105')} · {a(NY_S, 'Suffolk County Code ch. 374')}",
 sections=[
  ("NYSDOH guidance", f"<p>NYSDOH says a septic tank should be pumped every two to three years by a septage transporter licensed by the New York State Department of Environmental Conservation, who can also measure the tank's layers. The same guide says to avoid septic tank additives, because a properly sized and maintained tank handles household wastewater without them. {a(NY_D, 'NYSDOH, Septic System Operation and Maintenance')}</p>"),
  ("Long Island", f"<p>Environmental Conservation Law section 39-0105 bans additives containing more than 1% restricted chemical material in Nassau and Suffolk counties. Suffolk County's code also requires approval from the County Health Commissioner before a cesspool additive is sold, a rule New York's highest court upheld in 1987. Until we confirm an approval, Suffolk County addresses are excluded. {a(NY_E, 'ECL 39-0105')} · {a(NY_S, 'Suffolk ch. 374')}</p>"),
 ],
 faq_intro="New York-specific questions, including Long Island. Product dosing and first aid are on the product page.",
 faq=[
  ("Can I buy BioOne for a Suffolk County home?", f"Not from us. Suffolk requires County Health Commissioner approval before a cesspool additive is sold, and we found none, so we don't sell or ship there. {a(NY_S, 'Suffolk ch. 374')}"),
  ("What about Nassau County?", f"State law bans additives with more than 1% restricted chemical material there. BioOne contains none, so that law doesn't bar it. {a(NY_E, 'ECL 39-0105')}"),
  ("How often does NYSDOH say to pump?", f"Every two to three years. {a(NY_D, 'NYSDOH')}"),
  ("Does NYSDOH recommend additives?", f"No. It says to avoid them, because a properly sized and maintained tank doesn't need them. {a(NY_D, 'NYSDOH')}"),
  ("Who licenses septic pumpers in New York?", f"The New York State Department of Environmental Conservation licenses septage waste transporters. {a(NY_D, 'NYSDOH')}"),
  ("Can I keep the jug in an upstate garage over winter?", f"Not if it will freeze. BioOne says freezing reduces bacteria viability. {a(FAQ, 'BioOne FAQ')}"),
  ("What's the first aid if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to New York?", "Call or text @PHONE. We don't ship to Suffolk County, and we haven't set shipping costs or delivery times for the rest of New York."),
 ],
 order="For New York addresses outside Suffolk County, call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering. We do not sell or ship BioOne to Suffolk County, and we aren't quoting New York delivery times or shipping charges.",
 sources=[(NY_D, "NYSDOH, Septic System Operation and Maintenance (publication 3208)"), (NY_E, "New York Environmental Conservation Law § 39-0105"), (NY_S, "Suffolk County Code, chapter 374")],
),
]
