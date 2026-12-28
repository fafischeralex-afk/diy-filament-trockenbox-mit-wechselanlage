"""All sizes of the sideboard in mm, used by the model, the cutting list and the calculations.
World axes: x right (0 = middle), y back (0 = just in front of the doors), z up (0 = floor)."""
import math, os

# ---------- boards ----------
T = 19                                     # coated chipboard
TOP_T, TOP_W, TOP_D = 38, 1000, 600        # worktop, standard depth 600
BAY = 934                                  # clear width: 12 slots of 77 mm and 5 mm on each side
W = BAY + 2 * T                            # 972 outer width
FULL = os.environ.get("AUSBAU") != "12"    # AUSBAU=12 draws an earlier stage with only the top row on the changer
Z_LOW, Z_MID, Z_TOP = 120, 374, 646        # height of the pipe axes: store and dryer, lanes 13 to 24, lanes 1 to 12
ZL = Z_TOP + 284                           # height of the lanes in the changer
SIDE_D, SIDE_H = 530, ZL + 82              # side boards
Y_SIDE = 24                                # front edge of the side boards
Y_BACK = Y_SIDE + SIDE_D                   # front face of the back board
Y_TOP = -8                                 # front edge of the worktop, its back edge touches the wall
FLOOR_Z = 60                               # underside of the floor board
FLOOR_TOP = FLOOR_Z + T
RAIL_H = 50                                # front rail under the worktop
RAIL_Z = SIDE_H - RAIL_H
PLINTH_H, PLINTH_Y, PLINTH_W = 58, 64, BAY - 2       # a little short, so that it comes out again
BACK_H = SIDE_H - FLOOR_Z
H = SIDE_H + TOP_T                         # overall height

# ---------- doors ----------
DOOR_W, DOOR_H, DOOR_Z = 483, SIDE_H - 66, 62      # 4 mm gap under the worktop and between the doors
DOOR_Y, SEAL = 2, 3                        # door front, gap for the seal between door and body
DOOR_BACK = DOOR_Y + T
BORDER, SILL, TOP_BORDER = 65, 320, 83     # frame around the window; the clamping strips have to clear the magnetic catches under the front rail and the lid of the dryer
WIN_W, WIN_H = DOOR_W - 2 * BORDER, DOOR_H - SILL - TOP_BORDER
LAP = 10                                   # the pane lies on the frame by this much on every side
CLAMP_W, CLAMP_T, STEP = 20, 7.5, 5        # printed clamping strips: width, height, step for the pane (4 mm) and its tape; screwed down beside the pane
CLAMP_SCREW = 5                            # screws this far from the outer edge of the strip
PANE_W, PANE_H = WIN_W + 2 * LAP, WIN_H + 2 * LAP
CUP_D, CUP_DEEP, CUP_X = 35, 12.5, 22.5    # cup hinge: 5 mm from the edge of the door
HINGE_Z = [90, Z_TOP - 8 - DOOR_Z, Z_TOP + 288 - DOOR_Z]      # hinge middles above the lower edge of the door; each one sits between two rows of spools
PLATE_Y = 34                               # mounting plate: distance from the front edge of the side board; the usual 37 minus the 3 mm that the seal holds the door off
HANDLE_X, HANDLE_Z, HANDLE_L = 30, 640, 160    # from the free edge of the door; middle; distance of the two screws
CATCH_X, CATCH_W, CATCH_H, CATCH_D, PLATE_T = 72, 45, 14, 15, 1      # magnetic catches (Hettich 4 kg): middle of the catch beside the middle of the cabinet; body; plate on the door
CATCH_Z = (FLOOR_TOP, RAIL_Z)              # on the floor board and under the front rail: they pull the doors against the seal, the hinges are too weak for that
PLINTH_CATCH_X = 300                       # two more under the floor board hold the plinth
STRIP_L, STRIP_ON = RAIL_Z - FLOOR_TOP - 6, 23     # aluminium 40 x 2 behind the gap between the doors: length, width that lies on the right door

# ---------- pipes and spools ----------
T_D, T_W = 21.3, 2.6                       # half-inch steel pipe
R_TUBE = T_D / 2
TUBE_HOLE = 22
Y0, HALF = 146, 42                         # middle of the front pipe pairs, half the spacing of a pair
ROWS = {'lager': (Y0, Z_LOW), 'mitte': (Y0, Z_MID), 'geladen': (Y0, Z_TOP)}      # middle of the pair, height of the pipe axes
N = 12; PITCH = 77; ROOM = N * PITCH
STORE = 75                                 # pitch of stored spools

# ---------- changer ----------
PLACES, LP = 24, 17                        # every spool of the two upper rows has its own lane
LANES = PLACES if FULL else 12             # lanes 1 to 12 belong to the top row, 13 to 24 to the middle one
XL0, YC = -104, 178                        # lane 1 axis
OUTLET = (370, 110)                        # hole in the worktop: x, y
VENTS_Y, VENTS_Z = 320, (152, 292)         # dryer air through the left side board
AIR_Y, AIR_Z = 400, (150, 420)             # two hoses to the drying unit beside the cabinet, through the right side board: dry air in below, cabinet air out above
AIR_GAP, UNIT = 150, (395, 300, 508)       # free length of the hoses; drying unit: width, depth, height as stated by the maker
UNIT_Y = 232                               # its front edge, 60 mm stay free behind it
HOSE_ID, HOSE_OD, PORT_D, PORT_BORE, PORT_L = 32, 38, 31.8, 27, 26      # hose and the printed port it is pushed on
DRYER = (-445, 44, 80)                     # lower left front corner of the dryer box
GLAND = (-440, 489)                        # 24 V cable through the floor board; the straps of the power supply need 11 mm to the back edge of that board

def rise(r_spool, r_sup): return math.sqrt((r_spool + r_sup) ** 2 - HALF ** 2) + .06      # a hair above contact
def pipes(): return [(y + s * HALF, z) for y, z in ROWS.values() for s in (-1, 1)]
SCREWS_FLOOR = [Y_SIDE + a for a in (50, 180, 310, 430)]      # Konfirmat 7 x 50 through the side boards into the floor board: y; the last one stays clear of the cable hole
SCREWS_RAIL = [RAIL_Z + RAIL_H / 2]                           # and one into each end of the front rail: z
SCREWS_RAIL_TOP = [-250, 250]                                 # 4 x 70 from below through the rail into the worktop: x
BACK_SIDE = [40 + round(i * (BACK_H - 80) / 5) for i in range(6)]                          # 4 x 50 through the back board into the side boards: height above its lower edge
BACK_FLOOR = [-370, -185, 0, 185, 370]                        # and into the floor board: x
TOP_BRACKETS_Y, TOP_BRACKETS_X, WALL_X = (115, 520), (-250, 250), (-330, 330)      # angles under the worktop at the sides and at the back; wall brackets
STRIP_W = 115                                                 # rail and plinth come from one strip: shops do not cut anything narrower than 100

# ---------- cutting list: name, pieces, length, width, thickness, edges that get edging, note ----------
def edging(n, a): return n * a / 1000
BOARDS = [
 ('Seite', 2, SIDE_H, SIDE_D, T, (f'1 × {SIDE_H} vorn', SIDE_H), 'links und rechts, stehen auf dem Boden'),
 ('Boden', 1, BAY, SIDE_D, T, ('1 × 934 vorn', 934), 'zwischen den Seiten'),
 ('Rückwand', 1, W, BACK_H, T, (f'2 × {BACK_H} seitlich', 2 * BACK_H), 'wird hinten aufgeschraubt'),
 ('Tür', 2, DOOR_H, DOOR_W, T, ('rundum und im Fenster', 2 * (DOOR_H + DOOR_W) + 2 * (WIN_H + WIN_W)), 'das Fenster schneidest du danach selbst aus'),
 ('Streifen für zwei Leisten', 1, BAY, STRIP_W, T, ('1 × 934 an der Querleiste', 934), 'trennst du selbst auf, die meisten Märkte sägen nichts unter 100 Breite'),
 ('Arbeitsplatte', 1, TOP_W, TOP_D, TOP_T, ('2 × 600 seitlich', 2 * TOP_D), '60 cm ist die normale Tiefe, nur auf 1 m kürzen lassen')]
