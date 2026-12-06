from .common import a, LABEL, FAQ, SDS, EPA_FS, PRODUCT, POISON

DC_CODE = "https://code.dccouncil.gov/us/dc/council/code/sections/8-201"
DC_REG = "https://dcrules.elaws.us/dcmr/21-901"
DC_W = "https://www.dcwater.com/water-and-sewer-availability-certificate"
GA_ADV = "https://dph.georgia.gov/document/document/envhealthonsitesepticadditivesadvisory/download"
GA_RULE = "https://rules.sos.ga.gov/GAC/511-3-1"
GA_BG = "https://dph.georgia.gov/document/document/background-and-use-onsite-wastewater-treatment-systems-ga/download"
HI_FAQ = "https://health.hawaii.gov/wastewater/home/general-info-and-faq/"
HI_HRS = "https://www.capitol.hawaii.gov/hrscurrent/Vol06_Ch0321-0344/HRS0342D/HRS_0342D-0072.htm"
HI_IWS = "https://health.hawaii.gov/wastewater/home/iws/"
ID_S = "https://www.deq.idaho.gov/water-quality/wastewater/septic-and-septage/"
ID_N = "https://www.deq.idaho.gov/proper-septic-system-operation-and-maintenance-protect-human-health-and-idahos-water-quality/"
ID_G = "https://www2.deq.idaho.gov/admin/LEIA/api/document/download/15300"
ID_R = "https://files.dfm.idaho.gov/dfm-admin-website/rules/current/58/580103.pdf"
ID_D = "https://legislature.idaho.gov/statutesrules/idstat/title39/t39ch4/sect39-408/"
IL_C = "https://www.ilga.gov/agencies/JCAR/EntirePart?titlepart=07700905"
IL_E = "https://epa.illinois.gov/topics/drinking-water/private-well-users/septic-system-maintenance.html"
IN_P = "https://www.extension.purdue.edu/extmedia/AY/AY-377-W.pdf"
IN_J = "https://www.in.gov/localhealth/jaspercounty/environmental-health/maintaining-a-septic-system/"
IN_M = "https://www.in.gov/localhealth/miamicounty/files/special_fs_01.pdf"

STATES = [
dict(slug="district-of-columbia", name="District of Columbia", abbr="DC",
 title="BioOne in Washington, DC: Drains and Grease Traps | Express Septic",
 desc="Almost every DC property is on public sewer. What that means for BioOne, which is also labeled for drains and grease traps, and what DC law says.",
 hero="Washington, DC is almost entirely sewered. Here is what DC law says about connecting to the sewer, and where a drain maintainer still comes up.",
 intro="The District of Columbia is the least septic-dependent place in the country. DC law requires lots to drain into the public sewer where it is available, and in 1990 only a few hundred DC homes reported a septic tank or cesspool. For most DC buyers the relevant uses of BioOne are drain lines and grease traps, not a tank.",
 status="<strong>DC status:</strong> we did not find a District rule against selling a bacterial drain or septic maintainer. That reflects a search, not a legal review. Questions about a property's sewer connection go to DC Water; questions about a remaining septic system go to the District's health and building authorities.",
 sections=[
  ("Sewer first, by law", f"<p>Section 8-201 of the DC Code provides for lots to be drained into the public sewers and connected with water mains. District municipal regulations in Title 21, section 901, cover the septic tank and subsoil disposal systems that remain where a sewer was not available. {a(DC_CODE, 'DC Code § 8-201')} · {a(DC_REG, '21 DCMR 901')}</p><p>For a new connection, DC Water issues a Water and Sewer Availability Certificate. {a(DC_W, 'DC Water')}</p>"),
  ("Where BioOne fits on a sewer", f"<p>BioOne's label covers drains and grease traps as well as septic tanks. On a sewered DC property, those are the likely uses: a slow kitchen or bathroom drain, or a small grease trap. It is a maintainer, not a drain opener, so a fully clogged line still needs a plumber. Doses for each use are on the {a(PRODUCT, 'product page')}. {a(LABEL, 'BioOne label')}</p>"),
 ],
 faq_intro="Questions we expect from DC residents and businesses. The product page has full dosing and first aid.",
 faq=[
  ("Do any homes in DC still use septic tanks?", f"Very few. The 1990 census counted 575 DC housing units on a septic tank or cesspool, 0.2% of the total. DC regulations still cover the systems that remain. {a(DC_REG, '21 DCMR 901')}"),
  ("I'm on DC sewer. Is there any reason to buy BioOne?", f"Its label includes drain-line and grease-trap uses. It won't open a blocked pipe; it's meant for routine maintenance. {a(LABEL, 'Label')}"),
  ("Is BioOne allowed in the District?", "We found no District rule against selling it, in a search that was not a full legal review. Businesses with grease traps should follow any requirements their sewer authority sets."),
  ("Who handles sewer connections in DC?", f"DC Water, which issues the Water and Sewer Availability Certificate for new connections. {a(DC_W, 'DC Water')}"),
  ("Will it clear a backed-up drain in my rowhouse?", "No. BioOne is not a drain opener. Call a plumber for a blocked line, then use the maintainer to help keep the line flowing."),
  ("Is it safe to keep under a kitchen sink in a DC apartment?", f"Only behind a child-proof latch, capped, where kids and pets can't get to it. If someone in a DC home swallows any, rinse the mouth, don't induce vomiting, and call {POISON}. {a(SDS, 'SDS')}"),
  ("Can you deliver to a DC address?", "Call or text @PHONE. We haven't set delivery times or shipping costs for the District."),
 ],
 order_h="Ordering in the District",
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering to a DC address. We are not quoting District shipping charges or delivery dates.",
 sources=[(DC_CODE, "DC Code § 8-201, Lots to be drained into public sewers"), (DC_REG, "21 DCMR 901, Septic tank and subsoil disposal systems"), (DC_W, "DC Water, Water and Sewer Availability Certificate")],
),
dict(slug="georgia", name="Georgia", abbr="GA",
 title="BioOne and Georgia Septic Systems | Express Septic",
 desc="Georgia's rules ban strong acids, bases, and solvents in septic systems, and Georgia DPH advises against additives, including biological ones.",
 hero="Georgia DPH has a written advisory against septic additives, including biological ones. Here is what it says and what Georgia's rule bans.",
 intro="Georgia's Department of Public Health (DPH) oversees onsite sewage systems through county environmental health offices. It has published a specific advisory on septic additives, and it does not exempt bacterial products. Anyone considering BioOne in Georgia should read that advisory first.",
 status=f"<strong>Georgia status:</strong> we checked Georgia's onsite sewage rule. It bans strong bases, strong acids, and organic solvents in a system, and BioOne's disclosed ingredients are none of those, so the rule does not bar it. Georgia DPH advises against all additives, including biological ones. {a(GA_RULE, 'Rule 511-3-1')} · {a(GA_ADV, 'DPH advisory')}",
 sections=[
  ("What the rule bans, and what DPH advises", f"<p>Rule 511-3-1-.17 prohibits putting strong bases, acids, or organic solvents into an onsite system. Separately, DPH's septic additives advisory recommends against using additives at all, and it includes biological products in that advice. {a(GA_RULE, 'Ga. Comp. R. & Regs. 511-3-1')} · {a(GA_ADV, 'Georgia DPH advisory')}</p><p>We are not going to argue with the state health department. If you follow DPH's advice, you don't need BioOne. If you choose to use it, it doesn't replace pumping.</p>"),
  ("Georgia pumping guidance", f"<p>DPH's background document on onsite systems recommends pumping a conventional tank every three to five years. Its table puts a 1,000-gallon tank serving three to four people at roughly 2.6 to 3.7 years, and a disposal shortens that. {a(GA_BG, 'Georgia DPH background document')}</p>"),
 ],
 faq_intro="Georgia-only answers. For product details, see the BioOne product page.",
 faq=[
  ("Does Georgia's health department recommend BioOne?", f"No. DPH's advisory recommends against septic additives, biological ones included. {a(GA_ADV, 'DPH advisory')}"),
  ("Is BioOne banned in Georgia?", f"No. Georgia's rule bans strong bases, acids, and organic solvents in onsite systems. BioOne's disclosed ingredients don't fall into those groups. {a(GA_RULE, 'Rule 511-3-1')}"),
  ("How often should a Georgia family of four pump a 1,000-gallon tank?", f"DPH's table works out to about every 2.6 years for four people, and about 3.7 years for three. Disposals shorten it. {a(GA_BG, 'DPH')}"),
  ("Who permits septic systems in Georgia?", "County environmental health offices, working under Georgia DPH. They're the right call for questions about your property."),
  ("If I ignore the advisory, does BioOne replace pump-outs?", f"No. Its first labeled dose is poured in right after a pump-out, then 4 ounces a month. {a(LABEL, 'Label')}"),
  ("Can it go in a Georgia aerobic unit?", f"Check the manufacturer's manual or ask your service provider. If the maker of a Georgia unit rules out additives, don't use one."),
  ("What's the first aid if a child swallows some?", f"Rinse the child's mouth, don't induce vomiting, and call Poison Control at {POISON}. Store the jug out of reach of children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Georgia?", "Call or text @PHONE to ask. Georgia shipping prices and delivery times aren't set."),
 ],
 order="Georgia orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We have not set shipping charges or delivery times for Georgia, and we do not offer pumping there.",
 sources=[(GA_ADV, "Georgia DPH, Septic tank additives advisory"), (GA_RULE, "Ga. Comp. R. & Regs. 511-3-1, On-site Sewage Management Systems"), (GA_BG, "Georgia DPH, Background and use of onsite wastewater treatment systems in Georgia")],
),
dict(slug="hawaii", name="Hawaii", abbr="HI",
 title="BioOne and Hawaii Septic Systems and Cesspools | Express Septic",
 desc="Hawaii law requires every cesspool to be converted or connected to sewer by 2050. How that affects homeowners, and why BioOne is not a cesspool fix.",
 hero="Hawaii is phasing out cesspools by 2050. Here is what the Department of Health requires, and what an additive can't do.",
 intro="Hawaii's biggest onsite wastewater issue is the cesspool. State law requires every cesspool to be upgraded to an approved individual wastewater system or connected to a sewer by January 1, 2050. The Department of Health's Wastewater Branch oversees that work.",
 status="<strong>Hawaii status:</strong> our search found no Hawaii rule against selling a bacterial septic additive, but we haven't reviewed every Hawaii regulation. No additive satisfies the cesspool conversion requirement. Contact the DOH Wastewater Branch with questions about your system.",
 sections=[
  ("The 2050 cesspool deadline", f"<p>Hawaii Revised Statutes section 342D-72 requires all cesspools to be converted to a Department of Health-approved individual wastewater system or connected to a sewer by January 1, 2050, unless the Director of Health grants an exemption. DOH says some events, such as certain renovations or spills, can require conversion sooner. {a(HI_HRS, 'HRS § 342D-72')} · {a(HI_FAQ, 'DOH Wastewater Branch FAQ')}</p><p>For a conversion, DOH points owners to a licensed engineer for the design and a properly licensed contractor for the work. {a(HI_IWS, 'DOH, Individual Wastewater Systems')}</p>"),
  ("Where BioOne does and doesn't fit", f"<p>BioOne's directions are written for drains, septic tanks, grease traps, and drain fields. It is not a cesspool conversion, and adding it does not change a property's obligations under the 2050 law. For a septic tank or aerobic unit that replaced a cesspool, follow the system designer's or manufacturer's instructions before adding anything. See the {a(PRODUCT, 'product page')} for doses.</p>"),
 ],
 faq_intro="Questions specific to Hawaii. The product page covers general use and safety.",
 faq=[
  ("Can BioOne help me avoid converting my Hawaii cesspool?", f"No. State law requires conversion or sewer connection by January 1, 2050 unless DOH grants an exemption. No product changes that. {a(HI_HRS, 'HRS § 342D-72')}"),
  ("Who oversees wastewater systems in Hawaii?", f"The Department of Health's Wastewater Branch. {a(HI_FAQ, 'DOH')}"),
  ("Is BioOne allowed in Hawaii?", "We found no Hawaii prohibition in our search, which wasn't a full legal review. Ask the DOH Wastewater Branch if you're unsure about your system."),
  ("My cesspool was replaced with an aerobic unit. Can I add BioOne?", f"Ask the unit's manufacturer first. Aerobic units that replace Hawaii cesspools have their own maintenance requirements."),
  ("Who designs a cesspool conversion?", f"DOH directs owners to a licensed civil engineer for plans and a properly licensed contractor for installation. {a(HI_IWS, 'DOH')}"),
  ("Does island heat affect storage?", f"Keep the jug cool, capped, and out of direct sun. BioOne says its bacteria survive up to 105°F, so a hot car or lanai isn't a good place for it. {a(FAQ, 'BioOne FAQ')}"),
  ("What if someone swallows it?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. Keep it away from children and pets. {a(SDS, 'SDS')}"),
  ("Do you ship to Hawaii?", "Call or text @PHONE to ask. We haven't set Hawaii shipping costs or delivery times."),
 ],
 order="To ask about an order to Hawaii, call or text <a href=\"tel:@TEL\">@PHONE</a>. We aren't quoting delivery times or shipping charges to the islands yet.",
 sources=[(HI_FAQ, "Hawaii DOH Wastewater Branch, General Info and FAQ"), (HI_HRS, "Hawaii Revised Statutes § 342D-72"), (HI_IWS, "Hawaii DOH Wastewater Branch, Individual Wastewater Systems")],
),
dict(slug="idaho", name="Idaho", abbr="ID",
 title="BioOne and Idaho Septic Systems | Express Septic",
 desc="Idaho DEQ says to pump every three to five years and inspect yearly, and its homeowner guide calls additives unnecessary. How BioOne fits in Idaho.",
 hero="Idaho DEQ and the state's public health districts share septic oversight. Here is what DEQ says about pumping and additives.",
 intro="The Idaho Department of Environmental Quality (DEQ) writes the state's septic rules and guidance, and Idaho's public health districts issue permits. DEQ's homeowner guide does not recommend additives. We put that up front because it's the state's position.",
 status="<strong>Idaho status:</strong> we found no Idaho rule against selling a bacterial septic additive, based on a search rather than a legal review. Idaho DEQ guidance calls additives unnecessary. Check with your public health district before using one.",
 sections=[
  ("DEQ's maintenance advice", f"<p>DEQ recommends pumping a septic tank every three to five years, depending on use and sludge buildup, and an annual inspection, especially for systems with electrical parts. {a(ID_N, 'Idaho DEQ')} · {a(ID_S, 'DEQ, Septic and Septage')}</p><p>DEQ's homeowner guide says additives are not needed and don't reduce the need for pumping. {a(ID_G, 'DEQ, A Homeowner’s Guide to Septic Systems (PDF)')}</p>"),
  ("Seven public health districts run permits", f"<p>Idaho's Individual/Subsurface Sewage Disposal Rules, IDAPA 58.01.03, set minimum standards for designing, siting, building, and using onsite systems, and for pumping and disposing of septage. Idaho's seven public health districts administer those rules under an agreement with DEQ: they do site evaluations, issue permits, inspect installations, and keep permit records. {a(ID_S, 'DEQ, Septic and Septage')}</p><p>Under the rules, installing, modifying, repairing, or expanding a system generally needs a valid installation permit, with limited exceptions. DEQ advises having a site evaluation done by the district and a licensed installer before you buy property. Idaho Code 39-408 sets which counties belong to each district; Ada County, for example, is in District 4 and Kootenai County in District 1. {a(ID_R, 'IDAPA 58.01.03 (PDF)')} · {a(ID_D, 'Idaho Code 39-408')}</p>"),
  ("Shallow groundwater and aerobic units", f"<p>DEQ or a health district may require a nutrient-pathogen evaluation, a review of how a system could affect water quality, where soil is shallow, where coarse gravel dominates, or where groundwater or fractured bedrock is within 10 feet of the surface. On sites like these, DEQ says an extended treatment package system (an aerobic treatment unit) may be required. {a(ID_S, 'DEQ')}</p><p>Those units need constant electricity. DEQ requires at least one operation and maintenance visit and effluent monitoring each year by a certified service provider, and an annual report to the health district by July 31. The owner is responsible for meeting those permit terms. {a(ID_S, 'DEQ, Extended treatment package systems')}</p>"),
 ],
 faq_intro="Idaho-specific questions. See the BioOne product page for doses and ingredients.",
 faq=[
  ("What does Idaho DEQ say about septic additives?", f"Its homeowner guide says they're unnecessary and don't reduce pumping. {a(ID_G, 'DEQ guide')}"),
  ("Can BioOne be used legally in Idaho?", "We didn't find a rule against it, though we haven't reviewed all Idaho regulations. Your public health district can confirm."),
  ("How often should an Idaho tank be pumped?", f"DEQ says every three to five years based on use and sludge, with a yearly inspection. {a(ID_N, 'DEQ')}"),
  ("Who issues septic permits in Idaho?", f"One of Idaho's seven public health districts, depending on your county. They administer IDAPA 58.01.03 for DEQ. {a(ID_S, 'DEQ')}"),
  ("Can I keep BioOne in an unheated Idaho shop over winter?", f"No. BioOne warns that freezing lowers the bacteria's viability, so store it in a heated space, capped and out of the sun. {a(FAQ, 'BioOne FAQ')}"),
  ("My Idaho home has an aerobic treatment unit. What does DEQ require?", f"A yearly maintenance visit and effluent sample by a certified service provider, plus a report to your health district by July 31. Ask that provider before adding BioOne. {a(ID_S, 'DEQ')}"),
  ("Do I need a permit to repair an Idaho septic system?", f"Usually. IDAPA 58.01.03 requires an installation permit to install, modify, repair, or expand a system, with a few listed exceptions. Your health district can tell you which applies. {a(ID_R, 'IDAPA 58.01.03')}"),
  ("What's the first aid for eye contact?", f"Rinse with plenty of water for at least 15 minutes. If swallowed, rinse the mouth, don't induce vomiting, and call {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order for Idaho?", "Call or text @PHONE. We are not quoting Idaho shipping charges or delivery times."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about an Idaho order. Delivery times and shipping costs for Idaho aren't set.",
 sources=[(ID_S, "Idaho DEQ, Septic and Septage"), (ID_R, "IDAPA 58.01.03, Individual/Subsurface Sewage Disposal Rules (PDF)"), (ID_D, "Idaho Code 39-408, public health districts"), (ID_N, "Idaho DEQ, Proper septic system operation and maintenance"), (ID_G, "Idaho DEQ, A Homeowner's Guide to Septic Systems (PDF)")],
),
dict(slug="illinois", name="Illinois", abbr="IL",
 title="BioOne and Illinois Septic Systems | Express Septic",
 desc="Illinois' Private Sewage Disposal Code calls for tank evaluations and pumping when solids pass a third of capacity. How BioOne fits in Illinois.",
 hero="Illinois' Private Sewage Disposal Code sets when a tank should be evaluated and pumped. Here is what it says.",
 intro="Illinois regulates private septic systems through the Private Sewage Disposal Code, administered by the Illinois Department of Public Health (IDPH) and local health departments. The code is more specific than most about when a tank should be checked.",
 status="<strong>Illinois status:</strong> our search found no Illinois rule against selling a bacterial septic additive. It was not a full legal review. Ask your county health department before you use any additive.",
 sections=[
  ("Evaluation and pumping under the Illinois code", f"<p>The Private Sewage Disposal Code, 77 Ill. Adm. Code 905, says a residential septic tank should be evaluated within three years of installation and then at least every five years, and pumped when scum and settled solids exceed one-third of the tank's liquid capacity. {a(IL_C, '77 Ill. Adm. Code 905')}</p><p>Illinois EPA also publishes homeowner maintenance tips for households on private wells and septic systems. {a(IL_E, 'Illinois EPA')}</p>"),
  ("BioOne alongside that schedule", f"<p>BioOne's label calls for a half-gallon dose after a pump-out, then 4 ounces a month. That fits between the evaluations and pump-outs the code describes; it doesn't change them. {a(LABEL, 'BioOne label')}</p>"),
 ],
 faq_intro="Illinois questions. The BioOne product page covers ingredients, dosing, and first aid.",
 faq=[
  ("Can I use BioOne in Illinois?", "We found no Illinois rule against it in our search. That isn't a full legal review; your county health department can confirm."),
  ("How often does Illinois say a tank should be evaluated?", f"Within three years of installation, then at least every five years for a residence. {a(IL_C, '77 Ill. Adm. Code 905')}"),
  ("When does an Illinois tank need pumping?", f"When scum and settled solids pass one-third of the liquid capacity, under the Private Sewage Disposal Code. {a(IL_C, 'Part 905')}"),
  ("Who enforces septic rules in Illinois?", "IDPH and local health departments. Your county health department handles permits and complaints."),
  ("Will BioOne stretch the time between Illinois pump-outs?", f"Don't count on it. Pump when the code's one-third threshold is reached. EPA says additives don't replace pumping. {a(EPA_FS, 'EPA')}"),
  ("Can it go in an Illinois aerobic system?", f"Ask the system's manufacturer first; if its instructions rule out additives, skip BioOne in your Illinois unit."),
  ("How should I store it through an Illinois winter?", f"Indoors, above freezing, capped, and away from children and pets. BioOne says freezing reduces its effectiveness. {a(FAQ, 'BioOne FAQ')}"),
  ("How do I order to Illinois?", "Call or text @PHONE. We aren't quoting Illinois shipping charges or delivery times."),
 ],
 order="For an Illinois address, call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering. Shipping prices and delivery dates for Illinois aren't set.",
 sources=[(IL_C, "77 Ill. Adm. Code 905, Private Sewage Disposal Code"), (IL_E, "Illinois EPA, Septic System Maintenance")],
),
dict(slug="indiana", name="Indiana", abbr="IN",
 title="BioOne and Indiana Septic Systems | Express Septic",
 desc="Purdue Extension and Indiana county health departments say to pump every three to five years and discourage additives. Where BioOne fits.",
 hero="Purdue Extension and Indiana's county health departments give consistent septic advice. Here is what they say about pumping and additives.",
 intro="In Indiana, county health departments permit and inspect residential septic systems. Purdue Extension and several of those departments publish homeowner guidance, and they are skeptical of additives.",
 status="<strong>Indiana status:</strong> we found no Indiana rule against selling a bacterial septic additive in our search, which was not a legal review. Several county health departments advise against additives. Ask yours before using one.",
 sections=[
  ("What Indiana agencies advise", f"<p>Jasper County's health department, for example, tells homeowners they are responsible for their own system, to have the tank inspected about every three years, and to pump it every three to five years. {a(IN_J, 'Jasper County Health Department')}</p><p>Miami County's fact sheet on septic tank additives says they are unnecessary and can let solids escape and clog the absorption field. {a(IN_M, 'Miami County fact sheet (PDF)')} Purdue Extension's AY-377-W covers the same basics. {a(IN_P, 'Purdue AY-377-W (PDF)')}</p>"),
  ("If you choose to use BioOne", f"<p>It doesn't replace pumping. The label's first dose follows a pump-out. See the {a(PRODUCT, 'product page')} for the amounts.</p>"),
 ],
 faq_intro="Answers for Indiana homeowners. General product information is on the BioOne product page.",
 faq=[
  ("Is BioOne legal in Indiana?", "We found no state rule against it, though our search wasn't a full legal review. Your county health department can confirm."),
  ("What do Indiana county health departments say about additives?", f"Miami County's fact sheet calls them unnecessary and warns they can push solids into the absorption field. {a(IN_M, 'Miami County')}"),
  ("How often should I pump in Indiana?", f"County guidance such as Jasper County's says every three to five years, with an inspection about every three. {a(IN_J, 'Jasper County')}"),
  ("Who do I call about my Indiana septic system?", "Your county health department, which permits and inspects residential systems."),
  ("Is there Purdue guidance I can read?", f"Yes, Purdue Extension's AY-377-W on keeping an on-site sewage system working. {a(IN_P, 'AY-377-W')}"),
  ("Can I add BioOne to an aerobic unit in Indiana?", f"Follow the aerobic unit's manual. If the manufacturer doesn't allow additives, leave BioOne out of the Indiana system."),
  ("What if my dog licks up a spill?", f"Call your vet. For people: rinse the mouth if swallowed, don't induce vomiting, and call {POISON}. Wipe up spills and keep the jug capped. {a(SDS, 'SDS')}"),
  ("How do I order to Indiana?", "Call or text @PHONE. Indiana shipping costs and delivery times are not set."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> about ordering to Indiana. We have not set delivery times or shipping prices there.",
 sources=[(IN_J, "Jasper County (IN) Health Department, Maintaining a Septic System"), (IN_M, "Miami County (IN) Health Department, Septic Tank Additives (PDF)"), (IN_P, "Purdue Extension, AY-377-W (PDF)")],
),
]
