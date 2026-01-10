import glob
def bundle():
 files=sorted([f for f in glob.glob("*.py")if f!="bundler.py"])
 with open("source_code.md","w")as o:
  o.write("# Source Bundle\n\n## TOC\n"+"\n".join([f"- [{f}](#{f.replace('.','')})"for f in files])+"\n\n---\n\n")
  for f in files:o.write(f"## {f}\n```python\n{open(f).read()}\n```\n\n")
 print(f"Bundled {len(files)} files.")
if __name__=="__main__":bundle()