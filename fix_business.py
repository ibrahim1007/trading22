import re

business_html = """                <!-- Paket Business (Aktif) -->
                <div class="bg-gradient-to-b from-slate-900 to-black rounded-xl p-5 lg:p-6 lg:pt-8 border border-slate-800 flex flex-col relative transition-all duration-500 shadow-2xl z-10 hover:-translate-y-2 hover:shadow-[0_20px_50px_rgba(0,0,0,0.5)] hover:border-slate-600 group">
                    <div class="absolute inset-0 bg-gradient-to-br from-blue-500/5 to-purple-500/5 opacity-0 group-hover:opacity-100 transition-opacity duration-500 rounded-xl pointer-events-none"></div>
                    <div class="flex justify-between items-start mb-1 mt-2 relative z-10">
                        <h3 class="text-lg font-semibold text-white">Business</h3>
                    </div>
                    <p class="text-slate-400 text-[9px] leading-relaxed mb-5 h-10 pr-2 relative z-10">Performa tanpa batas. Dirancang khusus untuk trader profesional yang membutuhkan akurasi tinggi dan analitik multi-dimensi.</p>
                    <div class="mb-5 relative z-10">
                        <span class="text-2xl font-bold tracking-tight text-white group-hover:text-blue-50 transition-colors duration-300">Rp 49.000</span>
                        <span class="text-slate-400 font-medium text-[9px]">/bln</span>
                    </div>
                    
                    <button onclick="openPaymentModal('business')" class="w-full py-3 px-4 bg-white text-slate-900 hover:bg-gray-100 rounded-lg font-bold text-[9px] tracking-widest uppercase transition-transform active:scale-95 mb-6 shadow-[0_0_15px_rgba(255,255,255,0.1)] relative z-10 group-hover:shadow-[0_0_20px_rgba(255,255,255,0.2)]">
                        Perpanjang Paket
                    </button>

                    <div class="flex-1 relative z-10">
                        <p class="text-[8px] font-bold text-slate-300 tracking-widest uppercase mb-3 opacity-80 group-hover:text-white transition-colors duration-300">Fitur Termasuk:</p>
"""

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

ul_html = '                        <ul class="space-y-2.5">\n'
for title, desc in features:
    ul_html += f'''                            <li class="flex items-start gap-2.5 text-[9px] text-slate-300 leading-snug">
                                <i data-lucide="check" class="w-3.5 h-3.5 text-blue-400 shrink-0 mt-0.5 group-hover:text-blue-300 transition-colors duration-300"></i>
                                <div class="flex flex-col">
                                    <span class="font-bold text-white">{title}</span>
                                    <span class="text-[8.5px] opacity-80">{desc}</span>
                                </div>
                            </li>\n'''
ul_html += '                        </ul>\n                    </div>\n                </div>\n'

full_business = business_html + ul_html

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Insert before "<!-- Paket Enterprise (Coming Soon) -->"
insert_pos = content.find('                <!-- Paket Enterprise (Coming Soon) -->')
if insert_pos != -1:
    content = content[:insert_pos] + full_business + "\n" + content[insert_pos:]

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Restored Business block.")
