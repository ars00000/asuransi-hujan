def hitung_payout(hujan, trigger, exit, limit):
    if hujan >= trigger:
        return 0
    if hujan <= exit:
        return limit
    return (trigger - hujan) / (trigger - exit) * limit

def hitung_premi(data_hujan, trigger, exit, limit, loading):
    total = 0
    for h in data_hujan:
        total += hitung_payout(h, trigger, exit, limit)
    murni = total / len(data_hujan)
    bruto = murni * (1 + loading)
    return murni, bruto

def hitung_payout_basah(hujan, trigger_atas, exit_atas, limit):
    if hujan <= trigger_atas:
        return 0
    if hujan >= exit_atas:
        return limit
    return (hujan - trigger_atas) / (exit_atas - trigger_atas) * limit

def hitung_payout_total(hujan, exit_bawah, trigger_bawah, trigger_atas, exit_atas, limit):
    if not (exit_bawah < trigger_bawah < trigger_atas < exit_atas):
        raise ValueError("urutan batas harus: exit_bawah < trigger_bawah < trigger_atas < exit_atas")
    kering = hitung_payout(hujan, trigger_bawah, exit_bawah, limit)
    basah = hitung_payout_basah(hujan, trigger_atas, exit_atas, limit)
    return kering + basah

def hitung_premi_total(data_hujan, exit_bawah, trigger_bawah, trigger_atas, exit_atas, limit, loading):
    total = 0
    for h in data_hujan:
        total += hitung_payout_total(h, exit_bawah, trigger_bawah, trigger_atas, exit_atas, limit)
    murni = total / len (data_hujan)
    bruto = murni * (1 + loading)
    return murni, bruto

def bandingkan_trigger(data_hujan, daftar_trigger, exit_bawah, trigger_atas, exit_atas, limit, loading):
    hasil =[]
    for t in daftar_trigger :
        # hitung berapa musim yang menghasilkan payout
        frekuensi = 0
        for h in data_hujan:
            payout = hitung_payout_total(h, exit_bawah, t, trigger_atas, exit_atas, limit)
            if payout > 0:
                frekuensi += 1

        murni, bruto = hitung_premi_total(data_hujan, exit_bawah, t, trigger_atas, exit_atas, limit, loading) 
        hasil.append({"trigger":t, "frekuensi": frekuensi, "murni": murni, "bruto": bruto})       
    return hasil  

def cek_hujan_normal(klaim, trigger_bawah, trigger_atas):
    if trigger_bawah <= klaim["hujan"] <= trigger_atas:
        return 40, "hujan resmi masih normal, tidak memicu pembayaran"
    return 0, ""

def cek_pendaftaran_ganda(klaim, semua_klaim):
    jumlah = 0
    for k in semua_klaim:
        if k["lahan"] == klaim["lahan"]and k ["musim"]== klaim["musim"]:
            jumlah += 1
    if jumlah > 1:
        return 30, "lahan yang sama didaftarkan lebih dari sekali di musim ini"
    return 0, ""

def cek_luas_lahan(klaim, batas_luas):
    if klaim ["luas"]> batas_luas:
        return 20, "luas lahan melebih batas wajar"
    return 0, ""
    
def cek_polis(klaim):
    if not klaim ["polis_aktif"]:
        return 60, "polis tidak aktif"
    return 0, ""
    
def cek_data_stasiun(klaim):
    if klaim["hujan"] <= 0 or klaim["hujan"] > 1500:
        return 30, "Data curah hujan tidak wajar"
    return 0, ""
    
def verifikasi_klaim(klaim, semua_klaim, param):
    hasil_cek = [
        cek_hujan_normal(klaim, param["trigger_bawah"], param["trigger_atas"]),
        cek_pendaftaran_ganda(klaim, semua_klaim),
        cek_luas_lahan(klaim, param["batas_luas"]),
        cek_polis(klaim),
        cek_data_stasiun(klaim),
    ]
    skor = 0
    alasan = []
    for poin, teks in hasil_cek :
        skor +=poin
        if poin> 0:
            alasan.append(teks)

    if skor >= 60:
        status = "Ditolak"
    elif skor >= 30:
        status = "Perlu Cek Manual"
    else:
        status ="Disetujui"   

    payout = 0
    if status == "Disetujui":
        per_hektare = hitung_payout_total(klaim["hujan"], param["exit_bawah"],
                                          param["trigger_bawah"], param["trigger_atas"],
                                          param["exit_atas"], param["limit"])
        payout = per_hektare * klaim["luas"]

    return {"id": klaim["id"], "skor": skor, "status": status, "alasan": alasan, "payout": payout}
   
