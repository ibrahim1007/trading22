import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Apple Toast HTML and CSS
toast_html = """
    <!-- Apple Style Toast Notification -->
    <div id="apple-toast" class="fixed top-10 left-1/2 -translate-x-1/2 z-[999] transition-all duration-500 transform -translate-y-10 opacity-0 pointer-events-none flex items-center justify-center">
        <div class="bg-white/70 backdrop-blur-3xl shadow-[0_8px_30px_rgb(0,0,0,0.12)] border border-white/50 px-6 py-3.5 rounded-full flex items-center gap-3 max-w-sm w-full mx-4">
            <div id="toast-icon" class="w-6 h-6 rounded-full flex items-center justify-center shrink-0"></div>
            <p id="toast-message" class="text-sm font-medium text-slate-800 text-center flex-1"></p>
        </div>
    </div>
"""
if "apple-toast" not in content:
    content = content.replace("</body>", toast_html + "\n</body>")

# 2. Add Toast JS function
toast_js = """
        // ---------------- APPLE TOAST LOGIC ----------------
        window.showAppleToast = function(message, type = 'error') {
            const toast = document.getElementById('apple-toast');
            const toastMsg = document.getElementById('toast-message');
            const toastIcon = document.getElementById('toast-icon');
            
            toastMsg.textContent = message;
            
            if (type === 'error') {
                toastIcon.innerHTML = '<i data-lucide="alert-circle" class="w-4 h-4 text-rose-500"></i>';
                toastIcon.className = 'w-6 h-6 rounded-full bg-rose-100 flex items-center justify-center shrink-0';
            } else if (type === 'success') {
                toastIcon.innerHTML = '<i data-lucide="check-circle-2" class="w-4 h-4 text-emerald-500"></i>';
                toastIcon.className = 'w-6 h-6 rounded-full bg-emerald-100 flex items-center justify-center shrink-0';
            } else {
                toastIcon.innerHTML = '<i data-lucide="info" class="w-4 h-4 text-blue-500"></i>';
                toastIcon.className = 'w-6 h-6 rounded-full bg-blue-100 flex items-center justify-center shrink-0';
            }
            
            lucide.createIcons();
            
            toast.classList.remove('-translate-y-10', 'opacity-0');
            toast.classList.add('translate-y-0', 'opacity-100');
            
            setTimeout(() => {
                toast.classList.remove('translate-y-0', 'opacity-100');
                toast.classList.add('-translate-y-10', 'opacity-0');
            }, 3500);
        }
"""
if "showAppleToast" not in content:
    js_insert_pos = content.find('        // ---------------- MODAL & POP-UP LOGIC ----------------')
    content = content[:js_insert_pos] + toast_js + "\n" + content[js_insert_pos:]

# 3. Replace alerts
content = content.replace("alert(label + \" tersalin: \" + text);", "showAppleToast(label + \" tersalin!\", 'success');")
content = content.replace("alert(\"Silakan pilih metode pembayaran terlebih dahulu.\");", "showAppleToast(\"Silakan pilih metode pembayaran terlebih dahulu.\", 'error');")
content = content.replace("alert(\"Lisensi \" + pkgName + \" Anda telah aktif! Terima kasih.\");", "showAppleToast(\"Lisensi \" + pkgName + \" Anda telah aktif!\", 'success');")
content = content.replace("alert(\"Mesin PDF belum termuat sempurna, coba lagi.\");", "showAppleToast(\"Mesin PDF belum termuat sempurna, coba lagi.\", 'error');")
content = content.replace("alert(\"Tidak ada riwayat invois untuk diunduh.\");", "showAppleToast(\"Tidak ada riwayat invois untuk diunduh.\", 'error');")

# 4. Make Modals Apple Glassmorphism

# 4a. payment-modal-content
# Currently: bg-white w-full max-w-3xl lg:max-w-5xl xl:max-w-[75rem] rounded-none shadow-2xl relative
# Change bg-white to bg-white/70 backdrop-blur-2xl border border-white/50
content = re.sub(
    r'class="apple-content bg-white w-full max-w-3xl lg:max-w-5xl xl:max-w-\[75rem\]',
    r'class="apple-content bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-3xl lg:max-w-5xl xl:max-w-[75rem]',
    content
)
# Left side of payment-modal is bg-slate-50
content = re.sub(
    r'bg-slate-50 p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-slate-200 overflow-y-auto custom-scrollbar max-h-\[90vh\]',
    r'bg-slate-50/50 backdrop-blur-lg p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-white/40 overflow-y-auto custom-scrollbar max-h-[90vh]',
    content
)
# Right side of payment-modal is bg-white
content = re.sub(
    r'bg-white p-5 sm:p-6 md:p-8 flex flex-col relative pt-6 md:pt-8 overflow-y-auto custom-scrollbar max-h-\[90vh\]',
    r'bg-white/40 backdrop-blur-lg p-5 sm:p-6 md:p-8 flex flex-col relative pt-6 md:pt-8 overflow-y-auto custom-scrollbar max-h-[90vh]',
    content
)

# 4b. payment-instruction-content
# Currently: class="apple-content bg-white w-full max-w-lg rounded-none shadow-2xl relative transform
content = re.sub(
    r'class="apple-content bg-white w-full max-w-lg rounded-none',
    r'class="apple-content bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-lg rounded-none',
    content
)

# 4c. tnc-modal-content
# Currently: class="bg-white w-full max-w-2xl rounded-[2rem] shadow-2xl relative
content = re.sub(
    r'class="bg-white w-full max-w-2xl rounded-\[2rem\] shadow-2xl relative transform scale-95',
    r'class="bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-2xl rounded-[2rem] shadow-2xl relative transform scale-95',
    content
)

# 4d. sales-modal-content
# Currently: class="bg-white w-full max-w-sm rounded-[2.5rem] shadow-2xl p-8 text-center relative
content = re.sub(
    r'class="bg-white w-full max-w-sm rounded-\[2\.5rem\] shadow-2xl p-8 text-center relative',
    r'class="bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-sm rounded-[2.5rem] shadow-2xl p-8 text-center relative',
    content
)


with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated alerts to toasts and applied glassmorphism.")
