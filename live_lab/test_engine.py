"""Smoke/invariant tests using temporary artificial images (not EuroSAT measurements)."""
import tempfile, unittest
from dataclasses import replace
from pathlib import Path
import numpy as np
from PIL import Image
import torch
from engine import Config, Simulation, load_eurosat, partition, CLASSES, BalancedCNN, CompactCNN, augment_batch, subset_data

class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(2); cls.temp=tempfile.TemporaryDirectory(); root=Path(cls.temp.name)
        rng=np.random.default_rng(5)
        for k,c in enumerate(CLASSES):
            (root/c).mkdir()
            for i in range(24):
                im=rng.integers(0,50,(32,32,3),dtype=np.uint8); im[:,:,k%3]+=k*15
                Image.fromarray(im).save(root/c/f'{i}.png')
        cls.data=load_eurosat(root,120,100,42); cls.cfg=Config(train_size=120,test_size=100,steps=5,epochs=1,eval_every=1)
    @classmethod
    def tearDownClass(cls): cls.temp.cleanup()
    def test_architecture(self):
        m=BalancedCNN(); self.assertEqual(sum(p.numel() for p in m.parameters()),90058)
        for r in (32,48,64): self.assertEqual(tuple(m(torch.zeros(2,3,r,r)).shape),(2,10))
    def test_compact(self):
        m=CompactCNN(); self.assertEqual(sum(p.numel() for p in m.parameters()),26538)
        self.assertEqual(tuple(m(torch.zeros(2,3,32,32)).shape),(2,10))
    def test_sparse_eval(self):
        s=Simulation(replace(self.cfg,eval_every=2),self.data); s.run()
        self.assertEqual([h['step'] for h in s.history if h['accuracy'] is not None],[0,2,4,5])
    def test_nested(self):
        x,y,vx,vy=subset_data(self.data,100)
        self.assertEqual(len(y),100); self.assertIs(vx,self.data[2]); self.assertIs(vy,self.data[3])
        for k in range(10): self.assertTrue(torch.equal(x[y==k],self.data[0][self.data[1]==k][:10]))
    def test_interleaved(self):
        a=Simulation(self.cfg,self.data); b=Simulation(replace(self.cfg,distribution='Non-IID'),self.data)
        for _ in range(self.cfg.steps): a.step(); b.step()
        c=Simulation(self.cfg,self.data); c.run(); self.assertEqual(a.history,c.history)
    def test_pack(self):
        from prepare_pack import main
        from unittest.mock import patch
        path=Path(self.temp.name)/'mini.npz'
        with patch('sys.argv',['prepare_pack.py','--root',self.temp.name,'--out',str(path),'--per-class','24']): main()
        a=load_eurosat(path,120,100,42); b=load_eurosat(path,100,100,42)
        self.assertTrue(torch.equal(a[2],b[2])); self.assertTrue(torch.equal(a[3],b[3]))
        self.assertTrue(torch.equal(subset_data(a,100)[0],b[0]))
    def test_augmentation(self):
        x=self.data[0][:16]; before=x.clone()
        a=augment_batch(x,torch.Generator().manual_seed(5)); b=augment_batch(x,torch.Generator().manual_seed(5))
        self.assertTrue(torch.equal(x,before)); self.assertTrue(torch.equal(a,b)); self.assertTrue(a.min()>=-1 and a.max()<=1); self.assertFalse(torch.equal(a,x))
    def test_sgd(self):
        s=Simulation(replace(self.cfg,optimizer="SGD",lr=.05,augment=False,steps=1),self.data); s.run(); self.assertEqual(s.accepted,4)
    def test_partition(self):
        for mode in ('IID','Non-IID'):
            groups=partition(self.data[1],8,mode,.05,3); self.assertTrue(all(len(g) for g in groups)); np.testing.assert_array_equal(np.sort(np.concatenate(groups)),np.arange(120))
    def test_sync(self):
        s=Simulation(self.cfg,self.data);s.run(); self.assertEqual(s.accepted,20); self.assertEqual(s.version,5); self.assertEqual(s.trained_examples,600); self.assertEqual(len(s.history),6)
        r=Simulation(self.cfg,self.data);r.run(); self.assertEqual(s.history,r.history)
        self.assertTrue(all(np.isfinite(x['loss']) for x in s.history))
    def test_holdout(self):
        data=load_eurosat(self.temp.name,100,100,42); self.assertTrue(torch.equal(data[2],self.data[2])); self.assertTrue(torch.equal(data[3],self.data[3]))
    def test_no_contacts(self):
        s=Simulation(replace(self.cfg,contact=0.),self.data); s.run(); self.assertEqual(s.version,0); self.assertEqual(s.history[0]['loss'],s.history[-1]['loss'])
    def test_async(self):
        for policy in ['Constant mixing','Inverse staleness','Reject old']:
            cfg=replace(self.cfg,mode='Asynchronous',delay=2,stale_policy=policy,stale_limit=0,steps=12)
            s=Simulation(cfg,self.data); s.run(); self.assertEqual(s.attempted,s.accepted+s.rejected); self.assertEqual(s.version,s.accepted); self.assertEqual(s.downloads,s.attempted+len(s.pending)); self.assertEqual(s.uploads.sum(),s.attempted)
            if policy=='Reject old': self.assertGreater(s.rejected,0)
            if policy=='Inverse staleness':
                for e in s.events:
                    if e['event']=='Async mix': self.assertAlmostEqual(e['weight'],cfg.mix/(1+e['staleness']))
    def test_stale_arrivals(self):
        s=Simulation(replace(self.cfg,mode='Asynchronous',delay=0),self.data); s.step(); self.assertEqual(s.version,4); self.assertEqual([e['staleness'] for e in s.events if e['event']=='Async mix'],[0,1,2,3])

if __name__=='__main__': unittest.main(verbosity=2)
