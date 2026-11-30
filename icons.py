"""Original shoe-type icons for SoleSearch (drawn for this app, no brand designs).

Five generic types: high-top, low-top, runner, chunky runner and slide. Every sneaker
model in the app is mapped to one of them in SHOE_TYPE below. Side view, toe pointing right.
"""

_DEFS = """<defs>
<linearGradient id="u{k}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#C4B5FD"/><stop offset=".55" stop-color="#9F7AEA"/><stop offset="1" stop-color="#7C3AED"/></linearGradient>
<linearGradient id="p{k}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#6D28D9"/><stop offset="1" stop-color="#4C1D95"/></linearGradient>
<linearGradient id="s{k}" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D8D0F5"/></linearGradient>
<linearGradient id="h{k}" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#FFFFFF" stop-opacity=".0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".55"/>
<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
<filter id="b{k}" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="2.2"/></filter>
<radialGradient id="g{k}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".7"/>
<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="82" cy="68.5" rx="70" ry="3.4" fill="url(#g{k})" filter="url(#b{k})"/>"""

_LINE = 'stroke="#F5F3FF" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"'
_THIN = 'stroke="#F5F3FF" stroke-width="1.1" stroke-linecap="round" fill="none"'
_STITCH = 'stroke="#EDE9FE" stroke-width="0.9" stroke-dasharray="2.2 2.2" fill="none" opacity=".8"'

# a cupsole shared by the court shoes: slight toe spring, outsole strip, sidewall stitching
_CUPSOLE = """
<path d="M9 57 Q9 53 14 53 L134 53 Q147 53 151 57 Q154 61 150 64 Q146 67 136 67 L18 67 Q9 67 9 61 Z" fill="url(#s{k})" {l}/>
<path d="M12 64.5 L148 64.5" stroke="#7C3AED" stroke-width="2.4" stroke-linecap="round" opacity=".85"/>
<path d="M15 58 L147 58" {st}/>
<path d="M24 65.5 v1.8 M36 65.5 v1.8 M48 65.5 v1.8 M60 65.5 v1.8 M72 65.5 v1.8 M84 65.5 v1.8 M96 65.5 v1.8 M108 65.5 v1.8 M120 65.5 v1.8 M132 65.5 v1.8"
 stroke="#4C1D95" stroke-width="1.4" stroke-linecap="round" opacity=".7"/>"""

_SHAPES = {
    # high-top: tall padded ankle collar, long laced throat, toe cap, heel counter
    "high": """
<path d="M13 54 C11 40 11 24 14 12 C15 8 19 6 24 7 C31 9 37 11 43 10 L47 5 C49 2 54 2 56 5 L57 9
 C61 21 70 33 88 39 C106 43 124 42 138 44 C146 46 150 50 148 54 Z" fill="url(#u{k})" {l}/>
<path d="M13 54 C12 46 12 38 14 30 C21 31 28 36 31 44 C32 48 32 52 32 54 Z" fill="url(#p{k})" opacity=".9"/>
<path d="M14 11 C22 14 34 16 45 12" {t} opacity=".9"/>
<path d="M14 18 C24 20 34 20 46 16" {st}/>
<path d="M118 54 C118 47 125 42 135 42 C143 43 147 48 148 51 Q148 54 146 54 Z" fill="url(#s{k})" opacity=".35"/>
<path d="M115 54 C115 45 123 40 135 40" {st}/>
<path d="M55 9 C59 20 68 31 84 39 L92 41 C76 33 66 22 61 9 Z" fill="url(#p{k})" opacity=".85"/>
<path d="M56 12 L62 11 M57 17 L64 16 M60 22 L67 22 M64 27 L71 28 M69 32 L76 34 M75 36 L82 38" {t}/>
<path d="M56 12 L64 16 M57 17 L67 22 M60 22 L71 28 M64 27 L76 34 M69 32 L82 38" {t} opacity=".55"/>
<path d="M34 50 C60 47 92 47 116 50" {st}/>

<path d="M47 5 C49 2 54 2 56 5 L57 9 C55 10 50 10 47 9 Z" fill="#DDD6FE" opacity=".55"/>
<g fill="#F5F3FF"><circle cx="56.5" cy="12" r="1.2"/><circle cx="57.6" cy="17" r="1.2"/><circle cx="60.5" cy="22" r="1.2"/>
<circle cx="64.5" cy="27" r="1.2"/><circle cx="69.5" cy="32" r="1.2"/><circle cx="75.5" cy="36" r="1.2"/></g>
<path d="M13 16 Q9 14 10 9 Q12 6 15 8" fill="none" {l}/><path d="M20 26 C30 22 40 20 50 22" stroke="url(#h{k})" stroke-width="3" stroke-linecap="round" fill="none"/>""" + _CUPSOLE,

    # low-top court shoe: low padded collar, tongue, laced eyestay, toe cap, heel counter
    "low": """
<path d="M13 54 C11 45 12 37 17 32 C21 29 27 29 32 31 C38 34 44 34 49 31 L52 25 C54 22 58 22 60 25 L62 29
 C78 34 98 38 118 40 C132 41 144 44 148 49 Q150 53 147 54 Z" fill="url(#u{k})" {l}/>
<path d="M13 54 C12 47 13 40 16 35 C22 36 28 41 31 47 C32 50 32 53 32 54 Z" fill="url(#p{k})" opacity=".9"/>
<path d="M17 33 C25 36 37 37 49 32" {t} opacity=".9"/>
<path d="M60 26 C72 33 86 40 98 46 L106 45 C92 39 76 31 64 25 Z" fill="url(#p{k})" opacity=".85"/>
<path d="M62 29 L66 27 M68 33 L72 31 M74 36 L79 35 M81 40 L86 39 M88 43 L94 42" {t}/>
<path d="M62 29 L72 31 M68 33 L79 35 M74 36 L86 39 M81 40 L94 42" {t} opacity=".55"/>
<path d="M118 54 C118 47 124 42 134 42 C142 43 147 47 148 51 Q149 54 146 54 Z" fill="url(#s{k})" opacity=".35"/>
<path d="M115 54 C115 45 123 40 134 40" {st}/>
<path d="M34 50 C60 46 92 46 117 50" {st}/>

<path d="M52 25 C54 22 58 22 60 25 L62 29 C58 30 54 30 51 28 Z" fill="#DDD6FE" opacity=".55"/>
<g fill="#F5F3FF"><circle cx="62.5" cy="29" r="1.15"/><circle cx="68.5" cy="33" r="1.15"/><circle cx="74.5" cy="36.4" r="1.15"/>
<circle cx="81.5" cy="40" r="1.15"/><circle cx="88.5" cy="43.2" r="1.15"/></g>
<path d="M15 35 Q10 33 11 28 Q13 25 16 27" fill="none" {l}/><path d="M22 40 C34 38 44 38 54 40" stroke="url(#h{k})" stroke-width="3" stroke-linecap="round" fill="none"/>""" + _CUPSOLE,

    # runner: sock-like collar with pull tab, mesh vamp, sweeping overlay, wedge midsole with toe spring
    "runner": """
<path d="M15 47 C11 40 13 33 19 29 L21 20 C22 17 25 16 27 19 L31 25 C39 30 48 31 57 29
 C80 31 104 36 124 40 C138 42 146 46 148 50 Q149 53 145 53 L18 51 Z" fill="url(#u{k})" {l}/>
<path d="M21 20 L27 19 L31 25 L24 27 Z" fill="url(#p{k})"/>
<path d="M57 29 C61 35 64 41 66 47" {t}/>
<path d="M58 30 L63 29 M61 35 L67 34 M64 40 L70 40" {t}/>
<path d="M28 48 C46 36 70 34 92 40 C106 44 118 48 126 50 L120 50 C100 46 80 42 64 43 C50 44 38 47 34 50 Z" fill="url(#p{k})" opacity=".8"/>
<g fill="#EDE9FE" opacity=".45"><circle cx="100" cy="42" r=".9"/><circle cx="106" cy="43.5" r=".9"/><circle cx="112" cy="45" r=".9"/>
<circle cx="118" cy="46.5" r=".9"/><circle cx="103" cy="46" r=".9"/><circle cx="109" cy="47.5" r=".9"/><circle cx="124" cy="48" r=".9"/></g>

<path d="M14 44 C13 38 15 33 19 30 C22 33 24 38 24 46 L16 48 Z" fill="url(#p{k})" opacity=".9"/>
<path d="M17 36 L21 35" stroke="#F5F3FF" stroke-width="1.6" stroke-linecap="round"/><path d="M30 36 C44 32 58 31 70 33" stroke="url(#h{k})" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M9 54 Q9 48 16 48 L60 50 Q110 52 136 53 Q148 53 151 55 Q153 59 147 61 Q140 63 128 63 L20 66 Q9 66 9 60 Z" fill="url(#s{k})" {l}/>
<path d="M14 57 Q30 54 46 58 T78 58 T110 57 T146 57" fill="none" stroke="#7C3AED" stroke-width="1.8" stroke-linecap="round" opacity=".8"/>
<path d="M12 63.5 L130 61.5" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" opacity=".85"/>""",

    # chunky runner: layered overlays, thick two-layer sole with sculpted sidewall
    "chunky": """
<path d="M15 44 C11 36 13 28 20 24 L23 16 C24 13 27 13 29 15 L33 20 C42 25 52 26 61 24
 C82 25 106 30 126 34 C138 36 146 40 148 44 Q149 47 145 47 L18 47 Z" fill="url(#u{k})" {l}/>
<path d="M23 16 L29 15 L33 20 L26 22 Z" fill="url(#p{k})"/>
<path d="M61 24 C64 30 67 36 68 42" {t}/>
<path d="M62 26 L67 25 M64 31 L70 31 M66 36 L72 36" {t}/>
<path d="M16 40 C30 32 48 30 60 34 C74 38 86 42 100 42 C114 42 126 42 138 44 L140 47 L18 47 Z" fill="url(#p{k})" opacity=".75"/>
<path d="M84 30 C96 30 110 34 122 39 L110 40 C100 36 92 34 82 34 Z" fill="url(#s{k})" opacity=".3"/>

<g fill="#EDE9FE" opacity=".45"><circle cx="96" cy="36" r=".9"/><circle cx="102" cy="37" r=".9"/><circle cx="108" cy="38.5" r=".9"/>
<circle cx="99" cy="40" r=".9"/><circle cx="105" cy="41" r=".9"/><circle cx="114" cy="40.5" r=".9"/></g><path d="M30 30 C42 27 54 27 64 29" stroke="url(#h{k})" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M9 50 Q9 46 15 46 L140 46 Q152 46 153 51 L152 55 Q150 58 144 58 L15 58 Q9 58 9 54 Z" fill="url(#s{k})" {l}/>
<path d="M11 58 L150 58 Q152 58 151 61 Q149 66 141 66 L19 66 Q11 66 11 62 Z" fill="url(#p{k})" {l}/>
<path d="M24 50 Q34 55 44 50 Q54 55 64 50 Q74 55 84 50 Q94 55 104 50 Q114 55 124 50 Q134 55 144 50" fill="none" stroke="#9F7AEA" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>
<path d="M24 63.5 h6 M38 63.5 h6 M52 63.5 h6 M66 63.5 h6 M80 63.5 h6 M94 63.5 h6 M108 63.5 h6 M122 63.5 h6"
 stroke="#C4B5FD" stroke-width="1.4" stroke-linecap="round" opacity=".6"/>""",

    # slide: contoured footbed (thicker at the heel), toe bar, one wide padded strap
    "slide": """
<path d="M9 50 Q9 44 16 44 Q36 45 60 47 Q100 49 138 49 Q150 49 152 53 Q153 58 146 59 L20 61 Q9 61 9 55 Z" fill="url(#s{k})" {l}/>
<path d="M12 58 Q60 57.5 148 56.5" stroke="#7C3AED" stroke-width="2.2" stroke-linecap="round" opacity=".85"/>
<path d="M16 52 Q70 52 146 52.5" {st}/>
<path d="M54 47 C56 30 70 20 90 20 C108 20 118 32 120 49 Z" fill="url(#u{k})" {l}/>
<path d="M60 42 C64 30 76 25 90 25 C104 25 112 32 114 42" {st}/>
<path d="M66 31 C76 26 92 25 104 29" stroke="url(#h{k})" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M58 47 C66 44 108 44 117 47" {t} opacity=".7"/>
<path d="M72 23 C70 30 70 38 72 46 M87 21 C86 30 86 38 87 46 M102 23 C104 30 104 38 102 46" {st}/>
<path d="M124 50 q3 -1.6 6 0 M132 50.3 q3 -1.6 6 0 M140 50.6 q3 -1.6 6 0" stroke="#9F7AEA" stroke-width="1.2" fill="none" stroke-linecap="round"/>""",
}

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
    """Inline SVG for one shoe type. uid keeps gradient ids unique on a page."""
    k = f"{kind}{uid}"
    body = (_SHAPES[kind].replace("{l}", _LINE).replace("{t}", _THIN)
            .replace("{st}", _STITCH).replace("{k}", k))
    return (f'<svg viewBox="0 0 162 72" width="{width}" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{TYPE_LABELS[kind]} sneaker icon">{_DEFS.replace("{k}", k)}{body}</svg>')


def model_icon(model_key, width=120, uid=""):
    return icon_svg(shoe_type(model_key), width, uid)
