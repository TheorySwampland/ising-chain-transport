# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
from pathlib import Path
import sys,json
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from tensor_optimizer import Objective,tensor,tt_inner
from tensor_core_optimizer import center_zero,move_right,float_value
base=Path(__file__).resolve().parents[1]
archive=np.load(base/'work/tensor-core-optimizer-span-eight-bond-sixteen.npz')
cores=center_zero([archive[f'primal_{i}'] for i in range(8)])
objective=Objective(8,'1/2','1')
records=[]
for j in range(7):
    before=float_value(cores,objective,'primal')
    theta=np.einsum('asc,ctb->astb',cores[j],cores[j+1])
    if j==0:theta=theta[:,1:,:,:]
    l,d,_,r=theta.shape
    ident=np.eye(l*d,dtype=complex).reshape(l,d,l*d)
    if j==0:ident=np.concatenate((np.zeros((1,1,l*d),complex),ident),axis=1)
    variable=theta.reshape(l*d,4,r)
    embedded=list(cores);embedded[j]=ident;embedded[j+1]=variable
    value_error=abs(float_value(embedded,objective,'primal')-before)
    norm=float(tt_inner([tensor(c) for c in embedded],[tensor(c) for c in embedded]).real)
    gauge_error=abs(norm-float(np.vdot(variable,variable).real))
    u,s,vh=np.linalg.svd(theta.reshape(l*d,4*r),full_matrices=False)
    right=[u.reshape(l,d,len(s)),(s[:,None]*vh).reshape(len(s),4,r)]
    left=[(u*s).reshape(l,d,len(s)),vh.reshape(len(s),4,r)]
    split_error=0
    for pair in [right,left]:
        if j==0:pair[0]=np.concatenate((np.zeros((1,1,len(s)),complex),pair[0]),axis=1)
        restored=list(cores);restored[j:j+2]=pair
        split_error=max(split_error,abs(float_value(restored,objective,'primal')-before))
    assert max(value_error,gauge_error,split_error)<2e-12
    records.append({'bond':j,'expanded_identity_bond':l*d,'variable_complex_size':variable.size,'embedding_objective_error':value_error,'mixed_gauge_error':gauge_error,'untruncated_split_error':split_error})
    move_right(cores,j)
print(json.dumps(records,indent=2))
