import sys
SITE = sys.argv[1] if len(sys.argv)>1 else "https://ziyadweb.github.io/sozala-website"
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def inner(f, cls, label=None):
    s=open(f"{root}/assets/img/{f}.svg").read()
    s=s.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" focusable="false" ',1)
    return s
src=open(os.path.join(root,"src","index.src.html")).read()
out=src.replace("{{SITE}}",SITE).replace("{{MARK}}",inner("mark","mark")).replace("{{WORDMARK}}",inner("wordmark","wm"))
open(f"{root}/index.html","w").write(out)
print(len(out))
