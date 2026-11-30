"""SneakPeek: identify sneakers from a photo and keep a digital closet.

Run with:  streamlit run app.py
"""
import base64
import hashlib
import html
import io
import json
from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image, ImageOps

from catalog import Catalog
from closet import Closet
from icons import TYPE_LABELS, model_icon, shoe_type

ROOT = Path(__file__).parent
# Model files can live in a "models" folder or at the top level of the repo
MODELS_DIR = ROOT / "models" if (ROOT / "models" / "solesearch_effnet_b0.pt").exists() else ROOT
MODEL_PATH = MODELS_DIR / "solesearch_effnet_b0.pt"
GALLERY_DIR = ROOT / "gallery"
DATA_DIR = ROOT / "data"
CONDITIONS = ["New / deadstock", "Like new", "Used - good", "Used - well worn"]
UNKNOWN = "__unknown__"

st.set_page_config(page_title="SneakPeek", page_icon="👟", layout="centered")

# ---------- look and feel: all white, bright red accent ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { --bg: #FFFFFF; --card: #F5F5F7; --card2: #EDEDF0; --line: #E6E6EA;
  --text: #111114; --muted: #6E6E78; --accent: #E11D2E; --accent2: #E11D2E; --accentSoft: #FDECEE; }
.stApp { background: var(--bg); color: var(--text); }
html, body, [class*="css"], .stMarkdown, button, input { font-family: 'Inter', sans-serif !important; }
h1, h2, h3, h4, h5 { font-family: 'Inter', sans-serif !important; font-weight: 700 !important; letter-spacing: -.02em; color: var(--text) !important; }
footer, header [data-testid="stToolbar"] { visibility: hidden; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stMainBlockContainer"], .block-container { padding-top: 1.4rem !important; padding-bottom: 130px !important; max-width: 760px; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] { display: none !important; }
@keyframes ssUp { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }

/* screen title bar */
.ss-bar { display: flex; align-items: center; justify-content: center; position: relative; margin: 2px 0 18px; }
.ss-bar .t { font-weight: 700; font-size: 1.25rem; color: var(--text); }
.ss-logo { font-weight: 800; font-size: 1.5rem; letter-spacing: -.03em; color: var(--text); }
.ss-logo span { color: var(--accent); }

/* welcome screen */
.ss-splash { text-align: center; padding: 70px 20px 24px; animation: ssUp .6s ease; }
.ss-splash svg { width: 190px; height: auto; filter: drop-shadow(0 14px 30px rgba(225,29,46,.22)); }
.ss-splash .name { font-weight: 800; font-size: 3.4rem; letter-spacing: -.04em; color: var(--text); margin-top: 18px; line-height: 1; }
.ss-splash .name span { color: var(--accent); }
.ss-splash .tag { color: #4A4A55; font-size: 1.2rem; margin-top: 14px; }
.ss-splash .fine { color: var(--muted); font-size: .85rem; margin-top: 26px; }
.st-key-getstarted button { background: var(--accent) !important; color: #FFF !important; border: none !important;
  border-radius: 16px !important; font-weight: 700 !important; font-size: 1.05rem !important; padding: .9rem 0 !important; width: 100% !important;
  box-shadow: 0 10px 26px rgba(225,29,46,.3); }
.st-key-getstarted button:hover { background: #C81526 !important; }

/* camera viewfinder = the upload drop zone with corner brackets */
[data-testid="stFileUploaderDropzone"] { min-height: 300px; border: none !important; border-radius: 26px !important;
  display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  background:
    linear-gradient(#E11D2E,#E11D2E) left 22px top 22px / 40px 4px no-repeat, linear-gradient(#E11D2E,#E11D2E) left 22px top 22px / 4px 40px no-repeat,
    linear-gradient(#E11D2E,#E11D2E) right 22px top 22px / 40px 4px no-repeat, linear-gradient(#E11D2E,#E11D2E) right 22px top 22px / 4px 40px no-repeat,
    linear-gradient(#E11D2E,#E11D2E) left 22px bottom 22px / 40px 4px no-repeat, linear-gradient(#E11D2E,#E11D2E) left 22px bottom 22px / 4px 40px no-repeat,
    linear-gradient(#E11D2E,#E11D2E) right 22px bottom 22px / 40px 4px no-repeat, linear-gradient(#E11D2E,#E11D2E) right 22px bottom 22px / 4px 40px no-repeat,
    #F5F5F7 !important; color: var(--text) !important; }
[data-testid="stFileUploaderDropzone"] button { border-radius: 999px !important; background: var(--accent) !important; color: #FFF !important; border: none !important; font-weight: 600 !important; }
.ss-hint { text-align: center; color: #4A4A55; font-size: .95rem; margin: -4px 0 14px; }
[data-testid="stCameraInput"] video, [data-testid="stCameraInput"] img { border-radius: 26px; }

/* results */
.ss-top { display: flex; gap: 16px; align-items: center; background: var(--card); border: 1px solid var(--line);
  border-radius: 22px; padding: 14px; animation: ssUp .45s ease; margin-bottom: 12px; }
.ss-top img { width: 132px; height: 132px; object-fit: cover; border-radius: 16px; flex: none; }
.ss-top .n { font-weight: 700; font-size: 1.35rem; line-height: 1.2; color: var(--text); }
.ss-top .c { color: #4A4A55; font-size: 1.05rem; margin-top: 2px; }
.ss-pill { display: inline-block; margin-top: 10px; padding: 6px 14px; border-radius: 999px; font-weight: 700; font-size: .9rem;
  background: var(--accent); color: #FFF; }
.ss-pill.warn { background: #FFF4D6; color: #8A5A00; border: 1px solid #F5D48A; }
.ss-row-thumb { width: 100%; aspect-ratio: 4 / 3; border-radius: 14px; overflow: hidden; background: #FFFFFF;
  display: flex; align-items: center; justify-content: center; }
.ss-row-thumb img { width: 100%; height: 100%; object-fit: cover; }
.ss-row-thumb svg { width: 86%; height: auto; }
.ss-row-name { font-weight: 600; color: var(--text); font-size: 1rem; line-height: 1.25; }
.ss-row-sub { color: var(--muted); font-size: .9rem; margin-top: 4px; }
[class*="st-key-row_"], [class*="st-key-rowsel_"] { background: var(--card); border: 1px solid var(--line); border-radius: 20px; padding: 10px 12px; }
[class*="st-key-rowsel_"] { border: 1.5px solid var(--accent) !important; background: var(--accentSoft); }
[class*="st-key-row"] [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; align-items: center; gap: 14px !important; }
[class*="st-key-row"] [data-testid="stColumn"], [class*="st-key-row"] [data-testid="column"] { min-width: 0 !important; }
[class*="st-key-row"] button { border-radius: 999px !important; min-height: 0 !important; padding: .35rem .8rem !important; }

/* product card */
.ss-product { background: #FFFFFF; color: var(--text); border: 1px solid var(--line); border-radius: 26px; overflow: hidden;
  box-shadow: 0 12px 34px rgba(17,17,20,.08); animation: ssUp .5s ease; margin-top: 8px; }
.ss-product .img { background: linear-gradient(180deg, #F7F7F9, #ECECF0); padding: 18px; display: flex; justify-content: center; }
.ss-product .img img { width: 100%; max-height: 300px; object-fit: contain; border-radius: 14px; }
.ss-product .img svg { width: 80%; height: auto; }
.ss-product .body { padding: 18px 22px 22px; }
.ss-product .brand { color: var(--accent); font-size: .8rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.ss-product .n { font-weight: 800; font-size: 1.7rem; line-height: 1.15; letter-spacing: -.02em; margin-top: 4px; color: var(--text); }
.ss-product .price { font-weight: 800; font-size: 1.6rem; margin-top: 10px; color: var(--text); }
.ss-product .price.na { font-size: 1rem; font-weight: 600; color: var(--muted); }
.ss-product .meta { color: var(--muted); font-size: .9rem; margin-top: 4px; }
.ss-product .d { color: #3A3A44; margin-top: 12px; line-height: 1.55; }
.ss-type { display: inline-flex; align-items: center; gap: 6px; padding: 3px 10px 3px 6px; border-radius: 999px; margin-top: 10px;
  background: var(--accentSoft); color: #B3111F; font-size: .75rem; font-weight: 700; }
.ss-type svg { width: 30px; height: auto; }

/* buttons */
div.stButton > button, [data-testid="stLinkButton"] a { border-radius: 999px !important; font-weight: 600 !important; }
div.stButton > button[kind="primary"], div.stButton > button[data-testid="stBaseButton-primary"] { background: var(--accent) !important; border-color: var(--accent) !important; color: #FFF !important; }
[class*="st-key-buynow"] a { background: var(--accent) !important; color: #FFF !important; border: none !important;
  border-radius: 16px !important; padding: .85rem 0 !important; font-size: 1.05rem !important; width: 100% !important;
  box-shadow: 0 10px 26px rgba(225,29,46,.3); }
[data-testid="stFormSubmitButton"] button { background: var(--accent) !important; color: #FFF !important; border: none !important;
  border-radius: 14px !important; font-weight: 700 !important; padding: .7rem 1.6rem !important; }
[data-testid="stForm"], [data-testid="stExpander"] details { background: var(--card); border: 1px solid var(--line) !important; border-radius: 20px !important; }

/* grid of product cards (Explore + Saved) */
.ss-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(165px, 1fr)); gap: 12px; }
.ss-gcard { background: #FFFFFF; border: 1px solid var(--line); border-radius: 20px; overflow: hidden; animation: ssUp .5s ease both;
  box-shadow: 0 4px 14px rgba(17,17,20,.05); transition: transform .2s ease, box-shadow .2s ease; }
.ss-gcard:hover { transform: translateY(-3px); box-shadow: 0 12px 26px rgba(17,17,20,.1); }
.ss-gcard .img { aspect-ratio: 4 / 3; background: linear-gradient(180deg, #F7F7F9, #ECECF0); display: flex; align-items: center; justify-content: center; }
.ss-gcard .img img { width: 100%; height: 100%; object-fit: cover; }
.ss-gcard .img svg { width: 82%; height: auto; }
.ss-gcard .tx { padding: 10px 12px 13px; }
.ss-gcard .n { color: var(--text); font-weight: 600; font-size: .95rem; line-height: 1.25; }
.ss-gcard .s { color: var(--muted); font-size: .82rem; margin-top: 2px; }
@media (max-width: 480px) { .ss-grid { grid-template-columns: 1fr 1fr; gap: 10px; } }

/* stats + profile */
.ss-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 10px; margin: 4px 0 14px; }
.ss-stat { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 14px 16px; }
.ss-stat .k { color: var(--muted); font-size: .78rem; font-weight: 600; }
.ss-stat .v { color: var(--text); font-size: 1.35rem; font-weight: 800; margin-top: 4px; letter-spacing: -.02em; }
.ss-profile { display: flex; align-items: center; gap: 16px; margin: 6px 0 18px; }
.ss-avatar { width: 66px; height: 66px; border-radius: 50%; background: var(--accentSoft); color: var(--accent); font-weight: 700; font-size: 1.5rem;
  display: flex; align-items: center; justify-content: center; }
.ss-profile .n { color: var(--text); font-weight: 700; font-size: 1.3rem; }
.ss-profile .h { color: var(--muted); }
.ss-banner { display: flex; gap: 14px; align-items: center; padding: 18px 20px; border-radius: 20px; margin-bottom: 18px;
  background: linear-gradient(135deg, #E11D2E, #FF4D5E); color: #FFF; box-shadow: 0 10px 26px rgba(225,29,46,.25); }
.ss-banner .e { font-size: 1.8rem; }
.ss-banner .t { font-weight: 700; font-size: 1.05rem; }
.ss-banner .d { opacity: .95; font-size: .9rem; margin-top: 2px; }
.ss-empty { text-align: center; padding: 50px 20px; color: var(--muted); background: var(--card); border: 1px dashed #E7B3B8; border-radius: 22px; }
.ss-empty .e { font-size: 2.6rem; } .ss-empty .t { color: var(--text); font-weight: 700; font-size: 1.2rem; margin: 8px 0 4px; }

/* bottom tab bar, full width like a phone app */
.st-key-bottomnav { position: fixed; left: 0; right: 0; bottom: 0; z-index: 1000; padding: 6px 10px calc(8px + env(safe-area-inset-bottom));
  background: rgba(255,255,255,.96); backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); border-top: 1px solid var(--line);
  box-shadow: 0 -6px 20px rgba(17,17,20,.05); }
.st-key-bottomnav [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: 0 !important; max-width: 560px; margin: 0 auto; }
.st-key-bottomnav [data-testid="stColumn"], .st-key-bottomnav [data-testid="column"] { min-width: 0 !important; width: auto !important; flex: 1 1 0 !important; }
.st-key-bottomnav button { width: 100% !important; background: transparent !important; border: none !important; box-shadow: none !important;
  color: #8A8A94 !important; padding: 6px 0 !important; min-height: 0 !important; }
.st-key-bottomnav button > div, .st-key-bottomnav button > span { flex-direction: column !important; gap: 2px !important; }
.st-key-bottomnav button p { font-size: .72rem !important; font-weight: 600 !important; }
.st-key-bottomnav button span[data-testid="stIconMaterial"] { font-size: 1.5rem !important; }
.st-key-bottomnav button[kind="primary"], .st-key-bottomnav button[data-testid="stBaseButton-primary"] { color: var(--accent) !important; background: transparent !important; }
</style>
""", unsafe_allow_html=True)


# ---------- helpers ----------
def esc(text):
    return html.escape(str(text))


def bar(title_html):
    st.markdown(f'<div class="ss-bar">{title_html}</div>', unsafe_allow_html=True)


def stat_tiles(items):
    st.markdown('<div class="ss-stats">' + "".join(
        f'<div class="ss-stat"><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>' for k, v in items)
        + "</div>", unsafe_allow_html=True)


def pil_b64(img, max_side=900):
    im = img.copy()
    im.thumbnail((max_side, max_side))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=85)
    return base64.b64encode(buf.getvalue()).decode()


@st.cache_data(show_spinner=False)
def file_b64(path_str, mtime):  # mtime in the key: a replaced photo shows up right away
    return pil_b64(Image.open(path_str).convert("RGB"), max_side=800)


def img_tag_from_path(path):
    path = Path(path)
    return f'<img src="data:image/jpeg;base64,{file_b64(str(path), path.stat().st_mtime)}" alt="">'


@st.cache_resource(show_spinner="Warming up the AI...")
def load_model():
    from model import SneakerModel  # imported here so the closet works even without torch
    return SneakerModel(MODEL_PATH)


@st.cache_resource(show_spinner="Indexing colorway reference photos...")
def load_matcher(_model):
    from matcher import ColorwayMatcher
    return ColorwayMatcher(GALLERY_DIR, DATA_DIR / "gallery_index.npz", _model.analyze)


@st.cache_resource
def load_closet():
    return Closet(DATA_DIR / "closet.db", DATA_DIR / "photos")


catalog = Catalog(ROOT / "catalog.json")  # re-read every run, so catalog edits show up immediately
closet = load_closet()


def model_name(key):
    return catalog.model(key)["name"]


def fmt_price(p):
    return f"${p:,.0f}" if p is not None else None


def display_image(key):
    """A real photo for each sneaker model: displays/<key>.jpg or <key>.jpg at the top of the repo."""
    for folder in (ROOT / "displays", ROOT):
        for ext in (".jpg", ".jpeg", ".png", ".webp"):
            path = folder / f"{key}{ext}"
            if path.exists():
                return path
    return None


def model_media(key, uid=""):
    """display photo if there is one, otherwise the shoe-type icon"""
    path = display_image(key)
    return img_tag_from_path(path) if path else model_icon(key, uid=uid)


def load_metrics():
    path = MODELS_DIR / "metrics.json"
    return json.loads(path.read_text()) if path.exists() else None


# ---------- welcome screen ----------
LOGO_SVG = """<svg viewBox="0 0 200 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="SneakPeek logo">
<g fill="none" stroke="#E11D2E" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">
<path d="M12 44 V22 Q12 12 22 12 H44"/><path d="M156 12 H178 Q188 12 188 22 V44"/>
<path d="M12 106 V128 Q12 138 22 138 H44"/><path d="M156 138 H178 Q188 138 188 128 V106"/></g>
<g fill="none" stroke="#111114" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
<path d="M46 96 C44 86 45 76 50 70 C54 66 60 66 66 69 C72 72 78 72 84 68 L88 60 C90 56 95 56 97 60 L100 66
 C116 74 134 80 148 84 C158 87 162 92 160 96 Z"/>
<path d="M42 98 Q42 94 47 94 L156 94 Q164 94 163 100 Q162 106 154 106 L50 106 Q42 106 42 101 Z"/>
<path d="M98 66 L105 63 M103 72 L111 69 M109 77 L118 75"/></g></svg>"""


def page_welcome():
    st.markdown(f'<div class="ss-splash">{LOGO_SVG}<div class="name">Sneak<span>Peek</span></div>'
                f'<div class="tag">Snap. Find. Buy.</div></div>', unsafe_allow_html=True)
    st.write("")
    if st.button("Get Started", key="getstarted"):
        st.session_state.started = True
        st.rerun()
    st.markdown('<div class="ss-splash" style="padding:0;animation:none"><div class="fine">'
                'AI sneaker recognition · digital closet</div></div>', unsafe_allow_html=True)


# ---------- Search tab: viewfinder → results → product card ----------
def product_card(model_key, colorway_key, fallback_img=None):
    m = catalog.model(model_key)
    cw = catalog.colorway(model_key, colorway_key) if colorway_key else None
    path = display_image(model_key)
    media = (img_tag_from_path(path) if path
             else f'<img src="data:image/jpeg;base64,{pil_b64(fallback_img)}" alt="">' if fallback_img is not None
             else model_icon(model_key, uid="pc"))
    title = esc(m["name"]) + (f'<br>“{esc(cw["name"])}”' if cw else "")
    price = fmt_price(cw["retail_price_usd"]) if cw else None
    price_html = (f'<div class="price">{price}</div><div class="meta">Retail price</div>' if price
                  else '<div class="price na">Retail price not verified</div>')
    meta = []
    if cw and cw["release_date"]:
        meta.append(f"Released {esc(cw['release_date'])}")
    if cw and cw["sku"]:
        meta.append(f"Style {esc(cw['sku'])}")
    meta_html = f'<div class="meta">{" · ".join(meta)}</div>' if meta else ""
    desc = f'<div class="d">{esc(m["description"])}</div>' if m["description"] else ""
    st.markdown(
        f'<div class="ss-product"><div class="img">{media}</div><div class="body">'
        f'<div class="brand">{esc(m["brand"] or "Sneaker")}</div><div class="n">{title}</div>'
        f'<span class="ss-type">{model_icon(model_key, uid="ty")}{TYPE_LABELS[shoe_type(model_key)]}</span>'
        f'{price_html}{meta_html}{desc}</div></div>', unsafe_allow_html=True)
    if cw and cw["source"]:
        st.caption(f"Verified at: {cw['source']}")

    links = catalog.buy_links(model_key, colorway_key)
    first_site, first_url = next(iter(links.items()))
    with st.container(key="buynow_wrap"):  # the key lets CSS style this as the big purple button
        st.link_button(f"Buy Now  ↗  {first_site}", first_url)
    others = list(links.items())[1:]
    if others:
        st.caption("Also available at")
        for col, (site, url) in zip(st.columns(len(others)), others):
            col.link_button(f"{site} ↗", url)



def page_search():
    bar('<div class="ss-logo">Sneak<span>Peek</span></div>')
    if not MODEL_PATH.exists():
        st.markdown('<div class="ss-empty"><div class="e">🧠</div><div class="t">The AI is still training</div>'
                    'Upload <b>solesearch_effnet_b0.pt</b> to the repo and refresh.</div>', unsafe_allow_html=True)
        return
    model = load_model()
    matcher = load_matcher(model)

    labels = {"upload": ":material/image: Upload", "camera": ":material/photo_camera: Camera"}
    if hasattr(st, "segmented_control"):
        source = st.segmented_control("Photo source", list(labels), format_func=labels.get,
                                      default="upload", label_visibility="collapsed") or "upload"
    else:
        source = st.radio("Photo source", list(labels), format_func=labels.get, horizontal=True,
                          label_visibility="collapsed")
    if source == "upload":
        st.markdown('<div class="ss-hint">Take a photo or upload one to find this sneaker</div>', unsafe_allow_html=True)
        file = st.file_uploader("Sneaker photo", type=["jpg", "jpeg", "png", "webp"], label_visibility="collapsed")
    else:
        file = st.camera_input("Point the camera at one sneaker", label_visibility="collapsed")
    if file is None:
        return

    data = file.getvalue()
    photo_id = hashlib.md5(data).hexdigest()[:12]
    img = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    probs, emb = model.analyze(img)
    top3 = model.top_k(probs, 3)
    best_key, best_p = top3[0]
    confident = best_p >= model.threshold

    sel_key = f"sel_{photo_id}"
    if sel_key not in st.session_state:
        st.session_state[sel_key] = best_key
    choice = st.session_state[sel_key]

    bar('<div class="t">Results</div>')
    best_matches = matcher.match(img, emb, model_key=best_key, k=1)
    cw_line = (f'<div class="c">“{esc(catalog.colorway(best_key, best_matches[0]["colorway"])["name"])}”</div>'
               if best_matches else "")
    pill = (f'<span class="ss-pill">{best_p:.0%} Match</span>' if confident
            else f'<span class="ss-pill warn">Not sure · {best_p:.0%}</span>')
    st.markdown(f'<div class="ss-top"><img src="data:image/jpeg;base64,{pil_b64(img, 500)}" alt="Your photo">'
                f'<div><div class="n">{esc(model_name(best_key))}</div>{cw_line}{pill}</div></div>',
                unsafe_allow_html=True)
    if not confident:
        st.caption("The AI isn't confident. Tap the sneaker below that matches your photo.")

    for i, (key, p) in enumerate(top3):
        m = catalog.model(key)
        cws = catalog.colorway_keys(key)
        prices = [catalog.colorway(key, c)["retail_price_usd"] for c in cws]
        prices = [x for x in prices if x is not None]
        sub = f"From {fmt_price(min(prices))}" if prices else (m["brand"] or "")
        is_sel = key == choice
        with st.container(key=f"{'rowsel' if is_sel else 'row'}_{i}"):
            c1, c2, c3 = st.columns([1.1, 2.2, 0.9])
            c1.markdown(f'<div class="ss-row-thumb">{model_media(key, uid=f"r{i}")}</div>', unsafe_allow_html=True)
            c2.markdown(f'<div class="ss-row-name">{esc(m["name"])}</div>'
                        f'<div class="ss-row-sub">{esc(sub)} · {p:.0%}</div>', unsafe_allow_html=True)
            if c3.button("Viewing" if is_sel else "View", key=f"view_{photo_id}_{i}",
                         type="primary" if is_sel else "secondary", disabled=is_sel):
                st.session_state[sel_key] = key
                st.rerun()
    with st.expander("Not in the list? Pick the sneaker"):
        other = st.selectbox("Sneaker", model.class_names, format_func=model_name,
                             index=model.class_names.index(choice), key=f"other_{photo_id}")
        if other != choice:
            st.session_state[sel_key] = other
            st.rerun()

    # colorway for the selected sneaker
    matches = matcher.match(img, emb, model_key=choice, k=3)
    if matches:
        st.markdown("##### Closest colorways")
        for col, m in zip(st.columns(3), matches):
            col.image(m["photo"])
            col.caption(f"**{catalog.colorway(choice, m['colorway'])['name']}** · {m['score']:.0%}")
    cw_options = []
    for key in [m["colorway"] for m in matches] + matcher.colorways_for(choice) + catalog.colorway_keys(choice):
        if key not in cw_options:
            cw_options.append(key)
    cw_options.append(UNKNOWN)
    cw_choice = st.selectbox("Colorway", cw_options, key=f"cw_{photo_id}_{choice}",
                             format_func=lambda k: "I don't know / not listed" if k == UNKNOWN
                             else catalog.colorway(choice, k)["name"])
    colorway_key = None if cw_choice == UNKNOWN else cw_choice

    product_card(choice, colorway_key, fallback_img=img)

    with st.expander(":material/bookmark: Save to my closet", expanded=False):
        with st.form(f"add_{photo_id}"):
            c1, c2 = st.columns(2)
            size = c1.text_input("Size (US)", placeholder="e.g. 10.5")
            condition = c2.selectbox("Condition", CONDITIONS)
            price = c1.number_input("What you paid ($)", min_value=0.0, step=5.0, value=None)
            bought = c2.date_input("Date acquired", value=None)
            notes = st.text_area("Notes", placeholder="Gift, where you copped them, etc.")
            submitted = st.form_submit_button("Save")
        if submitted:
            photo_path = closet.save_photo(img)
            closet.add_pair(choice, colorway_key, size or None, condition, price,
                            bought.isoformat() if bought else None, notes or None, photo_path)
            if choice != best_key:  # the AI's first guess was wrong: log it to improve training later
                closet.log_correction(photo_path, best_key, choice, best_p)
            st.toast(f"{model_name(choice)} saved", icon="✅")
            st.success("Saved! Find it in the **Saved** tab.")


# ---------- Explore tab ----------
def page_explore():
    bar('<div class="t">Explore</div>')
    if MODEL_PATH.exists():
        classes = load_model().class_names
    else:
        m = load_metrics()
        classes = m["class_names"] if m else catalog.all_models()
    query = st.text_input("Search sneakers", placeholder="Search sneakers, e.g. Jordan, Samba, 9060",
                          label_visibility="collapsed")
    counts = {}
    for key in classes:
        counts[shoe_type(key)] = counts.get(shoe_type(key), 0) + 1
    kinds = ["all"] + [k for k in TYPE_LABELS if counts.get(k)]
    kind = st.selectbox("Shoe type", kinds, key="type_explore",
                        format_func=lambda k: f"All types ({len(classes)})" if k == "all"
                        else f"{TYPE_LABELS[k]}s ({counts[k]})")
    shown = [k for k in classes if (kind == "all" or shoe_type(k) == kind)
             and (not query or query.lower() in model_name(k).lower() or query.lower() in catalog.model(k)["brand"].lower())]
    if not shown:
        st.markdown('<div class="ss-empty"><div class="e">🔍</div><div class="t">No sneakers found</div>'
                    'Try a different search or shoe type.</div>', unsafe_allow_html=True)
        return
    st.caption(f"{len(shown)} sneaker{'s' if len(shown) != 1 else ''} the AI can recognize")
    cards = "".join(
        f'<div class="ss-gcard" style="animation-delay:{min(i, 12) * 40}ms"><div class="img">{model_media(k, uid=f"x{i}")}</div>'
        f'<div class="tx"><div class="n">{esc(model_name(k))}</div>'
        f'<div class="s">{esc(catalog.model(k)["brand"])} · {TYPE_LABELS[shoe_type(k)]}</div></div></div>'
        for i, k in enumerate(shown))
    st.markdown(f'<div class="ss-grid">{cards}</div>', unsafe_allow_html=True)


# ---------- Saved tab ----------
def page_saved():
    bar('<div class="t">Saved</div>')
    pairs = closet.pairs()
    if not pairs:
        st.markdown('<div class="ss-empty"><div class="e">🔖</div><div class="t">Nothing saved yet</div>'
                    'Scan a sneaker in the <b>Search</b> tab and tap <b>Save to my closet</b>.</div>',
                    unsafe_allow_html=True)
        return
    for p in pairs:
        m = catalog.model(p["model_key"])
        cw = catalog.colorway(p["model_key"], p["colorway_key"]) if p["colorway_key"] else None
        p["name"], p["brand"] = m["name"], m["brand"] or "Other"
        p["colorway"] = cw["name"] if cw else None
        p["retail"] = cw["retail_price_usd"] if cw else None
    paid = sum(p["purchase_price"] or 0 for p in pairs)
    stat_tiles([("Pairs", len(pairs)), ("Total paid", f"${paid:,.0f}"),
                ("Brands", len({p["brand"] for p in pairs}))])

    cols = st.columns(2)
    for i, p in enumerate(pairs):
        with cols[i % 2]:
            photo = (img_tag_from_path(p["photo_path"]) if p["photo_path"] and Path(p["photo_path"]).exists()
                     else model_media(p["model_key"], uid=f"s{i}"))
            sub = f'“{esc(p["colorway"])}”' if p["colorway"] else esc(p["brand"])
            st.markdown(f'<div class="ss-gcard"><div class="img">{photo}</div><div class="tx">'
                        f'<div class="n">{esc(p["name"])}</div><div class="s">{sub}</div></div></div>',
                        unsafe_allow_html=True)
            details = [f"Size {p['size']}" if p["size"] else None, p["condition"],
                       f"Paid ${p['purchase_price']:,.0f}" if p["purchase_price"] is not None else None,
                       f"Worn {p['wear_count']}x"]
            st.caption(" · ".join(d for d in details if d))
            b1, b2 = st.columns(2)
            if b1.button("+1 wear", key=f"wear_{p['id']}"):
                closet.add_wear(p["id"])
                st.rerun()
            confirm_key = f"confirm_{p['id']}"
            if not st.session_state.get(confirm_key):
                if b2.button("Remove", key=f"del_{p['id']}"):
                    st.session_state[confirm_key] = True
                    st.rerun()
            elif b2.button("Confirm", key=f"del2_{p['id']}", type="primary"):
                closet.delete_pair(p["id"])
                st.session_state.pop(confirm_key, None)
                st.rerun()
            st.write("")


# ---------- Profile tab ----------
def page_profile():
    pairs = closet.pairs()
    st.markdown(f'<div class="ss-profile"><div class="ss-avatar">👟</div><div><div class="n">My SneakPeek</div>'
                f'<div class="h">{len(pairs)} pair{"s" if len(pairs) != 1 else ""} in your closet</div></div></div>',
                unsafe_allow_html=True)
    m = load_metrics()
    if m:
        st.markdown(f'<div class="ss-banner"><div class="e">🧠</div><div><div class="t">SneakPeek AI · '
                    f'{len(m["class_names"])} sneakers</div><div class="d">{m["test_top1_accuracy"]:.1%} accurate on '
                    f'{m["num_images"]["test"]:,} test photos · {m["test_top3_accuracy"]:.1%} in the top 3</div></div></div>',
                    unsafe_allow_html=True)

    with st.expander(":material/bookmark: My saved sneakers"):
        if st.button("Open Saved", key="open_saved"):
            st.session_state.page = "saved"
            st.rerun()
    with st.expander(":material/insights: How the AI works"):
        st.markdown("""
1. **Recognize:** EfficientNet-B0, pretrained on ImageNet and fine-tuned on three public sneaker datasets, predicts the model with its top 3 guesses.
2. **Stay honest:** below the confidence threshold, the app says it isn't sure instead of guessing.
3. **Match the colorway:** deep features plus a color histogram are compared against reference photos.
4. **Learn:** when you correct the AI, the photo and the right answer are logged as new training data.
""")
        if m:
            n = m["num_images"]
            stat_tiles([("Top-1 accuracy", f"{m['test_top1_accuracy']:.1%}"), ("Top-3 accuracy", f"{m['test_top3_accuracy']:.1%}"),
                        ("Training photos", f"{n['train']:,}"), ("Sneakers", len(m["class_names"]))])
        for fname, caption in [("confusion_matrix.png", "Confusion matrix: which sneakers get mixed up"),
                               ("training_curves.png", "Training curves")]:
            if (MODELS_DIR / fname).exists():
                st.image(str(MODELS_DIR / fname), caption=caption)
    corrections = closet.corrections()
    with st.expander(f":material/history: Corrections log ({len(corrections)})"):
        st.write("Each time you pick a different sneaker than the AI's first guess, the photo and the correct "
                 "answer are saved here as future training data.")
        if corrections:
            st.dataframe(pd.DataFrame(corrections)[["created_at", "predicted_model", "confirmed_model", "confidence"]])
    if MODEL_PATH.exists():
        with st.expander(":material/settings: Settings"):
            if st.button("Rebuild colorway index"):
                load_matcher.clear()
                st.success("Reference photos will be re-indexed on the next scan.")
            st.caption("Use after adding photos to the gallery folder.")
    with st.expander(":material/help: About this project"):
        st.write("SneakPeek is a student project. Recognition is a best guess, so always check the details "
                 "before buying. Retail prices and release dates only show when they've been verified. Buy links "
                 "open each store's own search.")


# ---------- navigation ----------
PAGES = [
    ("search", "Search", ":material/photo_camera:"),
    ("explore", "Explore", ":material/search:"),
    ("saved", "Saved", ":material/bookmark:"),
    ("profile", "Profile", ":material/person:"),
]
st.session_state.setdefault("page", "search")
st.session_state.setdefault("started", False)


def go_to(page_key):
    st.session_state.page = page_key


if not st.session_state.started:
    page_welcome()
else:
    try:
        nav = st.container(key="bottomnav")  # the key gives it a CSS class, so it can be pinned to the bottom
    except TypeError:
        nav = st.container()
    with nav:
        for col, (page_key, label, icon) in zip(st.columns(len(PAGES)), PAGES):
            col.button(label, icon=icon, key=f"nav_{page_key}", on_click=go_to, args=(page_key,),
                       type="primary" if st.session_state.page == page_key else "secondary")
    {"search": page_search, "explore": page_explore, "saved": page_saved, "profile": page_profile}[st.session_state.page]()
