"""Make a portable 32x32 RGB EuroSAT subset from a local copy; no pretrained weights."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image
from engine import CLASSES, locate

def main():
    p=argparse.ArgumentParser(); p.add_argument('--root',required=True); p.add_argument('--out',default='data/eurosat_mini.npz'); p.add_argument('--per-class',type=int,default=350); p.add_argument('--seed',type=int,default=2026); a=p.parse_args()
    root=locate(a.root); rng=np.random.default_rng(a.seed); images=[]; labels=[]
    for k,c in enumerate(CLASSES):
        files=sorted(f for f in (root/c).iterdir() if f.suffix.lower() in {'.jpg','.jpeg','.png','.tif','.tiff'})
        if len(files)<a.per_class: raise ValueError(f'Not enough images in {c}')
        for i in rng.choice(len(files),a.per_class,replace=False):
            with Image.open(files[i]) as im: images.append(np.asarray(im.convert('RGB').resize((32,32),Image.Resampling.BILINEAR),dtype=np.uint8))
            labels.append(k)
    out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True); np.savez_compressed(out,images=np.stack(images),labels=np.asarray(labels,dtype=np.int64)); print(f'{len(labels)} real EuroSAT images saved to {out} ({out.stat().st_size/2**20:.1f} MiB)')
if __name__=='__main__': main()
