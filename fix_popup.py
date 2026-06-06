import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update packageData JS sizes
# <span class=\"font-bold text-slate-800\"> -> <span class=\"font-bold text-slate-800 lg:text-sm\">
content = re.sub(
    r'<span class=\\"font-bold text-slate-800\\">',
    r'<span class=\"font-bold text-slate-800 lg:text-sm\">',
    content
)
# <span class=\"text-[8.5px] text-slate-500 mt-0.5\"> -> <span class=\"text-[8.5px] lg:text-[13px] text-slate-500 mt-0.5\">
content = re.sub(
    r'<span class=\\"text-\[8\.5px\] text-slate-500 mt-0\.5\\">',
    r'<span class=\"text-[8.5px] lg:text-[13px] text-slate-500 mt-0.5\">',
    content
)

# 2. Update Modal Container width
# w-full max-w-3xl rounded-[1.5rem]
content = re.sub(
    r'w-full max-w-3xl rounded-\[1\.5rem\]',
    r'w-full max-w-3xl lg:max-w-5xl xl:max-w-[75rem] rounded-[1.5rem]',
    content
)

# 3. Update Left Side
# class="w-full md:w-1/2 bg-slate-50 p-5 sm:p-6 md:p-8
content = re.sub(
    r'class="w-full md:w-1/2 bg-slate-50 p-5 sm:p-6 md:p-8',
    r'class="w-full md:w-1/2 lg:w-7/12 xl:w-2/3 bg-slate-50 p-5 sm:p-6 md:p-8',
    content
)

# 4. Update Right Side
# class="w-full md:w-1/2 bg-white p-5 sm:p-6 md:p-8 flex flex-col
content = re.sub(
    r'class="w-full md:w-1/2 bg-white p-5 sm:p-6 md:p-8 flex flex-col relative',
    r'class="w-full md:w-1/2 lg:w-5/12 xl:w-1/3 bg-white p-5 sm:p-6 md:p-8 flex flex-col relative',
    content
)

# 5. Update Features list UL to Grid
# <ul id="modal-pkg-features" class="space-y-2.5 md:space-y-3">
content = re.sub(
    r'<ul id="modal-pkg-features" class="space-y-2\.5 md:space-y-3">',
    r'<ul id="modal-pkg-features" class="space-y-2.5 md:space-y-3 lg:grid lg:grid-cols-2 lg:gap-6 xl:gap-8 lg:space-y-0">',
    content
)

# 6. Update JS render for LI
# <li class="flex items-start gap-2 text-[10px] text-gray-600 leading-relaxed">
# <i data-lucide="${feat.type === 'x' ? 'x-circle' : 'check-circle-2'}" class="w-3.5 h-3.5
content = re.sub(
    r'<li class="flex items-start gap-2 text-\[10px\] text-gray-600 leading-relaxed">',
    r'<li class="flex items-start gap-2 lg:gap-3 text-[10px] lg:text-sm text-gray-600 leading-relaxed">',
    content
)
content = re.sub(
    r'class="w-3\.5 h-3\.5 \$\{feat\.type',
    r'class="w-3.5 h-3.5 lg:w-5 lg:h-5 ${feat.type',
    content
)

# Also update the title in Left side
# <h3 class="text-lg md:text-xl font-bold text-gray-900 mb-4 md:mb-6">Ringkasan Pesanan</h3>
content = re.sub(
    r'<h3 class="text-lg md:text-xl font-bold text-gray-900 mb-4 md:mb-6">Ringkasan Pesanan</h3>',
    r'<h3 class="text-lg md:text-xl lg:text-2xl font-bold text-gray-900 mb-4 md:mb-6">Ringkasan Pesanan</h3>',
    content
)
# <h4 id="modal-pkg-name" class="text-xl md:text-2xl font-bold text-black mt-1">Business</h4>
content = re.sub(
    r'<h4 id="modal-pkg-name" class="text-xl md:text-2xl font-bold text-black mt-1">',
    r'<h4 id="modal-pkg-name" class="text-xl md:text-2xl lg:text-4xl font-bold text-black mt-1">',
    content
)

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated popup layout.")
