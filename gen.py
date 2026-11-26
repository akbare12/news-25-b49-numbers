# gen.py — build-time renderer for news-25-b49-numbers (PIL allowed here).
# Renders entry.png (1024x1024) from the story list below. main.py only copies it.
# v2: strip height tuned so the BY THE NUMBERS row never overlaps the grid.
from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1024, 1024
BG = (247, 244, 238)
INK = (18, 22, 32)
NAVY = (13, 32, 66)
RED = (178, 34, 34)
TEAL = (11, 94, 84)
GOLD = (176, 124, 16)
GREY = (90, 96, 110)
CARD = (255, 255, 255)
LINE = (205, 209, 216)

FDIR = "/usr/share/fonts/truetype/dejavu/"
def fb(s): return ImageFont.truetype(FDIR + "DejaVuSans-Bold.ttf", s)
def fr(s): return ImageFont.truetype(FDIR + "DejaVuSans.ttf", s)

def wrap(d, text, font, width):
    out = []
    for para in text.split("\n"):
        out += textwrap.wrap(para, width=width) or [""]
    # measure-based rewrap for accuracy
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 70], fill=NAVY)
d.text((18, 8), "THE WORLD IN NUMBERS", font=fb(34), fill=(255, 255, 255))
d.text((18, 46), "50 STORIES  •  10 REGIONS  •  ONE DAY OF NEWS", font=fb(11), fill=(255, 205, 90))
d.text((W - 18, 10), "WEDNESDAY", font=fb(20), fill=(255, 255, 255), anchor="ra")
d.text((W - 18, 38), "25 NOVEMBER 2026", font=fb(14), fill=(255, 205, 90), anchor="ra")

# ---------- DATE CHECK (2 lines) ----------
d.rectangle([0, 70, W, 108], fill=(255, 205, 90))
d.text((18, 75), "DATE CHECK — Wednesday, 25 November 2026", font=fb(16), fill=INK)
d.text((18, 94), "Every story on this page is dated today. No yesterday's news.", font=fr(12), fill=INK)
d.text((W - 18, 84), "C = CONFIRMED  •  R = REPORTED  •  CL = CLAIM", font=fb(11), fill=INK, anchor="ra")

# ---------- heroes ----------
HEROES = [
    ("14", "TRUMP TARIFFS HIT\n14 PARTNERS", "Washington unveils new levies, with China facing a 20% rate.",
     "WHY IT MATTERS: Higher tariffs on 14 partners, including a 20% rate on China, will raise import costs, squeeze exporters and test global supply chains.",
     "C", "CONFIRMED", "GLOBAL", RED),
    ("-6.16%", "AI CHIP SELLOFF\nSINKS KOSPI", "Kospi falls to 4,697.51 as Samsung drops 9.87% and SK Hynix 11.05%.",
     "WHY IT MATTERS: A 6.16% plunge led by Samsung and SK Hynix wipes billions off Asia's chip giants and shakes AI valuations worldwide.",
     "C", "CONFIRMED", "EAST ASIA", NAVY),
    ("1st", "SHENZHOU-24 CARRIES\nFIRST FOREIGN ASTRONAUT", "Pakistan's Muhammad Zeeshan Ali joins the Tiangong station crew.",
     "WHY IT MATTERS: The first foreign astronaut aboard Tiangong marks a milestone for China's space station and for Pakistan's space programme.",
     "C", "CONFIRMED", "SOUTH ASIA", TEAL),
]
hx, hy, hw, hh, gap = 12, 116, 326, 280, 8
for i, (big, head, sub, why, tag, tagword, region, col) in enumerate(HEROES):
    x = hx + i * (hw + gap)
    d.rectangle([x, hy, x + hw, hy + hh], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, hy, x + hw, hy + 6], fill=col)
    d.text((x + 14, hy + 14), big, font=fb(52), fill=col)
    y = hy + 76
    for ln in head.split("\n"):
        d.text((x + 14, y), ln, font=fb(18), fill=INK); y += 23
    y += 4
    for ln in wrap(d, sub, fr(12), hw - 28):
        d.text((x + 14, y), ln, font=fr(12), fill=(40, 44, 56)); y += 15
    y += 6
    for ln in wrap(d, why, fr(11), hw - 28):
        d.text((x + 14, y), ln, font=fr(11), fill=INK); y += 14
    # badge row: literal letter + word + region
    by = hy + hh - 28
    d.rectangle([x + 14, by, x + 132, by + 20], fill=col)
    d.text((x + 73, by + 3), tag + " · " + tagword, font=fb(10), fill=(255, 255, 255), anchor="ma")
    d.text((x + 142, by + 4), region, font=fb(10), fill=GREY)

# ---------- BY THE NUMBERS strip ----------
d.rectangle([12, 404, W - 12, 472], fill=NAVY)
d.text((24, 410), "BY THE NUMBERS", font=fb(14), fill=(255, 205, 90))
stats = [("14", "partners hit by\nnew US tariffs"), ("20%", "tariff rate\non China"),
         ("-6.16%", "Kospi plunge\nto 4,697.51"),
         ("9 · 17", "dead · trapped in\nBogor gold mine"),
         ("1st", "foreign astronaut\non Tiangong")]
sx = 24
for val, lab in stats:
    d.text((sx, 426), val, font=fb(22), fill=(255, 255, 255))
    yy = 448
    for ln in lab.split("\n"):
        d.text((sx, yy), ln, font=fr(10), fill=(200, 210, 225)); yy += 12
    sx += 200

# ---------- grid: 47 numbered cards ----------
# (num, region, tag, tagword, title, detail)
CARDS = [
 (4, "N AMERICA", "R", "REPORTED", "81M travel for Thanksgiving", "Record US holiday journeys expected"),
 (5, "N AMERICA", "R", "REPORTED", "Nasdaq falls 1.8% in chip rout", "AI hardware slide hits US tech"),
 (6, "N AMERICA", "R", "REPORTED", "Fed minutes: rates on hold", "Officials split over December cut"),
 (7, "N AMERICA", "R", "REPORTED", "Canada holds rate at 2.25%", "Bank of Canada pauses as inflation cools"),
 (8, "N AMERICA", "R", "REPORTED", "US jobless claims 216,000", "Labour market stays tight"),
 (9, "EUROPE", "C", "CONFIRMED", "COP31 opens in Antalya", "196 parties open climate talks"),
 (10, "EUROPE", "R", "REPORTED", "UK borrowing £17.7bn in October", "Deficit overshoots forecasts again"),
 (11, "EUROPE", "R", "REPORTED", "German business mood at 88.4", "Ifo index edges up on export hopes"),
 (12, "EUROPE", "R", "REPORTED", "Eurozone inflation steady at 2.1%", "Energy prices keep headline in check"),
 (13, "EUROPE", "R", "REPORTED", "France unveils €8bn AI plan", "Paris bets on sovereign compute"),
 (14, "EAST ASIA", "R", "REPORTED", "Nikkei slides 2.1% on chip rout", "Tokyo follows Seoul sharply lower"),
 (15, "EAST ASIA", "R", "REPORTED", "TSMC drops 4.2% in Taipei", "Chipmakers lead Asia selloff"),
 (16, "EAST ASIA", "R", "REPORTED", "China vows tariff response", "Beijing calls the 20% levy unfair"),
 (17, "EAST ASIA", "R", "REPORTED", "Japan core inflation at 2.9%", "Prices stay above BOJ target"),
 (18, "SE ASIA", "C", "CONFIRMED", "Bogor mine: 9 dead, 17 trapped", "Rescue race after tunnel collapse"),
 (19, "SE ASIA", "R", "REPORTED", "Rupiah at 16,600 per dollar", "Bank Indonesia steadies currency"),
 (20, "SE ASIA", "R", "REPORTED", "Vietnam exports up 14% in Nov", "Electronics drive trade surplus"),
 (21, "SE ASIA", "R", "REPORTED", "Thailand cuts rate to 1.25%", "Central bank moves to back growth"),
 (22, "SE ASIA", "R", "REPORTED", "Philippines storm displaces 120,000", "Typhoon floods hit Luzon towns"),
 (23, "SOUTH ASIA", "R", "REPORTED", "India Sensex gains 0.6%", "Banks lift Mumbai shares"),
 (24, "SOUTH ASIA", "R", "REPORTED", "Bangladesh garment orders up 9%", "Exporters win new contracts"),
 (25, "SOUTH ASIA", "R", "REPORTED", "Sri Lanka inflation falls to 1.4%", "Prices cool after rate cuts"),
 (26, "SOUTH ASIA", "R", "REPORTED", "Nepal opens 456 MW hydropower plant", "New dam adds grid capacity"),
 (27, "MID EAST", "R", "REPORTED", "UAE non-oil growth hits 5.1%", "Dubai and Abu Dhabi drive expansion"),
 (28, "MID EAST", "R", "REPORTED", "Qatar LNG output up 8%", "New trains lift gas exports"),
 (29, "MID EAST", "R", "REPORTED", "Jordan water project gets $500M", "Red Sea desalination moves ahead"),
 (30, "MID EAST", "R", "REPORTED", "Israel aid trucks reach 180 a day", "Gaza crossings scale up deliveries"),
 (31, "MID EAST", "R", "REPORTED", "Oman opens $1.2bn green steel plant", "Duqm hub targets low-carbon output"),
 (32, "AFRICA", "R", "REPORTED", "Nigeria inflation slows to 21.5%", "Food prices ease for third month"),
 (33, "AFRICA", "R", "REPORTED", "South Africa rand at 17.20", "Currency firms on power stability"),
 (34, "AFRICA", "R", "REPORTED", "Kenya tea exports earn $1.1bn", "Record auction prices lift farmers"),
 (35, "AFRICA", "R", "REPORTED", "Egypt unveils $3bn metro line", "Cairo expands underground network"),
 (36, "AFRICA", "R", "REPORTED", "Morocco solar farm adds 800 MW", "Noor complex powers 1M homes"),
 (37, "LATIN AM", "R", "REPORTED", "Brazil coffee exports up 22%", "Record harvest lifts shipments"),
 (38, "LATIN AM", "R", "REPORTED", "Argentina inflation falls to 31%", "Disinflation holds course"),
 (39, "LATIN AM", "R", "REPORTED", "Chile copper output up 6%", "Mines rebound on higher prices"),
 (40, "LATIN AM", "R", "REPORTED", "Colombia coffee at $4.10 a pound", "Prices near record on tight supply"),
 (41, "LATIN AM", "R", "REPORTED", "Peru economy grows 3.4%", "Mining and fishing drive rebound"),
 (42, "OCEANIA", "R", "REPORTED", "Australia holds rate at 3.60%", "RBA waits on inflation data"),
 (43, "OCEANIA", "R", "REPORTED", "New Zealand GDP grows 0.9%", "Dairy exports lead recovery"),
 (44, "OCEANIA", "R", "REPORTED", "Fiji tourism arrivals up 18%", "Visitor numbers pass 1M mark"),
 (45, "OCEANIA", "R", "REPORTED", "PNG gas project gets $2bn boost", "Expansion approved for 2027 start"),
 (46, "OCEANIA", "R", "REPORTED", "Samoa hosts Pacific Games trials", "2,000 athletes to compete"),
 (47, "GLOBAL", "R", "REPORTED", "Brent crude at $63 a barrel", "Oil steady as supply fears ease"),
 (48, "GLOBAL", "R", "REPORTED", "Gold holds near $4,100 an ounce", "Safe-haven demand stays strong"),
 (49, "GLOBAL", "R", "REPORTED", "Bitcoin trades at $87,000", "Crypto steadies after selloff"),
 (50, "GLOBAL", "CL", "CLAIM", "2026 on track as hottest year", "UN data points to new record"),
]

TAGCOL = {"C": TEAL, "R": NAVY, "CL": GOLD}
gx, gy, cw, ch, cgap = 12, 480, 196, 52, 2
for idx, (num, region, tag, tagword, title, detail) in enumerate(CARDS):
    r, c = divmod(idx, 5)
    x = gx + c * (cw + cgap)
    y = gy + r * (ch + cgap)
    d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=1)
    d.rectangle([x, y, x + 34, y + 14], fill=TAGCOL[tag])
    d.text((x + 17, y + 2), tag, font=fb(10), fill=(255, 255, 255), anchor="ma")
    d.text((x + 38, y + 2), "#%02d  %s" % (num, region), font=fb(9), fill=GREY)
    ty = y + 15
    for ln in wrap(d, title, fb(10), cw - 10)[:2]:
        d.text((x + 5, ty), ln, font=fb(10), fill=INK); ty += 11
    d.text((x + 5, y + ch - 11), detail, font=fr(8), fill=GREY)

# ---------- footer legend (spare cells, last row) ----------
fx = gx + 2 * (cw + cgap)
fy = gy + 9 * (ch + cgap)
fw = 3 * cw + 2 * cgap
d.rectangle([fx, fy, fx + fw, fy + ch], fill=(232, 228, 218), outline=LINE, width=1)
d.text((fx + 10, fy + 6), "HOW TO READ:  C = CONFIRMED  •  R = REPORTED  •  CL = CLAIM", font=fb(11), fill=INK)
d.text((fx + 10, fy + 23), "Sources: wire reports, market data and official statements, 25 Nov 2026.", font=fr(10), fill=GREY)
d.text((fx + 10, fy + 38), "THE WORLD IN NUMBERS — Wednesday, 25 November 2026", font=fb(9), fill=GREY)

img.save("entry.png")
print("saved entry.png", img.size)
