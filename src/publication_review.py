"""Local PDF contact sheets for review, using Poppler."""
import subprocess,sys
from PIL import Image
from pathlib import Path
D=Path('qa')
D.mkdir(exist_ok=True)
for name in sys.argv[1:]:
    path=(D if name=='Decision' else Path('release'))/(name+'.pdf')
    count=int(subprocess.check_output(['pdfinfo',str(path)]).decode(errors='replace').split('Pages:')[1].split()[0])
    out=D/name
    subprocess.run(['pdftoppm','-scale-to','1100','-png',str(path),str(out)],check=True)
    cols,w,h,rows=(3,370,210,3) if name=='Pitchbook' else (5,196,280,3) if name=='Research' else (2,445,630,1)
    for i in range(count):
        if i%(cols*rows)==0:
            sheet=Image.new('RGB',(cols*(w+4),rows*(h+4)),'#aabbcc')
        img=Image.open(f'{out}-{i+1:0{len(str(count))}d}.png')
        img.thumbnail((w,h))
        sheet.paste(img,((i%cols)*(w+4),((i//cols)%rows)*(h+4)))
        if (i+1)%(cols*rows)==0 or i==count-1:sheet.save(f'{out}_sheet{i//(cols*rows)}.png')
