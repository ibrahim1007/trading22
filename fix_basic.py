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

basic_html = '                        <ul class="space-y-2.5">\n'
for title, desc in features:
    basic_html += f'''                            <li class="flex items-start gap-2.5 text-[9px] text-slate-600 leading-snug">
                                <i data-lucide="check" class="w-3.5 h-3.5 text-slate-400 shrink-0 mt-0.5 group-hover:text-slate-600 transition-colors duration-300"></i>
                                <div class="flex flex-col">
                                    <span class="font-bold text-slate-800">{title}</span>
                                    <span class="text-[8.5px] opacity-80">{desc}</span>
                                </div>
                            </li>\n'''
basic_html += '                        </ul>'

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# The basic block starts after "Fitur Termasuk:" and ends at the first </ul>
basic_start_idx = content.find('<p class="text-[8px] font-bold text-slate-800 tracking-widest uppercase mb-3 opacity-80 group-hover:text-black transition-colors duration-300">Fitur Termasuk:</p>')
if basic_start_idx != -1:
    ul_start = content.find('<ul class="space-y-2.5">', basic_start_idx)
    ul_end = content.find('</ul>', ul_start) + len('</ul>')
    content = content[:ul_start] + basic_html + content[ul_end:]

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed basic block.")
