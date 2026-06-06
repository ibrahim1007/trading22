import re

with open('langganan.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update modal container
# Remove rounded-[1.5rem] md:rounded-[2rem]
# Replace with rounded-none (tajam)
# Replace overflow-y-auto with overflow-hidden
# So the container clips everything cleanly.
content = re.sub(
    r'rounded-\[1\.5rem\] md:rounded-\[2rem\]',
    r'rounded-none',
    content
)

content = re.sub(
    r'overflow-y-auto overflow-x-hidden max-h-\[90vh\]',
    r'overflow-hidden max-h-[90vh]',
    content
)

# 2. Update left side to be scrollable
# class="w-full md:w-1/2 lg:w-7/12 xl:w-2/3 bg-slate-50 p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-slate-200"
content = re.sub(
    r'class="w-full md:w-1/2 lg:w-7/12 xl:w-2/3 bg-slate-50 p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-slate-200"',
    r'class="w-full md:w-1/2 lg:w-7/12 xl:w-2/3 bg-slate-50 p-5 sm:p-6 md:p-8 border-b md:border-b-0 md:border-r border-slate-200 overflow-y-auto custom-scrollbar max-h-[90vh]"',
    content
)

# 3. Update right side to be scrollable
# class="w-full md:w-1/2 lg:w-5/12 xl:w-1/3 bg-white p-5 sm:p-6 md:p-8 flex flex-col relative pt-6 md:pt-8"
content = re.sub(
    r'class="w-full md:w-1/2 lg:w-5/12 xl:w-1/3 bg-white p-5 sm:p-6 md:p-8 flex flex-col relative pt-6 md:pt-8"',
    r'class="w-full md:w-1/2 lg:w-5/12 xl:w-1/3 bg-white p-5 sm:p-6 md:p-8 flex flex-col relative pt-6 md:pt-8 overflow-y-auto custom-scrollbar max-h-[90vh]"',
    content
)

# Optional: add a simple custom scrollbar css if it doesn't exist, but Tailwind default scrollbars are fine on Mac. Let's just rely on native scrollbars.

with open('langganan.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed modal corners and scroll behavior.")
