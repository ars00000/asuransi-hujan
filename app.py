import streamlit as st
from data import DATA_HUJAN, DATA_KLAIM, PARAM
from hitung import (hitung_payout_total, hitung_premi_total,
                    bandingkan_trigger, verifikasi_klaim)


def tabel_markdown(baris):
    kolom = list(baris[0].keys())
    teks = "| " + " | ".join(kolom) + " |\n"
    teks += "|" + "---|" * len(kolom) + "\n"
    for b in baris:
        teks += "| " + " | ".join(str(b[k]) for k in kolom) + " |\n"
    return teks


st.set_page_config(page_title="Asuransi Indeks Curah Hujan", layout="wide")
st.title("Asuransi Parametrik Indeks Curah Hujan")
st.caption("Perlindungan petani dari gagal panen akibat kekeringan dan hujan berlebih")

# ---------- Sidebar: parameter produk ----------
st.sidebar.header("Parameter produk")
exit_bawah = st.sidebar.number_input("Exit bawah (mm)", value=PARAM["exit_bawah"])
trigger_bawah = st.sidebar.number_input("Trigger bawah (mm)", value=PARAM["trigger_bawah"])
trigger_atas = st.sidebar.number_input("Trigger atas (mm)", value=PARAM["trigger_atas"])
exit_atas = st.sidebar.number_input("Exit atas (mm)", value=PARAM["exit_atas"])
limit = st.sidebar.number_input("Limit per hektare (Rp)", value=PARAM["limit"], step=100000)
loading = st.sidebar.slider("Loading", 0.0, 0.5, PARAM["loading"], 0.05)
batas_luas = st.sidebar.number_input("Batas luas lahan (ha)", value=PARAM["batas_luas"])

if not (exit_bawah < trigger_bawah < trigger_atas < exit_atas):
    st.error("Urutan batas harus: exit bawah < trigger bawah < trigger atas < exit atas")
    st.stop()

param = {"exit_bawah": exit_bawah, "trigger_bawah": trigger_bawah,
         "trigger_atas": trigger_atas, "exit_atas": exit_atas,
         "limit": limit, "loading": loading, "batas_luas": batas_luas}

# ---------- Tiga tab ----------
tab1, tab2, tab3 = st.tabs(["Hitung Premi", "Bandingkan Trigger", "Verifikasi Klaim"])

with tab1:
    hujan = st.number_input("Curah hujan musim ini (mm)", value=325)
    payout = hitung_payout_total(hujan, exit_bawah, trigger_bawah,
                                 trigger_atas, exit_atas, limit)
    st.metric("Payout per hektare", f"Rp{payout:,.0f}")

    murni, bruto = hitung_premi_total(DATA_HUJAN, exit_bawah, trigger_bawah,
                                      trigger_atas, exit_atas, limit, loading)
    kolom1, kolom2 = st.columns(2)
    kolom1.metric("Premi murni", f"Rp{murni:,.0f}")
    kolom2.metric("Premi bruto", f"Rp{bruto:,.0f}")

    st.subheader("Curah hujan historis per musim (mm)")
    grafik = []
    for i, h in enumerate(DATA_HUJAN, start=1):
        batang = "█" * int(h / 20)
        catatan = ""
        if h < trigger_bawah:
            catatan = "  ◄ kering"
        elif h > trigger_atas:
            catatan = "  ◄ basah"
        grafik.append(f"Musim {i:>2} | {batang} {h}{catatan}")
    st.code("\n".join(grafik))

with tab2:
    pilihan = st.multiselect("Pilih trigger bawah yang dibandingkan",
                             [300, 350, 400, 450], default=[300, 350, 400, 450])
    if pilihan:
        try:
            hasil = bandingkan_trigger(DATA_HUJAN, pilihan, exit_bawah,
                                       trigger_atas, exit_atas, limit, loading)
            baris2 = []
            for b in hasil:
                baris2.append({
                    "Trigger (mm)": b["trigger"],
                    "Frekuensi bayar": f"{b['frekuensi']} dari {len(DATA_HUJAN)}",
                    "Premi murni (Rp)": f"{b['murni']:,.0f}",
                    "Premi bruto (Rp)": f"{b['bruto']:,.0f}",
                })
            st.markdown(tabel_markdown(baris2))
        except ValueError as e:
            st.error(str(e))

with tab3:
    jumlah = {"Disetujui": 0, "Perlu Cek Manual": 0, "Ditolak": 0}
    total_dana = 0
    baris = []

    for k in DATA_KLAIM:
        h = verifikasi_klaim(k, DATA_KLAIM, param)
        jumlah[h["status"]] += 1
        total_dana += h["payout"]
        baris.append({"ID": k["id"], "Nama": k["nama"], "Skor": h["skor"],
                      "Status": h["status"], "Payout (Rp)": round(h["payout"]),
                      "Alasan": "; ".join(h["alasan"])})

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Disetujui", jumlah["Disetujui"])
    m2.metric("Perlu Cek Manual", jumlah["Perlu Cek Manual"])
    m3.metric("Ditolak", jumlah["Ditolak"])
    m4.metric("Total dana", f"Rp{total_dana:,.0f}")

    simbol = {"Disetujui": "🟢", "Perlu Cek Manual": "🟡", "Ditolak": "🔴"}
    for b in baris:
        b["Status"] = simbol[b["Status"]] + " " + b["Status"]
        b["Payout (Rp)"] = f"{b['Payout (Rp)']:,}"
    st.markdown(tabel_markdown(baris))