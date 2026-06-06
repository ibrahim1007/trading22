import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# For all list items inside the Basic and Business blocks, we need to add laptop-specific sizes.

# 1. Update the LI container gap and base text:
# <li class="flex items-start gap-2.5 text-[9px]
# Change to: <li class="flex items-start gap-2.5 lg:gap-4 text-[9px] lg:text-sm
content = re.sub(
    r'<li class="flex items-start gap-2\.5 text-\[9px\]',
    r'<li class="flex items-start gap-2.5 lg:gap-4 text-[9px] lg:text-sm',
    content
)

# 2. Update the Lucide icons:
# <i data-lucide="check" class="w-3.5 h-3.5
# Change to: <i data-lucide="check" class="w-3.5 h-3.5 lg:w-5 lg:h-5
content = re.sub(
    r'class="w-3\.5 h-3\.5',
    r'class="w-3.5 h-3.5 lg:w-5 lg:h-5',
    content
)

# 3. Update the description text size:
# <span class="text-[8.5px]
# Change to: <span class="text-[8.5px] lg:text-[13px]
content = re.sub(
    r'<span class="text-\[8\.5px\]',
    r'<span class="text-[8.5px] lg:text-[13px]',
    content
)

# Also update the title of the section:
# <p class="text-[8px] font-bold ...>Fitur Termasuk:</p>
# Change to: lg:text-xs
content = re.sub(
    r'<p class="text-\[8px\] font-bold',
    r'<p class="text-[8px] lg:text-xs font-bold',
    content
)

# Also update the price text:
# <span class="text-2xl font-bold
# Change to lg:text-4xl
content = re.sub(
    r'<span class="text-2xl font-bold',
    r'<span class="text-2xl lg:text-4xl font-bold',
    content
)
# <span class="text-slate-400 font-medium text-[9px]">/bln</span>
# Change to lg:text-sm
content = re.sub(
    r'font-medium text-\[9px\]">/bln</span>',
    r'font-medium text-[9px] lg:text-sm">/bln</span>',
    content
)
content = re.sub(
    r'font-medium text-\[9px\]">/bln</span>',
    r'font-medium text-[9px] lg:text-sm">/bln</span>',
    content
) # doing twice just in case, wait, sub replaces all occurrences globally in python by default.

# Also update the paragraph descriptions:
# <p class="text-slate-500 text-[9px] leading-relaxed
content = re.sub(
    r'text-\[9px\] leading-relaxed mb-5 h-10',
    r'text-[9px] lg:text-sm leading-relaxed mb-5 h-10 lg:h-16',
    content
)

# And Enterprise paragraph:
# <p class="text-rose-200/70 text-[9px] leading-relaxed max-w-[200px]">
content = re.sub(
    r'<p class="text-rose-200/70 text-\[9px\] leading-relaxed',
    r'<p class="text-rose-200/70 text-[9px] lg:text-sm leading-relaxed max-w-[200px] lg:max-w-md"',
    content
)

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated text sizes for laptop.")
