import time
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import json
import streamlit as st
from streamlit import config as _cfg

for _k, _v in {"theme.primaryColor": "#1C9AA3", "theme.base": "light", "theme.textColor": "#0F2B46"}.items():
    try:
        _cfg.set_option(_k, _v)
    except Exception:
        pass

st.set_page_config(page_title="MilletMunch Shelf Desk", page_icon="🥣", layout="wide", initial_sidebar_state="expanded")
if "themed" not in st.session_state:  # theme colours reach the browser from the second run
    st.session_state.themed = True
    st.rerun()

NAVY, TEAL, SBLUE, LTEAL, DEEP = "#0F2B46", "#1C9AA3", "#5E8FC4", "#8FCFD5", "#137079"
GREEN, AMBER, RED, GREY = "#2A9D6B", "#E0A232", "#D64545", "#94A3B0"

# ---------------------------------------------------------------- style
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap');
html, body, [class*="css"], .stApp {font-family:'Inter',sans-serif; color:#0F2B46;}
.stApp {background:#F4F7FA;}
.block-container {padding-top:1.2rem; padding-bottom:1rem; max-width:1400px;}
header[data-testid="stHeader"] {background:transparent;}
h1,h2,h3,h4 {font-family:'Montserrat',sans-serif !important; color:#0F2B46 !important;}
.topbar {background:linear-gradient(110deg,#0F2B46 0%,#14476B 55%,#1C9AA3 100%); border-radius:18px; padding:18px 26px;
  display:flex; align-items:center; justify-content:space-between; box-shadow:0 10px 30px rgba(15,43,70,.25); margin-bottom:14px;}
.brand {display:flex; align-items:center; gap:14px;}
.logo {width:46px; height:46px; border-radius:12px; background:#fff; display:flex; align-items:center; justify-content:center; font-size:26px;}
.bt {font-family:'Montserrat'; font-weight:800; font-size:24px; color:#fff; letter-spacing:.3px; line-height:1.1;}
.bs {font-size:13px; color:#BFE6EA; font-weight:500; margin-top:2px;}
.pills {display:flex; gap:8px;}
.pill {background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.25); color:#fff; padding:6px 12px; border-radius:30px; font-size:12.5px; font-weight:600;}
.card {background:#fff; border-radius:16px; padding:16px 18px; box-shadow:0 4px 18px rgba(15,43,70,.08); border:1px solid #E4EBF1; height:100%;}
.kpi .lab {font-size:12.5px; font-weight:600; color:#5C6F7E; text-transform:uppercase; letter-spacing:.6px;}
.kpi .val {font-family:'Montserrat'; font-weight:800; font-size:32px; color:#0F2B46; line-height:1.15; margin-top:4px;}
.kpi .sub {font-size:13px; color:#5C6F7E; margin-top:2px;}
.kpi.accent {background:linear-gradient(135deg,#1C9AA3,#137079); border:none;}
.kpi.accent .lab,.kpi.accent .sub {color:#D7F2F4;} .kpi.accent .val {color:#fff;}
.sec {font-family:'Montserrat'; font-weight:700; font-size:16px; color:#0F2B46; margin:2px 0 8px 0;}
.tag {display:inline-block; padding:3px 10px; border-radius:20px; font-size:12px; font-weight:700;}
.phone {background:#0F2B46; border-radius:30px; padding:12px; box-shadow:0 12px 30px rgba(15,43,70,.3);}
.screen {background:#fff; border-radius:22px; padding:12px 12px 6px 12px; min-height:430px;}
.notch {width:80px; height:6px; background:#2b4a66; border-radius:6px; margin:0 auto 10px auto;}
.ph {font-family:'Montserrat'; font-weight:700; font-size:14px; color:#0F2B46; display:flex; justify-content:space-between; margin-bottom:8px;}
.tx {display:flex; align-items:center; gap:10px; padding:8px 6px; border-bottom:1px solid #EEF2F5;}
.tx .ic {width:32px; height:32px; border-radius:50%; background:#E9F5F6; display:flex; align-items:center; justify-content:center; font-size:15px;}
.tx .t1 {font-weight:700; font-size:13px; color:#0F2B46;} .tx .t2 {font-size:11.5px; color:#7A8B98;}
.tx .amt {margin-left:auto; font-weight:800; color:#2A9D6B; font-size:14px;}
.stamp {font-family:'Montserrat'; font-weight:800; font-size:64px; letter-spacing:6px; padding:6px 30px; border:7px solid; border-radius:14px;
  display:inline-block; transform:rotate(-7deg); opacity:.92;}
.row3 {display:flex; gap:10px;}
.opt {flex:1; border-radius:14px; padding:12px; border:2px solid #E4EBF1; background:#fff; opacity:.45;}
.opt.on {opacity:1; box-shadow:0 6px 18px rgba(15,43,70,.12);}
.opt .h {font-family:'Montserrat'; font-weight:800; font-size:18px;}
.opt .d {font-size:13px; color:#33475A; margin-top:4px;}
.rep {display:flex; align-items:center; justify-content:space-between; padding:10px 2px; border-bottom:1px solid #EEF2F5;}
.rep .n {font-size:14px; font-weight:600; color:#33475A;}
.rep .v {font-family:'Montserrat'; font-weight:800; font-size:20px; color:#0F2B46;}
.chk {font-size:12px; font-weight:700; padding:2px 9px; border-radius:12px; margin-left:8px;}
[data-testid="stPlotlyChart"] {background:#fff; border-radius:16px; box-shadow:0 4px 18px rgba(15,43,70,.08); border:1px solid #E4EBF1; padding:6px 8px; overflow:hidden;}
section[data-testid="stSidebar"] {background:#fff; border-right:1px solid #E4EBF1;}
section[data-testid="stSidebar"] h3 {font-size:17px;}
div[role="tablist"] {gap:8px; background:#fff; padding:6px; border-radius:14px; box-shadow:0 2px 10px rgba(15,43,70,.06); border:none !important;}
div[data-testid="stTab"] {border-radius:10px; padding:8px 20px !important; margin:0 !important;}
div[data-testid="stTab"] p {font-family:'Montserrat' !important; font-weight:700 !important; font-size:15px !important; color:#33475A;}
div[data-testid="stTab"][aria-selected="true"] {background:#0F2B46;}
div[data-testid="stTab"][aria-selected="true"] p {color:#fff !important;}
.react-aria-SelectionIndicator {display:none !important;}
[data-testid="stToolbar"], [data-testid="stDeployButton"], .stAppDeployButton {display:none !important;}
div[data-baseweb="tab-list"] {gap:8px; background:#fff; padding:6px; border-radius:14px; box-shadow:0 2px 10px rgba(15,43,70,.06);}
button[data-baseweb="tab"] {border-radius:10px !important; padding:8px 18px !important; font-family:'Montserrat'; font-weight:700;}
button[data-baseweb="tab"][aria-selected="true"] {background:#0F2B46 !important; color:#fff !important;}
button[data-baseweb="tab"][aria-selected="true"] p {color:#fff !important;}
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] {display:none;}
.stButton>button {background:#1C9AA3; color:#fff; border:none; border-radius:12px; font-weight:700; padding:10px 18px; font-family:'Montserrat';}
.stButton>button:hover {background:#137079; color:#fff;}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------- model
WEEKS = list(range(1, 14))
LIFE = {"C": 95, "B": 120, "A": 150}
STOCK0 = {"C": 70000, "B": 90000, "A": 80000}
LADDER = [(0, 7.0), (16, 5.0), (46, 3.0), (76, 1.5)]


def rathore_price(day):
    p = 7.0
    for d, v in LADDER:
        if day >= d:
            p = v
    return p


@st.cache_data
def run_plan(cpw=25.0, pay=0.88, deliv=1.5, office_max=250, apply_call=False):
    MRP, GST, INST, MESS = 60, 0.05, 45, 36
    TCPW, NCPW, MCPW, EXIST, FREIGHT = 15, 80, 150, 2380, 3.0
    BUF_SHELF, BUF_ACC, COLLECT_BY = 37, 47, 60
    s2 = min(150, office_max)
    off = {w: (0 if w == 1 else min(60, office_max) if w <= 5 else s2 if w <= 7 else office_max) for w in WEEKS}
    trv = {1: 0, 2: 0, 3: 20, 4: 20, 5: 20, 6: 60, 7: 60, **{w: 80 for w in range(8, 14)}}
    new = {1: 0, 2: 0, 3: 10, 4: 10, 5: 10, 6: 30, 7: 30, **{w: 50 for w in range(8, 14)}}
    mes = {1: 0, 2: 0, 3: 0, 4: 10, 5: 10, **{w: 20 for w in range(6, 14)}}
    paid_cups = cpw * pay
    call = "GO" if (paid_cups >= 17 and pay >= 0.85) else ("STOP" if (paid_cups < 15 or pay < 0.80) else "HOLD")
    contract = {w: 0.0 for w in WEEKS}
    if apply_call and call == "HOLD":
        o5, t5 = off[5], trv[5]
        for w in range(6, 14):
            off[w] = o5 if w <= 7 else s2 if w <= 9 else office_max
            trv[w] = t5 if w <= 7 else 60 if w <= 9 else 80
    elif apply_call and call == "STOP":
        for w in range(6, 14):
            contract[w] = off[w] * cpw + trv[w] * TCPW
            off[w], trv[w] = off[5], trv[5]
            contract[w] -= off[w] * cpw + trv[w] * TCPW
    st_ = dict(STOCK0)
    prev = dict(off=0, trv=0, new=0, mes=0)
    sn, an, mn = MRP / (1 + GST), INST / (1 + GST), MESS / (1 + GST)
    rows = []
    for w in WEEKS:
        d0, d1 = 7 * (w - 1), 7 * (w - 1) + 6
        S = off[w] * cpw * (4 if w == 2 else 7) / 7
        T = trv[w] * TCPW
        E = (0 if w == 1 else EXIST) + contract[w]
        N = new[w] * NCPW
        M = mes[w] * MCPW
        samp = 4 * (max(0, off[w] - prev["off"]) + max(0, trv[w] - prev["trv"])) + 2 * (max(0, new[w] - prev["new"]) + max(0, mes[w] - prev["mes"]))
        newsites = (max(0, off[w] - prev["off"]) + max(0, trv[w] - prev["trv"]), max(0, new[w] - prev["new"]) + max(0, mes[w] - prev["mes"]))
        prev = dict(off=off[w], trv=trv[w], new=new[w], mes=mes[w])
        acc, shf = E + N + M, S + T + samp
        frac = lambda b, buf: max(0, min(d1, LIFE[b] - buf) - d0 + 1) / 7
        take = {}
        for grp, dem, buf in (("acc", acc, BUF_ACC), ("shf", shf, BUF_SHELF)):
            used = 0
            for b in "CBA":
                t = max(0, min(st_[b], dem * frac(b, buf) - used))
                st_[b] -= t; used += t; take[grp + b] = t
        inv = (E + N) * an + M * mn
        coll = max(0, min(d1, COLLECT_BY) - d0 + 1) / 7
        moved = sum(take.values())
        rows.append(dict(w=w, d0=d0, d1=d1, off=off[w], trv=trv[w], accs=14 + new[w] + mes[w], S=S, T=T, acc=acc,
                         shelf_cash=(S + T) * pay * sn, inv=inv, acc_cash=inv * coll, moved=moved,
                         freight=moved * FREIGHT, deliv=moved * deliv, new_shelves=newsites[0], new_accs=newsites[1],
                         C=st_["C"], B=st_["B"], A=st_["A"]))
    df = pd.DataFrame(rows)
    nsh = int(df.off.max() + df.trv.max())
    nacc = int(new[13] + mes[13])
    budget = {"Beat delivery": df.deliv.sum(), "QR displays": nsh * 450, "Shelf cards": (nsh * 30 + nacc * 20) * 3,
              "Promoters": 85000, "Hill travel": 35000, "Transfers": 22500}
    spent = sum(budget.values())
    net = df.shelf_cash.sum() + df.acc_cash.sum() - df.freight.sum() - spent
    # cash path: account cash lands 4 weeks after invoice, kit when sites open
    fixed = (85000 + 35000 + 22500) / 8
    cum, path = 0.0, [0.0]
    for i, r in df.iterrows():
        kit = r.new_shelves * 540 + r.new_accs * 60
        lag = df.acc_cash.iloc[i - 4] if i >= 4 else 0
        cum += r.shelf_cash + lag - r.freight - r.deliv - kit - (fixed if r.w <= 8 else 0)
        path.append(cum)
    path = [p * net / path[-1] for p in path] if path[-1] else path
    cross = next((d for d, p in zip([0] + list(df.d1), path) if p >= 33.6e5), None)
    w4, w5 = df.iloc[3], df.iloc[4]
    c30 = w4.C - (w4.C - w5.C) * 3 / 7
    cash30 = df.iloc[:4][["shelf_cash", "inv"]].sum().sum() + (w5.shelf_cash + w5.inv) * 3 / 7
    return dict(df=df, net=net, spent=spent, budget=budget, path=path, cross=cross, moved=df.moved.sum(),
                call=call, paid_cups=paid_cups, c30=c30, cash30=cash30, recv=df.inv.sum() - df.acc_cash.sum())


# ---------------------------------------------------------------- shelves for the map
STATES = json.loads('{"Chandigarh":[[[76.84,30.71],[76.73,30.7],[76.69,30.76],[76.8,30.79],[76.84,30.71]]],"Delhi":[[[77.2,28.86],[77.28,28.71],[77.32,28.72],[77.34,28.62],[77.29,28.58],[77.34,28.51],[77.24,28.48],[77.24,28.43],[77.17,28.41],[77.07,28.52],[77.01,28.54],[77.01,28.51],[76.88,28.51],[76.84,28.56],[76.88,28.64],[76.93,28.64],[76.94,28.82],[77.08,28.88],[77.14,28.84],[77.2,28.86]]],"Haryana":[[[76.85,30.87],[76.9,30.9],[76.95,30.81],[77.0,30.81],[77.01,30.74],[77.08,30.74],[77.15,30.69],[77.16,30.6],[77.11,30.57],[77.2,30.48],[77.35,30.46],[77.4,30.42],[77.45,30.47],[77.43,30.4],[77.51,30.45],[77.59,30.37],[77.42,30.16],[77.41,30.11],[77.27,30.05],[77.12,29.77],[77.14,29.71],[77.08,29.53],[77.14,29.44],[77.12,29.35],[77.15,29.34],[77.12,29.11],[77.21,29.01],[77.19,28.96],[77.22,28.9],[77.14,28.84],[77.08,28.88],[76.94,28.82],[76.93,28.64],[76.88,28.64],[76.83,28.58],[76.88,28.51],[77.01,28.51],[77.01,28.54],[77.07,28.52],[77.17,28.41],[77.24,28.43],[77.24,28.48],[77.33,28.51],[77.47,28.41],[77.49,28.29],[77.46,28.28],[77.54,28.25],[77.52,28.2],[77.49,28.21],[77.54,28.18],[77.47,28.09],[77.54,27.95],[77.23,27.79],[77.19,27.82],[77.13,27.78],[77.04,27.82],[77.02,27.78],[77.08,27.74],[76.99,27.74],[76.97,27.66],[76.91,27.66],[76.88,27.7],[76.91,27.7],[76.88,27.72],[76.96,28.14],[76.86,28.22],[76.65,28.1],[76.66,28.02],[76.54,27.97],[76.54,28.04],[76.45,28.05],[76.5,28.06],[76.45,28.09],[76.5,28.11],[76.47,28.15],[76.38,28.14],[76.29,28.18],[76.36,28.13],[76.3,28.1],[76.35,28.07],[76.34,28.03],[76.26,28.07],[76.18,28.06],[76.21,28.03],[76.15,28.0],[76.22,27.84],[76.17,27.81],[76.09,27.87],[75.96,27.86],[75.98,27.91],[75.92,27.93],[75.96,27.94],[75.97,28.03],[76.04,28.07],[75.98,28.05],[75.94,28.09],[76.03,28.17],[76.09,28.16],[75.92,28.37],[75.77,28.41],[75.78,28.46],[75.63,28.55],[75.62,28.6],[75.56,28.61],[75.47,28.93],[75.51,29.01],[75.43,29.02],[75.36,29.14],[75.4,29.19],[75.4,29.26],[75.31,29.24],[75.32,29.29],[75.22,29.23],[75.18,29.27],[75.08,29.23],[75.04,29.29],[74.95,29.28],[74.93,29.36],[74.84,29.4],[74.76,29.36],[74.65,29.37],[74.64,29.33],[74.6,29.33],[74.53,29.45],[74.58,29.46],[74.61,29.53],[74.57,29.56],[74.61,29.75],[74.47,29.74],[74.47,29.79],[74.55,29.87],[74.51,29.91],[74.52,29.95],[74.65,29.9],[74.69,29.97],[74.8,29.99],[74.92,29.95],[74.99,29.86],[75.08,29.92],[75.09,29.81],[75.15,29.78],[75.18,29.84],[75.23,29.75],[75.16,29.66],[75.22,29.61],[75.22,29.55],[75.3,29.57],[75.32,29.67],[75.35,29.66],[75.34,29.69],[75.44,29.81],[75.57,29.74],[75.7,29.76],[75.71,29.81],[75.77,29.83],[75.88,29.75],[76.04,29.75],[76.08,29.81],[76.24,29.87],[76.17,29.93],[76.2,29.94],[76.19,30.02],[76.25,30.1],[76.19,30.13],[76.2,30.16],[76.32,30.11],[76.33,30.15],[76.39,30.13],[76.41,30.2],[76.45,30.1],[76.6,30.08],[76.64,30.21],[76.58,30.26],[76.53,30.23],[76.55,30.26],[76.72,30.33],[76.74,30.36],[76.7,30.39],[76.76,30.44],[76.83,30.43],[76.88,30.36],[76.93,30.39],[76.89,30.44],[76.91,30.6],[76.86,30.68],[76.82,30.66],[76.85,30.79],[76.76,30.89],[76.81,30.93],[76.85,30.87]]],"Himachal Pradesh":[[[76.81,33.24],[76.8,33.16],[76.88,33.11],[76.92,33.03],[77.14,32.98],[77.15,32.91],[77.17,32.93],[77.33,32.82],[77.39,32.89],[77.46,32.86],[77.67,32.99],[77.71,32.97],[77.79,32.91],[77.76,32.86],[77.92,32.77],[77.9,32.69],[77.98,32.59],[78.37,32.76],[78.39,32.62],[78.3,32.58],[78.28,32.51],[78.31,32.48],[78.38,32.53],[78.44,32.51],[78.44,32.46],[78.52,32.42],[78.44,32.25],[78.59,32.22],[78.6,32.12],[78.77,32.0],[78.69,31.79],[78.73,31.69],[78.78,31.69],[78.83,31.62],[78.71,31.52],[78.8,31.45],[78.78,31.4],[78.83,31.37],[78.83,31.33],[79.0,31.12],[78.87,31.11],[78.8,31.21],[78.65,31.19],[78.6,31.24],[78.47,31.2],[78.36,31.29],[78.01,31.15],[77.89,31.15],[77.8,31.06],[77.82,30.95],[77.73,30.96],[77.75,30.92],[77.8,30.92],[77.79,30.86],[77.74,30.88],[77.69,30.77],[77.78,30.66],[77.78,30.62],[77.73,30.6],[77.81,30.53],[77.57,30.43],[77.57,30.38],[77.51,30.45],[77.42,30.41],[77.45,30.47],[77.4,30.42],[77.35,30.46],[77.2,30.48],[77.12,30.55],[77.15,30.69],[77.08,30.74],[77.01,30.74],[77.0,30.81],[76.95,30.81],[76.9,30.9],[76.85,30.87],[76.81,30.93],[76.77,30.91],[76.61,31.0],[76.63,31.11],[76.59,31.13],[76.59,31.18],[76.63,31.22],[76.58,31.22],[76.6,31.25],[76.57,31.28],[76.53,31.26],[76.47,31.31],[76.43,31.28],[76.36,31.44],[76.3,31.32],[76.17,31.31],[76.14,31.36],[76.15,31.41],[75.92,31.82],[75.97,31.81],[75.89,31.95],[75.58,32.08],[75.66,32.16],[75.62,32.19],[75.62,32.23],[75.74,32.27],[75.93,32.42],[75.85,32.51],[75.92,32.64],[75.91,32.76],[75.79,32.89],[75.83,32.93],[75.93,32.88],[75.99,32.9],[76.09,33.0],[76.24,33.03],[76.39,33.19],[76.58,33.21],[76.63,33.16],[76.73,33.18],[76.76,33.25],[76.81,33.24]]],"Jammu and Kashmir":[[[78.74,33.6],[78.82,33.48],[79.07,33.3],[79.07,33.23],[79.4,33.19],[79.35,33.0],[79.4,32.92],[79.4,32.56],[79.31,32.49],[79.26,32.52],[79.15,32.48],[79.1,32.37],[78.97,32.34],[78.82,32.44],[78.78,32.48],[78.75,32.7],[78.63,32.61],[78.45,32.58],[78.42,32.52],[78.38,32.53],[78.31,32.48],[78.28,32.51],[78.3,32.58],[78.39,32.62],[78.37,32.76],[77.98,32.59],[77.9,32.69],[77.92,32.77],[77.77,32.86],[77.79,32.91],[77.67,32.99],[77.46,32.86],[77.39,32.89],[77.33,32.82],[77.17,32.93],[77.15,32.91],[77.14,32.98],[76.92,33.03],[76.88,33.11],[76.8,33.16],[76.83,33.25],[76.78,33.26],[76.73,33.18],[76.63,33.16],[76.55,33.21],[76.39,33.19],[76.24,33.03],[76.09,33.0],[75.95,32.89],[75.81,32.93],[75.79,32.88],[75.91,32.76],[75.92,32.64],[75.8,32.49],[75.75,32.48],[75.68,32.4],[75.55,32.36],[75.5,32.28],[75.47,32.34],[75.32,32.34],[75.19,32.42],[75.13,32.42],[75.07,32.48],[74.98,32.45],[74.84,32.5],[74.7,32.48],[74.64,32.61],[74.7,32.84],[74.64,32.82],[74.61,32.76],[74.53,32.74],[74.47,32.78],[74.41,32.9],[74.32,32.92],[74.35,33.02],[74.21,33.04],[74.15,33.13],[74.01,33.22],[74.02,33.26],[74.1,33.27],[74.17,33.35],[74.19,33.46],[74.1,33.57],[74.01,33.6],[78.74,33.6]]],"Punjab":[[[75.85,32.51],[75.93,32.42],[75.62,32.23],[75.62,32.19],[75.66,32.16],[75.58,32.08],[75.89,31.95],[75.97,31.81],[75.92,31.82],[76.15,31.41],[76.14,31.36],[76.17,31.31],[76.3,31.32],[76.36,31.44],[76.43,31.28],[76.47,31.31],[76.53,31.26],[76.57,31.28],[76.6,31.25],[76.58,31.22],[76.63,31.23],[76.59,31.18],[76.59,31.13],[76.63,31.11],[76.61,31.0],[76.71,30.96],[76.85,30.79],[76.8,30.76],[76.75,30.8],[76.69,30.75],[76.74,30.69],[76.83,30.66],[76.86,30.68],[76.91,30.6],[76.89,30.44],[76.93,30.39],[76.88,30.36],[76.83,30.43],[76.76,30.44],[76.7,30.39],[76.74,30.36],[76.72,30.33],[76.55,30.26],[76.53,30.23],[76.58,30.26],[76.64,30.21],[76.6,30.08],[76.45,30.1],[76.41,30.2],[76.39,30.13],[76.33,30.15],[76.32,30.11],[76.2,30.16],[76.19,30.13],[76.25,30.1],[76.19,30.02],[76.2,29.94],[76.17,29.93],[76.24,29.87],[76.08,29.81],[76.04,29.75],[75.88,29.75],[75.77,29.83],[75.71,29.81],[75.7,29.76],[75.57,29.74],[75.44,29.81],[75.34,29.69],[75.35,29.66],[75.32,29.67],[75.3,29.57],[75.22,29.55],[75.22,29.61],[75.16,29.66],[75.23,29.75],[75.18,29.84],[75.15,29.78],[75.09,29.81],[75.08,29.92],[74.99,29.86],[74.92,29.95],[74.8,29.99],[74.69,29.97],[74.64,29.9],[74.52,29.95],[73.89,29.97],[73.97,30.18],[73.87,30.38],[73.99,30.5],[74.08,30.53],[74.09,30.61],[74.28,30.73],[74.26,30.77],[74.32,30.85],[74.36,30.85],[74.37,30.89],[74.54,30.99],[74.56,31.07],[74.62,31.05],[74.69,31.1],[74.62,31.14],[74.55,31.09],[74.5,31.14],[74.51,31.27],[74.64,31.46],[74.57,31.5],[74.6,31.57],[74.52,31.72],[74.6,31.89],[74.71,31.96],[74.81,31.96],[74.91,32.07],[75.0,32.03],[75.12,32.08],[75.16,32.07],[75.2,32.12],[75.24,32.09],[75.36,32.23],[75.33,32.34],[75.47,32.34],[75.5,32.28],[75.53,32.35],[75.71,32.42],[75.87,32.58],[75.85,32.51]]],"Rajasthan":[[[73.89,29.97],[74.52,29.94],[74.51,29.91],[74.55,29.87],[74.47,29.79],[74.47,29.74],[74.61,29.75],[74.57,29.56],[74.61,29.53],[74.58,29.46],[74.53,29.45],[74.6,29.33],[74.64,29.33],[74.65,29.37],[74.76,29.36],[74.84,29.4],[74.93,29.36],[74.95,29.28],[75.04,29.29],[75.08,29.23],[75.18,29.27],[75.22,29.23],[75.32,29.29],[75.31,29.24],[75.4,29.26],[75.4,29.19],[75.36,29.14],[75.43,29.02],[75.51,29.01],[75.47,28.93],[75.56,28.61],[75.62,28.6],[75.63,28.55],[75.78,28.46],[75.77,28.41],[75.92,28.37],[76.09,28.16],[76.03,28.17],[75.94,28.09],[75.98,28.05],[76.04,28.07],[75.97,28.03],[75.96,27.94],[75.92,27.93],[75.98,27.91],[75.96,27.86],[76.09,27.87],[76.17,27.81],[76.22,27.84],[76.15,28.0],[76.21,28.03],[76.18,28.06],[76.26,28.07],[76.34,28.03],[76.35,28.07],[76.3,28.1],[76.36,28.13],[76.29,28.18],[76.38,28.14],[76.47,28.15],[76.5,28.11],[76.45,28.09],[76.5,28.06],[76.45,28.05],[76.54,28.04],[76.54,27.97],[76.66,28.02],[76.65,28.1],[76.86,28.22],[76.96,28.14],[76.88,27.73],[76.9,27.66],[76.97,27.66],[76.99,27.74],[77.08,27.74],[77.02,27.78],[77.04,27.82],[77.13,27.78],[77.15,27.82],[77.17,27.78],[77.19,27.82],[77.23,27.79],[77.26,27.82],[77.33,27.71],[77.32,27.6],[73.3,27.6],[73.3,29.64],[73.39,29.94],[73.79,30.07],[73.97,30.2],[73.89,29.97]]],"Uttar Pradesh":[[[77.59,30.41],[77.93,30.25],[77.84,30.11],[77.79,30.1],[77.7,29.89],[77.79,29.68],[77.94,29.71],[77.98,29.64],[77.95,29.59],[77.98,29.59],[77.99,29.55],[78.33,29.8],[78.47,29.75],[78.53,29.62],[78.61,29.56],[78.92,29.46],[78.87,29.39],[78.81,29.38],[78.79,29.33],[78.76,29.35],[78.71,29.32],[78.85,29.26],[78.9,29.15],[78.96,29.17],[79.02,29.12],[79.03,29.17],[79.13,29.13],[79.17,29.02],[79.4,28.93],[79.4,27.6],[77.31,27.61],[77.34,27.7],[77.28,27.81],[77.54,27.95],[77.47,28.09],[77.54,28.18],[77.49,28.21],[77.52,28.2],[77.54,28.25],[77.47,28.27],[77.5,28.31],[77.46,28.34],[77.49,28.36],[77.47,28.41],[77.3,28.56],[77.34,28.61],[77.32,28.72],[77.19,28.8],[77.21,29.01],[77.12,29.11],[77.15,29.34],[77.12,29.36],[77.15,29.39],[77.09,29.6],[77.19,29.92],[77.27,30.05],[77.41,30.11],[77.42,30.17],[77.57,30.31],[77.59,30.41]]],"Uttaranchal":[[[79.13,31.44],[79.3,31.15],[79.4,31.08],[79.4,28.93],[79.17,29.02],[79.13,29.13],[79.03,29.17],[79.02,29.12],[78.96,29.17],[78.9,29.15],[78.85,29.26],[78.71,29.32],[78.76,29.35],[78.79,29.33],[78.81,29.38],[78.87,29.39],[78.92,29.46],[78.61,29.56],[78.53,29.62],[78.47,29.75],[78.33,29.8],[77.99,29.55],[77.98,29.59],[77.95,29.59],[77.98,29.64],[77.94,29.71],[77.79,29.68],[77.7,29.89],[77.79,30.1],[77.84,30.11],[77.93,30.25],[77.71,30.34],[77.63,30.41],[77.56,30.41],[77.81,30.53],[77.73,30.6],[77.78,30.62],[77.78,30.66],[77.69,30.77],[77.74,30.88],[77.79,30.86],[77.8,30.92],[77.75,30.92],[77.73,30.96],[77.82,30.95],[77.8,31.06],[77.89,31.15],[78.01,31.15],[78.36,31.29],[78.47,31.2],[78.6,31.24],[78.65,31.19],[78.8,31.21],[78.86,31.11],[78.94,31.11],[79.0,31.12],[78.91,31.23],[78.92,31.33],[78.99,31.36],[79.05,31.47],[79.13,31.44]]]}')
OURS = {"Jammu and Kashmir", "Punjab", "Himachal Pradesh", "Haryana", "Delhi", "Chandigarh", "Uttaranchal"}
LABELS = [("Delhi NCR", 28.55, 77.15), ("Tricity", 30.71, 76.76), ("Dehradun", 30.32, 78.03), ("Jammu", 32.72, 74.86), ("Ludhiana", 30.90, 75.85),
          ("Shimla", 31.10, 77.17), ("Mussoorie", 30.46, 78.07), ("Katra", 32.99, 74.93)]


@st.cache_data
def base_map():
    fig = go.Figure()
    for n, rings in STATES.items():
        for r in rings:
            xs, ys = zip(*r)
            fig.add_trace(go.Scatter(x=xs, y=ys, fill="toself", mode="lines", line=dict(color="#FFFFFF", width=1.6),
                                     fillcolor="#DCEAF0" if n in OURS else "#EEF2F5", hoverinfo="skip", showlegend=False))
    return fig


CITIES = {
    "NCR": (28.55, 77.15, 0.30, "Delhi NCR"), "TRI": (30.71, 76.76, 0.09, "Tricity"), "DDN": (30.32, 78.03, 0.06, "Dehradun"),
    "JMU": (32.72, 74.86, 0.05, "Jammu"), "LDH": (30.90, 75.85, 0.06, "Ludhiana"),
    "SML": (31.10, 77.17, 0.05, "Shimla"), "MSR": (30.46, 78.07, 0.04, "Mussoorie"), "KTR": (32.99, 74.93, 0.04, "Katra"),
}
WAVES = [{"NCR": 35, "TRI": 25}, {"NCR": 35, "TRI": 25, "DDN": 15, "JMU": 10, "LDH": 5}, {"NCR": 30, "TRI": 20, "DDN": 20, "JMU": 15, "LDH": 15}]
TWAVES = [{"SML": 10, "MSR": 10}, {"SML": 10, "MSR": 10, "KTR": 20}, {"SML": 10, "MSR": 10}]


@st.cache_data
def shelves():
    rng = np.random.default_rng(14)
    out, k = [], {c: 0 for c in CITIES}
    for kind, waves in (("Office", WAVES), ("Travel", TWAVES)):
        for wv in waves:
            for c, n in wv.items():
                la, lo, sp, nm = CITIES[c]
                for _ in range(n):
                    k[c] += 1
                    out.append(dict(id=f"{c}-{k[c]:03d}", city=nm, kind=kind, lat=la + rng.normal(0, sp * .6), lon=lo + rng.normal(0, sp),
                                    m=float(np.clip(rng.lognormal(0, .27), .35, 2.2)), p=float(rng.normal(0, .045))))
    d = pd.DataFrame(out)
    d["rank"] = d.groupby("kind").cumcount()
    return d


def shelf_week(sh, res, w, cpw, pay):
    r = res["df"].iloc[w - 1]
    o = sh[((sh.kind == "Office") & (sh["rank"] < r.off)) | ((sh.kind == "Travel") & (sh["rank"] < r.trv))].copy()
    if o.empty:
        return o
    rng = np.random.default_rng(100 + w)
    base = np.where(o.kind == "Office", cpw, 15)
    raw = o.m.values * (1 + rng.normal(0, .08, len(o)))
    for kind in ("Office", "Travel"):
        msk = (o.kind == kind).values
        if msk.any():
            raw[msk] = raw[msk] / raw[msk].mean()
    o["cups"] = base * raw
    pr = np.clip(pay + o.p.values, .55, .99)
    pr = pr - (np.average(pr, weights=o.cups) - pay)
    o["pay"] = np.clip(pr, .5, 1)
    o["paid"] = o.cups * o.pay
    o["upi"] = o.paid * 60
    o["status"] = np.where((o.kind == "Office") & ((o.paid < 15) | (o.pay < .80)), "Move",
                           np.where((o.kind == "Office") & ((o.paid < 17) | (o.pay < .85)), "Watch", "Healthy"))
    o.loc[(o.kind == "Travel") & (o.pay < .80), "status"] = "Move"
    return o


# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown("### 🎛️ Plan levers")
    cpw = st.slider("Cups taken per shelf / week", 10, 35, 25)
    pay = st.slider("Share of cups paid (%)", 65, 98, 88) / 100
    deliv = st.select_slider("Delivery per cup (₹)", options=[1.5, 3.5, 6.0], value=1.5)
    office_max = st.slider("Office shelves at full scale", 100, 300, 250, step=10)
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card' style='padding:12px'><div class='kpi'><div class='lab'>Base case</div>"
                f"<div class='sub'>25 cups · 88% paid · ₹1.50 · 250 shelves</div></div></div>", unsafe_allow_html=True)

res = run_plan(float(cpw), pay, deliv, office_max)
SH = shelves()
L = lambda v: f"₹{v / 1e5:.1f} L"

# ---------------------------------------------------------------- top bar
st.markdown(f"""
<div class='topbar'><div class='brand'><div class='logo'>🥣</div>
<div><div class='bt'>MilletMunch Shelf Desk</div><div class='bs'>Tawi Foods · 2,40,000 cups · 90 days to beat ₹33.6 L</div></div></div>
<div class='pills'><span class='pill'>📍 330 pantry & lobby shelves</span><span class='pill'>📲 UPI by shelf ID</span><span class='pill'>⏳ Oldest batch first</span></div></div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📍  Shelf Map", "🏁  90-Day Cash Race", "📋  Day-30 Report"])

# ================================================================= TAB 1
with tab1:
    if "week" not in st.session_state:
        st.session_state.week = 13
    c1, c2 = st.columns([5, 1.1])
    with c2:
        run = st.button("▶  Run 90 days", use_container_width=True)
    with c1:
        wk = st.select_slider("Week", options=WEEKS, value=st.session_state.week, format_func=lambda w: f"Day {7 * w - 1}", label_visibility="collapsed")
    st.session_state.week = wk
    kpi_ph = st.empty()
    left, right = st.columns([2.6, 1])
    map_ph = left.empty()
    feed_ph = right.empty()

    def draw(w):
        o = shelf_week(SH, res, w, cpw, pay)
        df = res["df"].iloc[:w]
        cups_total = df.moved.sum()
        upi_total = df.shelf_cash.sum() * 1.05
        live = 0 if o.empty else len(o)
        mv = 0 if o.empty else int((o.status == "Move").sum())
        k = kpi_ph.columns(4)
        cards = [("Shelves live", f"{live}", f"Day {7 * w - 1}", False), ("Cups out so far", f"{cups_total:,.0f}", f"{cups_total / 2400:.0f}% of the stock", False),
                 ("UPI collected", L(upi_total), "same-day, tagged by shelf", True), ("Shelves to move", f"{mv}", "under 15 paid cups or 80% paid", False)]
        for col, (a, b, c, acc) in zip(k, cards):
            col.markdown(f"<div class='card kpi {'accent' if acc else ''}'><div class='lab'>{a}</div><div class='val'>{b}</div><div class='sub'>{c}</div></div>", unsafe_allow_html=True)
        fig = go.Figure(base_map())
        routes = [((32.72, 74.86), (30.71, 76.76)), ((32.72, 74.86), (32.99, 74.93)), ((30.90, 75.85), (28.55, 77.15)),
                  ((30.90, 75.85), (31.10, 77.17)), ((30.90, 75.85), (30.32, 78.03)), ((30.32, 78.03), (30.46, 78.07))]
        for (la0, lo0), (la1, lo1) in routes:
            fig.add_trace(go.Scatter(x=[lo0, lo1], y=[la0, la1], mode="lines", line=dict(color=SBLUE, width=1.5, dash="dot"), hoverinfo="skip", showlegend=False))
        if not o.empty:
            for stt, col in (("Healthy", TEAL), ("Watch", AMBER), ("Move", RED)):
                s_ = o[o.status == stt]
                fig.add_trace(go.Scatter(x=s_.lon, y=s_.lat, mode="markers", name=f"{stt} · {len(s_)}",
                                         marker=dict(size=np.clip(s_.cups / 3 + 4, 6, 16), color=col, opacity=.82, line=dict(color="white", width=1)),
                                         customdata=np.stack([s_.id, s_.cups.round(0), (s_.pay * 100).round(0), s_.upi.round(0), s_.kind], axis=-1) if len(s_) else None,
                                         hovertemplate="<b>%{customdata[0]}</b> · %{customdata[4]}<br>%{customdata[1]} cups a week<br>%{customdata[2]}% paid<br>₹%{customdata[3]} by UPI<extra></extra>"))
        fig.add_trace(go.Scatter(x=[74.86, 75.85], y=[32.72, 30.90], mode="markers", marker=dict(size=20, color=NAVY, symbol="square", line=dict(color="white", width=2)),
                                 hovertext=["Jammu godown · Batches A + C", "Ludhiana godown · Batch B"], hoverinfo="text", name="Godown"))
        for nm, la, lo in LABELS:
            fig.add_annotation(x=lo, y=la, text=f"<b>{nm}</b>", showarrow=False, yshift=-26 if nm not in ("Mussoorie", "Katra", "Shimla", "Delhi NCR") else (0 if nm == "Delhi NCR" else 22), xshift={"Katra": 34, "Delhi NCR": -72, "Tricity": -40}.get(nm, 0),
                               font=dict(size=12.5, color=NAVY, family="Inter"), bgcolor="rgba(255,255,255,.75)", borderpad=2)
        fig.add_annotation(x=.985, y=.975, xref="paper", yref="paper", xanchor="right", yanchor="top", showarrow=False, align="right",
                           text=f"<span style='font-size:13px;color:#5C6F7E'>WEEK {w} OF 13</span><br><b>Day {7 * w - 1}</b>",
                           font=dict(size=26, color=NAVY, family="Montserrat"), bgcolor="rgba(255,255,255,.92)", bordercolor="#E4EBF1", borderwidth=1, borderpad=8)
        fig.update_layout(height=560, margin=dict(l=0, r=0, t=0, b=0), plot_bgcolor="#F7FAFC", paper_bgcolor="#F7FAFC",
                          xaxis=dict(range=[73.6, 79.2], visible=False, fixedrange=True),
                          yaxis=dict(range=[27.75, 33.35], visible=False, scaleanchor="x", scaleratio=1.16, fixedrange=True),
                          legend=dict(orientation="v", x=.015, y=.02, yanchor="bottom", bgcolor="rgba(255,255,255,.92)", bordercolor="#E4EBF1", borderwidth=1, font=dict(size=13, color=NAVY)),
                          hoverlabel=dict(bgcolor="white", font=dict(color=NAVY)))
        map_ph.plotly_chart(fig, use_container_width=True, key=f"map{w}{time.time()}", config=dict(displayModeBar=False))
        # UPI feed
        items = ""
        if not o.empty:
            rng = np.random.default_rng(w * 7)
            pick = o.sample(min(7, len(o)), random_state=w, weights=o.paid)
            times = sorted(rng.integers(9 * 60, 23 * 60, len(pick)), reverse=True)
            for (_, r), t in zip(pick.iterrows(), times):
                hh, mm = divmod(int(t), 60)
                ampm = "pm" if hh >= 12 else "am"
                hh = hh - 12 if hh > 12 else hh
                items += (f"<div class='tx'><div class='ic'>{'🏢' if r.kind == 'Office' else '🏔️'}</div><div><div class='t1'>Shelf {r.id}</div>"
                          f"<div class='t2'>{r.city} · {hh}:{mm:02d} {ampm}</div></div><div class='amt'>+₹60</div></div>")
        else:
            items = "<div class='t2' style='padding:30px 6px;color:#7A8B98'>Shelves open on Day 10</div>"
        feed_ph.markdown(f"<div class='phone'><div class='screen'><div class='notch'></div><div class='ph'><span>Tawi Foods · UPI</span>"
                         f"<span style='color:#2A9D6B'>● live</span></div>{items}</div></div>", unsafe_allow_html=True)

    if run:
        for w in WEEKS:
            draw(w)
            time.sleep(0.55)
        st.session_state.week = 13
    else:
        draw(wk)

# ================================================================= TAB 2
with tab2:
    net, cross = res["net"], res["cross"]
    k = st.columns(4)
    cards = [("Net cash by Day 90", L(net), f"{net / 16.8e5:.1f}× the Day-0 offer", True),
             ("Stock cleared", f"{res['moved'] / 2400:.0f}%", f"{res['moved']:,.0f} of 2,40,000 cups", False),
             ("Bar crossed", f"Day {cross}" if cross is not None else "Not yet", "₹33.6 L in hand", False),
             ("Budget used", L(res["spent"]), "cap ₹6.0 L" if res["spent"] <= 6e5 else "⚠ over the ₹6 L cap", False)]
    for col, (a, b, c, acc) in zip(k, cards):
        col.markdown(f"<div class='card kpi {'accent' if acc else ''}'><div class='lab'>{a}</div><div class='val'>{b}</div><div class='sub'>{c}</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    a, b = st.columns([2.2, 1])
    with a:
        days = [0] + list(res["df"].d1)
        fig = go.Figure()
        lad_x = list(range(0, 91))
        fig.add_trace(go.Scatter(x=lad_x, y=[2.4 * rathore_price(d) for d in lad_x], name="Sign Rathore that day", line=dict(color=GREY, width=3, shape="hv")))
        fig.add_trace(go.Scatter(x=days, y=[p / 1e5 for p in res["path"]], name="Our plan, cash in hand", fill="tozeroy",
                                 fillcolor="rgba(28,154,163,.13)", line=dict(color=TEAL, width=5, shape="spline"), mode="lines+markers", marker=dict(size=7)))
        fig.add_hline(y=33.6, line=dict(color=RED, dash="dash", width=2.5), annotation_text="Neha's bar ₹33.6 L", annotation_position="top left",
                      annotation_font=dict(color=RED, size=14))
        fig.add_annotation(x=90, y=net / 1e5, text=f"<b>{L(net)}</b>", showarrow=True, arrowhead=0, ax=-40, ay=-30, font=dict(size=16, color=DEEP))
        fig.update_layout(height=420, margin=dict(l=10, r=10, t=40, b=10), plot_bgcolor="white", paper_bgcolor="white",
                          title=dict(text="Cash race to Day 90 (₹ lakh)", font=dict(family="Montserrat", size=17, color=NAVY)),
                          legend=dict(orientation="h", y=1.02, x=.45, font=dict(size=13)), font=dict(size=13, color=NAVY),
                          xaxis=dict(title="Day", gridcolor="#EEF2F5", tickvals=[0, 15, 30, 45, 60, 75, 90], range=[-2, 94]), yaxis=dict(gridcolor="#EEF2F5", range=[-2, 50]))
        st.plotly_chart(fig, use_container_width=True, config=dict(displayModeBar=False))
    with b:
        g = go.Figure(go.Indicator(mode="gauge+number+delta", value=round(net / 1e5, 1), number=dict(prefix="₹", suffix=" L", font=dict(size=30, color=NAVY, family="Montserrat")),
                                   delta=dict(reference=33.6, increasing=dict(color=GREEN), decreasing=dict(color=RED), suffix=" L vs bar", font=dict(size=15)),
                                   gauge=dict(axis=dict(range=[0, 50], tickcolor=NAVY), bar=dict(color=TEAL, thickness=.3),
                                              steps=[dict(range=[0, 16.8], color="#F6DADA"), dict(range=[16.8, 33.6], color="#FBEFD9"), dict(range=[33.6, 50], color="#D8F0EE")],
                                              threshold=dict(line=dict(color=RED, width=5), thickness=.85, value=33.6))))
        g.update_layout(height=290, margin=dict(l=30, r=30, t=60, b=10), paper_bgcolor="white",
                        title=dict(text="Day-90 verdict", font=dict(family="Montserrat", size=17, color=NAVY)))
        st.plotly_chart(g, use_container_width=True, config=dict(displayModeBar=False))
        ok = net >= 33.6e5
        st.markdown(f"<div class='card' style='text-align:center;background:{'#E6F6F2' if ok else '#FCEAEA'};border:none'>"
                    f"<div style='font-family:Montserrat;font-weight:800;font-size:22px;color:{GREEN if ok else RED}'>{'✓ Bar cleared' if ok else '✗ Short of the bar'}</div>"
                    f"<div class='sub' style='font-size:14px;color:#33475A'>{'+' if ok else '−'}{L(abs(net - 33.6e5))} against ₹33.6 L</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    a, b = st.columns([1.4, 1])
    with a:
        df = res["df"]
        x = [0] + list(df.d1)
        fig = go.Figure()
        for bt, col, lab in (("A", "#A7D8DC", "Batch A · 150 days"), ("B", "#C9D8E8", "Batch B · 120 days"), ("C", "#EBB9B9", "Batch C · 95 days")):
            fig.add_trace(go.Scatter(x=x, y=[STOCK0[bt] / 1000] + list(df[bt] / 1000), stackgroup="s", name=lab, line=dict(width=.5, color=col), fillcolor=col))
        for d, t in ((58, "C off shelves"), (83, "B off shelves")):
            fig.add_vline(x=d, line=dict(color=AMBER, dash="dot", width=2), annotation_text=t, annotation_position="top left", annotation_font=dict(size=12, color="#9A6A10"))
        fig.update_layout(height=300, margin=dict(l=10, r=10, t=40, b=10), plot_bgcolor="white", paper_bgcolor="white",
                          title=dict(text="Stock left by batch ('000 cups), oldest first", font=dict(family="Montserrat", size=16, color=NAVY)),
                          legend=dict(orientation="h", y=-.2, font=dict(size=12)), font=dict(size=12, color=NAVY),
                          xaxis=dict(gridcolor="#EEF2F5", tickvals=[0, 30, 60, 90], range=[-1, 94]), yaxis=dict(gridcolor="#EEF2F5"))
        st.plotly_chart(fig, use_container_width=True, config=dict(displayModeBar=False))
    with b:
        bd = res["budget"]
        fig = go.Figure(go.Pie(labels=list(bd), values=list(bd.values()), hole=.62, sort=False, domain=dict(x=[0, .6]),
                               marker=dict(colors=[TEAL, SBLUE, LTEAL, "#9FB6CC", "#C3CED7", "#E4D3A8"]), textinfo="none"))
        fig.update_layout(height=300, margin=dict(l=10, r=10, t=40, b=10), paper_bgcolor="white",
                          title=dict(text="Where the ₹6 L budget goes", font=dict(family="Montserrat", size=16, color=NAVY)),
                          annotations=[dict(text=f"<b>{L(res['spent'])}</b><br>of ₹6.0 L", x=.3, y=.5, xref="paper", yref="paper", showarrow=False, font=dict(size=17, color=NAVY))],
                          legend=dict(font=dict(size=13), x=.66, y=.5, yanchor="middle"))
        st.plotly_chart(fig, use_container_width=True, config=dict(displayModeBar=False))

# ================================================================= TAB 3
with tab3:
    call = res["call"]
    colr = {"GO": GREEN, "HOLD": AMBER, "STOP": RED}[call]
    a, b = st.columns([1.15, 1])
    with a:
        def chip(ok):
            return f"<span class='chk' style='background:{'#E6F6F2' if ok else '#FCEAEA'};color:{GREEN if ok else RED}'>{'on track' if ok else 'below'}</span>"
        rows = [("Paid cups a shelf / week", f"{res['paid_cups']:.0f}", res["paid_cups"] >= 17, "go at 17+"),
                ("Share of cups paid", f"{pay * 100:.0f}%", pay >= .85, "go at 85%+"),
                ("Batch C left", f"{res['c30']:,.0f}", res["c30"] <= 53000, "under 53,000"),
                ("Cash + invoices so far", L(res["cash30"]), res["cash30"] >= 7e5, "₹7 L+"),
                ("Shelves live", "80", True, "60 office + 20 lobby")]
        html = "".join(f"<div class='rep'><div class='n'>{n}<div style='font-size:12px;color:#7A8B98;font-weight:500'>{g}</div></div>"
                       f"<div style='display:flex;align-items:center'><span class='v'>{v}</span>{chip(ok)}</div></div>" for n, v, ok, g in rows)
        st.markdown(f"<div class='card'><div style='display:flex;justify-content:space-between;align-items:center'>"
                    f"<div class='sec'>📋 Shelf report · Day 30</div><span class='tag' style='background:#E9F5F6;color:{DEEP}'>auto-built from UPI</span></div>{html}</div>",
                    unsafe_allow_html=True)
    with b:
        st.markdown(f"<div class='card' style='text-align:center;padding:26px 10px'><div class='kpi'><div class='lab'>Neha's call on Day 30</div></div>"
                    f"<div style='height:18px'></div><div class='stamp' style='color:{colr};border-color:{colr}'>{call}</div><div style='height:22px'></div>"
                    f"<div class='row3'>"
                    f"<div class='opt {'on' if call == 'GO' else ''}' style='border-color:{GREEN}'><div class='h' style='color:{GREEN}'>GO</div><div class='d'>Scale to 150, then {office_max} shelves</div></div>"
                    f"<div class='opt {'on' if call == 'HOLD' else ''}' style='border-color:{AMBER}'><div class='h' style='color:{AMBER}'>HOLD</div><div class='d'>Stay at 80, move weak shelves</div></div>"
                    f"<div class='opt {'on' if call == 'STOP' else ''}' style='border-color:{RED}'><div class='h' style='color:{RED}'>STOP</div><div class='d'>Good sites become ₹45 contracts</div></div>"
                    f"</div></div>", unsafe_allow_html=True)
    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    opts = [("Sign Rathore today", 16.8, GREY), ("…after retailer claims", 11.7, "#B8C3CC"), ("Neha's bar", 33.6, RED), ("Our plan by Day 90", net / 1e5, TEAL)]
    fig = go.Figure(go.Bar(y=[o[0] for o in opts][::-1], x=[o[1] for o in opts][::-1], orientation="h", marker=dict(color=[o[2] for o in opts][::-1]),
                           text=[f"<b>₹{o[1]:.1f} L</b>" for o in opts][::-1], textposition="outside", textfont=dict(size=16, color=NAVY)))
    fig.update_layout(height=270, margin=dict(l=10, r=40, t=45, b=10), plot_bgcolor="white", paper_bgcolor="white",
                      title=dict(text="Sign today, or run the shelves?", font=dict(family="Montserrat", size=17, color=NAVY)),
                      xaxis=dict(range=[0, 50], gridcolor="#EEF2F5", title="₹ lakh"), yaxis=dict(tickfont=dict(size=14, color=NAVY)), font=dict(color=NAVY))
    st.plotly_chart(fig, use_container_width=True, config=dict(displayModeBar=False))
