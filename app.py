"""
Bawang Merah Nusantara — dashboard produksi, produktivitas, harga, dan perdagangan bawang merah Indonesia.
Data: database pusat Neon (hasil sinkronisasi notebook Colab). Sumber asli: Kementan Pusdatin, Outlook Bawang Merah 2023
(BPS diolah Pusdatin) dan, opsional, Satu Data NTB.
"""
import os

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import psycopg2
import streamlit as st

st.set_page_config(page_title="Bawang Merah Nusantara", page_icon="🧅", layout="wide")

BURGUNDY, ROSE, GOLD, GREEN, SAND, INK = "#6B1F3A", "#B5385A", "#D9A441", "#2F6B4F", "#FBF3EA", "#2B2226"
PALET = ["#6B1F3A", "#D9A441", "#2F6B4F", "#B5385A", "#4B6FA5", "#8C6D46", "#7A9E7E", "#C2703D", "#5B5F97", "#A3A3A3", "#E0B0B8"]

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Source+Sans+3:wght@400;600&display=swap');
html, body, [class*="css"] {{ font-family: 'Source Sans 3', sans-serif; }}
h1, h2, h3, .serif {{ font-family: 'Fraunces', Georgia, serif !important; color: {BURGUNDY}; }}
.hero {{ background: linear-gradient(120deg, #4E1230 0%, {BURGUNDY} 45%, #A8742B 100%); color: #fff; padding: 26px 32px;
        border-radius: 22px; margin-bottom: 18px; }}
.hero h1 {{ color: #fff !important; font-size: 2.4rem; margin: 0 0 6px 0; }}
.hero p {{ font-size: 1.05rem; margin: 0 0 14px 0; opacity: .95; }}
.chip {{ display: inline-block; background: rgba(255,255,255,.16); border-radius: 999px; padding: 6px 16px; margin: 0 8px 6px 0; font-size: .9rem; }}
.kpi {{ background: #fff; border: 1px solid #EADFD2; border-radius: 18px; padding: 16px 18px 14px; border-top: 6px solid {BURGUNDY}; min-height: 150px; }}
.kpi .lbl {{ font-size: .78rem; letter-spacing: .08em; text-transform: uppercase; color: #6d6168; }}
.kpi .val {{ font-family: 'Fraunces', Georgia, serif; font-size: 2.1rem; font-weight: 700; color: {BURGUNDY}; line-height: 1.15; }}
.kpi .unit {{ font-size: .95rem; color: #6d6168; margin-left: 4px; }}
.kpi .dlt {{ font-size: .88rem; margin-top: 4px; }}
.up {{ color: {GREEN}; }} .down {{ color: #B3261E; }} .flat {{ color: #6d6168; }}
.insight {{ background: {SAND}; border-left: 6px solid {GOLD}; border-radius: 12px; padding: 14px 18px; margin: 14px 0; font-size: 1.02rem; }}
.note {{ background: #F4F1F6; border-left: 6px solid {ROSE}; border-radius: 12px; padding: 10px 16px; margin: 8px 0; font-size: .95rem; }}
[data-testid="stVerticalBlockBorderWrapper"] {{ border-radius: 18px; }}
.stTabs [data-baseweb="tab"] {{ font-size: 1rem; }}
</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------------ utilitas
def fmt(x, d=0):
    if x is None or (isinstance(x, float) and np.isnan(x)) or pd.isna(x):
        return "-"
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def tema(fig, h=400, legend=True):
    fig.update_layout(height=h, margin=dict(l=10, r=10, t=50, b=10), plot_bgcolor="#fff", paper_bgcolor="#fff",
                      font=dict(family="Source Sans 3, sans-serif", size=13, color=INK), colorway=PALET,
                      title_font=dict(family="Fraunces, Georgia, serif", size=18, color=BURGUNDY),
                      legend=dict(orientation="h", y=-0.18) if legend else dict(), showlegend=legend)
    fig.update_xaxes(gridcolor="#EFE7DD", zeroline=False)
    fig.update_yaxes(gridcolor="#EFE7DD", zeroline=False)
    return fig


def kpi(label, value, unit="", delta=None, delta_txt="dibanding tahun lalu", color=BURGUNDY, extra=""):
    if delta is None or pd.isna(delta):
        d = f'<div class="dlt flat">{extra}</div>'
    else:
        cls, arrow = ("up", "▲") if delta > 0 else (("down", "▼") if delta < 0 else ("flat", "■"))
        d = f'<div class="dlt {cls}">{arrow} {fmt(abs(delta), 1)}% {delta_txt}</div>'
    return (f'<div class="kpi" style="border-top-color:{color}"><div class="lbl">{label}</div>'
            f'<div class="val">{value}<span class="unit">{unit}</span></div>{d}</div>')


def cagr(a, b, n):
    return (b / a) ** (1 / n) - 1 if a and a > 0 and n > 0 else np.nan


def get_dsn():
    try:
        return st.secrets["neon"]["pusat_url"]
    except Exception:
        return os.environ.get("PUSAT_URL")


@st.cache_data(ttl=600, show_spinner="Mengambil data dari Neon...")
def muat(_dsn):
    conn = psycopg2.connect(_dsn, connect_timeout=15)
    out = {}
    try:
        for nama, sql in {"wilayah": "SELECT * FROM wilayah_pusat", "nasional": "SELECT * FROM nasional_pusat ORDER BY tahun",
                          "proyeksi": "SELECT * FROM proyeksi_pusat ORDER BY tahun",
                          "sumber": "SELECT * FROM sumber_data ORDER BY peringkat, sumber_id"}.items():
            with conn.cursor() as cur:
                cur.execute(sql)
                out[nama] = pd.DataFrame(cur.fetchall(), columns=[d[0] for d in cur.description])
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM ntb_kabupaten ORDER BY kabupaten, tahun")
                out["ntb"] = pd.DataFrame(cur.fetchall(), columns=[d[0] for d in cur.description])
        except Exception:
            conn.rollback()
            out["ntb"] = pd.DataFrame()
    finally:
        conn.close()
    for k, df in out.items():
        for c in df.columns:
            if c not in ("tingkat", "provinsi", "wilayah", "jenis", "sumber_id", "catatan", "nama_sumber", "jenis_sumber",
                         "url", "keterangan", "kabupaten", "updated_at"):
                df[c] = pd.to_numeric(df[c], errors="coerce")
    return out


# ------------------------------------------------------------------ koneksi
dsn = get_dsn()
if not dsn:
    st.error("Connection string belum diatur. Isi `[neon] pusat_url` di Streamlit Secrets (lihat README).")
    st.stop()
try:
    D = muat(dsn)
except Exception as e:
    st.error(f"Gagal terhubung ke database ({type(e).__name__}). Periksa Secrets dan pastikan notebook sinkronisasi sudah dijalankan.")
    st.stop()
W, N, P, S, NTB = D["wilayah"], D["nasional"], D["proyeksi"], D["sumber"], D["ntb"]
if W.empty or N.empty:
    st.warning("Tabel pusat masih kosong. Jalankan notebook sinkronisasi terlebih dahulu.")
    st.stop()

prov_df = W[W.tingkat == "provinsi"]
tahun_prov = sorted(prov_df.tahun.unique())
prov_nama = [p for p in prov_df.provinsi.unique() if "lainnya" not in p.lower()]
urut_prov = prov_df[prov_df.tahun == max(tahun_prov)].sort_values("produksi_ton", ascending=False).provinsi.tolist()
prov_nama = [p for p in urut_prov if p in prov_nama]
tgl = pd.to_datetime(N["updated_at"]).max()

# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.markdown('<h2 class="serif">🧅 Bawang Merah Nusantara</h2>', unsafe_allow_html=True)
    st.caption("Filter berlaku untuk halaman Ringkasan dan Provinsi.")
    tahun = st.slider("Tahun analisis", int(min(tahun_prov)), int(max(tahun_prov)), int(max(tahun_prov)))
    pilih = st.multiselect("Provinsi", prov_nama, default=prov_nama)
    if st.button("Muat ulang data", use_container_width=True):
        st.cache_data.clear()
        st.rerun()
    st.divider()
    st.caption("Sumber data: Neon PostgreSQL (tabel wilayah_pusat, nasional_pusat, proyeksi_pusat).")

if not pilih:
    st.info("Pilih minimal satu provinsi pada filter di sisi kiri.")
    st.stop()

# ------------------------------------------------------------------ hero
n_prov, tmin, tmax = len(prov_nama), int(N.tahun.min()), int(N.tahun.max())
st.markdown(f"""
<div class="hero"><h1>🧅 Bawang Merah Nusantara</h1>
<p>Pusat pantau produksi, produktivitas, harga, dan perdagangan bawang merah di Indonesia, dengan sorotan provinsi sentra dan Sumatera Utara.</p>
<span class="chip">{n_prov} provinsi sentra</span><span class="chip">Nasional {tmin}–{tmax}</span>
<span class="chip">Provinsi {int(min(tahun_prov))}–{int(max(tahun_prov))}</span><span class="chip">Data diperbarui {tgl:%d/%m/%Y}</span></div>
""", unsafe_allow_html=True)

n_th = N[N.tahun == tahun].iloc[0]
n_pv = N[N.tahun == tahun - 1].iloc[0] if (N.tahun == tahun - 1).any() else None
chg = lambda col: (n_th[col] / n_pv[col] - 1) * 100 if n_pv is not None and n_pv[col] else None
pv_th = prov_df[(prov_df.tahun == tahun) & prov_df.provinsi.isin(pilih)].sort_values("produksi_ton", ascending=False)
top3 = pv_th.head(3)
nas_th = float(W[(W.tingkat == "nasional") & (W.tahun == tahun)].produksi_ton.iloc[0])

c1, c2, c3, c4, c5 = st.columns(5)
c1.markdown(kpi(f"Produksi {tahun}", fmt(n_th.produksi_indonesia_ton), " ton", chg("produksi_indonesia_ton")), unsafe_allow_html=True)
c2.markdown(kpi("Produktivitas rata-rata", fmt(n_th.produktivitas_indonesia_ton_ha, 2), " ton/ha", chg("produktivitas_indonesia_ton_ha"), color=GOLD), unsafe_allow_html=True)
c3.markdown(kpi("Luas panen", fmt(n_th.luas_indonesia_ha), " ha", chg("luas_indonesia_ha"), color=GREEN), unsafe_allow_html=True)
c4.markdown(kpi("Harga di tingkat petani", fmt(n_th.harga_produsen_rp_kg), " Rp/kg", chg("harga_produsen_rp_kg"), color=ROSE), unsafe_allow_html=True)
c5.markdown(kpi("Pangsa 3 provinsi teratas", fmt(100 * top3.produksi_ton.sum() / nas_th, 1), " %", None, color="#6D6168",
                extra=", ".join(top3.provinsi) if len(top3) else "-"), unsafe_allow_html=True)

tabs = ["📊 Ringkasan", "🗺️ Provinsi", "🏘️ Kabupaten Sentra", "📈 Nasional", "💰 Harga & Pasar", "🚢 Perdagangan & Konsumsi", "🔮 Proyeksi"]
if not NTB.empty:
    tabs.append("🌴 NTB Kabupaten")
tabs.append("🗂️ Data & Sumber")
T = st.tabs(tabs)
TI = {n: t for n, t in zip(tabs, T)}

# ------------------------------------------------------------------ Ringkasan
with TI["📊 Ringkasan"]:
    ins = []
    if len(top3):
        ins.append(f"Pada {tahun}, {', '.join(top3.provinsi)} menyumbang {fmt(100 * top3.produksi_ton.sum() / nas_th, 1)}% produksi nasional "
                   f"({fmt(top3.produksi_ton.sum())} ton).")
    g = pv_th.dropna(subset=["pertumbuhan_persen"])
    if len(g) >= 2:
        a, b = g.sort_values("pertumbuhan_persen").iloc[-1], g.sort_values("pertumbuhan_persen").iloc[0]
        ins.append(f"Pertumbuhan tercepat dibanding {tahun - 1}: {a.provinsi} (+{fmt(a.pertumbuhan_persen, 1)}%); penurunan terdalam: "
                   f"{b.provinsi} ({fmt(b.pertumbuhan_persen, 1)}%).")
    base = N[N.tahun == tahun - 5]
    if len(base) and n_th.produktivitas_indonesia_ton_ha:
        ins.append(f"Produktivitas nasional {fmt(n_th.produktivitas_indonesia_ton_ha, 2)} ton/ha, "
                   f"{'naik' if n_th.produktivitas_indonesia_ton_ha > base.produktivitas_indonesia_ton_ha.iloc[0] else 'turun'} "
                   f"dari {fmt(base.produktivitas_indonesia_ton_ha.iloc[0], 2)} ton/ha pada {tahun - 5}.")
    st.markdown('<div class="insight">' + " ".join(ins) + "</div>", unsafe_allow_html=True)

    a, b = st.columns([3, 2])
    with a:
        with st.container(border=True):
            h = N[N.tahun >= tahun - 9]
            h = h[h.tahun <= tahun]
            fig = go.Figure()
            fig.add_bar(x=h.tahun, y=h.produksi_indonesia_ton, name="Produksi (ton)", marker_color=BURGUNDY,
                        text=h.produksi_indonesia_ton.map(lambda v: fmt(v)), textposition="outside")
            fig.add_scatter(x=h.tahun, y=h.produktivitas_indonesia_ton_ha, name="Produktivitas (ton/ha)", yaxis="y2",
                            mode="lines+markers", line=dict(color=GOLD, width=3))
            fig.update_layout(title="Tren produksi dan produktivitas nasional", yaxis=dict(title="ton"),
                              yaxis2=dict(title="ton/ha", overlaying="y", side="right", showgrid=False, rangemode="tozero"))
            fig.update_xaxes(dtick=1)
            st.plotly_chart(tema(fig, 420), use_container_width=True)
    with b:
        with st.container(border=True):
            if pd.notna(n_th.produksi_jawa_ton):
                comp = pd.DataFrame({"Wilayah": ["Jawa", "Luar Jawa"], "Produksi": [n_th.produksi_jawa_ton, n_th.produksi_luar_jawa_ton]})
                fig = px.pie(comp, names="Wilayah", values="Produksi", hole=0.55, color_discrete_sequence=[BURGUNDY, GOLD],
                             title=f"Jawa vs Luar Jawa {tahun}")
                fig.update_traces(textinfo="percent+label")
                fig.add_annotation(text=f"{fmt(n_th.produksi_indonesia_ton)}<br>ton", showarrow=False, font=dict(size=16, family="Fraunces"))
                st.plotly_chart(tema(fig, 420, False), use_container_width=True)
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            top = pv_th.head(10).iloc[::-1]
            fig = px.bar(top, x="produksi_ton", y="provinsi", orientation="h", text=top.produksi_ton.map(lambda v: fmt(v)),
                         color="pertumbuhan_persen", color_continuous_scale=["#B3261E", "#F1E3D3", GREEN], color_continuous_midpoint=0,
                         labels={"produksi_ton": "Produksi (ton)", "provinsi": "", "pertumbuhan_persen": "Pertumbuhan (%)"},
                         title=f"Provinsi produsen terbesar {tahun} (warna = pertumbuhan)")
            st.plotly_chart(tema(fig, 430, False), use_container_width=True)
    with b:
        with st.container(border=True):
            fig = px.treemap(pv_th, path=["provinsi"], values="produksi_ton", color="pangsa_persen",
                             color_continuous_scale=["#F1E3D3", ROSE, BURGUNDY], title=f"Peta pohon produksi {tahun} (warna = pangsa %)")
            fig.update_traces(texttemplate="%{label}<br>%{value:,.0f} ton")
            st.plotly_chart(tema(fig, 430, False), use_container_width=True)

# ------------------------------------------------------------------ Provinsi
with TI["🗺️ Provinsi"]:
    pv = prov_df[prov_df.provinsi.isin(pilih)]
    a, b = st.columns([3, 2])
    with a:
        with st.container(border=True):
            fig = px.line(pv, x="tahun", y="produksi_ton", color="provinsi", markers=True,
                          labels={"produksi_ton": "Produksi (ton)", "tahun": "Tahun", "provinsi": ""}, title="Tren produksi per provinsi")
            for tr in fig.data:
                if tr.name == "Sumatera Utara":
                    tr.line.width = 5
            fig.update_xaxes(dtick=1)
            st.plotly_chart(tema(fig, 430), use_container_width=True)
    with b:
        with st.container(border=True):
            t0, t1 = int(min(tahun_prov)), int(max(tahun_prov))
            rows = []
            for p in pilih:
                s = pv[pv.provinsi == p].set_index("tahun").produksi_ton
                if t0 in s.index and t1 in s.index:
                    rows.append({"Provinsi": p, f"{t0} (ton)": s[t0], f"{t1} (ton)": s[t1],
                                 "Perubahan (%)": round((s[t1] / s[t0] - 1) * 100, 1), "CAGR (%/th)": round(cagr(s[t0], s[t1], t1 - t0) * 100, 1)})
            tb = pd.DataFrame(rows).sort_values("CAGR (%/th)", ascending=False)
            st.markdown(f"**Pertumbuhan {t0}–{t1}**")
            st.dataframe(tb.style.format({f"{t0} (ton)": lambda v: fmt(v), f"{t1} (ton)": lambda v: fmt(v)}), hide_index=True, height=400)
    if len(tb):
        cepat = tb.iloc[0]
        txt = f"Provinsi dengan pertumbuhan tahunan (CAGR) tertinggi {t0}–{t1} adalah {cepat['Provinsi']} ({fmt(cepat['CAGR (%/th)'], 1)}%/tahun)."
        if "Sumatera Utara" in tb.Provinsi.values and cepat["Provinsi"] != "Sumatera Utara":
            su = tb[tb.Provinsi == "Sumatera Utara"].iloc[0]
            rank = int(list(tb.Provinsi).index("Sumatera Utara")) + 1
            txt += (f" Sumatera Utara naik dari {fmt(su[f'{t0} (ton)'])} menjadi {fmt(su[f'{t1} (ton)'])} ton "
                    f"({fmt(su['CAGR (%/th)'], 1)}%/tahun, peringkat {rank} dari {len(tb)} dalam kecepatan tumbuh).")
        if cepat["Provinsi"] != "Sumatera Utara":
            st.markdown('<div class="insight">' + txt + "</div>", unsafe_allow_html=True)
    if len(tb) and cepat["Provinsi"] == "Sumatera Utara":
        txt = (f"Sumatera Utara tumbuh paling cepat {t0}–{t1}: dari {fmt(cepat[f'{t0} (ton)'])} menjadi {fmt(cepat[f'{t1} (ton)'])} ton "
               f"({fmt(cepat['CAGR (%/th)'], 1)}%/tahun, CAGR), tetapi pangsanya masih {fmt(float(W[(W.tingkat == 'provinsi') & (W.provinsi == 'Sumatera Utara') & (W.tahun == t1)].pangsa_persen.iloc[0]), 1)}% produksi nasional.")
        st.markdown('<div class="insight">' + txt + "</div>", unsafe_allow_html=True)
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            sh = W[(W.tingkat == "provinsi")].copy()
            fig = px.bar(sh, x="tahun", y="pangsa_persen", color="provinsi", title="Komposisi produksi nasional (%)",
                         labels={"pangsa_persen": "Pangsa (%)", "tahun": "Tahun", "provinsi": ""})
            fig.update_xaxes(dtick=1)
            st.plotly_chart(tema(fig, 420), use_container_width=True)
    with b:
        with st.container(border=True):
            cons = []
            for t in tahun_prov:
                x = prov_df[(prov_df.tahun == t) & ~prov_df.provinsi.str.contains("lainnya", case=False)].sort_values("produksi_ton", ascending=False)
                sh_ = x.produksi_ton / x.produksi_ton.sum()
                cons.append({"Tahun": t, "Pangsa 3 teratas (%)": 100 * sh_.head(3).sum(), "HHI (0-10.000)": float((sh_ ** 2).sum() * 10000)})
            cn = pd.DataFrame(cons)
            fig = go.Figure()
            fig.add_scatter(x=cn.Tahun, y=cn["Pangsa 3 teratas (%)"], name="Pangsa 3 teratas (%)", mode="lines+markers", line=dict(color=BURGUNDY, width=3))
            fig.add_scatter(x=cn.Tahun, y=cn["HHI (0-10.000)"], name="HHI", yaxis="y2", mode="lines+markers", line=dict(color=GOLD, width=3, dash="dot"))
            fig.update_layout(title="Konsentrasi produksi antarprovinsi", yaxis=dict(title="%"),
                              yaxis2=dict(title="HHI", overlaying="y", side="right", showgrid=False))
            fig.update_xaxes(dtick=1)
            st.plotly_chart(tema(fig, 420), use_container_width=True)
    st.caption("HHI (Herfindahl-Hirschman Index) dihitung dari provinsi bernama saja, tanpa kategori \"provinsi lainnya\". Nilai di atas 2.500 menandakan konsentrasi tinggi.")

# ------------------------------------------------------------------ Kabupaten
with TI["🏘️ Kabupaten Sentra"]:
    kab = W[W.tingkat == "kabupaten"]
    pilih_p = st.selectbox("Provinsi", sorted(kab.provinsi.unique()))
    kk = kab[kab.provinsi == pilih_p].sort_values("produksi_ton", ascending=False)
    cat = kk.catatan.dropna().unique()
    if len(cat):
        st.warning("Catatan kualitas data: " + cat[0])
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            fig = px.bar(kk.iloc[::-1], x="produksi_ton", y="wilayah", orientation="h", text=kk.iloc[::-1].produksi_ton.map(lambda v: fmt(v)),
                         color_discrete_sequence=[BURGUNDY], labels={"produksi_ton": "Produksi (ton)", "wilayah": ""},
                         title=f"Kabupaten sentra {pilih_p}")
            st.plotly_chart(tema(fig, 430, False), use_container_width=True)
    with b:
        with st.container(border=True):
            fig = px.pie(kk, names="wilayah", values="produksi_ton", hole=0.5, title="Kontribusi kabupaten (%)", color_discrete_sequence=PALET)
            fig.update_traces(textinfo="percent")
            st.plotly_chart(tema(fig, 430), use_container_width=True)
    named = kk[~kk.wilayah.str.contains("lainnya", case=False)]
    if len(named):
        two = named.head(2)
        st.markdown(f'<div class="insight">{" dan ".join(two.wilayah)} menyumbang {fmt(two.pangsa_persen.sum(), 1)}% produksi tabel kabupaten '
                    f'{pilih_p}. Total kabupaten sentra ini {fmt(kk.produksi_ton.sum())} ton.</div>', unsafe_allow_html=True)
    st.dataframe(kk[["peringkat", "wilayah", "tahun", "produksi_ton", "pangsa_persen"]].rename(columns={"produksi_ton": "produksi (ton)", "pangsa_persen": "pangsa (%)"}),
                 hide_index=True)

# ------------------------------------------------------------------ Nasional
with TI["📈 Nasional"]:
    r0, r1 = st.slider("Rentang tahun", tmin, tmax, (2000, tmax), key="rng_nas")
    nn = N[(N.tahun >= r0) & (N.tahun <= r1)]
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            fig = go.Figure()
            fig.add_scatter(x=nn.tahun, y=nn.produksi_indonesia_ton, fill="tozeroy", name="Produksi (ton)", line=dict(color=BURGUNDY, width=3))
            fig.update_layout(title="Produksi nasional (ton)")
            st.plotly_chart(tema(fig, 380, False), use_container_width=True)
    with b:
        with st.container(border=True):
            fig = go.Figure()
            fig.add_scatter(x=nn.tahun, y=nn.luas_indonesia_ha, name="Luas panen (ha)", line=dict(color=GREEN, width=3))
            fig.add_scatter(x=nn.tahun, y=nn.produktivitas_indonesia_ton_ha, name="Produktivitas (ton/ha)", yaxis="y2", line=dict(color=GOLD, width=3))
            fig.update_layout(title="Luas panen dan produktivitas", yaxis=dict(title="ha"),
                              yaxis2=dict(title="ton/ha", overlaying="y", side="right", showgrid=False))
            st.plotly_chart(tema(fig, 380), use_container_width=True)
    # dekomposisi pertumbuhan
    s, e = nn.iloc[0], nn.iloc[-1]
    n_th_ = r1 - r0
    g_p, g_a = np.log(e.produksi_indonesia_ton / s.produksi_indonesia_ton), np.log(e.luas_indonesia_ha / s.luas_indonesia_ha)
    share_a = 100 * g_a / g_p if g_p else np.nan
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Produksi", f"{fmt((e.produksi_indonesia_ton / s.produksi_indonesia_ton - 1) * 100, 1)} %", f"CAGR {fmt(cagr(s.produksi_indonesia_ton, e.produksi_indonesia_ton, n_th_) * 100, 2)}%/th")
    m2.metric("Luas panen", f"{fmt((e.luas_indonesia_ha / s.luas_indonesia_ha - 1) * 100, 1)} %", f"CAGR {fmt(cagr(s.luas_indonesia_ha, e.luas_indonesia_ha, n_th_) * 100, 2)}%/th")
    m3.metric("Produktivitas", f"{fmt((e.produktivitas_indonesia_ton_ha / s.produktivitas_indonesia_ton_ha - 1) * 100, 1)} %",
              f"CAGR {fmt(cagr(s.produktivitas_indonesia_ton_ha, e.produktivitas_indonesia_ton_ha, n_th_) * 100, 2)}%/th")
    m4.metric("Peran luas panen", f"{fmt(share_a, 0)} %", f"produktivitas {fmt(100 - share_a, 0)} %" if pd.notna(share_a) else "")
    if pd.notna(share_a):
        dominan = "perluasan areal panen" if share_a >= 50 else "peningkatan produktivitas"
        st.markdown(f'<div class="insight">Pada {r0}–{r1}, kenaikan produksi nasional lebih banyak bersumber dari <b>{dominan}</b> '
                    f'(luas panen {fmt(share_a, 0)}%, produktivitas {fmt(100 - share_a, 0)}% dari kenaikan, dihitung dengan dekomposisi logaritmik).</div>', unsafe_allow_html=True)
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            jj = nn.dropna(subset=["produksi_jawa_ton"])
            fig = go.Figure()
            fig.add_bar(x=jj.tahun, y=jj.produksi_jawa_ton, name="Jawa", marker_color=BURGUNDY)
            fig.add_bar(x=jj.tahun, y=jj.produksi_luar_jawa_ton, name="Luar Jawa", marker_color=GOLD)
            fig.update_layout(barmode="stack", title="Produksi Jawa vs Luar Jawa (mulai 1999)")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    with b:
        with st.container(border=True):
            fig = go.Figure()
            fig.add_scatter(x=nn.tahun, y=nn.produktivitas_jawa_ton_ha, name="Jawa", line=dict(color=BURGUNDY, width=3))
            fig.add_scatter(x=nn.tahun, y=nn.produktivitas_luar_jawa_ton_ha, name="Luar Jawa", line=dict(color=GOLD, width=3))
            fig.add_scatter(x=nn.tahun, y=nn.produktivitas_indonesia_ton_ha, name="Indonesia", line=dict(color=GREEN, width=3, dash="dot"))
            fig.update_layout(title="Produktivitas (ton/ha) = produksi ÷ luas panen")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    g_ann = N.set_index("tahun").produksi_indonesia_ton.pct_change() * 100
    st.caption(f"Volatilitas produksi (simpangan baku pertumbuhan tahunan) {r0 + 1}–{r1}: {fmt(g_ann.loc[r0 + 1:r1].std(), 1)} poin persen. "
               "Produktivitas Jawa dan Luar Jawa dihitung ulang dari produksi ÷ luas panen karena angka produktivitas pada Lampiran 3 sumber tidak sama dengan hasil bagi tersebut.")

# ------------------------------------------------------------------ Harga
with TI["💰 Harga & Pasar"]:
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            fig = go.Figure()
            fig.add_scatter(x=N.tahun, y=N.harga_produsen_rp_kg, name="Harga petani (Rp/kg)", line=dict(color=BURGUNDY, width=3))
            fig.add_scatter(x=N.tahun, y=N.harga_konsumen_rp_kg, name="Harga konsumen (Rp/kg)", line=dict(color=GOLD, width=3))
            fig.update_layout(title="Harga produsen dan konsumen (nominal)")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    with b:
        with st.container(border=True):
            fig = px.bar(N, x="tahun", y="margin_harga_persen", color_discrete_sequence=[ROSE],
                         labels={"margin_harga_persen": "Margin (%)", "tahun": "Tahun"}, title="Margin tataniaga (konsumen − produsen) / konsumen (%)")
            st.plotly_chart(tema(fig, 400, False), use_container_width=True)
    dd = N.set_index("tahun")
    gx = pd.DataFrame({"g_prod": dd.produksi_indonesia_ton.pct_change() * 100, "g_hrg": dd.harga_produsen_rp_kg.pct_change() * 100}).dropna()
    gx = gx[gx.index != 1999]  # lonjakan 1999 pada sumber (perubahan cakupan data) dikeluarkan
    r = float(np.corrcoef(gx.g_prod, gx.g_hrg)[0, 1])
    a, b = st.columns([3, 2])
    with a:
        with st.container(border=True):
            gx_ = gx.reset_index()
            fig = px.scatter(gx_, x="g_prod", y="g_hrg", hover_name="tahun", labels={"g_prod": "Pertumbuhan produksi (%)", "g_hrg": "Pertumbuhan harga produsen (%)"},
                             title="Pertumbuhan produksi vs pertumbuhan harga (tahunan)", color_discrete_sequence=[BURGUNDY])
            k, c0 = np.polyfit(gx.g_prod, gx.g_hrg, 1)
            xs = np.array([gx.g_prod.min(), gx.g_prod.max()])
            fig.add_scatter(x=xs, y=k * xs + c0, mode="lines", name="Garis tren", line=dict(color=GOLD, width=3))
            st.plotly_chart(tema(fig, 420, False), use_container_width=True)
    with b:
        with st.container(border=True):
            top = (dd.harga_produsen_rp_kg.pct_change() * 100).dropna().sort_values(ascending=False).head(5).reset_index()
            top.columns = ["Tahun", "Kenaikan harga produsen (%)"]
            st.markdown("**5 lonjakan harga produsen terbesar**")
            st.dataframe(top.style.format({"Kenaikan harga produsen (%)": lambda v: fmt(v, 1)}), hide_index=True)
    arah = "berlawanan arah (produksi naik cenderung menekan harga)" if r < -0.15 else ("searah" if r > 0.15 else "hampir tidak berhubungan")
    st.markdown(f'<div class="insight">Korelasi pertumbuhan produksi dan harga produsen = <b>{fmt(r, 2)}</b> ({arah}), dihitung pada {len(gx)} tahun tanpa 1999. '
                f'Margin tataniaga rata-rata 2018–2022: <b>{fmt(N[N.tahun >= 2018].margin_harga_persen.mean(), 1)}%</b> dari harga konsumen. '
                'Korelasi tidak membuktikan sebab-akibat; harga masih dipengaruhi musim, biaya, dan kebijakan.</div>', unsafe_allow_html=True)
    st.caption("Harga nominal, belum dideflasi. Lonjakan 1998 (krisis moneter) tampak jelas pada kedua seri harga.")

# ------------------------------------------------------------------ Perdagangan
with TI["🚢 Perdagangan & Konsumsi"]:
    tr = N[N.tahun >= 1996]
    log = st.toggle("Skala logaritmik (volume)", value=True)
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            fig = go.Figure()
            fig.add_scatter(x=tr.tahun, y=tr.vol_impor_ton, name="Impor (ton)", line=dict(color=BURGUNDY, width=3))
            fig.add_scatter(x=tr.tahun, y=tr.vol_ekspor_ton, name="Ekspor (ton)", line=dict(color=GOLD, width=3))
            fig.update_layout(title="Volume impor dan ekspor", yaxis_type="log" if log else "linear")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    with b:
        with st.container(border=True):
            k = N.dropna(subset=["konsumsi_nasional_ribu_ton"])
            fig = go.Figure()
            fig.add_bar(x=k.tahun, y=k.produksi_indonesia_ton / 1000, name="Produksi (ribu ton)", marker_color=BURGUNDY)
            fig.add_scatter(x=k.tahun, y=k.konsumsi_nasional_ribu_ton, name="Konsumsi rumah tangga (ribu ton)", line=dict(color=GOLD, width=3))
            fig.update_layout(title="Produksi vs konsumsi rumah tangga nasional")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            k = N.dropna(subset=["konsumsi_perkapita_kg"])
            fig = px.line(k, x="tahun", y="konsumsi_perkapita_kg", markers=True, color_discrete_sequence=[GREEN],
                          labels={"konsumsi_perkapita_kg": "kg/kapita/tahun", "tahun": "Tahun"}, title="Konsumsi per kapita (Susenas)")
            st.plotly_chart(tema(fig, 380, False), use_container_width=True)
    with b:
        with st.container(border=True):
            k = N.dropna(subset=["konsumsi_nasional_ribu_ton"]).copy()
            k["ketergantungan_impor"] = 100 * k.vol_impor_ton / (k.konsumsi_nasional_ribu_ton * 1000)
            fig = px.bar(k, x="tahun", y="ketergantungan_impor", color_discrete_sequence=[ROSE],
                         labels={"ketergantungan_impor": "Impor / konsumsi (%)", "tahun": "Tahun"}, title="Rasio impor terhadap konsumsi rumah tangga (%)")
            st.plotly_chart(tema(fig, 380, False), use_container_width=True)
    pk = N[N.vol_impor_ton.notna()].sort_values("vol_impor_ton", ascending=False).iloc[0]
    last = N[N.vol_impor_ton.notna()].iloc[-1]
    kk_ = N.dropna(subset=["rasio_produksi_konsumsi"]).iloc[-1]
    st.markdown(f'<div class="insight">Impor mencapai puncak {fmt(pk.vol_impor_ton)} ton pada {int(pk.tahun)} lalu turun menjadi {fmt(last.vol_impor_ton)} ton pada {int(last.tahun)}. '
                f'Produksi nasional {int(kk_.tahun)} sekitar {fmt(kk_.rasio_produksi_konsumsi, 2)} kali konsumsi rumah tangga (konsumsi untuk bibit, industri, dan susut tidak termasuk).</div>', unsafe_allow_html=True)

# ------------------------------------------------------------------ Proyeksi
with TI["🔮 Proyeksi"]:
    st.markdown('<div class="note">Angka 2023–2027 adalah <b>proyeksi Pusdatin Kementan</b> (exponential smoothing, MAPE sekitar 12%), bukan data hasil pengukuran.</div>', unsafe_allow_html=True)
    pj = P.sort_values("tahun")
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            h = N[N.tahun >= 2010]
            fig = go.Figure()
            fig.add_scatter(x=h.tahun, y=h.produksi_indonesia_ton, name="Aktual", line=dict(color=BURGUNDY, width=3))
            pr = pj[pj.jenis == "proyeksi"]
            akh = pj[pj.jenis == "aktual"]
            fig.add_scatter(x=list(akh.tahun) + list(pr.tahun), y=list(akh.produksi_ton) + list(pr.produksi_ton), name="Proyeksi",
                            line=dict(color=GOLD, width=3, dash="dash"), mode="lines+markers")
            fig.update_layout(title="Produksi nasional: aktual dan proyeksi (ton)")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    with b:
        with st.container(border=True):
            fig = go.Figure()
            for col, nm, cl in [("konsumsi_langsung_ton", "Konsumsi langsung", BURGUNDY), ("tercecer_ton", "Tercecer", ROSE), ("bibit_ton", "Benih/bibit", GOLD),
                                ("horeka_ton", "Horeka & warung", GREEN), ("industri_ton", "Bahan baku industri", "#4B6FA5")]:
                fig.add_bar(x=pj.tahun, y=pj[col], name=nm, marker_color=cl)
            fig.add_scatter(x=pj.tahun, y=pj.produksi_ton, name="Produksi", line=dict(color=INK, width=3))
            fig.update_layout(barmode="stack", title="Penggunaan vs produksi (ton)")
            st.plotly_chart(tema(fig, 400), use_container_width=True)
    p27 = pj.iloc[-1]
    st.markdown(f'<div class="insight">Pusdatin memproyeksikan produksi {fmt(p27.produksi_ton)} ton pada {int(p27.tahun)} dengan luas panen {fmt(p27.luas_panen_ha)} ha '
                f'dan produktivitas {fmt(p27.produktivitas_ku_ha / 10, 2)} ton/ha. Neraca setelah memperhitungkan konsumsi, bibit, tercecer, horeka, industri, ekspor, dan impor '
                f'diproyeksikan surplus {fmt(p27.neraca_ton)} ton.</div>', unsafe_allow_html=True)
    st.dataframe(pj.rename(columns={"produktivitas_ku_ha": "produktivitas (ku/ha)"}).drop(columns=["sumber_id", "updated_at"]), hide_index=True)

# ------------------------------------------------------------------ NTB
if not NTB.empty:
    with TI["🌴 NTB Kabupaten"]:
        thn = int(NTB.tahun.max())
        nt = NTB[NTB.tahun == thn].sort_values("produksi_ton", ascending=False)
        k1, k2, k3 = st.columns(3)
        k1.markdown(kpi(f"Produksi NTB {thn}", fmt(nt.produksi_ton.sum()), " ton"), unsafe_allow_html=True)
        k2.markdown(kpi("Kabupaten/kota berdata", str(NTB.kabupaten.nunique()), "", color=GREEN), unsafe_allow_html=True)
        k3.markdown(kpi("Sentra utama", nt.iloc[0].kabupaten if len(nt) else "-", "", color=GOLD), unsafe_allow_html=True)
        fig = px.line(NTB, x="tahun", y="produksi_ton", color="kabupaten", markers=True, title="Produksi per kabupaten/kota NTB (ton)")
        st.plotly_chart(tema(fig, 430), use_container_width=True)
        a, b = st.columns(2)
        with a:
            hm = NTB.pivot_table(index="kabupaten", columns="tahun", values="produksi_ton")
            fig = px.imshow(hm, aspect="auto", color_continuous_scale=["#F1E3D3", ROSE, BURGUNDY], title="Peta panas produksi (ton)")
            st.plotly_chart(tema(fig, 400, False), use_container_width=True)
        with b:
            pr_ = nt.dropna(subset=["produktivitas_ton_ha"]).sort_values("produktivitas_ton_ha")
            fig = px.bar(pr_, x="produktivitas_ton_ha", y="kabupaten", orientation="h", color_discrete_sequence=[BURGUNDY], title=f"Produktivitas {thn} (ton/ha)")
            st.plotly_chart(tema(fig, 400, False), use_container_width=True)
        st.caption("Sumber: Satu Data NTB (Dinas Pertanian dan Perkebunan NTB), diunggah manual lewat notebook sinkronisasi.")

# ------------------------------------------------------------------ Data & Sumber
with TI["🗂️ Data & Sumber"]:
    st.subheader("Sumber data")
    st.dataframe(S[["sumber_id", "nama_sumber", "jenis_sumber", "url", "peringkat", "keterangan"]], hide_index=True,
                 column_config={"url": st.column_config.LinkColumn("URL")})
    st.subheader("Catatan kualitas data")
    st.markdown("""
- Seluruh angka berasal dari dokumen *Outlook Bawang Merah 2023* (Pusdatin Kementan, bersumber BPS). Tidak ada angka simulasi.
- Produksi Jawa dan Luar Jawa 1990–1998 tidak dipakai karena angka sumber tidak konsisten dengan total nasional.
- Tabel kabupaten sentra **Jawa Timur** dan **NTB** berlabel 2022, tetapi totalnya sama dengan angka provinsi **2021**; kemungkinan data 2021.
- Produktivitas Jawa/Luar Jawa dihitung ulang dari produksi ÷ luas panen.
- Data provinsi hanya mencakup produksi (tanpa luas panen), dan 10 provinsi sentra ditambah kategori lainnya.
- Data tingkat kecamatan tidak tersedia pada sumber ini.
""")
    for nama, df in [("wilayah_pusat", W), ("nasional_pusat", N), ("proyeksi_pusat", P)]:
        with st.expander(f"Tabel {nama} ({len(df)} baris)"):
            st.dataframe(df, hide_index=True)
            st.download_button(f"⬇️ Unduh {nama}.csv", df.to_csv(index=False).encode("utf-8"), f"{nama}.csv", "text/csv", key=f"dl_{nama}")

st.divider()
st.caption("Bawang Merah Nusantara | Data dari basis data Neon (tabel wilayah_pusat, nasional_pusat, proyeksi_pusat). Sumber: Kementan Pusdatin (BPS diolah Pusdatin). Bukan publikasi resmi.")
