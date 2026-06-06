import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove backdrop-blur from ALL overlays
content = re.sub(r'backdrop-blur-sm', '', content)
content = re.sub(r'backdrop-blur-md', '', content)
content = re.sub(r'backdrop-blur-lg', '', content)
content = re.sub(r'backdrop-blur-xl', '', content)
content = re.sub(r'backdrop-blur-2xl', '', content)
content = re.sub(r'backdrop-blur-3xl', '', content)

# 2. Revert modal backgrounds to solid white (no transparency) for max performance
# payment-modal-content
content = re.sub(
    r'bg-white/95 border border-white/50 w-full',
    r'bg-white w-full',
    content
)
# tnc-modal-content, sales-modal-content, payment-instruction-content
content = re.sub(
    r'bg-white/95 border border-white/50 w-full',
    r'bg-white w-full',
    content
)

# 3. Clean up the internal columns for payment-modal
# Left side
content = re.sub(
    r'bg-slate-50/80 p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-white/40',
    r'bg-slate-50 p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-slate-200',
    content
)
# Right side
content = re.sub(
    r'bg-transparent p-5 sm:p-6 md:p-8 flex flex-col',
    r'bg-white p-5 sm:p-6 md:p-8 flex flex-col',
    content
)

# 4. Replace transition-all with specific transitions to prevent layout thrashing
content = re.sub(
    r'transition-all duration-300',
    r'transition-[opacity,transform] duration-300 ease-out',
    content
)

# 5. Toast notification background (if it has /95)
content = re.sub(
    r'bg-white/95 shadow-\[0_8px_30px_rgb\(0,0,0,0\.12\)\]',
    r'bg-white shadow-xl',
    content
)

# 6. Change dark overlays to be slightly darker since there's no blur now
content = re.sub(r'bg-gray-900/60', r'bg-gray-900/70', content)
content = re.sub(r'bg-gray-900/50', r'bg-gray-900/70', content)
content = re.sub(r'bg-gray-900/40', r'bg-gray-900/70', content)

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Applied maximum performance fixes.")
