# Run before every commit: tags each css / picture / video link with a short code made from the file itself, so browsers fetch a changed file at once.
import re, hashlib, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def tag(m):
    f = m[2]; p = f.lstrip('/')
    return f'{m[1]}{f}?v={hashlib.sha1(open(p, "rb").read()).hexdigest()[:8]}"' if os.path.exists(p) else m[0]
for h in ('index.html', 'departments.html', '404.html'):
    s = open(h).read(); n, k = re.subn(r'((?:src|href|poster)=")(/?assets/[^"?]+)(?:\?v=\w+)?"', tag, s); open(h, 'w').write(n); print(h, k)
