from .common import a, LABEL, FAQ, SDS, EPA_FS, PRODUCT, POISON

VT_A = "https://dec.vermont.gov/sites/dec/files/dwgwp/ro/pdf/itemsavoidonsitesewagesystem.pdf"
VT_H = "https://www.healthvermont.gov/sites/default/files/document/env-tho-manual-wastewater.pdf"
VA_O = "https://www.vdh.virginia.gov/environmental-health/onsite-sewage-system-owner-responsibilities/"
VA_R = "https://law.lis.virginia.gov/admincode/title9/agency25/chapter830/section130/"
WA_L = "https://www.doh.wa.gov/sites/default/files/legacy/Documents/Pubs/337-025.pdf"
WA_S = "https://apps.leg.wa.gov/rcw/default.aspx?cite=70A.105.060"
WA_I = "https://apps.leg.wa.gov/WAC/default.aspx?cite=246-272A-0270"
WA_C = "https://doh.wa.gov/community-and-environment/wastewater-management/septic-system/caring-your-system"
WA_M = "https://doh.wa.gov/sites/default/files/legacy/Documents/Pubs/332-166.pdf"
WV_D = "https://dep.wv.gov/citizens/Documents/SepticSystems.pdf"
WV_H = "https://oehs.wvdhhr.org/phs/on-site-wastewater-management"
WY_R = "https://rules.wyo.gov/AjaxHandler.ashx?RULE_VERSION_ID=13245&handler=GetRuleVersionHTML"

STATES = [
dict(slug="vermont", name="Vermont", abbr="VT",
 title="BioOne and Vermont Septic Systems | Express Septic",
 desc="Vermont had the highest share of homes on septic in the 1990 census. Vermont DEC lists additives among items to keep out of onsite systems.",
 hero="Vermont relies on septic more than any other state. Here is what Vermont DEC says to keep out of a system.",
 intro="In the 1990 census, 55% of Vermont housing units used a septic tank or cesspool, the highest share of any state. Vermont's Department of Environmental Conservation (DEC) regulates onsite systems, and it publishes a list of items to keep out of them.",
 status="<strong>Vermont status:</strong> we found no ban on septic additives in Vermont's onsite rules, but Vermont DEC's guidance advises against them. Check with DEC's regional office before using one.",
 sections=[
  ("DEC's items to avoid", f"<p>Vermont DEC's handout on items to avoid putting in an onsite sewage system includes septic additives, alongside grease, harsh chemicals, and non-degradable items. {a(VT_A, 'Vermont DEC, Items to avoid (PDF)')}</p><p>The Vermont Department of Health's town health officer manual also covers onsite wastewater systems and when local officials get involved. {a(VT_H, 'Vermont Department of Health, THO manual (PDF)')}</p>"),
  ("Vermont winters", f"<p>BioOne must not freeze. The manufacturer says freezing reduces bacteria viability, so keep the jug in a heated part of the house, not a mudroom or barn. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="Vermont-specific questions. The product page covers dosing and first aid.",
 faq=[
  ("How common are septic systems in Vermont?", "In 1990, 55% of Vermont housing units used a septic tank or cesspool, the highest share in the country."),
  ("Does Vermont DEC recommend additives?", f"No. Its list of items to avoid in onsite systems includes additives. {a(VT_A, 'Vermont DEC')}"),
  ("Is BioOne banned in Vermont?", "We found no ban in Vermont's onsite rules. Check with DEC's regional office for your property."),
  ("Who do I call about a failing Vermont system?", f"Your town health officer or DEC's regional office. The Health Department's THO manual explains the local role. {a(VT_H, 'THO manual')}"),
  ("Can the jug stay in an unheated barn?", f"No. Freezing reduces the bacteria's viability. Keep it in a heated room. {a(FAQ, 'BioOne FAQ')}"),
  ("Does BioOne replace pumping?", f"No. Its label begins with a dose right after a pump-out. {a(LABEL, 'Label')}"),
  ("What's the first aid if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Vermont?", "Call or text @PHONE. Vermont shipping costs and delivery times aren't set."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> about ordering to Vermont. We aren't quoting delivery dates or shipping charges there.",
 sources=[(VT_A, "Vermont DEC, Items to avoid in your onsite sewage system (PDF)"), (VT_H, "Vermont Department of Health, Town Health Officer manual: onsite wastewater (PDF)")],
),
dict(slug="virginia", name="Virginia", abbr="VA",
 title="BioOne and Virginia Septic Systems | Express Septic",
 desc="In Virginia's Chesapeake Bay Preservation Areas, septic systems must be pumped at least once every five years. What that means for BioOne buyers.",
 hero="Septic systems in Virginia's Chesapeake Bay Preservation Areas carry a five-year pump-out rule. Here are the details.",
 intro="The Virginia Department of Health (VDH) regulates onsite sewage systems. In localities covered by the Chesapeake Bay Preservation Act, there's an added requirement: septic systems in Chesapeake Bay Preservation Areas must be pumped out at least once every five years.",
 status="<strong>Virginia status:</strong> we found no Virginia rule against selling a bacterial septic additive. That's from a search, not a legal review. An additive does not satisfy the Bay Act pump-out requirement.",
 sections=[
  ("The five-year Bay Act pump-out", f"<p>VDH's owner responsibilities page and 9VAC25-830-130 say onsite systems in Chesapeake Bay Preservation Areas must be pumped out at least once every five years. Some localities accept an inspection report from a qualified professional showing the system doesn't need pumping. Your local government handles the paperwork. {a(VA_O, 'VDH, Owner Responsibilities')} · {a(VA_R, '9VAC25-830-130')}</p>"),
  ("Where BioOne fits", f"<p>BioOne doesn't count toward that pump-out. Its label dose follows a pump-out, and then 4 ounces monthly. For an alternative system with a treatment unit, use it only if the maker allows it. {a(LABEL, 'BioOne label')}</p>"),
 ],
 faq_intro="Virginia-specific questions. See the product page for dosing.",
 faq=[
  ("Does Virginia require septic pumping?", f"In Chesapeake Bay Preservation Areas, at least once every five years. {a(VA_R, '9VAC25-830-130')}"),
  ("Can an inspection replace the Bay Act pump-out?", f"Some localities accept an inspection report showing pumping isn't needed. Ask yours. {a(VA_O, 'VDH')}"),
  ("Will BioOne satisfy the five-year rule?", "No. The rule requires a pump-out or an accepted inspection."),
  ("Who regulates septic systems in Virginia?", f"The Virginia Department of Health. {a(VA_O, 'VDH')}"),
  ("Is BioOne legal in Virginia?", "We found no Virginia rule against it, though our search wasn't a full legal review."),
  ("Can I use it in a Virginia alternative system?", "Only if the treatment unit's maker allows it."),
  ("What if someone swallows it?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to Virginia?", "Call or text @PHONE. Virginia shipping costs and delivery times aren't set."),
 ],
 order="Virginia orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We haven't set delivery times or shipping prices for Virginia.",
 sources=[(VA_O, "Virginia Department of Health, Onsite Sewage System Owner Responsibilities"), (VA_R, "9VAC25-830-130, General performance criteria")],
),
dict(slug="washington", name="Washington", abbr="WA",
 title="BioOne and Washington Septic Systems | Express Septic",
 desc="Washington allows only septic additives on the Department of Health's list, and BIO ONE appears on it. Inspection rules and what Washington law says about marketing.",
 hero="Washington keeps a state list of septic additives, and BIO ONE is on it. Here is the list entry and Washington's inspection rules.",
 intro="Washington is one of a few states that controls septic additives directly. Under RCW 70A.105.060, an additive can't be used, sold, or distributed in Washington unless the Department of Health (DOH) has reviewed its ingredients and placed it on the state list. “BIO ONE” is on that list.",
 status=f"<strong>Washington status:</strong> the DOH list of septic additives (publication 337-025, December 2024) includes “BIO ONE, Liquid, One Biotechnology, PO Box 758, Oneco, FL.” Washington law does not allow sellers to market an additive as backed by DOH, and we don't. Being on the list is not a performance finding. {a(WA_L, 'DOH list (PDF)')} · {a(WA_S, 'RCW 70A.105.060')}",
 sections=[
  ("The Washington additive law", f"<p>RCW 70A.105.060 bars the use, sale, or distribution of an onsite sewage additive in Washington unless DOH has reviewed its ingredients. Manufacturers must resubmit when a formula changes. The statute also bars using DOH's review in advertising. {a(WA_S, 'RCW 70A.105.060')}</p><p>BIO ONE is listed under One Biotechnology of Oneco, Florida, an earlier name in the company family now under Phibro. We've suggested the manufacturer confirm the listing covers the current 64 oz formula. {a(WA_L, 'DOH 337-025')}</p>"),
  ("Inspection rules", f"<p>WAC 246-272A-0270 requires owners to have a gravity system inspected at least every three years and all other systems every year, and a local health officer may require more. In Puget Sound Marine Recovery Areas, local health jurisdictions may set stricter programs. {a(WA_I, 'WAC 246-272A-0270')} · {a(WA_M, 'DOH 332-166 (PDF)')} · {a(WA_C, 'DOH, Caring for Your Septic System')}</p>"),
 ],
 faq_intro="Washington-specific questions. Dosing and first aid are on the BioOne product page.",
 faq=[
  ("Is BioOne on Washington's septic additive list?", f"Yes, as “BIO ONE, Liquid, One Biotechnology, PO Box 758, Oneco, FL” in DOH publication 337-025 (December 2024). {a(WA_L, 'DOH list')}"),
  ("Does the listing mean DOH says it works?", "No. The list reflects an ingredient review, and Washington law doesn't allow sellers to market it as a DOH endorsement."),
  ("Which Washington law covers additives?", f"RCW 70A.105.060. {a(WA_S, 'RCW')}"),
  ("How often must a Washington gravity system be inspected?", f"At least every three years; other system types every year. {a(WA_I, 'WAC 246-272A-0270')}"),
  ("I'm in a Puget Sound Marine Recovery Area. Anything different?", f"Your local health jurisdiction may require more frequent inspections. {a(WA_M, 'DOH 332-166')}"),
  ("Can I add BioOne to my Washington pressurized or aerobic system?", "For an aerobic or proprietary treatment unit, only if the maker allows it. Keep up the annual inspection."),
  ("What first aid applies if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it away from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Washington?", "Call or text @PHONE. Washington shipping costs and delivery times aren't set."),
 ],
 order="For a Washington address, call or text <a href=\"tel:@TEL\">@PHONE</a> to ask about ordering. We aren't quoting Washington delivery dates or shipping charges.",
 sources=[(WA_L, "Washington DOH, septic additives list, publication 337-025 (PDF, December 2024)"), (WA_S, "RCW 70A.105.060"), (WA_I, "WAC 246-272A-0270"), (WA_M, "Washington DOH, Puget Sound septic management programs, 332-166 (PDF)"), (WA_C, "Washington DOH, Caring for Your Septic System")],
),
dict(slug="west-virginia", name="West Virginia", abbr="WV",
 title="BioOne and West Virginia Septic Systems | Express Septic",
 desc="West Virginia guidance says chemical and biological additives are unnecessary. Here is what the state's environmental and health agencies say.",
 hero="West Virginia's environmental and health agencies both publish septic guidance. Here is what they say about additives and maintenance.",
 intro="In West Virginia, the state health department's Office of Environmental Health Services oversees on-site wastewater systems, and the Department of Environmental Protection (WV DEP) publishes homeowner guidance. That guidance treats additives as unnecessary.",
 status="<strong>West Virginia status:</strong> our search found no West Virginia rule against selling a bacterial septic additive. It wasn't a full legal review. State guidance calls additives unnecessary. Ask your county health department before using one.",
 sections=[
  ("WV DEP's septic brochure", f"<p>WV DEP's septic system brochure covers how a system works, keeping grease and chemicals out, and watching for soggy ground or odors over the drain field. It says chemical and biological additives are unnecessary. {a(WV_D, 'WV DEP, Septic Tank brochure (PDF)')}</p>"),
  ("Who to contact", f"<p>The Office of Environmental Health Services' on-site wastewater program and county health departments handle permits and complaints. {a(WV_H, 'WV OEHS, On-Site Wastewater Management')}</p><p>If you use BioOne, its label dose follows a pump-out, and it isn't a substitute for one. {a(LABEL, 'BioOne label')}</p>"),
 ],
 faq_intro="West Virginia questions. The product page covers dosing and first aid.",
 faq=[
  ("What does West Virginia guidance say about additives?", f"That chemical and biological additives are unnecessary. {a(WV_D, 'WV DEP')}"),
  ("Who oversees septic systems in West Virginia?", f"The Office of Environmental Health Services and county health departments. {a(WV_H, 'OEHS')}"),
  ("Is BioOne legal in West Virginia?", "We found no rule against it, but our search wasn't a full legal review."),
  ("What warning signs does WV DEP list?", f"Soggy ground, flooding, or odors over the drain field. {a(WV_D, 'WV DEP')}"),
  ("Does BioOne fix a soggy drain field?", "No. Call your county health department or a septic professional."),
  ("Can I use it in a West Virginia aerobic unit?", "Only if the unit's maker allows it."),
  ("What if a child swallows some?", f"Rinse the mouth, don't induce vomiting, and call Poison Control at {POISON}. {a(SDS, 'SDS')}"),
  ("How do I order to West Virginia?", "Call or text @PHONE. West Virginia shipping costs and delivery times aren't set."),
 ],
 order="Call or text <a href=\"tel:@TEL\">@PHONE</a> about ordering to West Virginia. Shipping prices and delivery times aren't set for West Virginia.",
 sources=[(WV_D, "WV DEP, Septic Tank brochure (PDF)"), (WV_H, "WV Office of Environmental Health Services, On-Site Wastewater Management")],
),
dict(slug="wyoming", name="Wyoming", abbr="WY",
 title="BioOne and Wyoming Septic Systems | Express Septic",
 desc="Wyoming's Chapter 25 bars chemical or biochemical additives that would harm groundwater and requires pumping as needed. Where BioOne fits.",
 hero="Wyoming's small wastewater rule speaks to additives directly. Here is what Chapter 25 says.",
 intro="The Wyoming Department of Environmental Quality (WDEQ) regulates small wastewater systems under Chapter 25 of its water quality rules, and some counties run delegated programs. Chapter 25 is one of the few state rules that mentions additives directly.",
 status=f"<strong>Wyoming status:</strong> Chapter 25, Section 18 says an owner shall not add any chemical or biochemical additive that would adversely affect groundwater quality. We are not aware of any finding that BioOne does, but we have not seen a WDEQ review of it either. Check with WDEQ or your county before using it. {a(WY_R, 'WDEQ Chapter 25')}",
 sections=[
  ("What Chapter 25, Section 18 says", f"<p>For systems that dispose of wastewater through land application or subsurface filtration, the owner “shall not add any chemical or biochemical additive to the system that would adversely affect the quality of the groundwater.” The same section says septic tanks shall be pumped as needed to prevent solids carryover into the soil absorption system. {a(WY_R, 'WDEQ Chapter 25, Section 18')}</p>"),
  ("Where BioOne fits", f"<p>BioOne's safety data sheet lists its ingredients and says it isn't hazardous under OSHA, but that is not a groundwater determination by WDEQ. Pumping as needed is the rule in either case. {a(SDS, 'SDS')} Wyoming winters can freeze an unheated space, and BioOne must not freeze. {a(FAQ, 'BioOne FAQ')}</p>"),
 ],
 faq_intro="Wyoming-specific answers. See the product page for doses.",
 faq=[
  ("Does Wyoming regulate septic additives?", f"Chapter 25 bars additives that would adversely affect groundwater quality. {a(WY_R, 'Chapter 25')}"),
  ("Has WDEQ reviewed BioOne?", "We haven't seen a WDEQ review. Ask WDEQ or your county if you want a determination."),
  ("How often does Wyoming require pumping?", f"As needed to prevent solids from carrying over into the absorption system. {a(WY_R, 'Section 18')}"),
  ("Who regulates small wastewater systems in Wyoming?", "WDEQ, with some counties running delegated programs."),
  ("Does BioOne replace pumping in Wyoming?", f"No. The rule requires pumping as needed, and BioOne's label starts after a pump-out. {a(LABEL, 'Label')}"),
  ("Can I keep the jug in a ranch outbuilding over winter?", f"Not if it freezes. BioOne says freezing reduces bacteria viability. {a(FAQ, 'BioOne FAQ')}"),
  ("What's the first aid if swallowed?", f"Rinse the mouth, don't induce vomiting, and call {POISON}. Keep it from children and pets. {a(SDS, 'SDS')}"),
  ("How do I order to Wyoming?", "Call or text @PHONE. Wyoming shipping costs and delivery times aren't set."),
 ],
 order="Wyoming orders: call or text <a href=\"tel:@TEL\">@PHONE</a>. We haven't set shipping charges or delivery dates for Wyoming.",
 sources=[(WY_R, "Wyoming DEQ Water Quality Rules, Chapter 25")],
),
]
