"""Small, reproducible EuroSAT FL engine. No UI dependency."""
from dataclasses import dataclass, asdict
import copy
from pathlib import Path
import math
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from PIL import Image

CLASSES = ('AnnualCrop','Forest','HerbaceousVegetation','Highway','Industrial','Pasture','PermanentCrop','Residential','River','SeaLake')

@dataclass(frozen=True)
class Config:
    clients: int = 4
    train_size: int = 1500
    test_size: int = 500
    distribution: str = 'IID'
    alpha: float = 0.5
    epochs: int = 1
    participation: float = 1.0
    steps: int = 20
    mode: str = 'Synchronous'
    contact: float = 1.0
    imbalance: str = 'Equal'
    delay: int = 0
    stale_policy: str = 'Inverse staleness'
    stale_limit: int = 2
    mix: float = 0.5
    lr: float = 0.001
    seed: int = 42
    batch: int = 32
    resolution: int = 32
    augment: bool = True
    optimizer: str = "AdamW"
    architecture: str = "Compact"
    eval_every: int = 2


def locate(root):
    root = Path(root).expanduser()
    for p in (root, root/'2750', root/'eurosat'/'2750', root/'EuroSAT', root/'EuroSAT_RGB', root/'EuroSAT'/'2750', root/'data'/'eurosat'/'2750'):
        if all((p/c).is_dir() for c in CLASSES): return p
    raise FileNotFoundError(f'No EuroSAT class folders found under {root}. Choose the folder containing all ten class directories.')


def load_eurosat(root, train_size=3000, test_size=500, seed=42, resolution=32):
    """Fixed stratified holdout from real RGB JPEG/PNG images. Read only selected files."""
    path = Path(root).expanduser()
    if path.is_file() and path.suffix == ".npz":
        return load_pack(path, train_size, test_size, seed, resolution)
    p = locate(root); rng = np.random.default_rng(seed)
    train, test, ty, vy = [], [], [], []
    for k,c in enumerate(CLASSES):
        files = sorted(f for f in (p/c).iterdir() if f.suffix.lower() in {'.jpg','.jpeg','.png','.tif','.tiff'})
        ntr = train_size//10 + (k < train_size%10); nte = test_size//10 + (k < test_size%10)
        if len(files) < ntr+nte: raise ValueError(f'{c}: need {ntr+nte} images, found {len(files)}. Reduce sample counts or use a larger folder.')
        perm = rng.permutation(len(files))
        # Holdout selected first; remains identical when training count changes.
        def read(i):
            with Image.open(files[i]) as im:
                return np.asarray(im.convert('RGB').resize((resolution,resolution), Image.Resampling.BILINEAR),dtype=np.float32)/255
        test.extend(read(i) for i in perm[:nte]); vy.extend([k]*nte)
        train.extend(read(i) for i in perm[nte:nte+ntr]); ty.extend([k]*ntr)
    def tensor(a): return torch.from_numpy(np.stack(a)).permute(0,3,1,2).contiguous().sub_(0.5).div_(0.5)
    return tensor(train), torch.tensor(ty), tensor(test), torch.tensor(vy)


def load_pack(path, train_size, test_size, seed, resolution=32):
    if resolution != 32: raise ValueError('Packed data supports only 32x32 images.')
    with np.load(path, allow_pickle=False) as z:
        images, labels = z['images'], z['labels']
    if images.dtype != np.uint8 or images.ndim != 4 or images.shape[1:] != (32,32,3) or labels.shape != (len(images),):
        raise ValueError('Invalid EuroSAT pack format.')
    rng=np.random.default_rng(seed); tr=[]; te=[]
    for k in range(10):
        ids=rng.permutation(np.flatnonzero(labels==k)); nt=train_size//10+(k<train_size%10); nv=test_size//10+(k<test_size%10)
        if len(ids)<nt+nv: raise ValueError(f'{CLASSES[k]}: pack needs {nt+nv} images; has {len(ids)}.')
        te.extend(ids[:nv]); tr.extend(ids[nv:nv+nt])
    def t(ids): return torch.from_numpy(images[ids]).permute(0,3,1,2).contiguous().float().div_(127.5).sub_(1)
    return t(tr), torch.tensor(labels[tr],dtype=torch.long), t(te), torch.tensor(labels[te],dtype=torch.long)


def subset_data(data, size):
    """Nested stratified training subsets; same evaluation tensors for every scenario."""
    x,y,vx,vy=data
    ids=[]
    for k in range(10):
        n=size//10+(k<size%10); avail=torch.where(y==k)[0]
        if n>len(avail): raise ValueError('Requested subset exceeds shared dataset.')
        ids.extend(avail[:n].tolist())
    if len(ids)==len(y): return data
    return x[ids],y[ids],vx,vy


def partition(y, clients, distribution, alpha, seed):
    rng = np.random.default_rng(seed); labels = np.asarray(y); groups = [[] for _ in range(clients)]
    for k in range(10):
        ids = rng.permutation(np.flatnonzero(labels == k))
        if distribution == 'IID':
            chunks = np.array_split(ids, clients); order = rng.permutation(clients)
            for j,ch in zip(order,chunks): groups[j].extend(ch.tolist())
        else:
            counts = rng.multinomial(len(ids),rng.dirichlet(np.full(clients,alpha)))
            for j,ch in enumerate(np.split(ids,np.cumsum(counts)[:-1])): groups[j].extend(ch.tolist())
    # Never drop examples or create empty clients; move one example from largest if needed.
    for g in groups:
        if not g: g.append(max(groups,key=len).pop())
    return [np.asarray(rng.permutation(g),dtype=int) for g in groups]


class BalancedCNN(nn.Module):
    """90,058 parameters; GroupNorm has no running-stat buffers to aggregate."""
    def __init__(self):
        super().__init__()
        layers = []
        for cin, cout in [(3,16),(16,32),(32,64)]:
            layers.extend([nn.Conv2d(cin,cout,3,padding=1), nn.GroupNorm(4,cout), nn.ReLU(), nn.MaxPool2d(2)])
        self.net = nn.Sequential(*layers, nn.AdaptiveAvgPool2d((4,4)), nn.Flatten(), nn.Linear(1024,64), nn.ReLU(), nn.Linear(64,10))
    def forward(self,x): return self.net(x)

class CompactCNN(nn.Module):
    """26,538 parameters; lighter convolutions and dense head."""
    def __init__(self):
        super().__init__()
        layers=[]
        for cin,cout in [(3,12),(12,24),(24,48)]:
            layers.extend([nn.Conv2d(cin,cout,3,padding=1),nn.GroupNorm(4,cout),nn.ReLU(),nn.MaxPool2d(2)])
        self.net=nn.Sequential(*layers,nn.AdaptiveAvgPool2d((2,2)),nn.Flatten(),nn.Linear(192,64),nn.ReLU(),nn.Linear(64,10))
    def forward(self,x): return self.net(x)


TinyCNN = BalancedCNN


def augment_batch(x, rng):
    """Independent per-image square symmetries (no color jitter)."""
    out = x.clone()
    rotations = torch.randint(0,4,(len(out),),generator=rng)
    for k in (1,2,3):
        mask = rotations == k
        out[mask] = torch.rot90(out[mask],k,(-2,-1))
    mask = torch.rand(len(out),generator=rng) < .5
    out[mask] = out[mask].flip(-1)
    return out


def snapshot(model): return {k:v.detach().clone() for k,v in model.state_dict().items()}


def contact_probabilities(cfg):
    # Same nominal mean probability before clipping; unequal case redistributes contact opportunities.
    factors = {'Equal': np.ones(cfg.clients), 'Moderate':np.linspace(.65,1.35,cfg.clients), 'Strong':np.linspace(.15,1.85,cfg.clients)}[cfg.imbalance]
    return np.minimum(1., cfg.contact*factors)


class Simulation:
    def __init__(self, cfg, data):
        self.cfg = cfg; self.x,self.y,self.vx,self.vy = data
        if cfg.clients > len(self.y): raise ValueError('More satellites than images.')
        self.groups = partition(self.y,cfg.clients,cfg.distribution,cfg.alpha,cfg.seed+1)
        self.rng = np.random.default_rng(cfg.seed+2)
        self.train_rng = torch.Generator().manual_seed(cfg.seed+3)
        with torch.random.fork_rng():
            torch.manual_seed(cfg.seed); self.model = CompactCNN() if cfg.architecture=="Compact" else BalancedCNN()
        self.probs = contact_probabilities(cfg); self.pending = []
        self.version=0; self.t=0; self.attempted=0; self.accepted=0; self.rejected=0; self.downloads=0; self.trained_examples=0
        self.bytes_per_model=sum(v.numel()*v.element_size() for v in self.model.state_dict().values())
        self.uploads=np.zeros(cfg.clients,dtype=int); self.accepts=self.uploads.copy()
        self.events=[]; self.history=[]; self.record([])

    def histogram(self): return np.stack([np.bincount(self.y[g].numpy(),minlength=10) for g in self.groups])

    def local(self,j):
        # Local training on a copy of the latest server weights; private data stays on client.
        model = copy.deepcopy(self.model); model.train()
        if self.cfg.optimizer == "AdamW":
            opt = torch.optim.AdamW(model.parameters(),lr=self.cfg.lr,weight_decay=1e-4)
        elif self.cfg.optimizer == "SGD":
            opt = torch.optim.SGD(model.parameters(),lr=self.cfg.lr,momentum=.9)
        else:
            raise ValueError(f"Unknown optimizer: {self.cfg.optimizer}")
        ids = torch.as_tensor(self.groups[j]); n=len(ids)
        for _ in range(self.cfg.epochs):
            for batch in ids[torch.randperm(n,generator=self.train_rng)].split(self.cfg.batch):
                x = self.x[batch]
                if self.cfg.augment: x = augment_batch(x,self.train_rng)
                opt.zero_grad(); loss=F.cross_entropy(model(x),self.y[batch]); loss.backward(); opt.step()
        self.downloads+=1; self.trained_examples+=n*self.cfg.epochs
        return snapshot(model), n, self.version

    def predict_logits(self):
        self.model.eval()
        with torch.inference_mode():
            return torch.cat([self.model(x) for x in self.vx.split(128)])

    def record(self, stale):
        acc=loss=None
        if self.t==0 or self.t==self.cfg.steps or self.t%self.cfg.eval_every==0:
            logits=self.predict_logits(); acc=(logits.argmax(1)==self.vy).float().mean().item()*100; loss=F.cross_entropy(logits,self.vy).item()
        self.history.append(dict(step=self.t,accuracy=acc,loss=loss,version=self.version,uploads=self.attempted,accepted=self.accepted,rejected=self.rejected,downloads=self.downloads,communication_kib=(self.attempted+self.downloads)*self.bytes_per_model/1024,training_examples=self.trained_examples,mean_staleness=float(np.mean(stale)) if stale else None,pending=len(self.pending)))

    def step(self):
        self.t+=1; cfg=self.cfg; stales=[]
        eligible=np.flatnonzero(self.rng.random(cfg.clients)<self.probs)
        if cfg.mode=='Asynchronous':
            busy={p[1] for p in self.pending}; eligible=np.array([j for j in eligible if j not in busy],dtype=int)
        cap=max(1,math.ceil(cfg.participation*cfg.clients))
        chosen=self.rng.choice(eligible,size=min(cap,len(eligible)),replace=False) if len(eligible) else []
        updates=[]
        for j in chosen:
            j=int(j); w,n,v=self.local(j)
            if cfg.mode=='Synchronous': updates.append((j,w,n,v))
            else:
                # Each job finishes in a random number of logical slots, capped by delay.
                due=self.t+int(self.rng.integers(0,cfg.delay+1)); self.pending.append((due,j,w,n,v))
                self.events.append(dict(step=self.t,satellite=j+1,event='Train / dispatch',base_version=v,server_version=self.version,staleness=None,weight=None))
        if cfg.mode=='Synchronous' and updates:
            total=sum(u[2] for u in updates)
            self.model.load_state_dict({k:sum(w[k]*(n/total) for _,w,n,_ in updates) for k in self.model.state_dict()}); self.version+=1
            for j,w,n,v in updates:
                self.attempted+=1; self.accepted+=1; self.uploads[j]+=1; self.accepts[j]+=1; stales.append(0)
                self.events.append(dict(step=self.t,satellite=j+1,event='FedAvg',base_version=v,server_version=self.version,staleness=0,weight=n/total))
        elif cfg.mode=='Asynchronous':
            ready=[p for p in self.pending if p[0]<=self.t]; self.pending=[p for p in self.pending if p[0]>self.t]
            # Stable arrival order: due time, then randomized dispatch order.
            for _,j,w,n,v in sorted(ready,key=lambda p:p[0]):
                stale=self.version-v; stales.append(stale); self.attempted+=1; self.uploads[j]+=1
                reject=cfg.stale_policy=='Reject old' and stale>cfg.stale_limit
                eta=0. if reject else cfg.mix/(1+stale) if cfg.stale_policy=='Inverse staleness' else cfg.mix
                if reject: self.rejected+=1
                else:
                    self.model.load_state_dict({k:(1-eta)*old+eta*w[k] for k,old in self.model.state_dict().items()}); self.version+=1; self.accepted+=1; self.accepts[j]+=1
                self.events.append(dict(step=self.t,satellite=j+1,event='Rejected' if reject else 'Async mix',base_version=v,server_version=self.version,staleness=stale,weight=eta))
        self.record(stales)
        return self.history[-1]

    def run(self):
        for _ in range(self.cfg.steps): self.step()
        return self.history
