import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

new_modal_html = """    <!-- 1B. POP-UP INSTRUKSI PEMBAYARAN -->
    <div id="payment-instruction-modal" class="fixed inset-0 z-[110] hidden items-center justify-center p-4 sm:p-6 bg-gray-900/60 backdrop-blur-sm transition-opacity duration-300 opacity-0">
        <div class="apple-content bg-white w-full max-w-lg rounded-none shadow-2xl relative transform translate-y-6 opacity-0 transition-all duration-300 flex flex-col overflow-hidden" id="payment-instruction-content">
            
            <!-- Timer Bar -->
            <div class="bg-amber-50 border-b border-amber-200 p-3 md:p-4 flex items-center justify-center gap-2">
                <i data-lucide="clock" class="w-4 h-4 md:w-5 md:h-5 text-amber-600"></i>
                <span class="text-[10px] md:text-xs font-medium text-amber-800 uppercase tracking-widest">Selesaikan pembayaran dalam</span>
                <span id="payment-countdown" class="text-xs md:text-sm font-bold text-amber-900 font-mono">23:59:59</span>
            </div>

            <div class="bg-slate-50 p-5 md:p-6 border-b border-slate-200 text-center relative">
                <button onclick="closePaymentInstructionModal()" class="absolute top-4 right-4 w-7 h-7 md:w-8 md:h-8 bg-white hover:bg-gray-100 rounded-none flex items-center justify-center text-gray-500 transition-colors border border-slate-200 focus:outline-none shadow-sm">
                    <i data-lucide="x" class="w-3.5 h-3.5 md:w-4 md:h-4"></i>
                </button>
                <h3 class="text-lg md:text-xl font-bold text-gray-900 mb-1.5">Instruksi Pembayaran</h3>
                <p id="instr-order-id" class="text-[10px] md:text-xs font-mono text-slate-500 uppercase tracking-widest">Order ID: #INV-</p>
            </div>
            
            <div class="p-5 md:p-6 overflow-y-auto max-h-[60vh] custom-scrollbar">
                
                <!-- Total Amount -->
                <div class="bg-white border border-slate-200 rounded-none p-4 md:p-5 mb-5 shadow-sm flex flex-col items-center justify-center group relative">
                    <p class="text-[9px] md:text-[10px] font-bold text-slate-400 uppercase tracking-widest mb-1.5 text-center">Total Pembayaran</p>
                    <div class="flex items-center justify-center gap-3 w-full relative">
                        <p id="instr-total" class="text-2xl md:text-3xl font-bold text-black text-center tracking-tight">Rp 54.390</p>
                        <button class="text-slate-400 hover:text-black transition-colors" title="Salin Nominal" onclick="copyToClipboard('instr-total', 'Nominal')">
                            <i data-lucide="copy" class="w-4 h-4 md:w-5 md:h-5"></i>
                        </button>
                    </div>
                </div>
                
                <!-- Details -->
                <div class="space-y-4 md:space-y-5 mb-6 bg-slate-50 border border-slate-200 p-4 md:p-5 rounded-none">
                    <div class="flex flex-col md:flex-row md:justify-between md:items-center gap-1 md:gap-4 border-b border-slate-200 pb-3 md:pb-4">
                        <p class="text-[10px] font-bold text-slate-500 uppercase tracking-widest">Metode</p>
                        <p id="instr-method-name" class="text-xs md:text-sm font-bold text-slate-900">BCA Virtual Account</p>
                    </div>
                    <div class="flex flex-col md:flex-row md:justify-between md:items-center gap-1 md:gap-4 border-b border-slate-200 pb-3 md:pb-4">
                        <p class="text-[10px] font-bold text-slate-500 uppercase tracking-widest">Atas Nama</p>
                        <p id="instr-account-name" class="text-xs md:text-sm font-bold text-slate-900">PT LEODRA FINANSIAL</p>
                    </div>
                    <div class="flex flex-col md:flex-row md:justify-between md:items-center gap-2 md:gap-4 pt-1">
                        <p class="text-[10px] font-bold text-slate-500 uppercase tracking-widest mt-1">No. Rekening / VA</p>
                        <div class="flex items-center gap-3 bg-white border border-slate-300 px-3 md:px-4 py-2 md:py-2.5 rounded-none">
                            <p id="instr-account-num" class="text-sm md:text-base font-mono font-bold text-black tracking-wider">8273 6619 2201</p>
                            <button class="text-slate-400 hover:text-black transition-colors" title="Salin VA" onclick="copyToClipboard('instr-account-num', 'Nomor Rekening')">
                                <i data-lucide="copy" class="w-4 h-4 md:w-5 md:h-5"></i>
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Cara Pembayaran Accordion -->
                <div class="mb-6">
                    <h4 class="text-xs md:text-sm font-bold text-slate-800 mb-3 border-b border-slate-200 pb-2">Cara Pembayaran</h4>
                    <ul class="text-[11px] md:text-xs text-slate-600 space-y-2.5 list-decimal list-inside px-1">
                        <li>Buka aplikasi Mobile Banking / Internet Banking / ATM.</li>
                        <li>Pilih menu <strong class="text-slate-800">Transfer</strong> &gt; <strong class="text-slate-800">Virtual Account</strong>.</li>
                        <li>Masukkan Nomor Rekening / VA yang tertera di atas.</li>
                        <li>Pastikan nama penerima adalah <strong class="text-slate-800">PT LEODRA FINANSIAL</strong> dan nominal tagihan sesuai.</li>
                        <li>Selesaikan transaksi dan simpan bukti pembayaran.</li>
                    </ul>
                </div>

                <button onclick="confirmSubscriptionPayment(this)" class="w-full py-3.5 md:py-4 bg-black text-white hover:bg-gray-800 rounded-none font-bold text-[10px] md:text-xs uppercase tracking-widest transition-colors shadow-md flex justify-center items-center gap-2 group">
                    <span>Cek Status Pembayaran</span> <i data-lucide="refresh-cw" class="w-3.5 h-3.5 md:w-4 md:h-4 group-hover:rotate-180 transition-transform duration-500"></i>
                </button>
                <p class="text-[9px] md:text-[10px] text-center text-slate-400 mt-3 md:mt-4 leading-relaxed">Pembayaran akan dikonfirmasi otomatis dalam 1-5 menit setelah transfer berhasil.</p>
            </div>
        </div>
    </div>"""

# Replace the old modal block
modal_start = content.find('    <!-- 1B. POP-UP INSTRUKSI PEMBAYARAN -->')
modal_end = content.find('    <!-- 2. POP-UP HUBUNGI SALES (Apple Minimalist) -->')
if modal_start != -1 and modal_end != -1:
    content = content[:modal_start] + new_modal_html + "\n\n" + content[modal_end:]

# Add JS functions
js_code = """
        // ---------------- TIMER & UTILS LOGIC ----------------
        let countdownInterval;
        
        window.startPaymentCountdown = function() {
            clearInterval(countdownInterval);
            let time = 24 * 60 * 60; // 24 hours in seconds
            const timerEl = document.getElementById('payment-countdown');
            
            countdownInterval = setInterval(() => {
                time--;
                if (time < 0) {
                    clearInterval(countdownInterval);
                    timerEl.textContent = "WAKTU HABIS";
                    return;
                }
                const h = Math.floor(time / 3600).toString().padStart(2, '0');
                const m = Math.floor((time % 3600) / 60).toString().padStart(2, '0');
                const s = (time % 60).toString().padStart(2, '0');
                timerEl.textContent = h + ":" + m + ":" + s;
            }, 1000);
        }

        window.copyToClipboard = function(elementId, label) {
            let text = document.getElementById(elementId).textContent;
            // Clean up Rp and dots if copying total
            if (label === 'Nominal') {
                text = text.replace('Rp', '').replace(/\./g, '').trim();
            } else if (label === 'Nomor Rekening') {
                text = text.replace(/\s/g, '').trim();
            }
            
            navigator.clipboard.writeText(text).then(() => {
                alert(label + " tersalin: " + text);
            }).catch(err => {
                console.error('Gagal menyalin text: ', err);
            });
        }
"""

js_insert_pos = content.find('        // ---------------- MODAL & POP-UP LOGIC ----------------')
if js_insert_pos != -1:
    content = content[:js_insert_pos] + js_code + "\n" + content[js_insert_pos:]

# Update the modal open function to set random Order ID and start timer
process_payment_pos = content.find('window.processSubscriptionPayment = function() {')

# We need to insert order ID logic in processSubscriptionPayment
order_logic = """
            // Generate Random Order ID
            const orderIdStr = 'INV-' + Math.floor(Math.random() * 1000000000);
            const orderIdEl = document.getElementById('instr-order-id');
            if(orderIdEl) orderIdEl.textContent = 'Order ID: #' + orderIdStr;
            
            startPaymentCountdown();
"""

insert_after = '            const instructionAccountName = document.getElementById(\'instr-account-name\');'
insert_idx = content.find(insert_after) + len(insert_after)

content = content[:insert_idx] + "\n" + order_logic + content[insert_idx:]

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated instruction modal.")
