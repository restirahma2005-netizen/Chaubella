import plotly.express as px
import streamlit as st

from utils import hero, load_data, show_plot, style_fig

df = load_data()
prov = df[df["Provinsi"].str.upper() != "INDONESIA"]
tahun_list = sorted(prov["Tahun"].unique(), reverse=True)

hero("📈 Visualisasi Data", "Bandingkan provinsi dan lihat hubungan antara pengangguran dan pembangunan manusia.")

tab1, tab2, tab3 = st.tabs(["🏆 Peringkat Provinsi", "📉 Bandingkan Provinsi", "🔗 Hubungan TPT & IPM"])

# ---------- Tab 1: peringkat ----------
with tab1:
    c1, c2, c3, c4 = st.columns(4)
    indikator = c1.selectbox("Indikator", ["TPT", "IPM"], key="ind1")
    tahun = c2.selectbox("Tahun", tahun_list, key="th1")
    urutan = c3.radio("Tampilkan", ["Tertinggi", "Terendah"], horizontal=True, key="urut1")
    n = c4.slider("Jumlah provinsi", 5, int(prov["Provinsi"].nunique()), 10, key="n1")

    sub = prov[prov["Tahun"] == tahun].sort_values(indikator, ascending=(urutan == "Terendah")).head(n)
    fig = px.bar(
        sub, x=indikator, y="Provinsi", orientation="h", color=indikator,
        color_continuous_scale="Purples",
        title=f"{n} provinsi dengan {indikator} {urutan.lower()} ({tahun})",
        text=indikator,
    )
    fig.update_traces(texttemplate="%{x:.2f}", textposition="outside")
    fig.update_layout(
        yaxis={"categoryorder": "total ascending" if urutan == "Tertinggi" else "total descending"},
        coloraxis_showscale=False,
    )
    show_plot(style_fig(fig, height=max(380, 36 * n + 120)))

# ---------- Tab 2: bandingkan ----------
with tab2:
    terbaru = prov[prov["Tahun"] == prov["Tahun"].max()]
    default = terbaru.sort_values("IPM", ascending=False)["Provinsi"].head(3).tolist()

    pilih = st.multiselect("Pilih provinsi", sorted(prov["Provinsi"].unique()), default=default)
    indikator2 = st.radio("Indikator", ["TPT", "IPM"], horizontal=True, key="ind2")

    if pilih:
        fig = px.line(
            prov[prov["Provinsi"].isin(pilih)],
            x="Tahun", y=indikator2, color="Provinsi", markers=True,
            title=f"Perbandingan {indikator2} antarprovinsi",
        )
        fig.update_traces(line=dict(width=3), marker=dict(size=9))
        fig.update_xaxes(dtick=1)
        show_plot(style_fig(fig, height=460))
    else:
        st.info("Pilih minimal satu provinsi untuk membandingkan.")

# ---------- Tab 3: scatter ----------
with tab3:
    tahun3 = st.selectbox("Tahun", tahun_list, key="th3")
    sub = prov[prov["Tahun"] == tahun3]
    fig = px.scatter(
        sub, x="IPM", y="TPT", hover_name="Provinsi", color="TPT",
        color_continuous_scale="Viridis",
        title=f"Hubungan IPM dan TPT antarprovinsi ({tahun3})",
    )
    fig.update_traces(marker=dict(size=13, line=dict(width=1, color="white")))
    fig.update_layout(coloraxis_showscale=False)
    show_plot(style_fig(fig, height=480))

    r = sub["IPM"].corr(sub["TPT"])
    arah = "positif" if r > 0 else "negatif"
    st.caption(f"Korelasi IPM dan TPT tahun {tahun3}: **{r:.2f}** (hubungan {arah}).")