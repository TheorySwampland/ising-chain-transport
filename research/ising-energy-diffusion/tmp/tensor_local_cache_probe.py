# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
from pathlib import Path
import sys,time,json
import numpy as np
import torch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from tensor_optimizer import Objective,tensor,DTYPE


def transfer_left(environment,a,b):
    return torch.einsum('asx,ab,bsy->xy',a.conj(),environment,b)


def transfer_right(environment,a,b):
    return torch.einsum('asx,xy,bsy->ab',a.conj(),environment,b)


class PairCache:
    def __init__(self,a,b,ia,ib):
        self.lo,self.hi=min(ia,ib),max(ia,ib)
        self.left=torch.ones((1,1),dtype=DTYPE)
        self.right=torch.ones((1,1),dtype=DTYPE)
        for i in range(self.lo):self.left=transfer_left(self.left,a[i],b[i])
        for i in range(len(a)-1,self.hi,-1):self.right=transfer_right(self.right,a[i],b[i])
    def value(self,a,b):
        middle=self.left
        for i in range(self.lo,self.hi+1):middle=transfer_left(middle,a[i],b[i])
        return (middle*self.right).sum()


class WordCache:
    def __init__(self,cores,site,word):
        self.site=site;self.symbol=(word>>(2*site))&3
        self.left=torch.ones((1,1),dtype=DTYPE);self.right=torch.ones((1,1),dtype=DTYPE)
        for i in range(site):self.left=self.left@cores[i][:,(word>>(2*i))&3,:]
        for i in range(len(cores)-1,site,-1):self.right=cores[i][:,(word>>(2*i))&3,:]@self.right
    def value(self,cores):return (self.left@cores[self.site][:,self.symbol,:]@self.right)[0,0]


class LocalObjective:
    def __init__(self,objective,cores,site):
        self.objective,self.cores,self.site=objective,cores,site
        self.base=objective.raw_action(cores)
        self.positions=[site,max(0,site-1),site+1]
        self.norm_cache=PairCache(cores,cores,site,site)
        self.raw_cache={(i,j):PairCache(a,b,self.positions[i],self.positions[j]) for i,(_,a) in enumerate(self.base) for j,(_,b) in enumerate(self.base) if i<=j}
        self.word_cache={w:WordCache(cores,site,w) for w in (1,3,11,15)}
        self.source_cache=[WordCache(v,p,11) for (_,v),p in zip(self.base,self.positions)]
    def branches(self,active):
        o,i=self.objective,self.site
        base=[(c,list(v)) for c,v in self.base]
        w=o.mpo[i];l,_,r=active.shape
        opened=torch.einsum('aboi,lir->alobr',w,active).reshape(w.shape[0]*l,4,w.shape[1]*r)
        if i==0:opened=opened*o.anchor_mask
        base[0][1][i]=opened
        if i==0:reduced=torch.einsum('ab,bsc->asc',active[:,3,:],self.cores[1])
        elif i==1:reduced=torch.einsum('ab,bsc->asc',self.cores[0][:,3,:],active)
        else:reduced=active
        if i<=1:reduced=torch.einsum('oi,lir->lor',o.cz,reduced)
        base[1][1][self.positions[1]]=reduced
        base[2][1][i+1]=torch.einsum('oi,lir->lor',o.cz,active) if i==0 else active
        return base
    def components(self,active):
        o=self.objective
        cores=list(self.cores);cores[self.site]=active
        raw=self.branches(active)
        raw_norm=torch.zeros((),dtype=torch.float64)
        for (i,j),cache in self.raw_cache.items():
            a,left=raw[i];b,right=raw[j]
            value=complex(a).conjugate()*b*cache.value(left,right)
            raw_norm=raw_norm+(1 if i==j else 2)*value.real
        raw_source=sum(c*cache.value(v) for (c,v),cache in zip(raw,self.source_cache))
        values={w:cache.value(cores) for w,cache in self.word_cache.items()}
        energy=values[15]+1.4*values[1]+.9045*values[3]
        source=values[11]
        projected_norm=self.norm_cache.value(cores,cores).real-abs(energy)**2/o.chi
        subtraction=energy*o.alpha/o.chi
        derivative_norm=raw_norm-2*(subtraction.conj()*raw_source).real+abs(subtraction)**2-abs(o.alpha*source)**2/o.chi
        derivative_source=raw_source-subtraction
        primal=o.eta*projected_norm+(1-2*derivative_source.real+derivative_norm)/o.eta
        dual=2*source.real-o.eta*projected_norm-derivative_norm/o.eta
        return {'primal':primal,'dual':dual}
    def value(self,active,role):
        c=self.components(active)
        return c['primal'] if role=='primal' else -c['dual']


def main():
    base=Path(__file__).resolve().parents[1]
    archive=np.load(base/'work/tensor-optimizer-span-eight-bond-sixteen.npz')
    cores=[tensor(archive[f'primal_{i}']) for i in range(8)]
    objective=Objective(8,'1/2','1')
    records=[]
    for i in range(8):
        local=LocalObjective(objective,cores,i)
        active=cores[i].clone().requires_grad_()
        full=list(cores);full[i]=active
        full_value=objective.value(full,'primal');full_grad=torch.autograd.grad(full_value,active)[0]
        local_value=local.value(active,'primal');local_grad=torch.autograd.grad(local_value,active)[0]
        error=float(torch.max(torch.abs(full_grad-local_grad)))
        assert error<2e-11
        times=[]
        for cached in (False,True):
            t0=time.monotonic()
            for n in range(10):
                x=cores[i].clone().requires_grad_()
                if cached:v=local.value(x,'primal')
                else:
                    full=list(cores);full[i]=x;v=objective.value(full,'primal')
                torch.autograd.grad(v,x)
            times.append((time.monotonic()-t0)/10)
        records.append({'site':i,'value_error':float(abs(local_value-full_value)),'gradient_max_error':error,'full_seconds':times[0],'cached_seconds':times[1],'speedup':times[0]/times[1]})
    print(json.dumps(records,indent=2))
if __name__=='__main__':main()
