import re

free_item = '''                            <li class="flex items-start gap-2.5 text-[9px] text-slate-600 leading-snug">
                                <i data-lucide="check" class="w-3.5 h-3.5 text-slate-400 shrink-0 mt-0.5 group-hover:text-slate-600 transition-colors duration-300"></i>
                                <div class="flex flex-col">
                                    <span class="font-bold text-slate-800">Batas Harian.</span>
                                    <span class="text-[8.5px] opacity-80">Maksimal 5 eksekusi transaksi harian untuk rencana trading baru Anda.</span>
                                </div>
                            </li>\n'''

business_item = '''                            <li class="flex items-start gap-2.5 text-[9px] text-slate-300 leading-snug">
                                <i data-lucide="check" class="w-3.5 h-3.5 text-blue-400 shrink-0 mt-0.5 group-hover:text-blue-300 transition-colors duration-300"></i>
                                <div class="flex flex-col">
                                    <span class="font-bold text-white">Eksekusi Tanpa Batas.</span>
                                    <span class="text-[8.5px] opacity-80">Kebebasan penuh. Eksekusi tak terbatas di seluruh tabel rencana trading.</span>
                                </div>
                            </li>\n'''

js_item = '                    { text: "<div class=\\"flex flex-col\\"><span class=\\"font-bold text-slate-800\\">Eksekusi Tanpa Batas.</span><span class=\\"text-[8.5px] text-slate-500 mt-0.5\\">Kebebasan penuh. Eksekusi tak terbatas di seluruh tabel rencana trading.</span></div>", type: "check" },\n'

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Insert Free Item
# Find the first <ul> after the "Fitur Termasuk:" in the Basic block
basic_start = content.find('Fitur Termasuk:</p>')
ul_basic = content.find('<ul class="space-y-2.5">', basic_start)
if ul_basic != -1:
    ul_basic += len('<ul class="space-y-2.5">\n')
    content = content[:ul_basic] + free_item + content[ul_basic:]

# 2. Insert Business Item
# Find the second <ul> after "Fitur Termasuk:" in the Business block
business_start = content.find('Fitur Termasuk:</p>', ul_basic)
ul_business = content.find('<ul class="space-y-2.5">', business_start)
if ul_business != -1:
    ul_business += len('<ul class="space-y-2.5">\n')
    content = content[:ul_business] + business_item + content[ul_business:]

# 3. Insert JS Item
features_start = content.find('features: [')
if features_start != -1:
    features_start += len('features: [\n')
    content = content[:features_start] + js_item + content[features_start:]

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added top features.")
