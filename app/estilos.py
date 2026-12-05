import streamlit as st


def aplicar_estilos():
    st.markdown("""
    <style>
    :root { --rai-navy:#102A43; --rai-teal:#167D8D; --rai-muted:#60758A; }
    .stApp { background:#F4F7FB; color:#172B4D; }
    h1,h2,h3 { color:var(--rai-navy)!important; letter-spacing:-.035em; }
    h1 { font-size:2.6rem!important; }
    .block-container { max-width:1240px; padding-top:2.5rem; padding-bottom:3rem; }
    [data-testid="stSidebar"] { background:var(--rai-navy); }
    [data-testid="stSidebar"] * { color:white!important; }
    [data-testid="stSidebar"] [role="radiogroup"] { gap:.35rem; }
    [data-testid="stSidebar"] label { border-radius:10px; padding:.45rem .6rem; }
    [data-testid="stSidebar"] label:hover { background:#FFFFFF12; }
    [data-testid="stSidebar"] hr { border-color:#FFFFFF20; }
    [data-testid="stForm"] { background:white; border:1px solid #DFE7EF; border-radius:18px; padding:1.4rem; }
    [data-testid="stVerticalBlockBorderWrapper"] { border-radius:18px!important; background:white; border-color:#DFE7EF!important; }
    .stButton>button, .stDownloadButton>button, [data-testid="stFormSubmitButton"]>button {
      background:var(--rai-teal); color:white; border-radius:10px; border:1px solid var(--rai-teal); min-height:2.8rem;
    }
    .stButton>button:hover, .stDownloadButton>button:hover, [data-testid="stFormSubmitButton"]>button:hover {
      background:#106575; color:white; border-color:#106575;
    }
    button:focus-visible, input:focus-visible { outline:3px solid #56C7CD!important; outline-offset:3px; }
    .rai-eyebrow { text-transform:uppercase; letter-spacing:.16em; font-size:.75rem; font-weight:700; color:#87DFDF; margin-bottom:1.5rem; }
    .rai-login-hero, .encabezado { background:linear-gradient(135deg,#102A43 5%,#145B70 72%,#167D8D); color:white; border-radius:24px; padding:2.5rem; }
    .rai-login-hero h2, .encabezado h2 { color:white!important; font-size:2.6rem!important; line-height:1.12; margin:1rem 0; }
    .rai-login-hero p { color:#D8EAF0; font-size:1.03rem; line-height:1.65; }
    .rai-mark { display:inline-flex; align-items:center; justify-content:center; background:#FFFFFF14; border:1px solid #FFFFFF35; border-radius:16px; width:72px; height:58px; font-size:1.45rem; font-weight:800; letter-spacing:.04em; }
    .rai-countries { display:flex; gap:.5rem; flex-wrap:wrap; margin:2rem 0 0; }
    .rai-countries span { border:1px solid #FFFFFF35; border-radius:999px; padding:.35rem .8rem; color:#EAF6F7; font-size:.85rem; }
    .rai-login-note { color:var(--rai-muted); font-size:.82rem; line-height:1.6; margin-top:1rem; }
    .st-key-rai_login { max-width:1080px; margin:1.8rem auto 0; }
    .st-key-rai_login h1 { font-size:2rem!important; margin-bottom:.25rem; }
    .rai-badge { display:inline-block; background:#E7F5F5; color:#126373; padding:.3rem .7rem; border-radius:999px; font-size:.8rem; font-weight:600; margin:.2rem 0 .7rem; }
    .rai-account { padding:.6rem 0 1rem; }
    .rai-account strong { display:block; font-size:1.05rem; }
    .rai-account small { opacity:.7; }
    .encabezado { margin-bottom:1.5rem; }
    .tarjeta { background:white; padding:1.5rem; border-radius:18px; border:1px solid #DFE7EF; color:var(--rai-navy); box-shadow:0 6px 24px #102A4305; }
    .tarjeta p { color:var(--rai-muted); }
    @media(max-width:900px) {
      .st-key-rai_login [data-testid="stHorizontalBlock"] { flex-direction:column; gap:1.5rem; }
      .st-key-rai_login [data-testid="stColumn"] { width:100%!important; flex:1 1 auto!important; min-width:0!important; }
      .rai-login-hero h2 { font-size:clamp(1.7rem,6vw,2.6rem)!important; overflow-wrap:normal; word-break:normal; }
    }
    @media(max-width:640px) {
      .block-container { padding:1.5rem 1rem 2rem; }
      h1 { font-size:2rem!important; }
      .rai-login-hero, .encabezado { padding:1.7rem; }
      .rai-login-hero h2, .encabezado h2 { font-size:2rem!important; }
      .st-key-rai_login { margin:0 auto; }
    }
    </style>
    """, unsafe_allow_html=True)
