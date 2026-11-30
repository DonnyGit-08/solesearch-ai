"""Original shoe-type icons for SneakPeek, drawn for this app (no brand logos or designs).

Cartoon "sticker" style: bold black outlines, flat color blocks, chunky outlined laces,
dashed stitching, and a white sticker edge so they pop on the dark background.
Five generic types: high-top, low-top, runner, chunky runner and slide.
"""

# palette
PURPLE, DEEP, LAV, PALE, WHITE, INK = "#E11D2E", "#8E0F1C", "#FCA5A5", "#FEE2E2", "#FFFFFF", "#111114"  # red palette


def _fill(d, color, w=2.4):
    return f'<path d="{d}" fill="{color}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def _line(d, w=2.0, color=INK, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def _stitch(d):
    return _line(d, 1.1, INK, 'stroke-dasharray="2.4 2.2"')


def _sticker(*paths):
    """white outline behind the whole shoe, like a die-cut sticker"""
    return "".join(f'<path d="{d}" fill="{WHITE}" stroke="{WHITE}" stroke-width="8" stroke-linejoin="round"/>' for d in paths)


def _laces(points):
    """chunky white laces with black outlines; points = list of ((x1,y1),(x2,y2))"""
    out = []
    for (x1, y1), (x2, y2) in points:
        d = f"M{x1} {y1} L{x2} {y2}"
        out.append(_line(d, 5.4, INK) + _line(d, 3.0, WHITE))
    return "".join(out)


def _dots(coords, r=0.95):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>' for x, y in coords)


# ---- shared sole for the court shoes ----
CUP = "M9 57 Q9 53 14 53 L134 53 Q147 53 151 57 Q154 61 150 64 Q146 67 136 67 L18 67 Q9 67 9 61 Z"
CUP_STRIP = "M10.5 62 L152 62 Q150 66 140 67 L18 67 Q10 67 10.5 62 Z"


def _cupsole():
    return (_fill(CUP, WHITE) + _fill(CUP_STRIP, PURPLE, 2.0) + _stitch("M16 58 L146 58"))


def _high():
    upper = ("M13 54 C11 40 11 24 14 12 C15 8 19 6 24 7 C31 9 37 11 43 10 L47 5 C49 2 54 2 56 5 L57 9 "
             "C61 21 70 33 88 39 C106 43 124 42 138 44 C146 46 150 50 148 54 Z")
    return (_sticker(upper, CUP) +
            _fill(upper, PURPLE) +
            _fill("M13 54 C12 46 12 38 14 30 C21 31 28 36 31 44 C32 48 32 52 32 54 Z", DEEP) +           # heel counter
            _fill("M14.5 12 C15.5 8 19 6.5 24 7.5 C31 9.5 37 11 43 10.5 L45 17 C36 19 25 19 14 19 Z", LAV) +  # ankle collar
            _fill("M47 5 C49 2 54 2 56 5 L57 9 C58 15 61 20 64 25 L56 27 C53 20 50 13 47 9 Z", WHITE) +   # tongue
            _fill("M55 9 C59 20 68 31 84 39 L92 41 C76 33 66 22 61 9 Z", DEEP) +                           # eyestay
            _fill("M116 54 C116 46 124 41 135 42 C143 43 147 48 148 51 Q148 54 146 54 Z", PALE) +          # toe box
            _dots([(124, 47), (129, 46), (134, 46), (139, 47), (127, 50), (132, 49.5), (137, 50), (142, 50)]) +
            _laces([((54, 12), (64, 15)), ((56, 17), (67, 21)), ((59, 22), (71, 27)), ((63, 27), (76, 33)), ((68, 32), (82, 37))]) +
            _stitch("M34 50 C60 47 92 47 114 50") + _stitch("M16 24 C24 26 32 27 42 24") +
            _line("M13 16 Q8 14 9 8 Q11 5 15 7", 2.4) +                                                   # pull loop
            _cupsole())


def _low():
    upper = ("M13 54 C11 45 12 37 17 32 C21 29 27 29 32 31 C38 34 44 34 49 31 L52 25 C54 22 58 22 60 25 L62 29 "
             "C78 34 98 38 118 40 C132 41 144 44 148 49 Q150 53 147 54 Z")
    return (_sticker(upper, CUP) +
            _fill(upper, PURPLE) +
            _fill("M13 54 C12 47 13 40 16 35 C22 36 28 41 31 47 C32 50 32 53 32 54 Z", DEEP) +           # heel counter
            _fill("M17.5 32.5 C21 29.5 27 29.5 32 31.5 C38 34.5 44 34.5 49 31.5 L50 37 C41 40 29 39 17 37 Z", LAV) +  # collar
            _fill("M52 25 C54 22 58 22 60 25 L62 29 C64 31 66 33 68 36 L61 38 C58 34 55 31 51 29 Z", WHITE) +  # tongue
            _fill("M58 27 C72 33 88 40 100 46 L107 45 C92 38 76 31 63 25 Z", DEEP) +                       # eyestay
            _fill("M116 54 C116 46 123 41 134 41 C142 42 147 47 148 51 Q149 54 146 54 Z", PALE) +          # toe box
            _dots([(124, 47), (129, 45.5), (134, 45.5), (139, 46.5), (127, 50), (132, 49.5), (137, 50), (142, 50.5)]) +
            _laces([((61, 29), (69, 31)), ((66, 33), (75, 35)), ((72, 36), (82, 39)), ((79, 40), (90, 43))]) +
            _stitch("M34 50 C60 46 92 46 114 50") +
            _line("M15 35 Q10 33 11 28 Q13 25 16 27", 2.4) +                                              # pull loop
            _cupsole())


def _runner():
    upper = ("M15 47 C11 40 13 33 19 29 L21 20 C22 17 25 16 27 19 L31 25 C39 30 48 31 57 29 "
             "C80 31 104 36 124 40 C138 42 146 46 148 50 Q149 53 145 53 L18 51 Z")
    sole = ("M9 54 Q9 48 16 48 L60 50 Q110 52 136 53 Q148 53 151 55 Q153 59 147 61 Q140 63 128 63 "
            "L20 66 Q9 66 9 60 Z")
    return (_sticker(upper, sole) +
            _fill(upper, PURPLE) +
            _fill("M21 20 L27 19 L31 25 L24 27 Z", DEEP) +                                                # pull tab
            _fill("M28 48 C46 36 70 34 92 40 C106 44 118 48 126 50 L120 51 C100 47 80 43 64 44 C50 45 38 48 34 51 Z", LAV) +
            _fill("M14 44 C13 38 15 33 19 30 C22 33 24 38 24 46 L16 48 Z", DEEP) +                        # heel clip
            _fill("M112 51 C113 45 119 41 128 42 C138 43 145 47 147 51 Z", PALE) +                         # mesh toe
            _dots([(120, 46.5), (125, 45.5), (130, 45.5), (135, 46.5), (140, 48), (123, 49.5), (128, 49), (133, 49), (138, 50)], 0.8) +
            _laces([((57, 30), (64, 32)), ((60, 35), (67, 37)), ((63, 40), (70, 42))]) +
            _fill(sole, WHITE) +
            _line("M15 57 Q27 54 39 57 T63 57 T87 57 T111 56.5 T143 56.5", 2.0, PURPLE) +
            _fill("M10 61 Q30 63 60 63 L128 62 Q142 61.5 149 59.5 Q146 62.5 128 63 L20 66 Q10 66 10 61 Z", PURPLE, 1.8))


def _chunky():
    upper = ("M15 44 C11 36 13 28 20 24 L23 16 C24 13 27 13 29 15 L33 20 C42 25 52 26 61 24 "
             "C82 25 106 30 126 34 C138 36 146 40 148 44 Q149 47 145 47 L18 47 Z")
    sole_top = "M9 50 Q9 46 15 46 L140 46 Q152 46 153 51 L152 55 Q150 58 144 58 L15 58 Q9 58 9 54 Z"
    sole_bot = "M11 58 L150 58 Q152 58 151 61 Q149 66 141 66 L19 66 Q11 66 11 62 Z"
    return (_sticker(upper, sole_top, sole_bot) +
            _fill(upper, PURPLE) +
            _fill("M23 16 L29 15 L33 20 L26 22 Z", DEEP) +
            _fill("M16 40 C30 32 48 30 60 34 C74 38 86 42 100 42 C114 42 126 42 138 44 L141 47 L18 47 Z", DEEP) +
            _fill("M84 30 C96 30 110 34 122 39 L110 41 C100 37 92 35 82 35 Z", LAV) +
            _fill("M118 44 C120 39 127 37 134 38 C141 39 146 42 147 45 Z", PALE) +
            _laces([((61, 25), (67, 27)), ((63, 30), (70, 32)), ((65, 35), (72, 37))]) +
            _fill(sole_top, WHITE) +
            _line("M22 52 Q32 56 42 52 Q52 56 62 52 Q72 56 82 52 Q92 56 102 52 Q112 56 122 52 Q132 56 142 52", 1.8, PURPLE) +
            _fill(sole_bot, PURPLE) +
            _stitch("M18 62 L144 62"))


def _slide():
    bed = "M9 50 Q9 44 16 44 Q36 45 60 47 Q100 49 138 49 Q150 49 152 53 Q153 58 146 59 L20 61 Q9 61 9 55 Z"
    strap = "M54 47 C56 30 70 20 90 20 C108 20 118 32 120 49 Z"
    return (_sticker(bed, strap) +
            _fill(bed, WHITE) +
            _fill("M10 55 Q20 57 40 57 L146 56 Q152 55.5 151 57 Q149 59 146 59 L20 61 Q10 61 10 55 Z", PURPLE, 1.8) +
            _stitch("M16 51 Q70 51.5 146 52") +
            _fill(strap, PURPLE) +
            _fill("M60 41 C63 30 74 25 88 25 C102 25 111 31 114 41 C104 38 72 38 60 41 Z", LAV) +
            _stitch("M72 24 C70 31 70 39 72 46") + _stitch("M87 21 C86 30 86 39 87 46") + _stitch("M102 23 C104 31 104 39 102 46"))


_DRAW = {"high": _high, "low": _low, "runner": _runner, "chunky": _chunky, "slide": _slide}
_CACHE = {}

TYPE_LABELS = {"high": "High-top", "low": "Low-top", "runner": "Runner", "chunky": "Chunky runner", "slide": "Slide"}

SHOE_TYPE = {
    # high-tops
    "air_jordan_1": "high", "air_jordan_3": "high", "air_jordan_4": "high", "air_jordan_5": "high",
    "air_jordan_6": "high", "air_jordan_11": "high", "air_jordan_12": "high", "air_jordan_13": "high",
    "nike_dunk_high": "high", "nike_blazer": "high", "converse_chuck_taylor": "high",
    "converse_chuck_70": "high", "vans_sk8_hi": "high",
    # low-tops
    "nike_dunk_low": "low", "nike_sb_dunk": "low", "nike_air_force_1": "low", "adidas_samba": "low",
    "adidas_gazelle": "low", "adidas_superstar": "low", "adidas_stan_smith": "low", "adidas_forum": "low",
    "new_balance_550": "low", "reebok_club_c": "low", "puma_suede": "low", "vans_old_skool": "low",
    "vans_slip_on": "low",
    # runners
    "nike_air_max_1": "runner", "nike_air_max_90": "runner", "nike_air_max_95": "runner",
    "nike_air_max_97": "runner", "nike_air_max_270": "runner", "nike_vapormax": "runner",
    "nike_cortez": "runner", "nike_air_huarache": "runner", "adidas_ultraboost": "runner",
    "adidas_nmd": "runner", "yeezy_boost_350": "runner", "new_balance_990": "runner",
    "new_balance_992": "runner", "new_balance_574": "runner", "new_balance_327": "runner",
    "asics_gel_kayano": "runner", "asics_gel_lyte_iii": "runner", "asics_gel_1130": "runner",
    # chunky runners
    "yeezy_500": "chunky", "yeezy_700": "chunky", "new_balance_9060": "chunky", "new_balance_2002r": "chunky",
    # slides
    "yeezy_slide": "slide", "yeezy_foam_runner": "slide",
}


def shoe_type(model_key):
    return SHOE_TYPE.get(model_key, "low")


def icon_svg(kind, width=120, uid=""):
    """Inline SVG for one shoe type. (uid is accepted for compatibility; this style needs no ids.)"""
    if kind not in _CACHE:
        _CACHE[kind] = _DRAW[kind]()
    return (f'<svg viewBox="0 0 162 72" width="{width}" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{TYPE_LABELS[kind]} sneaker icon">'
            f'<ellipse cx="82" cy="69" rx="68" ry="2.6" fill="#000" opacity=".45"/>{_CACHE[kind]}</svg>')


def model_icon(model_key, width=120, uid=""):
    return icon_svg(shoe_type(model_key), width, uid)
