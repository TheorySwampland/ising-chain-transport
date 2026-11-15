# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
from pathlib import Path
import sys, gzip, json
from fractions import Fraction as F
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from joint_memory_certificate import decode_vector,numerical_vector,build_full_operator,rational_kinematics
from curvature_resolvent import CHI,PREF,QINT,SCALE,index
base=Path(__file__).resolve().parents[1]
with gzip.open(base/'work/joint-memory-certificate.trial.json.gz','rt') as f: archive=json.load(f)
entry=next(x for x in archive['trial'] if x['t']=='1/2' and x['z']=='1')
span=archive['span']; n=3*4**(span-1)
a=numerical_vector(decode_vector(entry['primal']),n)
b=numerical_vector(decode_vector(entry['dual']),n)
sine,cosine,eta=rational_kinematics(F(1,2),F(1)); eta=float(eta)
C=build_full_operator(span,sine,cosine)
u=np.zeros(C.shape[0],complex);u[index(11)]=1
q=np.zeros(n,complex)
for word,value in QINT.items(): q[index(word)]=value/SCALE

def compress(vector,rank):
    physical=[3]+[4]*(span-1)
    residual=vector.reshape(physical,order='F')
    cores=[]; left=1
    singular=[]
    for i in range(span-1):
        matrix=residual.reshape(left*physical[i],-1)
        uu,ss,vv=np.linalg.svd(matrix,full_matrices=False)
        keep=min(rank,len(ss));singular.append(ss.tolist())
        core=uu[:,:keep].reshape(left,physical[i],keep)
        if i==0:
            core=np.concatenate([np.zeros((1,1,keep),complex),core],axis=1)
        cores.append(core)
        residual=(ss[:keep,None]*vv[:keep,:]).reshape((keep,)+tuple(physical[i+1:]))
        left=keep
    cores.append(residual.reshape(left,physical[-1],1))
    return cores,singular

def expand(cores):
    full=cores[0]
    for core in cores[1:]:full=np.tensordot(full,core,axes=([-1],[0]))
    full=full.reshape((4,)*span)
    return full[1:,...].reshape(-1,order='F')

def costs(av,bv):
    av=av-q*np.vdot(q,av)/float(CHI);bv=bv-q*np.vdot(q,bv)/float(CHI)
    da=C@av; db=C@bv
    P=eta*np.vdot(av,av).real+np.vdot(u-da,u-da).real/eta
    D=2*np.vdot(u[:n],bv).real-eta*np.vdot(bv,bv).real-np.vdot(db,db).real/eta
    return {'primal':P,'dual':D,'lower':float(PREF)*max(0,D),'upper':float(PREF)*P,'primal_norm':np.linalg.norm(av),'dual_norm':np.linalg.norm(bv)}
print(json.dumps({'full':costs(a,b),'saved':entry['certificate']['memory_lower']},indent=2))
for rank in [2,4,8,16]:
    ac,sa=compress(a,rank);bc,sb=compress(b,rank)
    av,bv=expand(ac),expand(bc)
    result={'rank':rank,'cost':costs(av,bv),'primal_relative_error':np.linalg.norm(av-a)/np.linalg.norm(a),'dual_relative_error':np.linalg.norm(bv-b)/np.linalg.norm(b),'bond': [x.shape[2] for x in ac[:-1]],'first_singular_primal':sa[0],'first_singular_dual':sb[0]}
    np.savez(base/f'tmp/tensor-warmstart-bond-{rank}.npz',**{f'primal_{i}':core for i,core in enumerate(ac)},**{f'dual_{i}':core for i,core in enumerate(bc)})
    print(json.dumps(result,indent=2))
    aq=av-q*np.vdot(q,av)/float(CHI);bq=bv-q*np.vdot(q,bv)/float(CHI)
    da=C@aq;db=C@bq
    ca=np.conj(np.vdot(u,da))/(eta*eta*np.vdot(aq,aq).real+np.vdot(da,da).real)
    cb=np.conj(np.vdot(u[:n],bq))/(eta*np.vdot(bq,bq).real+np.vdot(db,db).real/eta)
    print(json.dumps({'rank':rank,'ray_scale_primal':[ca.real,ca.imag],'ray_scale_dual':[cb.real,cb.imag],'ray_scaled_cost':costs(ca*av,cb*bv)},indent=2))
