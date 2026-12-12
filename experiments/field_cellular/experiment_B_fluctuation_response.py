"""Plan B: paired perturbation and periodic transform-mixture response."""
from __future__ import annotations
import argparse, copy, json, math
import numpy as np

SEEDS=(3,7,21,42,99,2024,11,17,31,55)
PERIODS=(20,40,80,160,320,640)

def geometry(pos):
    delta=pos[None,:,:]-pos[:,None,:]
    delta-=np.round(delta)
    d=np.sqrt(np.sum(delta*delta,axis=2))
    np.fill_diagonal(d,np.inf)
    return delta,d

def labels_components(pos,radius=.04):
    _,d=geometry(pos); adj=d<radius; n=len(pos)
    labels=np.full(n,-1,dtype=int); sizes=[]; cid=0
    for start in range(n):
        if labels[start]>=0: continue
        stack=[start]; labels[start]=cid; size=0
        while stack:
            x=stack.pop(); size+=1
            for y in np.flatnonzero(adj[x]):
                if labels[y]<0: labels[y]=cid; stack.append(int(y))
        sizes.append(size); cid+=1
    return labels,sizes

def clone_rng(state):
    r=np.random.default_rng()
    r.bit_generator.state=copy.deepcopy(state)
    return r

def update_context(pos,states,i,j,target):
    midpoint=(pos[i]+.5*((pos[j]-pos[i])-np.round(pos[j]-pos[i])))%1.0
    dv=pos-midpoint; dv-=np.round(dv)
    dm=np.sqrt(np.sum(dv*dv,axis=1))
    ns=[k for k in range(len(pos)) if k not in (i,j) and dm[k]<.13]
    source=[int(states[k]) for k in ns]
    old=int(states[target]); ctx=0
    if source:
        for bit in range(16):
            ones=sum((x>>bit)&1 for x in source)
            if 2*ones>len(source): ctx|=1<<bit
            elif 2*ones==len(source) and ((old>>bit)&1): ctx|=1<<bit
    else: ctx=old
    a,b=int(states[i]),int(states[j])
    return (a&b)|(a&ctx)|(b&ctx)

def move_and_pairs(pos,move_rng,info_rng):
    delta,d=geometry(pos); near=d<.15; rep=d<.04
    w=np.where(near,np.exp(-d/.075),0)-np.where(rep,5*np.exp(-d/.02),0)
    force=np.sum(delta*w[:,:,None],axis=1)
    force/=1+np.linalg.norm(force,axis=1)[:,None]
    pos[:]=(pos+.004*force+move_rng.normal(0,.002,pos.shape))%1.0
    _,d=geometry(pos)
    pairs=np.argwhere(np.triu(d<.13,1))
    if len(pairs):
        chosen=info_rng.choice(len(pairs),size=min(2,len(pairs)),replace=False)
        return pairs[chosen]
    return np.empty((0,2),dtype=int)

def advance(pos,states,mr,ir,rule,steps):
    for _ in range(steps):
        pairs=move_and_pairs(pos,mr,ir)
        for i,j in pairs:
            i,j=int(i),int(j)
            target=i if ir.random()<.5 else j
            if rule=="xor": new=int(states[i])^int(states[j])
            else: new=update_context(pos,states,i,j,target)
            states[target]=new
    return pos,states,mr,ir

def compare_branches(seed,rule,pre_steps=400,post_steps=800):
    init=np.random.default_rng(seed)
    pos=init.random((40,2)); states=init.integers(0,65536,40,dtype=np.uint32)
    mr=np.random.default_rng(seed+2000003); ir=np.random.default_rng(seed+1000003)
    pos,states,mr,ir=advance(pos,states,mr,ir,"xor" if rule=="xor_pre" else "ctx_local",pre_steps)
    lab,sizes=labels_components(pos)
    largest=max(sizes); target=min(i for i in range(40) if sizes[lab[i]]==largest)
    group=np.flatnonzero(lab==lab[target]); ext=np.array([i for i in range(40) if i not in set(group)])
    snap=(pos.copy(),states.copy(),copy.deepcopy(mr.bit_generator.state),copy.deepcopy(ir.bit_generator.state))
    branches={}
    for name in ("control","perturbed"):
        p,st=snap[0].copy(),snap[1].copy()
        mri,iri=clone_rng(snap[2]),clone_rng(snap[3])
        if name=="perturbed": st[target]^=np.uint32(3)
        records={"0":st.copy()}
        for t in range(1,post_steps+1):
            p,st,mri,iri=advance(p,st,mri,iri,rule,1)
            if t in (10,50,100,200,400,800): records[str(t)]=st.copy()
        branches[name]=(p,records)
    assert np.array_equal(branches["control"][0],branches["perturbed"][0])
    output={}
    for t in ("0","10","50","100","200","400","800"):
        a,b=branches["control"][1][t],branches["perturbed"][1][t]
        h=np.array([(int(a[i])^int(b[i])).bit_count() for i in range(40)])
        output[t]={
            "group_changed_fraction":float(np.mean(h[group]>0)),
            "external_changed_fraction":float(np.mean(h[ext]>0)) if len(ext) else None,
            "group_mean_hamming":float(np.mean(h[group])),
            "external_mean_hamming":float(np.mean(h[ext])) if len(ext) else None,
            "all_changed_fraction":float(np.mean(h>0)),
            "all_mean_hamming":float(np.mean(h)),
            "total_different_bits":int(np.sum(h))}
    return {"seed":seed,"group_size":int(len(group)),"target":int(target),"snapshots":output}

def modulated_seed(seed,mode,period=None,post_steps=800):
    init=np.random.default_rng(seed)
    pos=init.random((40,2)); states=init.integers(0,65536,40,dtype=np.uint32)
    mr=np.random.default_rng(seed+2000003); ir=np.random.default_rng(seed+1000003)
    pos,states,mr,ir=advance(pos,states,mr,ir,"xor",400)
    lab,sizes=labels_components(pos); largest=max(sizes)
    target=min(i for i in range(40) if sizes[lab[i]]==largest)
    group=np.flatnonzero(lab==lab[target]); ext=np.array([i for i in range(40) if i not in set(group)])
    snap=(pos.copy(),states.copy(),copy.deepcopy(mr.bit_generator.state),copy.deepcopy(ir.bit_generator.state))
    branches={}
    for name in ("control","perturbed"):
        p,st=snap[0].copy(),snap[1].copy()
        mri,iri=clone_rng(snap[2]),clone_rng(snap[3])
        rule_rng=np.random.default_rng(seed+4000003)
        if name=="perturbed": st[target]^=np.uint32(3)
        records={"0":st.copy()}
        for t in range(1,post_steps+1):
            pairs=move_and_pairs(p,mri,iri)
            for i,j in pairs:
                i,j=int(i),int(j); tgt=i if iri.random()<.5 else j
                if mode=="xor": q=0.0
                elif mode=="ctx": q=1.0
                elif mode=="static_half": q=.5
                else: q=.5+.5*math.sin(2*math.pi*t/period)
                if rule_rng.random()<q: new=update_context(p,st,i,j,tgt)
                else: new=int(st[i])^int(st[j])
                st[tgt]=new
            if t in (10,50,100,200,400,800): records[str(t)]=st.copy()
        branches[name]=(p,records)
    assert np.array_equal(branches["control"][0],branches["perturbed"][0])
    out={}
    for t in ("0","10","50","100","200","400","800"):
        a,b=branches["control"][1][t],branches["perturbed"][1][t]
        h=np.array([(int(a[i])^int(b[i])).bit_count() for i in range(40)])
        out[t]={"group_mean_hamming":float(np.mean(h[group])),
                "external_mean_hamming":float(np.mean(h[ext])),
                "all_mean_hamming":float(np.mean(h)),
                "changed_fraction":float(np.mean(h>0)),
                "total_different_bits":int(np.sum(h))}
    return {"seed":seed,"group_size":int(len(group)),"snapshots":out}

def run_experiment():
    stationary={}
    for rule in ("xor","ctx_local"):
        stationary[rule]=[compare_branches(s,rule) for s in SEEDS]
    conditions=[("xor",None),("ctx",None),("static_half",None)]+[("periodic",p) for p in PERIODS]
    modulated={}
    for mode,period in conditions:
        key=mode if period is None else f"period_{period}"
        modulated[key]=[modulated_seed(s,mode,period) for s in SEEDS]
    return {"seeds":list(SEEDS),"pre_steps":400,"post_steps":800,
            "stationary":stationary,"modulated":modulated}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--pretty",action="store_true")
    args=parser.parse_args()
    print(json.dumps(run_experiment(),indent=2 if args.pretty else None))
