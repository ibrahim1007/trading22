import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove backdrop-blur from the main payment modal
content = re.sub(
    r'class="apple-content bg-white/85 backdrop-blur-lg border border-white/50 w-full max-w-3xl lg:max-w-5xl xl:max-w-\[75rem\]',
    r'class="apple-content bg-white/95 border border-white/50 w-full max-w-3xl lg:max-w-5xl xl:max-w-[75rem]',
    content
)

# Fix the columns inside payment-modal to ensure they don't have weird transparency issues
content = re.sub(
    r'bg-slate-50/40 p-5 sm:p-6 md:p-8',
    r'bg-slate-50/80 p-5 sm:p-6 md:p-8',
    content
)

# 2. Remove backdrop-blur from payment instruction modal
content = re.sub(
    r'bg-white/90 backdrop-blur-md border border-white/50 w-full max-w-lg',
    r'bg-white/95 border border-white/50 w-full max-w-lg',
    content
)

# 3. Remove backdrop-blur from tnc modal
content = re.sub(
    r'bg-white/90 backdrop-blur-md border border-white/50 w-full max-w-2xl',
    r'bg-white/95 border border-white/50 w-full max-w-2xl',
    content
)

# 4. Remove backdrop-blur from sales modal
content = re.sub(
    r'bg-white/90 backdrop-blur-md border border-white/50 w-full max-w-sm',
    r'bg-white/95 border border-white/50 w-full max-w-sm',
    content
)

# 5. Remove backdrop-blur from the toast notification, keep it simple
content = re.sub(
    r'bg-white/70 backdrop-blur-3xl shadow-\[0_8px_30px_rgb\(0,0,0,0\.12\)\] border border-white/50',
    r'bg-white/95 shadow-[0_8px_30px_rgb(0,0,0,0.12)] border border-slate-200',
    content
)


with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Completely stripped all internal backdrop blurs.")
