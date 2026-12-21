#!/usr/bin/env python3
# Render a branded 1600x900 Insight Dial social card from a JSON spec.
# Usage: python3 scripts/social_card.py spec.json   (spec has keys below; writes spec["out"])
import sys, json, base64, os
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "assets", "insight-dial-logo.png")
amber="#FFB547"; ink0="#0A0A23"; ink1="#1A1550"
W,H=1600,900

def esc(s): return (s or "").replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def render(spec):
    eyebrow=esc(spec.get("eyebrow","NEW ON THE BLOG"))
    t1=esc(spec.get("title1","")); t2=esc(spec.get("title2",""))
    sub=esc(spec.get("sub","")); chips=spec.get("chips",[])[:3]
    cta=esc(spec.get("footer_cta","Read the full guide \u2192"))
    url=esc(spec.get("footer_url","insightdial.com/blog"))

    waves="".join(f'<circle cx="{W}" cy="0" r="{r}" fill="none" stroke="{amber}" stroke-width="2.5" opacity="{op}"/>'
        for r,op in [(260,.26),(380,.18),(500,.12),(620,.08)])
    bars="".join(f'<rect x="{1300+i*44}" y="{150-v}" width="30" height="{v}" rx="5" fill="{amber}" opacity="{0.35+i*0.12:.2f}"/>'
        for i,v in enumerate([70,110,150,95,135]))
    logo=""
    if os.path.exists(LOGO):
        b64=base64.b64encode(open(LOGO,"rb").read()).decode()
        logo=f'<image x="66" y="55" width="330" height="91" href="data:image/png;base64,{b64}"/>'
    else:
        logo=f'<text x="72" y="120" font-family="DejaVu Sans" font-size="40" font-weight="bold" fill="#FFFFFF" letter-spacing="2">INSIGHT DIAL</text>'

    cx=["72","568","1064"]; cardsvg=""
    for i,c in enumerate(chips):
        num=esc(c[0]); title=esc(c[1]); s=esc(c[2]) if len(c)>2 else ""
        cardsvg+=f'''<g transform="translate({cx[i]},585)">
  <rect width="466" height="155" rx="20" fill="rgba(255,255,255,0.07)" stroke="rgba(255,255,255,0.16)" stroke-width="1.5"/>
  <text x="30" y="52" font-family="DejaVu Sans" font-size="30" font-weight="bold" fill="{amber}">{num}</text>
  <text x="30" y="98" font-family="DejaVu Sans" font-size="30" font-weight="bold" fill="#FFFFFF">{title}</text>
  <text x="30" y="132" font-family="DejaVu Sans" font-size="21" fill="rgba(255,255,255,0.72)">{s}</text>
</g>'''
    cta_w = 18*len(spec.get("footer_cta","")) + 110  # rough px to place url after cta
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ink0}"/><stop offset="1" stop-color="{ink1}"/></linearGradient>
<clipPath id="cp"><rect width="{W}" height="{H}"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g clip-path="url(#cp)">{waves}<g transform="translate(0,55)">{bars}</g></g>
{logo}
<text x="72" y="265" font-family="DejaVu Sans" font-size="25" font-weight="bold" fill="{amber}" letter-spacing="3">{eyebrow}</text>
<text x="66" y="375" font-family="DejaVu Sans" font-size="90" font-weight="bold" fill="#FFFFFF">{t1}</text>
<text x="66" y="470" font-family="DejaVu Sans" font-size="90" font-weight="bold" fill="#FFFFFF">{t2}</text>
<text x="72" y="535" font-family="DejaVu Sans" font-size="29" fill="rgba(255,255,255,0.82)">{sub}</text>
{cardsvg}
<text x="72" y="810" font-family="DejaVu Sans" font-size="30" font-weight="bold" fill="#FFFFFF">{cta}</text>
<text x="{cta_w}" y="810" font-family="DejaVu Sans" font-size="30" fill="{amber}">{url}</text>
</svg>'''
    cairosvg.svg2png(bytestring=svg.encode(), write_to=spec["out"], output_width=W, output_height=H)
    return spec["out"]

if __name__=="__main__":
    spec=json.load(open(sys.argv[1]))
    print(render(spec))
