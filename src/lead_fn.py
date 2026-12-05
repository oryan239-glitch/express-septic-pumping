"""Writes <brand>/functions/api/lead.js (Cloudflare Pages Function) from src/lead_function.js.
Called by brands that opted in (Brand(lead_api=True))."""
import json, os

LEAD_TO = "expressseptictankpumping@gmail.com"        # default backup inbox (septic brands)
LEAD_FROM = "alerts@servicetechhub.com"                # verified Resend domain (servicetechhub.com)

def write_function(brand_dir, name, base, project, phone, tel, to=None, servicem8=True, brand_email=None, confirm_email=False):
  """confirm_email sends the visitor a Resend confirmation when true and they gave an email.
  brand_email is the public brand inbox used as reply-to on a customer confirmation."""
  from urllib.parse import urlparse
  host = urlparse(base).hostname
  cfg = dict(brand=name, site=host, to=to or LEAD_TO, **{"from": LEAD_FROM}, phone=phone, tel=tel,
             servicem8=bool(servicem8), reply_to=brand_email or "",
             confirm_email=bool(confirm_email),
             hosts=[host, project + ".pages.dev"])
  tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lead_function.js")).read()
  out = tpl.replace("__LEAD_CONFIG__", json.dumps(cfg, indent=2))
  d = os.path.join(brand_dir, "functions", "api"); os.makedirs(d, exist_ok=True)
  open(os.path.join(d, "lead.js"), "w").write(out)
