"""Builds the profile SVGs. City uses real data when GITHUB_TOKEN is set (GitHub Actions)."""
import json, os, random, urllib.request
from datetime import date, timedelta
from html import escape

USER = "anuragdewangan48-gif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
BG, PANEL, LINE, INK, DIM = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
GREEN, BLUE, GOLD = "#3fb950", "#58a6ff", "#e3b341"

def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{MONO}" role="img" aria-label="{escape(label)}">{body}</svg>')
def rect(x, y, w, h, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def text(x, y, s, c=INK, size=13, extra=""):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" {extra}>{escape(str(s))}</text>'
def frame(w, h):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}" stroke="{LINE}"/>'

# ---------- pixel room, drawn on a 215 x 80 grid at 4x ----------
GLYPH = {"A":"01110 10001 10001 11111 10001 10001 10001","N":"10001 11001 10101 10011 10001 10001 10001",
 "U":"10001 10001 10001 10001 10001 10001 01110","R":"11110 10001 10001 11110 10100 10010 10001",
 "G":"01110 10001 10000 10111 10001 10001 01110","D":"11110 10001 10001 10001 10001 10001 11110",
 "E":"11111 10000 10000 11110 10000 10000 11111","W":"10001 10001 10001 10101 10101 11011 10001"}

def room():
    o = []
    p = lambda x, y, w, h, c, e="": o.append(rect(x*4, y*4, w*4, h*4, c, e))
    p(0,0,215,80,"#171c33")
    for x in range(6,215,12): p(x,0,1,66,"#1b2140")          # wallpaper
    p(0,66,215,14,"#3a271f")                                  # floor
    for y in (66,71,76): p(0,y,215,1,"#2a1b16")
    for i,x in enumerate(range(10,215,31)): p(x,67+(i%3)*5,1,4,"#2a1b16")
    # window with night sky
    p(10,10,44,32,"#4a5170"); p(12,12,40,28,"#0b1024")
    for x,y in ((16,16),(22,30),(29,19),(45,34),(49,15),(19,36),(38,31)): p(x,y,1,1,"#aab4d6")
    p(39,16,7,7,"#f1ead0"); p(42,15,6,6,"#0b1024")
    for x,y,w in ((12,36,8),(20,33,6),(26,37,9),(35,35,7),(42,38,10)): p(x,y,w,40-y,"#05070f")
    for x,y in ((14,38),(23,35),(28,39),(37,37),(45,39)): p(x,y,1,1,GOLD)
    p(31,12,2,28,"#4a5170"); p(12,25,40,2,"#4a5170"); p(8,42,48,2,"#6b7394")
    # name plate in a pixel font
    name = "ANURAG DEWANGAN"
    width = sum(4 if ch==" " else 6 for ch in name) - 1
    x0 = (215-width)//2
    p(x0-5,6,width+10,15,"#2b2118"); p(x0-4,7,width+8,13,"#f1ead0")
    cx = x0
    for ch in name:
        if ch == " ": cx += 4; continue
        for j,row in enumerate(GLYPH[ch].split()):
            for i,b in enumerate(row):
                if b=="1": p(cx+i,10+j,1,1,"#171c33")
        cx += 6
    # clock
    p(177,7,10,14,"#f1ead0"); p(175,9,14,10,"#f1ead0"); p(181,9,2,6,"#171c33"); p(181,13,5,2,"#171c33")
    # shelves: books and trophy
    p(160,37,46,2,"#8a5a36")
    x = 163
    for w,h,c in ((5,12,"#3572a5"),(4,10,"#f1e05a"),(5,13,"#f34b7d"),(4,11,"#3178c6"),(5,9,"#4c9a6a"),(4,12,"#a8524a")):
        p(x,37-h,w,h,c); p(x,39-h,w,1,"#f1ead0"); x += w+1
    p(160,53,46,2,"#8a5a36")
    p(188,44,10,4,GOLD); p(186,44,2,2,GOLD); p(198,44,2,2,GOLD); p(192,48,2,3,GOLD); p(189,51,8,2,"#b8892c")
    p(165,47,8,6,"#6b7394"); p(167,45,4,2,"#6b7394"); p(167,49,4,2,GREEN)
    # lamp with light cone
    o.append('<path d="M240 192 L190 236 L330 236 L272 192 Z" fill="#e3b341" opacity=".13"/>')
    p(60,45,10,3,GOLD); p(58,48,14,2,GOLD); p(64,42,2,3,"#8b949e"); p(64,40,8,2,"#8b949e"); p(71,40,2,19,"#8b949e"); p(68,57,8,2,"#8b949e")
    # desk
    p(50,59,104,3,"#a06a3f"); p(50,62,104,1,"#6e4a2f"); p(54,63,3,11,"#6e4a2f"); p(147,63,3,11,"#6e4a2f")
    # monitor with real commit subjects
    p(79,25,58,29,"#3b4256"); p(81,27,54,25,"#05080d"); p(105,54,6,3,"#3b4256"); p(99,57,18,2,"#3b4256")
    for i,(c,s) in enumerate(((DIM,"$ git log --oneline"),(GREEN,"Build prompt injection"),(GREEN,"  sandbox + help tab"),
                              (BLUE,"Fix live demo link"),(BLUE,"Update portfolio links"),(GOLD,"Revamp README layout"))):
        o.append(text(330, 120+i*15, s, c, 11))
    o.append(rect(330,200,7,3,INK,'class="blink"'))
    # mug + steam, plant, cat
    p(141,53,6,6,"#f1ead0"); p(147,54,2,3,"#f1ead0")
    p(143,49,1,2,"#8b949e",'class="blink"'); p(145,47,1,3,"#8b949e")
    p(22,64,14,10,"#b5673a"); p(21,63,16,2,"#d07c48"); p(28,48,2,15,"#3f8f55")
    for x,y in ((22,52),(30,49),(20,58),(31,56),(25,45)): p(x,y,7,3,"#4caf66")
    p(170,69,18,6,"#d9914a"); p(184,65,9,8,"#d9914a"); p(184,63,2,2,"#d9914a"); p(191,63,2,2,"#d9914a")
    p(186,69,2,1,"#2a1b16"); p(190,69,2,1,"#2a1b16"); p(164,72,7,2,"#d9914a"); p(174,69,2,3,"#b8742f"); p(179,69,2,3,"#b8742f")
    o.append(text(786,245,"z z",DIM,14))
    style = "<style>.blink{animation:b 1.2s steps(1) infinite}@keyframes b{50%{opacity:0}}@media(prefers-reduced-motion:reduce){.blink{animation:none}}</style>"
    body = f'{style}<clipPath id="r"><rect width="860" height="320" rx="10"/></clipPath><g clip-path="url(#r)" shape-rendering="crispEdges">{"".join(o)}</g>'
    return svg(860,320,body,"Pixel art study room with the name Anurag Dewangan")

def about():
    b = [frame(860,150), text(24,32,"> about",GREEN), text(24,60,"Anurag Dewangan",INK,20,'font-weight="700"'),
         text(24,86,"First-year B.Tech CSE at IIIT Naya Raipur (2026–2030).",INK,13),
         text(24,106,"Learning how AI systems break, and how to build ones that hold.",INK,13),
         text(24,132,"Aiming for GSoC 2027 and AI research internships.",DIM,12), rect(560,24,1,102,LINE)]
    for i,(k,v) in enumerate((("languages","Python · C · C++ · JS"),("focus","AI security · ML"),("also","backend systems"),("off-screen","retro games · manga"))):
        b += [text(580,46+i*24,k,BLUE,12), text(668,46+i*24,v,INK,12)]
    return svg(860,150,"".join(b),"About Anurag Dewangan")

def card(title, l1, l2, stack, color, seed):
    rnd = random.Random(seed); b = [frame(280,150)]
    b.append(rect(16,16,40,40,PANEL,'rx="6"'))
    for x in range(3):                                        # mirrored identicon
        for y in range(5):
            if rnd.random() < .55:
                for xx in {x,4-x}: b.append(rect(21+xx*6, 21+y*6, 6, 6, color))
    b += [text(68,41,title,INK,14,'font-weight="700"'), text(16,82,l1,DIM,11.5), text(16,99,l2,DIM,11.5),
          f'<circle cx="21" cy="126" r="5" fill="{color}"/>', text(32,130,stack,INK,11.5)]
    return svg(280,150,"".join(b),f"{title}: {l1} {l2}")

def fetch_days():
    token = os.environ.get("GITHUB_TOKEN")
    if not token: return None
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query":q,"variables":{"u":USER}}).encode(),
                                 {"Authorization":f"bearer {token}","User-Agent":USER})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in weeks]

def city(weeks):
    b = [frame(860,380), text(24,34,"> contribution city",GREEN)]
    if weeks is None:
        b.append(text(430,190,"City gets built on the first workflow run.",DIM,14,'text-anchor="middle"'))
        return svg(860,380,"".join(b),"Contribution city, not built yet")
    days = [d for w in weeks for d in w]
    total = sum(n for _,n in days); peak = max(n for _,n in days); best = run = 0
    for _,n in days:
        run = run+1 if n else 0; best = max(best,run)
    for i,(v,k) in enumerate(((total,"contributions, 1 year"),(sum(n>0 for _,n in days),"active days"),(best,"day best streak"),(peak,"on busiest day"))):
        b += [text(280+i*145,38,v,INK,22,'font-weight="700"'), text(280+i*145,56,k,DIM,11)]
    ax, ay, bx, by = 12.4, 3.6, -9.0, 6.4                     # isometric axes: week, weekday
    for wi,w in enumerate(weeks):
        for di,(day,n) in enumerate(w):
            row = (date.fromisoformat(day).weekday()+1) % 7
            x, y = 110+wi*ax+row*bx, 128+wi*ay+row*by
            h = 2 if not n else 6+58*(n/peak)**.6
            top, left, right = ("#21262d","#161b22","#1b2027") if not n else ("#56d364","#196c2e","#2ea043")
            a = (x,y-h); c1 = (x+ax*.85,y+ay*.85-h); c2 = (x+ax*.85+bx*.85,y+ay*.85+by*.85-h); c3 = (x+bx*.85,y+by*.85-h)
            poly = lambda pts,c: f'<path d="M{" L".join(f"{px:.1f} {py:.1f}" for px,py in pts)}Z" fill="{c}"/>'
            down = lambda q: (q[0],q[1]+h)
            b += [poly([c3,c2,down(c2),down(c3)],left), poly([c2,c1,down(c1),down(c2)],right), poly([a,c1,c2,c3],top)]
    return svg(860,380,"".join(b),f"Contribution city: {total} contributions in the last year")

def write(name, content):
    with open(name,"w",encoding="utf-8") as f: f.write(content)

if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    write("assets/room.svg", room()); write("assets/about.svg", about())
    write("assets/sandbox.svg", card("Injection Sandbox","One attack, two LLM agents:","vulnerable vs hardened.","JavaScript · Gemini","#f1e05a",4))
    write("assets/pyq.svg", card("AcademiaPYQ","Past papers and notes portal","with an AI study assistant.","TypeScript · MongoDB","#3178c6",11))
    write("assets/hypercar.svg", card("Hypercar Visualizer","3D engineering explorer that","runs in the browser.","Three.js · WebGL","#f34b7d",7))
    write("assets/city.svg", city(fetch_days()))
