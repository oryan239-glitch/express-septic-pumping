"""Pumpout video section (O'Ryan Builds YouTube Shorts) for Express Septic.
Click-to-play facade: a self-hosted WebP poster of the official YouTube thumbnail links to the Short;
site.js swaps in the youtube-nocookie iframe on click, so no YouTube code loads until a visitor asks.
Express and Rapid use different videos: never add a Rapid video here (no duplicate content across brands)."""
import html as _h, re as _re
VIDEOS = {
 "wA5TRCx6clc": dict(title="3 AM: Why Is This Septic Tank Boiling?", up="2026-12-12T11:18:16-08:00", secs=83,
   desc="A 3 AM call: a septic tank foaming over. It turned out to be two problems at once, an aerator pushing out aggressive bubbles and an effluent filter so full of solids the water had nowhere to go. We cleaned the filter and unplugged the aerator so it wouldn't burn out. That's the kind of middle-of-the-night help we bring to homes in Estero, Bonita Springs and across Southwest Florida.",
   alt="Septic tank opened at night, foaming with an aerator and a clogged effluent filter"),
 "H5KUmZHH_Lw": dict(title="What NOT to Flush: Customer Backed Up, Look What We Found", up="2026-11-21T07:24:06-08:00", secs=108,
   desc="A customer was backed up, so we opened the tank to find out why: a dirty filter, wet wipes in the tank, and a crust so thick it had to be broken up before the truck could pump it. The lesson for every septic owner in Estero, Bonita Springs and Southwest Florida: don't flush wet wipes, keep oil out of your drains, keep your bacteria healthy and clean your filters.",
   alt="Opened septic tank full of solids and wet wipes beside a shovel"),
 "znInHxIrM-c": dict(title="First Time Using the Crust Buster", up="2026-11-07T07:16:09-08:00", secs=86,
   desc="Our first time using the Crust Buster on a really dirty tank, breaking up the hard crust so the truck can pump the solids out, not just the liquid. Then Cindy took over. Thick crust is something we see on pump-outs around Estero, Bonita Springs and Southwest Florida when a tank has waited too long.",
   alt="Express crew member running the Crust Buster mixer in a septic tank"),
 "-49CXB6IrtA": dict(title="Septic Replacement Day: Learning From My Employee", up="2026-11-21T07:20:30-08:00", secs=71,
   desc="On a septic system replacement day, our part was pumping out all three tanks, two septic tanks and a lift station, then cleaning up without making a mess. The best part was learning new techniques from someone with real experience: my employee. If your Southwest Florida system is getting replaced or repaired, we handle the pump-out.",
   alt="Vacuum hose running to an opened septic tank on a system replacement job"),
}
HOME = ["wA5TRCx6clc", "H5KUmZHH_Lw", "znInHxIrM-c", "-49CXB6IrtA"]
# One matching video on a service page (not on every city page).
PAGE_VIDEO = {"/emergency-septic-backup/": "H5KUmZHH_Lw", "/drain-field-replacement/": "-49CXB6IrtA"}
PLAY = '<span class="yt-play" aria-hidden="true"><svg viewBox="0 0 68 48" width="68" height="48" focusable="false"><path class="yt-bg" d="M66.5 7.7a8.5 8.5 0 0 0-6-6C55.3.3 34 .3 34 .3s-21.3 0-26.5 1.4a8.5 8.5 0 0 0-6 6C.1 12.9.1 24 .1 24s0 11.1 1.4 16.3a8.5 8.5 0 0 0 6 6C12.7 47.7 34 47.7 34 47.7s21.3 0 26.5-1.4a8.5 8.5 0 0 0 6-6c1.4-5.2 1.4-16.3 1.4-16.3s0-11.1-1.4-16.3z"/><path d="M27 34V14l18 10z" fill="#fff"/></svg></span>'
def _dur(s): return f"{s//60}:{s%60:02d}"
def facade(vid, sizes):
  v = VIDEOS[vid]; t = _h.escape(v["title"], True)
  return (f'<a class="yt" href="https://www.youtube.com/shorts/{vid}" data-yt="{vid}" data-title="{t}" aria-label="Play video: {t} ({_dur(v["secs"])})">'
          f'<img src="/assets/img/videos/{vid}-360.webp" srcset="/assets/img/videos/{vid}-360.webp 360w, /assets/img/videos/{vid}-540.webp 540w" sizes="{sizes}" width="540" height="960" alt="{_h.escape(v["alt"], True)}" loading="lazy" decoding="async">'
          f'{PLAY}<span class="yt-dur" aria-hidden="true">{_dur(v["secs"])}</span></a>')
def card(vid, htag="h3"):
  v = VIDEOS[vid]
  return (f'<figure class="vcard">{facade(vid, "(min-width:1040px) 280px, (min-width:640px) 45vw, 78vw")}'
          f'<figcaption><{htag} class="vt">{_h.escape(v["title"])}</{htag}><p>{_h.escape(v["desc"])}</p>'
          f'<a class="vlink" href="https://www.youtube.com/shorts/{vid}" rel="noopener">Watch on YouTube</a></figcaption></figure>')
def home_section():
  return ('<div class="shead"><p class="eyebrow">Real pumpout videos</p><h2>Watch our crew in action</h2>'
          '<p>Short clips from real Express Septic jobs: emergency calls, crusted-over tanks and what we find when a customer is backed up. Filmed by owner ORyan Atkinson for the O\'Ryan Builds channel.</p></div>'
          '<div class="vgrid">' + "".join(card(v) for v in HOME) + '</div>'
          '<p class="vmore"><a class="txtlink" href="https://www.youtube.com/@oryan.builds" rel="noopener">More on the O\'Ryan Builds YouTube channel</a></p>')
def page_block(vid):
  v = VIDEOS[vid]
  return (f'<aside class="vfeat" aria-label="Video">{facade(vid, "(min-width:640px) 280px, 78vw")}<div><p class="eyebrow">Watch the job</p>'
          f'<h2 class="vt">{_h.escape(v["title"])}</h2><p>{_h.escape(v["desc"])}</p>'
          f'<p><a class="vlink" href="https://www.youtube.com/shorts/{vid}" rel="noopener">Watch on YouTube</a> · <a href="/#videos">More pumpout videos</a></p></div></aside>')
def ld(vid):
  v = VIDEOS[vid]
  return {"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["desc"],
    "thumbnailUrl": [f"https://i.ytimg.com/vi/{vid}/oar2.jpg", f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", f"https://expresssepticpumping.com/assets/img/videos/{vid}-540.webp"],
    "uploadDate": v["up"], "duration": f"PT{v['secs']//60}M{v['secs']%60}S",
    "embedUrl": f"https://www.youtube.com/embed/{vid}", "contentUrl": f"https://www.youtube.com/shorts/{vid}",
    "publisher": {"@id": "https://expresssepticpumping.com/#business"}}
def ld_for(body):
  seen = []
  for m in _re.findall(r'data-yt="([^"]+)"', body):
    if m in VIDEOS and m not in seen: seen.append(m)
  return [ld(m) for m in seen]
