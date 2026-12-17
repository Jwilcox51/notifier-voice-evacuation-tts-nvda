import os, zipfile
root=os.path.dirname(os.path.abspath(__file__)); addon=os.path.join(root,'addon')
out=os.path.join(root,'dist','notifierTTS-0.1.0.nvda-addon')
os.makedirs(os.path.dirname(out),exist_ok=True)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for dp,_,files in os.walk(addon):
        for f in files:
            p=os.path.join(dp,f); z.write(p,os.path.relpath(p,addon))
print(f'Wrote {out} ({os.path.getsize(out)} bytes)')
