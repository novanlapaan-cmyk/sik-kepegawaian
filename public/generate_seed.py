# Membuat 60 data pegawai contoh -> public/seed-data.js dan pegawai.csv
import random, json, csv, datetime
random.seed(2026)
M = ["Agus","Budi","Dedi","Eko","Fransiskus","Gregorius","Heri","Imanuel","Yohanes","Kristian","Lukas","Markus","Nikolaus","Oktavianus","Petrus","Rudi","Samuel","Theodorus","Yosef","Andreas","Daniel","Elias","Fandi","Joko"]
F = ["Maria","Agnes","Bernadete","Cecilia","Dewi","Elisabeth","Fransiska","Grace","Helena","Imelda","Juliana","Katarina","Lestari","Margaretha","Natalia","Oktaviana","Paulina","Rosalinda","Sri","Theresia","Yuliana","Ayu","Rina","Siti"]
L = ["Nubatonis","Taneo","Boimau","Fanggidae","Manafe","Ndun","Lay","Bessie","Sabuna","Tefa","Amtiran","Kolo","Pello","Rohi","Dethan","Seran","Nenobais","Benu","Messakh","Hutapea","Siahaan","Wijaya","Santoso","Pratama","Kusuma","Haryanto","Nugroho","Leki"]
DEP = {
 "Teknologi Informasi": [("Kepala Divisi TI",14000000),("Software Engineer",9000000),("Network Administrator",7500000),("Staf Helpdesk",5500000)],
 "Keuangan": [("Manajer Keuangan",13000000),("Akuntan",7500000),("Staf Pajak",6000000),("Kasir",5000000)],
 "Sumber Daya Manusia": [("Manajer SDM",13000000),("Staf Rekrutmen",6500000),("Staf Payroll",6000000),("Staf Pelatihan",5800000)],
 "Pemasaran": [("Manajer Pemasaran",12500000),("Content Creator",6000000),("Staf Penjualan",5500000),("Desainer Grafis",6200000)],
 "Operasional": [("Manajer Operasional",12500000),("Supervisor Gudang",7000000),("Staf Logistik",5200000),("Staf Pengadaan",5600000)],
 "Hukum & Umum": [("Kepala Bagian Hukum",12000000),("Staf Legal",7000000),("Staf Administrasi",4800000),("Staf Umum",4500000)],
}
JALAN = ["Jl. El Tari","Jl. Timor Raya","Jl. Frans Seda","Jl. Piet A. Tallo","Jl. W.J. Lalamentik","Jl. Adisucipto","Jl. Perintis Kemerdekaan","Jl. Soeharto"]
KEC = ["Oebobo","Kelapa Lima","Kota Raja","Alak","Maulafa","Kota Lama"]
TMP = ["Kupang","Soe","Atambua","Ende","Ruteng","Kefamenanu","Waingapu","Maumere"]
deps = list(DEP)
rows, used = [], set()
for i in range(60):
    g = "L" if i % 2 == 0 else "P"
    while True:
        n = f"{random.choice(M if g=='L' else F)} {random.choice(L)}"
        if n not in used: used.add(n); break
    dep = deps[i % len(deps)]
    jab, gaji = DEP[dep][0] if (i // len(deps)) == 0 else random.choice(DEP[dep][1:])
    st = random.choices(["Tetap","Kontrak","Magang"], [70,22,8])[0]
    if st == "Magang": gaji = 2500000
    elif st == "Kontrak": gaji = int(gaji * 0.9 / 100000) * 100000
    masuk = datetime.date(random.randint(2012, 2025), random.randint(1, 12), random.randint(1, 28))
    lahir = datetime.date(max(1975, masuk.year - random.randint(22, 38)), random.randint(1, 12), random.randint(1, 28))
    nip = f"{lahir:%Y%m%d}{masuk:%Y%m}{1 if g=='L' else 2}{i+1:03d}"
    em = n.lower().replace(" ", ".") + "@tkd.co.id"
    rows.append(dict(nip=nip, nama=n, jenisKelamin=g, tempatLahir=random.choice(TMP), tanggalLahir=lahir.isoformat(),
        alamat=f"{random.choice(JALAN)} No. {random.randint(1,120)}, Kec. {random.choice(KEC)}, Kota Kupang",
        email=em, telepon="0812" + "".join(random.choice("0123456789") for _ in range(8)),
        departemen=dep, jabatan=jab, status=st, tanggalMasuk=masuk.isoformat(), gajiPokok=gaji))
open("public/seed-data.js","w",encoding="utf-8").write("// Data contoh 60 pegawai (dibuat oleh tools/generate_seed.py)\nexport const SEED = " + json.dumps(rows, ensure_ascii=False, indent=1) + ";\n")
with open("pegawai.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "pegawai dibuat")
