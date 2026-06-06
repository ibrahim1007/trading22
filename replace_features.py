import re

features = [
    ("Sinkron.", "Web dan ponsel Anda, menyatu tanpa jeda."),
    ("Koneksi instan.", "Pasar bergerak, Anda langsung tahu."),
    ("Bebas bergerak.", "Rencanakan di meja. Pantau dari saku."),
    ("Perisai pintar.", "Pengunci rugi otomatis. Dana Anda selalu aman."),
    ("Jurnal yang indah.", "Tinggalkan tabel kuno. Catat emosi trading Anda semudah mengirim pesan."),
    ("Profit murni.", "Tanpa kejutan. Semua biaya tersembunyi dihitung otomatis sebelum Anda memulai."),
    ("Bola salju.", "Target dan modal membesar sendiri, mengikuti pertumbuhan Anda secara otomatis."),
    ("Transparan.", "Ungkap kualitas asli strategi Anda ke akar-akarnya. Tanpa ada yang ditutupi."),
    ("Melihat masa depan.", "Kalkulator pintar. Proyeksikan kekayaan Anda hingga 10 tahun ke depan."),
    ("Kurva hidup.", "Bukan sekadar angka. Lacak detak pergerakan saldo Anda dalam satu grafik."),
    ("Disiplin otomatis.", "Batas harian tercapai? Sistem mengerem paksa emosi Anda di semua layar."),
    ("Satu ruang.", "Akun riil dan prop-firm Anda. Kini tertata sempurna di satu tempat."),
    ("Tumbuh dalam diam.", "Sistem investasi otomatis. Profit Anda menggandakan dirinya, bahkan saat Anda tidur."),
    ("Berkelas.", "Ekspor PDF yang elegan. Pikat investor besar, langsung dari genggaman Anda.")
]

# Create HTML for Basic
basic_html = '                        <ul class="space-y-2.5">\n'
for title, desc in features:
    basic_html += f'''                            <li class="flex items-start gap-2.5 text-[9px] text-slate-600 leading-snug">
                                <i data-lucide="check" class="w-3.5 h-3.5 text-slate-400 shrink-0 mt-0.5 group-hover:text-slate-600 transition-colors duration-300"></i>
                                <div class="flex flex-col">
                                    <span class="font-bold">{title}</span>
                                    <span class="text-[8.5px] opacity-80">{desc}</span>
                                </div>
                            </li>\n'''
basic_html += '                        </ul>'

# Create HTML for Business
business_html = '                        <ul class="space-y-2.5">\n'
for title, desc in features:
    business_html += f'''                            <li class="flex items-start gap-2.5 text-[9px] text-slate-300 leading-snug">
                                <i data-lucide="check" class="w-3.5 h-3.5 text-blue-400 shrink-0 mt-0.5 group-hover:text-blue-300 transition-colors duration-300"></i>
                                <div class="flex flex-col">
                                    <span class="font-bold text-white">{title}</span>
                                    <span class="text-[8.5px] opacity-80">{desc}</span>
                                </div>
                            </li>\n'''
business_html += '                        </ul>'

# Create JS Array
js_features = "                features: [\n"
for title, desc in features:
    js_features += f'                    {{ text: "<div class=\\"flex flex-col\\"><span class=\\"font-bold text-slate-800\\">{title}</span><span class=\\"text-[8.5px] text-slate-500 mt-0.5\\">{desc}</span></div>", type: "check" }},\n'
js_features = js_features.rstrip(',\n') + "\n                ]"

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Basic ul
basic_pattern = re.compile(r'                        <ul class="space-y-2\.5">\n.*?Maksimal 5 eksekusi transaksi harian di tabel rencana trading baru\..*?\n                        </ul>', re.DOTALL)
content = basic_pattern.sub(basic_html, content, 1)

# Replace Business ul
business_pattern = re.compile(r'                        <ul class="space-y-2\.5">\n.*?Bisa melakukan eksekusi unlimited di tabel rencana trading\..*?\n                        </ul>', re.DOTALL)
content = business_pattern.sub(business_html, content, 1)

# Replace JS
js_pattern = re.compile(r'                features: \[\n                    { text: "Bisa melakukan eksekusi unlimited di tabel rencana trading\.", type: "check" }\n                \]', re.DOTALL)
content = js_pattern.sub(js_features, content, 1)

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done replacing.")
