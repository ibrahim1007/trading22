import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix payment-modal-content parent
# Change bg-white/70 backdrop-blur-2xl to bg-white/80 backdrop-blur-xl (lighter)
content = re.sub(
    r'class="apple-content bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-3xl lg:max-w-5xl xl:max-w-\[75rem\]',
    r'class="apple-content bg-white/85 backdrop-blur-lg border border-white/50 w-full max-w-3xl lg:max-w-5xl xl:max-w-[75rem]',
    content
)

# Fix left side: remove backdrop-blur-lg
content = re.sub(
    r'bg-slate-50/50 backdrop-blur-lg p-5 sm:p-6 md:p-8',
    r'bg-slate-50/40 p-5 sm:p-6 md:p-8',
    content
)

# Fix right side: remove backdrop-blur-lg
content = re.sub(
    r'bg-white/40 backdrop-blur-lg p-5 sm:p-6 md:p-8',
    r'bg-transparent p-5 sm:p-6 md:p-8',
    content
)

# Fix other modals to use backdrop-blur-lg instead of 2xl for performance
# payment-instruction-content
content = re.sub(
    r'bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-lg',
    r'bg-white/90 backdrop-blur-md border border-white/50 w-full max-w-lg',
    content
)
# tnc-modal-content
content = re.sub(
    r'bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-2xl',
    r'bg-white/90 backdrop-blur-md border border-white/50 w-full max-w-2xl',
    content
)
# sales-modal-content
content = re.sub(
    r'bg-white/70 backdrop-blur-2xl border border-white/50 w-full max-w-sm',
    r'bg-white/90 backdrop-blur-md border border-white/50 w-full max-w-sm',
    content
)


with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed nested backdrop blurs.")
