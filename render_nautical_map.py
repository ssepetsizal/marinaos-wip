"""
Tethys Notation — Güllük Marina illustrated nautical map
Hand-illustrated cartographic style, 1400x800px PNG
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, random, os

W, H = 1400, 800
FONT_DIR = r"C:\Users\CARDINAL\AppData\Roaming\Claude\local-agent-mode-sessions\skills-plugin\bb073447-7896-4422-93fa-26bf48547895\f3478dfe-73fd-4eb6-8d1b-766da021626b\skills\canvas-design\canvas-fonts"

def load_font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except:
        return ImageFont.load_default()

# ── Palette ───────────────────────────────────────────────────────────────────
DEEP_SEA      = (  42,  98, 148)
MID_SEA       = (  66, 138, 180)
SHALLOW_SEA   = (  96, 174, 200)
VERY_SHALLOW  = ( 140, 205, 215)
SURF          = ( 185, 228, 230)
LAND          = ( 195, 185, 155)
LAND_DARK     = ( 165, 155, 120)
FOREST_DARK   = (  52,  95,  58)
FOREST_MID    = (  72, 118,  68)
FOREST_LIGHT  = (  98, 148,  85)
SCRUB         = ( 128, 158, 100)
SAND          = ( 215, 200, 165)
BREAKWATER    = ( 155, 148, 132)
BREAKWATER_D  = ( 120, 112,  98)
SLIP_WOOD     = ( 175, 148, 110)
SLIP_DARK     = ( 140, 115,  85)
ROAD          = ( 188, 175, 152)
BUILDING      = ( 195, 178, 155)
BUILDING_D    = ( 160, 142, 118)
ROUTE_LINE    = (  30,  80, 160)
WAYPOINT      = (255, 255, 255)
WAYPOINT_RING = ( 30,  80, 160)
RESTRICT_FILL = ( 178, 178, 168, 60)
RESTRICT_LINE = ( 140, 138, 128)
FLAG_RED      = ( 200,  40,  35)
FLAG_WHITE    = (245, 242, 238)
FLAG_POLE     = ( 80,  70,  60)
CONTOUR_LINE  = (255, 255, 255, 55)
TITLE_COL     = (  30,  55,  90)
LABEL_COL     = (  40,  65, 100)
ANNO_COL      = (  80, 100, 120)

rng = random.Random(42)

# ── Canvas ────────────────────────────────────────────────────────────────────
img  = Image.new("RGBA", (W, H), DEEP_SEA + (255,))
draw = ImageDraw.Draw(img, "RGBA")

# ── Sea gradient base ─────────────────────────────────────────────────────────
sea_layer = Image.new("RGBA", (W, H), (0,0,0,0))
sea_draw  = ImageDraw.Draw(sea_layer)
for y in range(H):
    t = y / H
    r = int(DEEP_SEA[0] + (MID_SEA[0]-DEEP_SEA[0])*t*0.5)
    g = int(DEEP_SEA[1] + (MID_SEA[1]-DEEP_SEA[1])*t*0.5)
    b = int(DEEP_SEA[2] + (MID_SEA[2]-DEEP_SEA[2])*t*0.5)
    sea_draw.line([(0,y),(W,y)], fill=(r,g,b,255))
img.paste(sea_layer, (0,0), sea_layer)
draw = ImageDraw.Draw(img, "RGBA")

# ── Helper: soft polygon with noise ───────────────────────────────────────────
def noisy_poly(pts, noise=4, seed=0):
    r = random.Random(seed)
    return [(x + r.uniform(-noise, noise), y + r.uniform(-noise, noise)) for x,y in pts]

def draw_tree(d, cx, cy, r, seed=0):
    rr = random.Random(seed)
    for layer in range(3):
        offs = layer * r * 0.25
        col = [FOREST_DARK, FOREST_MID, FOREST_LIGHT][layer]
        pts = []
        n = 10
        for i in range(n):
            angle = 2*math.pi*i/n + rr.uniform(-0.2, 0.2)
            rad   = (r - offs) * (0.7 + rr.uniform(0, 0.55))
            pts.append((cx + math.cos(angle)*rad, cy + math.sin(angle)*rad))
        d.polygon(pts, fill=col + (220,))
    # highlight
    d.ellipse([cx-r*0.2, cy-r*0.3, cx+r*0.2, cy+r*0.1], fill=FOREST_LIGHT+(160,))

def scatter_forest(d, region_pts, count, r_min=8, r_max=16, seed=0):
    rr = random.Random(seed)
    # simple bounding box scatter with inclusion test not done — just bbox
    xs = [p[0] for p in region_pts]; ys = [p[1] for p in region_pts]
    x0,x1,y0,y1 = min(xs),max(xs),min(ys),max(ys)
    placed = 0
    tries  = 0
    while placed < count and tries < count*20:
        tries += 1
        cx = rr.uniform(x0, x1)
        cy = rr.uniform(y0, y1)
        draw_tree(d, cx, cy, rr.uniform(r_min, r_max), seed+placed)
        placed += 1

# ═══════════════════════════════════════════════════════════════════════════════
# LAND MASSES
# ═══════════════════════════════════════════════════════════════════════════════

# ── Main peninsula / mainland (top + left) ────────────────────────────────────
mainland_pts = [
    (0,0),(480,0),(520,30),(560,20),(620,0),(700,0),(720,50),(680,100),
    (640,130),(600,160),(560,180),(520,200),(480,220),(440,250),(400,260),
    (370,290),(340,310),(310,330),(280,360),(260,380),(240,400),(220,420),
    (200,450),(185,480),(175,510),(170,540),(165,570),(160,600),
    (155,650),(150,700),(145,750),(140,800),(0,800)
]
draw.polygon(mainland_pts, fill=LAND+(255,))

# ── South-west headland ───────────────────────────────────────────────────────
sw_pts = [
    (0,800),(140,800),(145,750),(150,700),(160,640),
    (170,600),(175,560),(180,520),(185,480),(200,450),
    (220,420),(240,400),(220,460),(200,500),(185,550),
    (170,600),(155,660),(140,720),(120,780),(0,800)
]

# ── Coastal shelf — shallow water band near mainland coast ────────────────────
shelf_pts = noisy_poly([
    (155,800),(260,800),(340,750),(390,700),(430,640),(460,580),
    (480,520),(500,460),(510,420),(515,390),(505,370),(490,360),
    (470,360),(450,370),(430,390),(410,420),(380,460),(350,490),
    (310,520),(270,550),(240,570),(210,590),(190,610),(175,640),
    (165,680),(160,720),(155,800)
], noise=6, seed=10)
draw.polygon(shelf_pts, fill=VERY_SHALLOW+(180,))

shelf2_pts = noisy_poly([
    (200,800),(300,790),(370,740),(420,690),(460,630),(490,570),
    (510,510),(520,470),(525,430),(520,400),(508,385),(495,375),
    (478,378),(460,390),(440,420),(415,455),(385,490),(350,520),
    (310,545),(275,565),(245,582),(218,600),(198,625),(185,660),
    (178,700),(172,740),(170,800)
], noise=5, seed=11)
draw.polygon(shelf2_pts, fill=SHALLOW_SEA+(120,))

# ── Far right coast / headland ─────────────────────────────────────────────────
right_coast_pts = [
    (W,0),(W,800),(1280,800),(1260,760),(1250,720),(1240,680),
    (1235,640),(1238,600),(1248,560),(1260,520),(1275,480),
    (1290,440),(1300,400),(1302,360),(1295,320),(1280,280),
    (1265,250),(1255,220),(1258,190),(1270,165),(1285,140),
    (1300,115),(1310,85),(1305,55),(1290,30),(1270,10),(W,0)
]
draw.polygon(right_coast_pts, fill=LAND+(255,))

right_shelf_pts = noisy_poly([
    (1260,800),(1340,800),(W,800),(W,0),(1380,0),(1360,40),
    (1345,80),(1340,120),(1345,160),(1358,195),(1370,225),
    (1375,255),(1372,285),(1360,315),(1345,345),(1338,375),
    (1340,410),(1348,445),(1355,480),(1352,515),(1340,550),
    (1325,580),(1315,612),(1318,645),(1325,675),(1332,710),
    (1330,745),(1320,775),(1310,800),(1260,800)
], noise=5, seed=20)
draw.polygon(right_shelf_pts, fill=VERY_SHALLOW+(160,))

# ── Small islands ─────────────────────────────────────────────────────────────
island1_pts = noisy_poly([
    (730,390),(760,375),(795,368),(830,372),(860,385),
    (875,405),(870,428),(848,445),(818,452),(785,450),
    (758,440),(738,420),(730,390)
], noise=5, seed=30)
draw.polygon(island1_pts, fill=LAND+(255,))

island2_pts = noisy_poly([
    (860,480),(890,465),(920,462),(950,468),(975,482),
    (985,502),(978,522),(958,535),(930,540),(900,535),
    (875,520),(863,502),(860,480)
], noise=4, seed=31)
draw.polygon(island2_pts, fill=LAND+(255,))

island3_pts = noisy_poly([
    (940,340),(960,330),(985,325),(1010,328),(1030,340),
    (1038,358),(1030,375),(1010,385),(985,388),(960,382),
    (942,368),(938,352),(940,340)
], noise=4, seed=32)
draw.polygon(island3_pts, fill=LAND+(255,))

# ── Island shallow shelves ────────────────────────────────────────────────────
for ipts, s in [(island1_pts,33),(island2_pts,34),(island3_pts,35)]:
    cx = sum(p[0] for p in ipts)/len(ipts)
    cy = sum(p[1] for p in ipts)/len(ipts)
    expanded = [((p[0]-cx)*1.35+cx, (p[1]-cy)*1.35+cy) for p in ipts]
    draw.polygon(expanded, fill=VERY_SHALLOW+(100,))
    draw.polygon(ipts, fill=LAND+(255,))

# ═══════════════════════════════════════════════════════════════════════════════
# WATER DEPTH CONTOURS (white semi-transparent lines)
# ═══════════════════════════════════════════════════════════════════════════════
contour_layer = Image.new("RGBA", (W,H), (0,0,0,0))
cdraw = ImageDraw.Draw(contour_layer)

contours = [
    # (offset from coast approximation — simulated as concentric curves)
    [(260,800),(340,740),(400,680),(450,610),(490,540),(520,470),(545,410),
     (555,370),(545,340),(525,325),(505,325),(485,340),(465,365),(440,400),
     (410,440),(370,475),(330,505),(290,530),(255,552),(225,572),(200,595),
     (180,625),(168,660),(162,700),(158,750),(158,800)],
    [(310,800),(395,730),(458,665),(508,595),(545,522),(572,450),(592,390),
     (598,355),(588,330),(568,315),(545,315),(522,332),(498,362),(470,400),
     (435,438),(392,470),(348,498),(305,522),(268,544),(235,564),(208,585),
     (188,612),(175,645),(168,685),(164,730),(162,800)],
]
for c in contours:
    cdraw.line(c, fill=(255,255,255,40), width=1)
img = Image.alpha_composite(img, contour_layer)
draw = ImageDraw.Draw(img, "RGBA")

# ═══════════════════════════════════════════════════════════════════════════════
# MARINA COMPLEX
# ═══════════════════════════════════════════════════════════════════════════════
# The marina sits on the left side of the composition (like the reference)
# Breakwater arms extend into the bay

# Outer breakwater (main arm)
bw_main = [(155,430),(165,400),(180,370),(200,355),(220,350),
           (240,352),(258,360),(270,375),(275,395),(272,415),
           (260,430),(240,440),(220,442),(200,440),(180,438),(165,435),(155,430)]
draw.polygon(bw_main, fill=BREAKWATER+(255,))
draw.line([(155,430),(155,400),(170,365),(198,350),(228,348),
           (255,358),(272,378),(278,400),(274,422),(258,436),(230,444),(155,440)],
          fill=BREAKWATER_D+(220,), width=2)

# Inner breakwater / quay wall
bw_inner = [(160,490),(160,570),(172,578),(188,578),(200,570),
            (202,558),(194,550),(178,545),(168,540),(164,530),(162,510),(160,490)]
draw.polygon(bw_inner, fill=BREAKWATER+(255,))

# Finger piers (boat slips) — two rows
def draw_finger_pier(d, x_start, y_start, n_slips, slip_w, slip_h, gap, angle_deg=90, seed=0):
    rr = random.Random(seed)
    angle = math.radians(angle_deg)
    dx = math.cos(angle)*slip_h
    dy = math.sin(angle)*slip_h
    for i in range(n_slips):
        bx = x_start + i*(slip_w + gap)
        by = y_start
        # Finger pier rectangle
        pts = [(bx, by),(bx+slip_w, by),(bx+slip_w+dx, by+dy),(bx+dx, by+dy)]
        d.polygon(pts, fill=SLIP_WOOD+(220,))
        d.line([pts[0], pts[1], pts[2], pts[3], pts[0]], fill=SLIP_DARK+(200,), width=1)
        # Boat (small dark rectangle)
        if rr.random() > 0.25:
            blen = slip_h * 0.65
            bwid = slip_w * 0.55
            bx2  = bx + (slip_w-bwid)*0.5
            by2  = by + (slip_h-blen)*0.5 + dy*0.4
            bdx  = math.cos(angle)*blen
            bdy  = math.sin(angle)*blen
            bpts = [(bx2,by2),(bx2+bwid,by2),(bx2+bwid+bdx,by2+bdy),(bx2+bdx,by2+bdy)]
            col  = rr.choice([(220,220,218),(200,215,225),(225,210,190)])
            d.polygon(bpts, fill=col+(230,))

# Upper pier row
draw_finger_pier(draw, 165, 390, 8, 12, 38, 3, angle_deg=270, seed=1)
# Lower pier row
draw_finger_pier(draw, 162, 465, 9, 11, 36, 3, angle_deg=270, seed=2)

# Main quay / parking apron
quay = [(140,380),(155,380),(155,590),(140,590)]
draw.polygon(quay, fill=BREAKWATER+(255,))

# Service dock (small horizontal)
service_dock = [(162,510),(235,510),(235,520),(162,520)]
draw.polygon(service_dock, fill=SLIP_WOOD+(200,))

# ═══════════════════════════════════════════════════════════════════════════════
# LAND FEATURES — roads, buildings, forest
# ═══════════════════════════════════════════════════════════════════════════════
# Roads
road_pts = [
    [(0,320),(80,310),(140,300),(180,285),(210,270),(240,260),(280,255),
     (320,252),(360,248),(400,246)],
    [(80,310),(90,350),(100,400),(110,450),(115,500),(118,550),(120,600),(122,700),(125,800)],
    [(0,200),(60,205),(120,210),(165,215),(200,220),(240,225)],
]
for rp in road_pts:
    draw.line(rp, fill=ROAD+(220,), width=5)
    draw.line(rp, fill=(205,192,168,180), width=2)

# Buildings cluster — left mainland
def draw_building(d, x, y, w, h, seed=0):
    rr = random.Random(seed)
    roof = rr.choice([(180,100,85),(160,90,70),(140,120,100),(120,100,80)])
    d.rectangle([x,y,x+w,y+h], fill=BUILDING+(230,))
    d.rectangle([x,y,x+w,y+4], fill=roof+(220,))  # roof band

building_locs = [
    (20,260,22,14),(50,255,18,12),(75,265,20,14),(30,285,24,12),
    (60,280,16,12),(90,272,18,14),(20,302,20,12),(48,298,18,12),
    (78,290,16,10),(105,280,14,10),(15,318,22,12),(45,314,18,12),
    (72,308,16,10),(100,300,14,10),(18,200,18,10),(45,198,16,10),
    (70,202,14,10),(95,196,18,10),(120,200,14,10),
]
for i,(x,y,w,h) in enumerate(building_locs):
    draw_building(draw, x, y, w, h, seed=i+100)

# Forest on mainland
forest_regions = [
    [(80,50),(350,50),(450,80),(500,120),(480,200),(430,240),(380,260),
     (320,270),(260,280),(200,300),(160,330),(140,360),(140,300),(100,250),(60,200),(40,150),(60,100),(80,50)],
    [(0,50),(80,50),(60,100),(40,150),(20,200),(0,250)],
]
for fr in forest_regions:
    scatter_forest(draw, fr, count=60, r_min=7, r_max=15, seed=200)

# Forest on right coast
right_forest = [
    (1270,0),(1400,0),(1400,300),(1385,280),(1370,250),(1360,210),
    (1358,170),(1368,130),(1382,95),(1390,60),(1385,25),(1270,0)
]
scatter_forest(draw, right_forest, count=35, r_min=7, r_max=13, seed=300)

# Forest on islands
for ipts in [island1_pts, island2_pts, island3_pts]:
    scatter_forest(draw, ipts, count=18, r_min=5, r_max=10, seed=400)

# ═══════════════════════════════════════════════════════════════════════════════
# LIGHTHOUSE
# ═══════════════════════════════════════════════════════════════════════════════
lx, ly = 1310, 75
# Base
draw.ellipse([lx-12,ly-12,lx+12,ly+12], fill=LAND_DARK+(255,))
# Tower
draw.rectangle([lx-5,ly-28,lx+5,ly], fill=(230,225,215,255))
draw.rectangle([lx-5,ly-28,lx+5,ly-24], fill=(190,50,45,255))
draw.rectangle([lx-7,ly-32,lx+7,ly-28], fill=(160,40,36,255))
# Light flash suggestion
draw.ellipse([lx-3,ly-31,lx+3,ly-25], fill=(255,245,180,220))

# ═══════════════════════════════════════════════════════════════════════════════
# RESTRICTED / ANCHORING ZONES (gray rectangles, slight angle)
# ═══════════════════════════════════════════════════════════════════════════════
restrict_zones = [
    [(390,100),(550,90),(560,180),(400,190)],
    [(820,230),(1010,215),(1020,310),(830,325)],
    [(580,510),(750,495),(762,590),(592,608)],
    [(1040,430),(1210,415),(1220,510),(1052,528)],
    [(440,600),(610,585),(622,665),(452,682)],
]
for zone in restrict_zones:
    draw.polygon(zone, fill=(178,175,165,55))
    draw.line(zone + [zone[0]], fill=RESTRICT_LINE+(120,), width=1)

# ═══════════════════════════════════════════════════════════════════════════════
# DASHED ROUTE LINE + WAYPOINTS
# ═══════════════════════════════════════════════════════════════════════════════
waypoints = [
    (250, 440),  # Marina exit
    (490, 350),  # NW waypoint
    (830, 330),  # Central N
    (1080, 350), # East N
    (1240, 395), # Far east
    (1080, 495), # East S
    (870, 510),  # Central S
    (600, 530),  # SW
    (360, 520),  # Near marina S
]

# Draw dashed line
dash_layer = Image.new("RGBA", (W,H),(0,0,0,0))
ddraw = ImageDraw.Draw(dash_layer)
def draw_dashed_line(d, pts, dash=14, gap=8, color=(30,80,160,210), width=2):
    for i in range(len(pts)-1):
        x0,y0 = pts[i]; x1,y1 = pts[i+1]
        length = math.hypot(x1-x0, y1-y0)
        if length == 0: continue
        ux,uy = (x1-x0)/length, (y1-y0)/length
        dist = 0
        drawing = True
        while dist < length:
            seg = dash if drawing else gap
            end = min(dist+seg, length)
            if drawing:
                sx,sy = x0+ux*dist, y0+uy*dist
                ex,ey = x0+ux*end,  y0+uy*end
                d.line([(sx,sy),(ex,ey)], fill=color, width=width)
            dist = end
            drawing = not drawing

draw_dashed_line(ddraw, waypoints, dash=16, gap=9,
                 color=(30,80,160,200), width=3)
img = Image.alpha_composite(img, dash_layer)
draw = ImageDraw.Draw(img, "RGBA")

# Waypoint circles
for wx, wy in waypoints:
    draw.ellipse([wx-9,wy-9,wx+9,wy+9], fill=WAYPOINT+(255,), outline=WAYPOINT_RING+(255,), width=2)
    draw.ellipse([wx-5,wy-5,wx+5,wy+5], fill=WAYPOINT_RING+(200,))

# ═══════════════════════════════════════════════════════════════════════════════
# DIVE FLAGS
# ═══════════════════════════════════════════════════════════════════════════════
dive_sites = [(430,280),(600,450),(740,430),(950,395),(830,490),(1060,440)]

def draw_dive_flag(d, x, y, scale=1.0):
    ph = int(28*scale); pw = int(20*scale); ps = int(3*scale)
    # Pole
    d.line([(x,y),(x,y-ph-ps)], fill=FLAG_POLE+(255,), width=max(1,int(2*scale)))
    # Flag body (red with white diagonal stripe)
    fx, fy = x, y-ph-ps
    fw, fh = int(22*scale), int(16*scale)
    d.rectangle([fx,fy,fx+fw,fy+fh], fill=FLAG_RED+(240,))
    # White diagonal stripe
    d.line([(fx,fy+fh),(fx+fw,fy)], fill=FLAG_WHITE+(220,), width=max(1,int(3*scale)))
    # Border
    d.rectangle([fx,fy,fx+fw,fy+fh], outline=FLAG_WHITE+(120,), width=1)

for fx, fy in dive_sites:
    draw_dive_flag(draw, fx, fy, scale=1.0)

# ═══════════════════════════════════════════════════════════════════════════════
# TYPOGRAPHY
# ═══════════════════════════════════════════════════════════════════════════════
font_title    = load_font("Italiana-Regular.ttf", 32)
font_sub      = load_font("CrimsonPro-Italic.ttf", 14)
font_label    = load_font("CrimsonPro-Regular.ttf", 11)
font_label_sm = load_font("Jura-Light.ttf", 10)
font_mono     = load_font("DMMono-Regular.ttf", 9)

# Title
draw.text((W-20, 20), "GÜLLÜK KÖRFEZİ", font=font_title, fill=TITLE_COL+(220,), anchor="ra")
draw.text((W-20, 57), "Nautical Survey · Muğla, Türkiye", font=font_sub, fill=LABEL_COL+(180,), anchor="ra")

# Coordinate annotation
draw.text((W-20, H-18), "37°14'58\"N  27°32'07\"E", font=font_mono,
          fill=ANNO_COL+(160,), anchor="ra")

# Marina label
draw.text((145, 545), "GÜLLÜK\nMARİNASI", font=font_label, fill=TITLE_COL+(200,), anchor="ma")

# Lighthouse label
draw.text((lx+18, ly-10), "Fener", font=font_label_sm, fill=LABEL_COL+(180,))

# Island labels
draw.text((795, 415), "Kalem Adası", font=font_label_sm, fill=LABEL_COL+(180,), anchor="mm")
draw.text((920, 500), "Salih Adası", font=font_label_sm, fill=LABEL_COL+(180,), anchor="mm")
draw.text((986, 355), "Ada", font=font_label_sm, fill=LABEL_COL+(180,), anchor="mm")

# Depth zone annotations
draw.text((560, 620), "Demir Sahası", font=font_label_sm, fill=ANNO_COL+(150,), anchor="mm")
draw.text((1130, 465), "Sığ Su", font=font_label_sm, fill=ANNO_COL+(150,), anchor="mm")

# Compass rose (minimal)
cx_c, cy_c = 90, H-70
r_c = 22
draw.ellipse([cx_c-r_c,cy_c-r_c,cx_c+r_c,cy_c+r_c], outline=ANNO_COL+(120,), width=1)
for angle, lbl in [(0,"N"),(90,"E"),(180,"S"),(270,"W")]:
    rad = math.radians(angle - 90)
    x1 = cx_c + math.cos(rad)*(r_c-5)
    y1 = cy_c + math.sin(rad)*(r_c-5)
    x2 = cx_c + math.cos(rad)*(r_c+2)
    y2 = cy_c + math.sin(rad)*(r_c+2)
    draw.line([(x1,y1),(x2,y2)], fill=ANNO_COL+(180,), width=1)
    lx2 = cx_c + math.cos(rad)*(r_c+10)
    ly2 = cy_c + math.sin(rad)*(r_c+10)
    draw.text((lx2,ly2), lbl, font=font_label_sm, fill=LABEL_COL+(200,), anchor="mm")
# North arrow
draw.polygon([
    (cx_c, cy_c-r_c+5),(cx_c-3, cy_c),(cx_c, cy_c-r_c+12),(cx_c+3, cy_c)
], fill=TITLE_COL+(200,))

# Scale bar
sb_x, sb_y = 20, H-32
draw.line([(sb_x,sb_y),(sb_x+80,sb_y)], fill=ANNO_COL+(180,), width=2)
draw.line([(sb_x,sb_y-4),(sb_x,sb_y+4)], fill=ANNO_COL+(180,), width=2)
draw.line([(sb_x+80,sb_y-4),(sb_x+80,sb_y+4)], fill=ANNO_COL+(180,), width=2)
draw.text((sb_x+40, sb_y+6), "500 m", font=font_label_sm, fill=ANNO_COL+(160,), anchor="ma")

# ═══════════════════════════════════════════════════════════════════════════════
# FINAL POLISH — vignette + subtle texture
# ═══════════════════════════════════════════════════════════════════════════════
vignette = Image.new("RGBA", (W,H),(0,0,0,0))
vdraw = ImageDraw.Draw(vignette)
for i in range(60):
    t = i/60
    alpha = int(60 * t**2)
    vdraw.rectangle([i*2,i*2,W-i*2,H-i*2], outline=(0,0,0,alpha), width=2)
img = Image.alpha_composite(img, vignette)

# Convert to RGB and save
out = img.convert("RGB")
out_path = r"C:\Users\CARDINAL\Desktop\MarinaOS_WIP\gulluk_marina_nautical.png"
out.save(out_path, "PNG", dpi=(150,150))
print(f"Saved: {out_path}")
