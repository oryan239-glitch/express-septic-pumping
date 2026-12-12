"""Phase 1 audience pages: city pages for property managers/rental owners and builders/contractors,
three riser pages, and a septic pump installation page. Built from build.py via build(); link blocks
are appended to existing pages through page_append(). All facts are cited to public sources or to
facts already on the site. Prices use build.py tokens ([[RISER]], [[PUMP]], ...)."""
import re
import audience_content_pm as PM
import audience_content_builders as BU
import audience_content_other as OT

CITIES=[("Cape Coral","cape-coral"),("Lehigh Acres","lehigh-acres"),("Fort Myers","fort-myers"),
        ("Naples","naples"),("Bonita Springs","bonita-springs"),("Estero","estero")]
def pm_path(slug): return f"/septic-for-property-managers-and-rentals-{slug}-fl/"
def bu_path(slug): return f"/septic-service-for-builders-and-contractors-{slug}-fl/"
def pump_city_path(slug): return f"/septic-tank-pumping-{slug}-fl/"
RISER_WHY="/why-install-a-septic-tank-riser/"
RISER_COST="/septic-tank-riser-installation-cost/"
RISER_RENT="/septic-risers-for-rentals-and-property-managers/"
PUMP="/septic-pump-installation/"
ALL_PATHS=([pm_path(s) for _,s in CITIES]+[bu_path(s) for _,s in CITIES]+[RISER_WHY,RISER_COST,RISER_RENT,PUMP])

SRC={
 "epa":("U.S. EPA, How to care for your septic system","https://www.epa.gov/septic/how-care-your-septic-system"),
 "fgua":("FGUA, Lehigh Acres service area description","https://fgua.com/docs/systems/System-Description-Lehigh-Acres-Lee.pdf"),
 "leelehigh":("Lee County, Lehigh Acres septic-to-sewer planning document","https://www.leegov.com/dhs/Documents/Grant%20Programs/LeeCountyPD_GPS4.pdf"),
 "estero":("Village of Estero, Septic to Sewer","https://estero-fl.gov/sewer/"),
 "esterotoday":("EsteroToday, Utilities Expansion Program update (2025)","https://esterotoday.com/uepupdate2025/"),
 "bsu":("Bonita Springs Utilities, Sun Village septic-to-sewer","https://bsu.us/sunvillage/"),
 "bsufaq":("Bonita Springs Utilities, Sans Souci FAQ","https://bsu.us/sanssouci-faqs/"),
 "fmcity":("City of Fort Myers Utilities","https://www.cityftmyers.com/utilities"),
 "lcu":("Lee County Utilities","https://www.leegov.com/utilities"),
 "uep":("City of Cape Coral, Utilities Extension Project","https://www.capecoral.gov/departments/public_works/capital_improvements/utilities_extension_project_uep/index.php"),
 "uepn1":("City of Cape Coral, North 1 UEP","https://www.capecoral.gov/departments/public_works/capital_improvements/utilities_extension_project_uep/north_1_uep.php"),
 "ccrent":("City of Cape Coral, Rental Property Registration","https://www.capecoral.gov/rentalregistration"),
 "fw":("Florida Weekly, Cape Coral's canals (2025)","https://www.floridaweekly.com/articles/fort-myers-arts-and-entertainment-news/fort-myers/cape-corals-canals-the-backbone-of-a-resilient-city/"),
 "stat":("Florida Statutes 381.0065, onsite sewage treatment and disposal systems","http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0300-0399/0381/Sections/0381.0065.html"),
 "dohnew":("Florida Department of Health in Lee County, new septic system application requirements","https://lee.floridahealth.gov/programs-and-services/environmental-health/onsite-sewage-disposal/permits/ostds-new-permit/"),
 "dohab":("Florida Department of Health in Lee County, septic tank abandonment","https://lee.floridahealth.gov/programs-and-services/environmental-health/onsite-sewage-disposal/permits/abandonments/"),
 "fac":("Florida Administrative Code 64E-6.011, abandonment of systems","https://flrules.elaws.us/fac/64e-6.011"),
 "lsi":("LSI Companies, Market Trends Q2 2026 (permit counts for the year ending June 2026)","https://lsicompanies.com/wp-content/uploads/2026/08/lsi-market-trends-q2-2026-final.pdf"),
}
def _link(k): return f'<a href="{SRC[k][1]}" rel="noopener">{SRC[k][0]}</a>'
def _short(k): return f'<a href="{SRC[k][1]}" rel="noopener">{SRC[k][0]}</a>'
def cite(text):
  """Replace @key@ markers with a source link (full source title)."""
  def rep(m):
    k=m.group(1)
    return "("+_link(k)+")"
  return re.sub(r"@([a-z0-9]+)@",rep,text)
def srcs_html(keys):
  return "<h2>Sources</h2><ul class='srcs'>"+"".join(f"<li>{_link(k)}</li>" for k in keys)+"</ul>"

CTA=("<p><a class='btn primary' href='tel:+12394513261'>Call (239) 451-3261</a> "
     "<a class='btn ghost' href='/contact/#quote'>Send a request</a></p>")

def _faq_ld(faq_ld,items): return faq_ld(items)

def _body(d):
  out=[d["lead"]]
  for h,t in d["sections"]:
    out.append(f"<h2>{h}</h2>"+t)
  if d.get("links"): out.append("<h2>"+d.get("links_h","Related pages")+"</h2>"+d["links"])
  out.append(CTA)
  if d.get("srcs"): out.append(srcs_html(d["srcs"]))
  return cite("".join(out))

def _svc_ld(name,url,BASE,PROV,offer=None,area=None):
  s={"@context":"https://schema.org","@type":"Service","name":name,"serviceType":name,"url":BASE+url,"provider":PROV}
  if area: s["areaServed"]={"@type":"City","name":area+", FL"}
  if offer: s["offers"]=offer
  return s

def build(page,crumbs_ld,faq_ld,faq_html,BASE,PROV,PRICES):
  RISER_FIG=PRICES["RISER_FIG"]; LIDS=PRICES["LIDS"]
  made=[]
  # --- city pages ---
  for kind,mod,pathf,crumb_label in (("pm",PM,pm_path,"Property managers and rentals"),("bu",BU,bu_path,"Builders and contractors")):
    for city,slug in CITIES:
      d=mod.PAGES[city]
      p=pathf(slug)
      body=_body(d)+"<h2>"+city+" questions</h2>"+faq_html(d["faq"])
      page(p,d["title"],d["desc"],d["h1"],body,
           [_svc_ld(d["svc"],p,BASE,PROV,area=city),faq_ld(d["faq"]),
            crumbs_ld([("Home",BASE+"/"),(crumb_label,BASE+(["/septic-for-property-managers-and-hoas/"] if kind=="pm" else ["/septic-service-for-builders-and-contractors/"])[0]),(city,BASE+p)])],
           trail=[("Home","/"),(crumb_label,("/septic-for-property-managers-and-hoas/" if kind=="pm" else "/septic-service-for-builders-and-contractors/")),(city,p)])
      made.append(p)
  # --- riser + pump pages ---
  for key,path in (("why",RISER_WHY),("cost",RISER_COST),("rent",RISER_RENT),("pump",PUMP)):
    d=OT.PAGES[key]
    body=_body(d)
    body=body.replace("@@RISER@@",RISER_FIG).replace("@@LIDS@@",LIDS)
    body+="<h2>Questions</h2>"+faq_html(d["faq"])
    extra=[faq_ld(d["faq"]),crumbs_ld([("Home",BASE+"/"),(d["crumb"],BASE+path)])]
    if d.get("offer"):
      off=dict(d["offer"]); off["price"]=PRICES["RISER_PRICE"] if key=="cost" else PRICES["PUMP_PRICE"]
      svc=_svc_ld(d["svc"],path,BASE,PROV,offer=off)
      svc["areaServed"]=[{"@type":"AdministrativeArea","name":"Lee County, FL"},{"@type":"AdministrativeArea","name":"Collier County, FL"}]
      extra.insert(0,svc)
    page(path,d["title"],d["desc"],d["h1"],body,extra,trail=[("Home","/"),(d["crumb"],path)])
    made.append(path)
  return made

# ---------- link blocks appended to existing pages ----------
def _ul(items): return "<ul>"+"".join(f"<li><a href='{u}'>{t}</a></li>" for t,u in items)+"</ul>"
def _pm_links(): return [(f"Septic service for property managers and rental owners in {c}",pm_path(s)) for c,s in CITIES]
def _bu_links(): return [(f"Septic service for builders and contractors in {c}",bu_path(s)) for c,s in CITIES]
RISER_LINKS=[("Why install a septic tank riser?",RISER_WHY),("What septic tank riser installation costs",RISER_COST),("Septic risers for rentals and property managers",RISER_RENT)]
def page_append(path):
  if path in ("/septic-for-property-managers-and-hoas/","/septic-for-landlords-and-short-term-rentals/"):
    return ("<h2>Property manager and rental owner pages by city</h2><p>Local notes for the markets we work in most:</p>"+_ul(_pm_links())
            +"<p>Planning to make lids easier to reach across several addresses? See <a href='"+RISER_RENT+"'>septic risers for rentals and property managers</a>.</p>")
  if path in ("/septic-service-for-builders-and-contractors/","/septic-for-construction-sites/"):
    return "<h2>Builder and contractor pages by city</h2><p>Local notes for the markets we work in most:</p>"+_ul(_bu_links())
  if path=="/septic-tank-riser-installation/":
    return "<h2>More about septic tank risers</h2>"+_ul(RISER_LINKS)
  if path=="/septic-repair/":
    return "<h2>Septic pump installation</h2><p>Need a septic pump installed or replaced? See <a href='"+PUMP+"'>septic pump installation</a>.</p>"
  for c,s in CITIES:
    if path==pump_city_path(s):
      return (f"<h2>For property managers, rental owners and builders in {c}</h2><p>Managing rentals here? See "
              f"<a href='{pm_path(s)}'>septic service for property managers and rental owners in {c}</a>. Working on a job site? See "
              f"<a href='{bu_path(s)}'>septic service for builders and contractors in {c}</a>.</p>")
  return ""

def home_links():
  """Homepage block linking the 16 phase-1 pages."""
  def cards(items): return "<ul class='cards'>"+"".join(f"<li><a href='{u}'>{t}</a></li>" for t,u in items)+"</ul>"
  return ("<div class='shead'><p class='eyebrow'>More ways we help</p><h2>Property managers, builders, risers and pump installation</h2></div>"
    "<h3>Property managers and rental owners</h3>"+cards([(c,pm_path(s)) for c,s in CITIES])
    +"<h3>Builders and contractors</h3>"+cards([(c,bu_path(s)) for c,s in CITIES])
    +"<h3>Risers and septic pumps</h3>"+cards(RISER_LINKS+[("Septic pump installation ([[PUMP]])",PUMP)]))

def llms_lines(BASE):
  L=["","## Property managers, builders, risers and pumps (phase 1)"]
  for c,s in CITIES:
    L.append(f"- [Property managers and rental owners in {c}]({BASE}{pm_path(s)})")
  for c,s in CITIES:
    L.append(f"- [Builders and contractors in {c}]({BASE}{bu_path(s)})")
  L+= [f"- [Why install a septic tank riser]({BASE}{RISER_WHY}): 6-inch risers [[RISER]] each.",
       f"- [Septic tank riser installation cost]({BASE}{RISER_COST}): [[RISER]] per 6-inch riser.",
       f"- [Septic risers for rentals and property managers]({BASE}{RISER_RENT})",
       f"- [Septic pump installation]({BASE}{PUMP}): pump installation [[PUMP]]."]
  return L
