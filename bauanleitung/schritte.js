// Welche Teile in welchem Schritt neu sind und wie man daraufschaut. Texte stehen in index.html.
const KORPUS = ['side_left', 'side_right', 'floor', 'rail', 'body_screws*'], WAND = [...KORPUS, 'back', 'back_screws*'], NETZ = ['supply', 'supply_straps*', 'gland', 'cable', 'plinth_catches*'], DACH = ['top_board', 'top_brackets*', 'rail_screws*'], ROHRE = ['tubes*', 'tube_caps*'];
const TUEREN = ['door_left', 'door_right', 'pane*', 'clamp*', 'handle*', 'hinge*', 'catch*', 'seal', 'strip'], LICHT = ['side_lights*', 'top_light', 'fuses'], FERTIG = ['wall_brackets*', 'plinth'];
const SCHRANK = [...WAND, ...NETZ, ...DACH, ...ROHRE, ...LICHT, ...FERTIG, 'hinge_arms*', 'seal'], VORN = [-.55, -1, .45];
const GLAS = ['top_board', 'side_left', 'body_screws_left*', 'tube_caps_left*', 'hinge_arms_left*', 'side_lights*', 'top_light'], GERIPPE = [...WAND, ...DACH, ...ROHRE];
const WECHSLER = { von: [-.45, -1, .42], auf: [60, 170, 925], hoch: 470 };
export const SCHRITTE = [
  { neu: ['side_left', 'side_right', 'floor', 'rail', 'back', 'door_left', 'door_right', 'plinth', 'top_board'], zug: 1, von: [-.6, -1, .5], auf: [0, -100, 560], hoch: 2350,
    weg: [['side_left', -380, 0, 0], ['side_right', 380, 0, 0], ['floor', 0, 0, 0], ['rail', 0, 0, 60], ['back', 0, 420, 0], ['door_left', -160, -620, 0], ['door_right', 160, -620, 0], ['plinth', 0, -250, -30], ['top_board', 0, 0, 330]] },
  { neu: ['side_left', 'side_right'], zug: 1, von: [-.75, -1, .3], auf: [-40, 290, 500], hoch: 1500, weg: [['side_left', 250, 0, 0], ['side_right', 0, 0, 0]] },
  { alt: ['side_left', 'side_right'], neu: ['floor', 'rail', 'body_screws*'], zug: 1, von: [-.6, -1, .5], auf: [0, 260, 500], hoch: 1560, weg: [['body_screws_left*', -150, 0, 0], ['body_screws_right*', 150, 0, 0]] },
  { alt: KORPUS, neu: ['back', 'back_screws*'], zug: 1, von: [.75, 1, .5], auf: [0, 420, 510], hoch: 1700, weg: [['back_screws*', 0, 330, 0], ['back', 0, 220, 0]] },
  { alt: WAND, neu: NETZ, zug: 1, unten: true, von: [-.5, .8, -.7], auf: [-170, 420, 90], hoch: 860, weg: [['supply_straps*', 0, 0, -200], ['supply', 0, 0, -110], ['gland', 0, 0, -70], ['plinth_catches*', 0, 0, -60], ['cable', 0, 0, 0]] },
  { alt: [...WAND, ...NETZ], neu: DACH, zug: 1, von: [-.6, -1, .3], auf: [0, 270, 620], hoch: 1700, weg: [['top_board', 0, 0, 260], ['top_brackets*', 0, 0, 90], ['rail_screws*', 0, 0, -110]] },
  { alt: [...WAND, ...NETZ, ...DACH], glas: ['top_board'], neu: ROHRE, zug: 1, von: [.95, -1, .35], auf: [180, 270, 520], hoch: 1750, weg: [['tube_caps_left*', -120, 0, 0], ['tube_caps_right*', 560, 0, 0], ['tubes*', 420, 0, 0]] },
  { neu: ['door_left', 'pane_left', 'clamp_left', 'handle_left', 'door_right', 'pane_right', 'clamp_right', 'handle_right', 'strip'], zug: 1, von: [.55, 1, .35], auf: [-30, 60, 530], hoch: 1620,
    weg: [['handle_left', -260, -110, 0], ['door_left', -260, 0, 0], ['pane_left', -260, 130, 0], ['clamp_left', -260, 260, 0], ['handle_right', 170, -110, 0], ['door_right', 170, 0, 0], ['pane_right', 170, 130, 0], ['clamp_right', 170, 260, 0], ['strip', 170, 130, 0]] },
  { alt: [...WAND, ...NETZ, ...DACH, ...ROHRE], neu: TUEREN, offen: .82, von: [-.3, -1, .32], auf: [0, 0, 520], hoch: 1720 },
  { alt: [...WAND, ...NETZ, ...ROHRE, 'top_brackets*'], glas: GLAS.filter(x => !/lights|light/.test(x)), neu: LICHT, von: [-.85, -1, .4], auf: [-60, 260, 500], hoch: 1500 },
  { alt: [...WAND, ...DACH, 'tubes*', ...LICHT.filter(x => !/lights/.test(x))], glas: ['side_right', 'body_screws_right*'], neu: ['air_*'], zug: 1, von: [.62, -1, .42], auf: [660, 300, 330], hoch: 1260,
    weg: [['air_fan', -90, 0, 0], ['air_ports[0]', 40, 0, 0], ['air_ports[1]', 40, 0, 0], ['air_hoses*', 110, 0, 0], ['air_ports*', 180, 0, 0], ['air_unit', 260, 0, 0]] },
  { alt: [...SCHRANK.filter(x => !FERTIG.includes(x)), ...TUEREN, 'air_*'], neu: [...FERTIG, 'row_lager*', 'row_mitte.p*', 'row_geladen.p*', 'printer'], aufRohren: true, offen: .95, zug: 1, von: [-.4, -1, .38], auf: [170, 60, 760], hoch: 2250, weg: [['plinth', 0, -260, 0], ['wall_brackets*', 0, 0, 0]] },

  { alt: ['side_right', 'back', 'floor', 'tubes*'], neu: ['row_geladen.r01*', 'row_geladen.p01', 'hose_1'], von: [-.95, -1, .3], auf: [-330, 170, 790], hoch: 520 },
  { alt: ['side_left', 'side_right', 'back', 'floor', 'tubes*'], neu: ['changer.beam', 'changer.rail', 'changer.block', 'changer.bracket*'], zug: 1, von: [-.5, -1, .6], auf: [0, 220, 900], hoch: 860, weg: [['changer.rail', 0, 0, 90], ['changer.block', 0, 0, 90], ['changer.b*', 0, 0, 0]] },
  { alt: ['back', 'side_right', 'side_left', 'changer.beam', 'changer.rail', 'changer.bracket*'], neu: ['changer.block', 'changer.carriage', 'changer.drive_motor', 'changer.servo'], zug: 1, von: [-.5, -1, .55], auf: [0, 170, 950], hoch: 300, weg: [['changer.carriage', 0, -40, 45], ['changer.drive_motor', 0, -40, 100], ['changer.servo', 0, -90, 60]] },
  { alt: ['back', 'side_right', 'side_left', 'changer.beam', 'changer.rail', 'changer.bracket*', 'changer.block', 'changer.carriage', 'changer.drive_motor', 'changer.servo'], neu: ['changer.left_end', 'changer.right_end', 'changer.travel_motor', 'changer.pulleys*', 'changer.belt'], ...WECHSLER, hoch: 560 },
  { alt: ['back', 'side_right', 'side_left', 'changer*'], neu: ['changer.lanes*', 'changer.lane_lights'], zug: 1, ...WECHSLER, hoch: 520, weg: [['changer.lanes*', 0, -70, 0], ['changer.lane_lights', 0, -120, -20]] },
  { alt: ['side_right', 'back', 'floor', 'tubes*', 'changer*', 'hose_1', 'row_geladen.r01*'], neu: ['row_geladen.r02*', 'row_geladen.r03*', 'row_geladen.r04*', 'row_geladen.r05*', 'row_geladen.r06*', 'row_geladen.r07*', 'row_geladen.r08*', 'row_geladen.r09*', 'row_geladen.r1*', 'row_mitte.r*'], von: [-.5, -1, .7], auf: [0, 160, 640], hoch: 950 },
  { alt: ['side_right', 'back', 'floor', 'tubes*', 'changer*', 'row_geladen.r*', 'row_mitte.r*'], neu: ['hose*'], von: [-.35, -1, .5], auf: [0, 170, 700], hoch: 930 },
  { alt: ['side_right', 'side_left', 'back', 'floor', 'tubes*', 'changer*', 'hose*', 'row_geladen*', 'row_mitte*', 'fuses', 'cable', 'printer'], glas: ['top_board', 'side_left'], neu: ['controller', 'display', 'outlet'], von: [-.45, -1, .55], auf: [0, 170, 1010], hoch: 1150 },

  { alt: [...WAND, 'tube_caps*', 'tubes*'], neu: ['vents*'], zug: 1, von: [-1, -.75, .35], auf: [-560, 280, 240], hoch: 640, weg: [['vents*', -130, 0, 0]] },
  { alt: [...WAND, ...LICHT, 'tubes*', 'top_brackets*', 'vents*'], neu: ['dryer', 'dryer_lid'], zug: 1, von: [-.5, -1, .5], auf: [-120, 60, 300], hoch: 980, weg: [['dryer_lid', 0, -260, 0]] },
  { alt: ['floor', 'side_right', 'back', 'tubes*'], glas: ['dryer', 'side_left'], neu: ['shield', 'heater'], zug: 1, von: [-.5, -1, .6], auf: [-230, 230, 210], hoch: 520, weg: [['heater', 0, -90, 0]] },
  { alt: [...WAND, ...ROHRE, ...DACH, ...LICHT, 'dryer', 'vents*', 'shield', 'heater'], neu: ['drying*', 'dryer_lid'], zug: 1, von: [-.45, -1, .5], auf: [-120, 0, 330], hoch: 1000, weg: [['dryer_lid', 0, -330, 0]] }
];
SCHRITTE.forEach((s, i) => { s.gebohrt = [...(i >= 19 ? ['top_board_zu*'] : []), ...(i >= 20 ? ['side_left_zu*'] : []), ...(i === 10 || i === 11 ? ['side_right_zu*'] : [])]; s.alt ??= []; s.zug ??= 0; s.offen ??= 0; s.unten ??= false; s.glas ??= []; s.ohne ??= []; });
