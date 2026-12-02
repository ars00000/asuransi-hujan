#mm per musim, data buatan
DATA_HUJAN = [520, 480, 350, 610, 290, 455,530, 410,380, 560, 240, 500, 470, 330,590, 430, 310, 540, 460, 270, 510, 390, 580,420, 360]
PARAM = {
    "exit_bawah": 250,
    "trigger_bawah": 400,
    "trigger_atas": 600,
    "exit_atas": 800,
    "limit": 5000000,       #per hektare
    "loading": 0.2,
    "batas_luas": 5,        #hektare maksimum per petani
}
DATA_KLAIM = [
    {"id": "K01", "nama": "Pak Budi",  "lahan": "L01", "musim": "2026A", "luas": 2,   "hujan": 300, "polis_aktif": True},
    {"id": "K02", "nama": "Bu Sari",   "lahan": "L02", "musim": "2026A", "luas": 1.5, "hujan": 220, "polis_aktif": True},
    {"id": "K03", "nama": "Pak Joko",  "lahan": "L03", "musim": "2026A", "luas": 3,   "hujan": 700, "polis_aktif": True},
    {"id": "K04", "nama": "Pak Dedi",  "lahan": "L04", "musim": "2026A", "luas": 2,   "hujan": 500, "polis_aktif": True},
    {"id": "K05", "nama": "Bu Rina",   "lahan": "L05", "musim": "2026A", "luas": 2,   "hujan": 310, "polis_aktif": True},
    {"id": "K06", "nama": "Bu Rina",   "lahan": "L05", "musim": "2026A", "luas": 2,   "hujan": 310, "polis_aktif": True},
    {"id": "K07", "nama": "Pak Agus",  "lahan": "L06", "musim": "2026A", "luas": 12,  "hujan": 450, "polis_aktif": True},
    {"id": "K08", "nama": "Bu Wati",   "lahan": "L07", "musim": "2026A", "luas": 1,   "hujan": 0,   "polis_aktif": True},
    {"id": "K09", "nama": "Pak Hasan", "lahan": "L08", "musim": "2026A", "luas": 2,   "hujan": 280, "polis_aktif": False},
    {"id": "K10", "nama": "Pak Tono",  "lahan": "L09", "musim": "2026A", "luas": 1,   "hujan": 820, "polis_aktif": True},
]
