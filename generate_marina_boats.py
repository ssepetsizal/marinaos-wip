import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import date, timedelta
import random

random.seed(42)

# --- Data pools ---
boat_prefixes = ["Mavi", "Deniz", "Rüzgar", "Ege", "Akdeniz", "Yıldız", "Aşk", "Özgür", "Martı", "Dalgıç",
                 "Fırtına", "Ufuk", "Güneş", "Ay", "Nazar", "Liman", "Kaptanın", "Bora", "Poyraz", "Meltem",
                 "Karadeniz", "Boğaz", "Ada", "Koy", "Körfez", "Pelikan", "Yunus", "Balina", "Fok", "Akbaba"]

boat_suffixes = ["Star", "Queen", "Dream", "Spirit", "Breeze", "Lady", "King", "Prince", "Joy", "Glory",
                 "Legend", "Pearl", "Diamond", "Gem", "Wave", "Tide", "Horizon", "Voyage", "Quest", "Arrow",
                 "Wind", "Storm", "Crest", "Bay", "Point", "Light", "Fire", "Moon", "Sun", "Sky"]

english_names = ["Sea Wolf", "Blue Horizon", "Ocean Dancer", "Wind Rider", "Neptune's Call",
                 "Midnight Star", "Aqua Vitae", "Bella Mare", "Casa del Mar", "Dolce Vita",
                 "La Sirène", "Mon Amour", "Liberté", "Serendipity", "Perseverance",
                 "Wanderlust", "Salty Dog", "Happy Hours", "Second Chance", "No Regrets",
                 "Carpe Diem", "Tempest", "Calypso", "Poseidon", "Triton"]

turkish_first_names = ["Ahmet", "Mehmet", "Mustafa", "Ali", "Hasan", "Hüseyin", "İbrahim", "İsmail",
                        "Ömer", "Osman", "Yusuf", "Fatih", "Emre", "Burak", "Serkan", "Murat", "Kemal",
                        "Tamer", "Bülent", "Cem", "Deniz", "Ercan", "Güven", "Haluk", "Koray",
                        "Ayşe", "Fatma", "Zeynep", "Elif", "Merve", "Selin", "Büşra", "Gül",
                        "Hatice", "Kübra", "Leyla", "Meryem", "Neslihan", "Özlem", "Pınar",
                        "Gökhan", "Tolga", "Volkan", "Yiğit", "Zafer", "Sinan", "Rıza", "Berk",
                        "Caner", "Doruk"]

turkish_last_names = ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Yıldız", "Yıldırım", "Öztürk",
                       "Aydın", "Özdemir", "Arslan", "Doğan", "Kılıç", "Aslan", "Çetin", "Koç",
                       "Kurt", "Özkan", "Şimşek", "Erdoğan", "Bulut", "Güneş", "Tunç", "Polat",
                       "Aksoy", "Güler", "Tan", "Karahan", "Soylu", "Demirci", "Akın", "Ekinci",
                       "Kaplan", "Karaca", "Tekin", "Uzun", "Çakır", "Acar", "Güngör", "Duman",
                       "Başaran", "Çavuş", "Erdem", "Gündüz", "Kara", "Sarı", "Toprak", "Uçar",
                       "Vardar", "Zorlu"]

intl_names = [
    ("Andreas", "Müller"), ("Hans", "Schmidt"), ("Luca", "Ferrari"), ("Pierre", "Dubois"),
    ("John", "Smith"), ("Michael", "Johnson"), ("David", "Williams"), ("James", "Brown"),
    ("Nikos", "Papadopoulos"), ("Stavros", "Konstantinou"), ("Vladimir", "Petrov"),
    ("Ivan", "Sokolov"), ("Marco", "Rossi"), ("Giuseppe", "Esposito"), ("Carlos", "García"),
    ("Antonio", "Martínez"), ("François", "Bernard"), ("Jean", "Martin"), ("Robert", "Wilson"),
    ("Thomas", "Taylor")
]

boat_brands_sail = ["Beneteau", "Jeanneau", "Bavaria", "Hallberg-Rassy", "Oyster", "Hanse",
                    "Dufour", "Catalina", "Hunter", "Dehler", "X-Yachts", "Najad", "Swan", "Amel"]

boat_brands_motor = ["Ferretti", "Azimut", "Sunseeker", "Princess", "Pershing", "Galeon",
                     "Fairline", "Riva", "Absolute", "Cranchi", "Prestige", "Sealine",
                     "Bayliner", "Sea Ray", "Chris-Craft", "Cobalt", "Fiart", "Itama"]

hull_materials = ["GRP/Fiber", "Fiber", "Alüminyum", "Çelik", "Ahşap", "Çelik/GRP kompozit"]

insurance_companies = ["Güneş Sigorta", "Allianz Türkiye", "Axa Sigorta", "Mapfre Sigorta",
                        "Zurich Sigorta", "HDI Sigorta", "Generali Sigorta", "QNB Sigorta",
                        "Ergo Sigorta", "Neova Sigorta"]

flag_countries = ["TR", "TR", "TR", "TR", "TR", "TR", "GB", "DE", "IT", "GR", "FR", "NL", "RU", "US", "AT"]

berth_sections = ["A", "B", "C", "D", "E", "F"]

phone_prefixes_tr = ["0530", "0531", "0532", "0533", "0534", "0535", "0536", "0537", "0538", "0539",
                      "0541", "0542", "0543", "0544", "0545", "0546", "0547", "0548", "0549",
                      "0551", "0552", "0553", "0554", "0555"]


def random_boat_name():
    r = random.random()
    if r < 0.5:
        return random.choice(boat_prefixes) + " " + random.choice(boat_suffixes)
    elif r < 0.75:
        return random.choice(english_names)
    else:
        suffix = random.choice(boat_suffixes)
        num = random.randint(1, 4)
        return f"{suffix} {['I','II','III','IV'][num-1]}"


def random_owner():
    if random.random() < 0.75:
        fn = random.choice(turkish_first_names)
        ln = random.choice(turkish_last_names)
    else:
        fn, ln = random.choice(intl_names)
    return fn, ln


def make_email(first, last):
    domains = ["gmail.com", "hotmail.com", "yahoo.com", "outlook.com", "icloud.com", "yandex.com"]
    sep = random.choice([".", "_", ""])
    num = "" if random.random() < 0.5 else str(random.randint(1, 99))
    local = f"{first.lower().replace('ı','i').replace('ğ','g').replace('ş','s').replace('ç','c').replace('ü','u').replace('ö','o').replace('İ','i')}{sep}{last.lower().replace('ı','i').replace('ğ','g').replace('ş','s').replace('ç','c').replace('ü','u').replace('ö','o')}{num}"
    return f"{local}@{random.choice(domains)}"


def make_phone():
    prefix = random.choice(phone_prefixes_tr)
    rest = "".join([str(random.randint(0, 9)) for _ in range(7)])
    return f"{prefix} {rest[:3]} {rest[3:]}"


def make_emergency_phone():
    return make_phone()


def meters_to_feet(m):
    return round(m * 3.28084, 1)


def random_length():
    t = random.random()
    if t < 0.3:
        return round(random.uniform(7.5, 11.9), 1)
    elif t < 0.6:
        return round(random.uniform(12.0, 17.9), 1)
    elif t < 0.85:
        return round(random.uniform(18.0, 25.9), 1)
    else:
        return round(random.uniform(26.0, 45.0), 1)


def beam_from_length(l):
    ratio = random.uniform(0.28, 0.35)
    return round(l * ratio, 1)


def draft_from_type(boat_type, l):
    if boat_type == "Yelkenli":
        return round(random.uniform(1.5, min(3.5, l * 0.18)), 2)
    else:
        return round(random.uniform(0.8, min(2.2, l * 0.12)), 2)


def random_year():
    return random.randint(1985, 2024)


def add_months(d, months):
    m = d.month - 1 + months
    return date(d.year + m // 12, m % 12 + 1, 1)

def random_contract_dates():
    start_year = random.randint(2021, 2026)
    start_month = random.randint(1, 12)
    start = date(start_year, start_month, 1)
    duration_months = random.choice([6, 12, 12, 12, 24, 36])
    end = add_months(start, duration_months) - timedelta(days=1)
    return start.strftime("%d.%m.%Y"), end.strftime("%d.%m.%Y")


def random_insurance_expiry():
    year = random.randint(2025, 2028)
    month = random.randint(1, 12)
    return date(year, month, random.randint(1, 28)).strftime("%d.%m.%Y")


def vhf_channel():
    channels = [16, 9, 10, 11, 12, 67, 68, 69, 71, 72, 73, 77]
    return random.choice(channels)


# --- Generate 150 boats ---
boats = []
used_berths = set()
used_reg = set()

for i in range(1, 151):
    boat_type = "Yelkenli" if random.random() < 0.45 else "Motor"
    length_m = random_length()
    length_ft = meters_to_feet(length_m)
    beam_m = beam_from_length(length_m)
    draft_m = draft_from_type(boat_type, length_m)
    fn, ln = random_owner()
    owner = f"{fn} {ln}"
    email = make_email(fn, ln)
    phone = make_phone()
    emg_contact_name = f"{random.choice(turkish_first_names)} {random.choice(turkish_last_names)}"
    emg_phone = make_emergency_phone()
    flag = random.choice(flag_countries)

    # Registration number unique
    while True:
        reg = f"{random.choice(['TUR','IST','IZM','ANT','BOD','MRM','CES'])}-{random.randint(1000,9999)}-{random.randint(10,99)}"
        if reg not in used_reg:
            used_reg.add(reg)
            break

    # Berth unique
    while True:
        section = random.choice(berth_sections)
        num = random.randint(1, 60)
        berth = f"{section}-{num:02d}"
        if berth not in used_berths:
            used_berths.add(berth)
            break

    brand = random.choice(boat_brands_sail) if boat_type == "Yelkenli" else random.choice(boat_brands_motor)
    hull = random.choice(hull_materials)
    year_built = random_year()
    contract_start, contract_end = random_contract_dates()
    ins_company = random.choice(insurance_companies)
    ins_expiry = random_insurance_expiry()
    vhf = vhf_channel()

    # Boat name
    boat_name = random_boat_name()

    # Max displacement (rough estimate tonnes)
    displacement = round(length_m ** 2.8 * 0.003 + random.uniform(-0.5, 0.5), 1)
    if displacement < 1:
        displacement = round(random.uniform(1.0, 3.0), 1)

    # Max persons
    max_persons = max(4, int(length_m * 0.7) + random.randint(-2, 4))

    # Notes
    notes_pool = [
        "Yıllık abonelik", "Kış bekçisi var", "Su/elektrik aboneliği dahil",
        "Lifetim üye", "Geçici yanaşma", "Proje tekne", "Tamir bekliyor",
        "Sezonluk kiralık", "Özel bakım sözleşmesi", "VIP müşteri",
        "Uzun dönem sözleşme", "", "", "", ""
    ]
    note = random.choice(notes_pool) or ""

    boats.append({
        "No": i,
        "Tekne Adı": boat_name,
        "Tip": boat_type,
        "Marka/Model": brand,
        "Yıl": year_built,
        "Boy (m)": length_m,
        "Boy (ft)": length_ft,
        "Genişlik (m)": beam_m,
        "Draft / Su Kesimi (m)": draft_m,
        "Tekne Kabuğu": hull,
        "Bayrak/Sicil": flag,
        "Tescil No": reg,
        "İskele / Ponte": berth,
        "Tekne Sahibi / Sorumlusu": owner,
        "E-posta": email,
        "Telefon": phone,
        "Acil Durum İrtibat Kişisi": emg_contact_name,
        "Acil Durum Telefonu": emg_phone,
        "Sözleşme Başlangıcı": contract_start,
        "Sözleşme Bitişi": contract_end,
        "Sigorta Şirketi": ins_company,
        "Sigorta Son Kullanma": ins_expiry,
        "VHF Kanal": vhf,
        "Max Kişi": max_persons,
        "Notlar": note,
    })

# --- Build Excel ---
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Tekne Listesi"

# Colors
header_fill = PatternFill("solid", start_color="1B3A5C")
alt_fill    = PatternFill("solid", start_color="EBF2FA")
white_fill  = PatternFill("solid", start_color="FFFFFF")

header_font  = Font(name="Arial", bold=True, color="FFFFFF", size=10)
data_font    = Font(name="Arial", size=9)
title_font   = Font(name="Arial", bold=True, size=14, color="1B3A5C")

center_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_align   = Alignment(horizontal="left",   vertical="center", wrap_text=True)

thin = Side(style="thin", color="C0CDD8")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

# Title row
ws.merge_cells("A1:Y1")
ws["A1"] = "MARINA YÖNETİM SİSTEMİ — TEKNE VE MÜŞTERİ LİSTESİ"
ws["A1"].font = title_font
ws["A1"].alignment = center_align
ws["A1"].fill = PatternFill("solid", start_color="EBF2FA")
ws.row_dimensions[1].height = 28

# Subtitle
ws.merge_cells("A2:Y2")
ws["A2"] = f"Oluşturulma: 29.04.2026  |  Toplam Kayıt: 150 Tekne"
ws["A2"].font = Font(name="Arial", italic=True, size=9, color="5A7A9B")
ws["A2"].alignment = center_align
ws.row_dimensions[2].height = 16

# Headers row
headers = list(boats[0].keys())
ws.row_dimensions[3].height = 40
for col_idx, h in enumerate(headers, 1):
    cell = ws.cell(row=3, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_align
    cell.border = border

# Data rows
for row_idx, boat in enumerate(boats, 4):
    fill = alt_fill if row_idx % 2 == 0 else white_fill
    for col_idx, key in enumerate(headers, 1):
        cell = ws.cell(row=row_idx, column=col_idx, value=boat[key])
        cell.font = data_font
        cell.fill = fill
        cell.border = border
        if col_idx in (1, 3, 5, 6, 7, 8, 9, 13, 22, 23, 24):
            cell.alignment = center_align
        else:
            cell.alignment = left_align

# Column widths
col_widths = {
    "A": 5,   # No
    "B": 22,  # Tekne Adı
    "C": 11,  # Tip
    "D": 16,  # Marka
    "E": 7,   # Yıl
    "F": 9,   # Boy m
    "G": 9,   # Boy ft
    "H": 12,  # Genişlik
    "I": 16,  # Draft
    "J": 16,  # Kabuğu
    "K": 10,  # Bayrak
    "L": 18,  # Tescil
    "M": 12,  # İskele
    "N": 24,  # Sahip
    "O": 28,  # E-posta
    "P": 18,  # Telefon
    "Q": 26,  # Acil İrtibat
    "R": 18,  # Acil Tel
    "S": 16,  # Sözleşme Başlangıç
    "T": 14,  # Sözleşme Bitiş
    "U": 20,  # Sigorta Şirketi
    "V": 16,  # Sigorta Bitiş
    "W": 10,  # VHF
    "X": 10,  # Max Kişi
    "Y": 22,  # Notlar
}
for col_letter, width in col_widths.items():
    ws.column_dimensions[col_letter].width = width

# Freeze panes (freeze header rows + keep No/Tekne columns)
ws.freeze_panes = "C4"

# Summary sheet
ws2 = wb.create_sheet("Özet İstatistikler")
ws2["A1"] = "Marina Özet İstatistikleri"
ws2["A1"].font = Font(name="Arial", bold=True, size=13, color="1B3A5C")
ws2.merge_cells("A1:D1")
ws2["A1"].alignment = center_align

summary_labels = [
    ("Toplam Tekne Sayısı", "=COUNTA('Tekne Listesi'!B4:B153)"),
    ("Yelkenli Sayısı",     "=COUNTIF('Tekne Listesi'!C4:C153,\"Yelkenli\")"),
    ("Motor Tekne Sayısı",  "=COUNTIF('Tekne Listesi'!C4:C153,\"Motor\")"),
    ("Ortalama Boy (m)",    "=ROUND(AVERAGE('Tekne Listesi'!F4:F153),1)"),
    ("En Uzun Tekne (m)",   "=MAX('Tekne Listesi'!F4:F153)"),
    ("En Kısa Tekne (m)",   "=MIN('Tekne Listesi'!F4:F153)"),
    ("Türk Bayraklı",       "=COUNTIF('Tekne Listesi'!K4:K153,\"TR\")"),
    ("Yabancı Bayraklı",    "=COUNTIF('Tekne Listesi'!K4:K153,\"<>TR\")"),
]

for row_i, (lbl, formula) in enumerate(summary_labels, 3):
    ws2.cell(row=row_i, column=1, value=lbl).font = Font(name="Arial", bold=True, size=10)
    ws2.cell(row=row_i, column=1).fill = PatternFill("solid", start_color="EBF2FA")
    ws2.cell(row=row_i, column=1).alignment = left_align
    ws2.cell(row=row_i, column=1).border = border
    ws2.cell(row=row_i, column=2, value=formula).font = Font(name="Arial", size=10)
    ws2.cell(row=row_i, column=2).alignment = center_align
    ws2.cell(row=row_i, column=2).border = border

ws2.column_dimensions["A"].width = 26
ws2.column_dimensions["B"].width = 14

wb.save(r"C:\Users\CARDINAL\Desktop\MarinaOS_WIP\marina_tekne_listesi.xlsx")
print("Saved.")
