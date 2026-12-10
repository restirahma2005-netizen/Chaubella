
import streamlit as st
import plotly.express as px
import pandas as pd

from utils import hero, load_data, show_plot, style_fig


# ==================================================
# 1. PERSIAPAN DATA
# ==================================================

df = load_data()

# Menghilangkan data nasional agar analisis fokus pada provinsi
prov = df[df["Provinsi"].str.upper() != "INDONESIA"].copy()

# Memastikan kolom numerik
prov["Tahun"] = pd.to_numeric(prov["Tahun"], errors="coerce")
prov["TPT"] = pd.to_numeric(prov["TPT"], errors="coerce")
prov["IPM"] = pd.to_numeric(prov["IPM"], errors="coerce")

tahun_list = sorted(prov["Tahun"].dropna().unique(), reverse=True)

hero(
    "📈 Visualisasi Data",
    "Bandingkan provinsi dan lihat hubungan antara pengangguran dan pembangunan manusia."
)


# ==================================================
# 2. RINGKASAN STATISTIK (KPI CARDS)
# ==================================================

st.subheader("📊 Ringkasan Statistik")

tahun_ringkasan = st.selectbox(
    "Pilih tahun untuk ringkasan",
    tahun_list,
    key="tahun_kpi"
)

ringkasan = prov[prov["Tahun"] == tahun_ringkasan].copy()

tpt_valid = ringkasan.dropna(subset=["TPT"])
ipm_valid = ringkasan.dropna(subset=["IPM"])

k1, k2, k3, k4 = st.columns(4)

if not tpt_valid.empty:
    rata_tpt = tpt_valid["TPT"].mean()
    tertinggi_tpt = tpt_valid.loc[tpt_valid["TPT"].idxmax()]
    
    k1.metric("Rata-rata TPT", f"{rata_tpt:.2f}%")
    k3.metric(
        "TPT Tertinggi",
        f"{tertinggi_tpt['TPT']:.2f}%",
        help=tertinggi_tpt["Provinsi"]
    )
else:
    k1.metric("Rata-rata TPT", "-")
    k3.metric("TPT Tertinggi", "-")

if not ipm_valid.empty:
    rata_ipm = ipm_valid["IPM"].mean()
    tertinggi_ipm = ipm_valid.loc[ipm_valid["IPM"].idxmax()]

    k2.metric("Rata-rata IPM", f"{rata_ipm:.2f}")
    k4.metric(
        "IPM Tertinggi",
        f"{tertinggi_ipm['IPM']:.2f}",
        help=tertinggi_ipm["Provinsi"]
    )
else:
    k2.metric("Rata-rata IPM", "-")
    k4.metric("IPM Tertinggi", "-")

st.caption(
    "Catatan: Rata-rata dihitung dari nilai seluruh provinsi yang tersedia, "
    "bukan rata-rata nasional berbobot penduduk."
)


# ==================================================
# 3. INSIGHT OTOMATIS
# ==================================================

st.subheader("💡 Insight Data")

data_korelasi = ringkasan.dropna(subset=["TPT", "IPM"])

if not data_korelasi.empty:
    r = data_korelasi["TPT"].corr(data_korelasi["IPM"])

    if not tpt_valid.empty and not ipm_valid.empty:
        st.info(
            f"Pada tahun {tahun_ringkasan}, rata-rata TPT antarprovinsi "
            f"adalah **{rata_tpt:.2f}%**, sedangkan rata-rata IPM "
            f"adalah **{rata_ipm:.2f}**."
        )

    if pd.notna(r):
        if r > 0.1:
            arah = "positif"
            penjelasan = (
                "Provinsi dengan IPM lebih tinggi cenderung memiliki TPT "
                "yang lebih tinggi dalam data tahun tersebut."
            )
        elif r < -0.1:
            arah = "negatif"
            penjelasan = (
                "Provinsi dengan IPM lebih tinggi cenderung memiliki TPT "
                "yang lebih rendah dalam data tahun tersebut."
            )
        else:
            arah = "lemah atau mendekati nol"
            penjelasan = (
                "Hubungan linear antara IPM dan TPT relatif lemah."
            )

        st.write(
            f"**Korelasi TPT dan IPM: {r:.2f} ({arah}).** {penjelasan}"
        )
        st.caption(
            "Korelasi menunjukkan hubungan statistik, bukan sebab-akibat."
        )
else:
    st.warning("Data TPT dan IPM belum cukup untuk membuat insight.")


st.divider()


# ==================================================
# 4. TAB VISUALISASI
# ==================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "🏆 Peringkat Provinsi",
    "📉 Bandingkan Provinsi",
    "🔗 Hubungan TPT & IPM",
    "🔍 Analisis Kuadran"
])


# ==================================================
# TAB 1: PERINGKAT PROVINSI
# ==================================================

with tab1:
    c1, c2, c3, c4 = st.columns(4)

    indikator = c1.selectbox(
        "Indikator",
        ["TPT", "IPM"],
        key="ind1"
    )

    tahun = c2.selectbox(
        "Tahun",
        tahun_list,
        key="th1"
    )

    urutan = c3.radio(
        "Tampilkan",
        ["Tertinggi", "Terendah"],
        horizontal=True,
        key="urut1"
    )

    n = c4.slider(
        "Jumlah provinsi",
        5,
        int(prov["Provinsi"].nunique()),
        10,
        key="n1"
    )

    sub = prov[
        (prov["Tahun"] == tahun)
    ].dropna(subset=[indikator])

    sub = sub.sort_values(
        indikator,
        ascending=(urutan == "Terendah")
    ).head(n)

    fig = px.bar(
        sub,
        x=indikator,
        y="Provinsi",
        orientation="h",
        color=indikator,
        color_continuous_scale="Purples",
        title=f"{n} Provinsi dengan {indikator} {urutan.lower()} ({tahun})",
        text=indikator
    )

    fig.update_traces(
        texttemplate="%{x:.2f}",
        textposition="outside"
    )

    fig.update_layout(
        yaxis={
            "categoryorder": "total ascending"
            if urutan == "Tertinggi"
            else "total descending"
        },
        coloraxis_showscale=False
    )

    show_plot(style_fig(fig, height=max(380, 36 * n + 120)))


# ==================================================
# TAB 2: PERBANDINGAN ANTARPROVINSI
# ==================================================

with tab2:
    terbaru = prov[prov["Tahun"] == prov["Tahun"].max()]

    default = (
        terbaru.dropna(subset=["IPM"])
        .sort_values("IPM", ascending=False)["Provinsi"]
        .head(3)
        .tolist()
    )

    pilih = st.multiselect(
        "Pilih provinsi",
        sorted(prov["Provinsi"].unique()),
        default=default
    )

    indikator2 = st.radio(
        "Indikator",
        ["TPT", "IPM"],
        horizontal=True,
        key="ind2"
    )

    if pilih:
        data_banding = prov[
            prov["Provinsi"].isin(pilih)
        ].dropna(subset=[indikator2])

        fig = px.line(
            data_banding,
            x="Tahun",
            y=indikator2,
            color="Provinsi",
            markers=True,
            title=f"Perbandingan {indikator2} Antarprovinsi"
        )

        fig.update_traces(
            line=dict(width=3),
            marker=dict(size=9)
        )

        fig.update_xaxes(dtick=1)

        show_plot(style_fig(fig, height=460))

    else:
        st.info("Pilih minimal satu provinsi untuk membandingkan.")


# ==================================================
# TAB 3: HUBUNGAN TPT DAN IPM
# ==================================================

with tab3:
    tahun3 = st.selectbox(
        "Pilih tahun",
        tahun_list,
        key="th3"
    )

    sub3 = prov[
        prov["Tahun"] == tahun3
    ].dropna(subset=["IPM", "TPT"])

    if len(sub3) >= 2:
        fig = px.scatter(
            sub3,
            x="IPM",
            y="TPT",
            hover_name="Provinsi",
            color="TPT",
            color_continuous_scale="Viridis",
            title=f"Hubungan IPM dan TPT Antarprovinsi ({tahun3})"
        )

        fig.update_traces(
            marker=dict(
                size=13,
                line=dict(width=1, color="white")
            )
        )

        fig.update_layout(coloraxis_showscale=False)

        show_plot(style_fig(fig, height=480))

        r = sub3["IPM"].corr(sub3["TPT"])

        if pd.notna(r):
            arah = (
                "positif" if r > 0.1
                else "negatif" if r < -0.1
                else "lemah atau mendekati nol"
            )

            st.info(
                f"Korelasi IPM dan TPT tahun {tahun3}: "
                f"**{r:.2f}** (hubungan {arah})."
            )
        else:
            st.warning("Korelasi tidak dapat dihitung.")

    else:
        st.warning("Data belum cukup untuk membuat scatter plot.")


# ==================================================
# TAB 4: ANALISIS KUADRAN
# ==================================================

with tab4:
    st.write(
        "Analisis kuadran mengelompokkan provinsi berdasarkan "
        "rata-rata TPT dan IPM pada tahun yang dipilih."
    )

    tahun4 = st.selectbox(
        "Pilih tahun",
        tahun_list,
        key="th4"
    )

    sub4 = prov[
        prov["Tahun"] == tahun4
    ].dropna(subset=["TPT", "IPM"]).copy()

    if len(sub4) >= 2:
        rata_tpt4 = sub4["TPT"].mean()
        rata_ipm4 = sub4["IPM"].mean()

        def kelompok(row):
            if row["IPM"] >= rata_ipm4 and row["TPT"] >= rata_tpt4:
                return "IPM tinggi - TPT tinggi"

            elif row["IPM"] >= rata_ipm4 and row["TPT"] < rata_tpt4:
                return "IPM tinggi - TPT rendah"

            elif row["IPM"] < rata_ipm4 and row["TPT"] < rata_tpt4:
                return "IPM rendah - TPT rendah"

            else:
                return "IPM rendah - TPT tinggi"

        sub4["Kuadran"] = sub4.apply(kelompok, axis=1)

        fig = px.scatter(
            sub4,
            x="IPM",
            y="TPT",
            color="Kuadran",
            hover_name="Provinsi",
            hover_data={
                "IPM": ":.2f",
                "TPT": ":.2f"
            },
            title=f"Pengelompokan Provinsi Berdasarkan TPT dan IPM ({tahun4})"
        )

        fig.add_vline(
            x=rata_ipm4,
            line_dash="dash",
            annotation_text="Rata-rata IPM"
        )

        fig.add_hline(
            y=rata_tpt4,
            line_dash="dash",
            annotation_text="Rata-rata TPT"
        )

        show_plot(style_fig(fig, height=520))

        st.subheader("Jumlah Provinsi per Kuadran")

        jumlah_kuadran = (
            sub4["Kuadran"]
            .value_counts()
            .rename_axis("Kategori")
            .reset_index(name="Jumlah Provinsi")
        )

        st.dataframe(
            jumlah_kuadran,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Batas kuadran menggunakan rata-rata TPT dan IPM "
            "dari provinsi yang memiliki data lengkap pada tahun tersebut."
        )

    else:
        st.warning("Data belum cukup untuk analisis kuadran.")
