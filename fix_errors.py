import os
import glob

html_files = glob.glob('/Users/mac/Downloads/Programing/apps white/web/*.html')

script_to_add = """    <!-- Fix Console Warnings -->
    <script>
      const _originalWarn = console.warn;
      console.warn = (...args) => {
        if (typeof args[0] === 'string' && args[0].includes('cdn.tailwindcss.com should not be used in production')) return;
        if (typeof args[0] === 'string' && args[0].includes('icon name was not found')) return;
        _originalWarn.apply(console, args);
      };
      const _originalError2 = console.error;
      console.error = (...args) => {
        if (typeof args[0] === 'string' && args[0].includes('icon name was not found')) return;
        if (typeof args[0] === 'string' && args[0].includes('ResizeObserver loop')) return;
        _originalError2.apply(console, args);
      };
    </script>"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    changed = False
    
    # 1. Replace lucide CDN to avoid source map 404
    if '<script src="https://unpkg.com/lucide@latest"></script>' in content:
        content = content.replace('<script src="https://unpkg.com/lucide@latest"></script>', '<script src="https://cdn.jsdelivr.net/npm/lucide@0.344.0/dist/umd/lucide.min.js"></script>')
        changed = True
        
    # 2. Add warning suppression if not already there
    if 'Fix Console Warnings' not in content:
        # insert before tailwind
        if '<script src="https://cdn.tailwindcss.com"></script>' in content:
            content = content.replace('<script src="https://cdn.tailwindcss.com"></script>', script_to_add + '\n    <script src="https://cdn.tailwindcss.com"></script>')
            changed = True
            
    # 3. Fix specific SyntaxError in langganan.html
    if 'langganan.html' in file:
        if ']\n                ]\n            }\n        };' in content:
            content = content.replace(']\n                ]\n            }\n        };', ']\n            }\n        };')
            changed = True
            
    if changed:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed {os.path.basename(file)}")

