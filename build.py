import zipfile,pathlib
root=pathlib.Path(__file__).parent;out=root/'dist';out.mkdir(exist_ok=True)
with zipfile.ZipFile(out/'legacyMacintoshTTS-0.1.0.nvda-addon','w',zipfile.ZIP_DEFLATED) as z:
 for p in (root/'addon').rglob('*'):
  if p.is_file():z.write(p,p.relative_to(root/'addon'))
print('built')
