"""Ágata café header, styles and native Streamlit service cards."""

import base64
from pathlib import Path

import streamlit as st

BRAND = Path(__file__).resolve().parents[1] / "assets" / "brand"
LOGO = BRAND / "agata-bean.svg"  # flat bean: browser-tab icon
# The painted agate bean from the packaging, cut out by scripts/cut_painted_bean.py.
HEADER_LOGO = BRAND / "agata-bean-painted.png"


def styles():
    st.html("""<style>
    [data-testid="stMainBlockContainer"] {max-width:1440px;padding-top:3rem;padding-bottom:3rem;}
    h1 {font-size:clamp(1.9rem,3.2vw,2.75rem);line-height:1.3;letter-spacing:-.01em;padding-top:.25em;overflow:visible;}
    .st-key-agata_header {
        padding-top:1.25rem;margin-bottom:1.25rem;padding-bottom:1.25rem;border-bottom:1px solid rgba(122,127,94,.35);
    }
    .st-key-agata_header .agata-logo {display:block;margin-left:auto;width:80px;height:auto;}
    [class*="st-key-service_"]:not([class*="st-key-service_row_"]) {
        border-top:3px solid #7A7F5E;background:rgba(122,127,94,.07);
        border-radius:.65rem;justify-content:space-between;
    }
    [data-testid="stLinkButton"] a {border-color:#7A7F5E;}
    @media(max-width:640px) {
        [data-testid="stMainBlockContainer"] {padding-top:1.5rem;padding-bottom:2rem;}
        .st-key-agata_header [data-testid="stHorizontalBlock"],
        [class*="st-key-service_row_"] [data-testid="stHorizontalBlock"] {flex-direction:column;}
        .st-key-agata_header [data-testid="stColumn"],
        [class*="st-key-service_row_"] [data-testid="stColumn"] {width:100%;flex:0 0 auto;min-width:0;}
        .st-key-agata_header .agata-logo {width:60px;margin-left:0;}
    }
    </style>""")


def app_header():
    # The painted bean carries its own colours, so it suits both themes.
    encoded = base64.b64encode(HEADER_LOGO.read_bytes()).decode("ascii")
    with st.container(key="agata_header"):
        text, mark = st.columns([4, 1], vertical_alignment="center")
        with text:
            st.title("Ágata café: administración")
            st.write("Elija una aplicación para administrar Ágata café. Carrizal, Costa Rica.")
        with mark:
            st.html('<img class="agata-logo" alt="Grano de ágata de Ágata café" '
                    'src="data:image/png;base64,' + encoded + '">')


def service_card(service, url, *, invalid=False):
    with st.container(border=True, height=250, key=f"service_{service.slug}"):
        with st.container():
            st.subheader(service.title)
            st.write(service.description)
        with st.container():
            if url:
                st.link_button(f"Abrir {service.title}", url, width="stretch")
            else:
                st.button(f"Abrir {service.title}", disabled=True, width="stretch", key=service.slug,
                          help="El enlace configurado no es válido. Contacte al administrador." if invalid else None)
                st.caption("El enlace estará disponible cuando la app se publique.")
