import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove Pusat Bantuan block
block1_start = content.find('<!-- 4. PUSAT BANTUAN & TIKET UMUM -->')
block1_end = content.find('</button>\n            </div>', block1_start) + len('</button>\n            </div>')
if block1_start != -1 and block1_end != -1:
    content = content[:block1_start] + content[block1_end:]

# 2. Remove footer button
footer_btn_start = content.find('<button onclick="openSupportModal()"')
footer_btn_end = content.find('</button>', footer_btn_start) + len('</button>')
if footer_btn_start != -1 and footer_btn_end != -1:
    content = content[:footer_btn_start] + content[footer_btn_end:]

# 3. Remove Support Modal and Toast
modal_start = content.find('<!-- 4. POP-UP TIKET & BANTUAN')
modal_end = content.find('    <div id="toast-notification"')
if modal_end != -1:
    modal_end = content.find('</div>', modal_end + 35) + len('</div>')
else:
    modal_end = content.find('</div>\n    </div>\n    </div>', modal_start) # fallback
if modal_start != -1 and modal_end != -1:
    content = content[:modal_start] + content[modal_end:]

# 4. Remove renderTickets call
content = content.replace('            renderTickets();\n', '')

# 5. Remove LOGIKA SUPPORT
js_start = content.find('// ==========================================\n        // LOGIKA SUPPORT / TIKETING HELPDESK')
js_end = content.find('        // Tutup modal klik diluar area')
if js_start != -1 and js_end != -1:
    content = content[:js_start] + content[js_end:]

# 6. Remove variables in window.onclick
content = content.replace("            const supportModal = document.getElementById('support-modal');\n", "")
content = content.replace("            if (event.target === supportModal) { closeSupportModal(); }\n", "")

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Support sections removed.")
