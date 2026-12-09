"""Small educational coding models, not NR transport-channel implementations."""
import numpy as np

def ldpc_encode(bits):
    """Systematic (7,4) sparse parity-check teaching code."""
    u=np.asarray(bits,dtype=int)
    if u.shape[-1]!=4 or np.any((u!=0)&(u!=1)):
        raise ValueError("four binary information bits required")
    p=np.stack((u[...,0]^u[...,1]^u[...,3],u[...,0]^u[...,2]^u[...,3],u[...,1]^u[...,2]^u[...,3]),axis=-1)
    return np.concatenate((u,p),axis=-1)

def ldpc_decode(llr, iterations=10):
    """Sum-product decoding of the small sparse parity-check code."""
    H=np.array([[1,1,0,1,1,0,0],[1,0,1,1,0,1,0],[0,1,1,1,0,0,1]],bool)
    l=np.asarray(llr,dtype=float)
    if l.shape[-1]!=7 or iterations<1:
        raise ValueError("seven LLRs and positive iteration count required")
    q=l[...,None,:]*H
    for _ in range(iterations):
        r=np.zeros_like(q)
        for i in range(3):
            idx=np.flatnonzero(H[i])
            for j in idx:
                prod=np.prod(np.tanh(q[...,i,idx[idx!=j]]/2),axis=-1)
                r[...,i,j]=2*np.arctanh(np.clip(prod,-1+1e-12,1-1e-12))
        posterior=l+r.sum(axis=-2)
        q=(posterior[...,None,:]-r)*H
    return (posterior[...,:4]<0).astype(int)

def polar_encode(u):
    """Arikan binary transform without bit reversal; length must be a power of two."""
    x=np.asarray(u,dtype=int).copy()
    n=x.shape[-1]
    if n<1 or n&(n-1) or np.any((x!=0)&(x!=1)):
        raise ValueError("binary power-of-two block required")
    step=1
    while step<n:
        for i in range(0,n,2*step):
            x[...,i:i+step]^=x[...,i+step:i+2*step]
        step*=2
    return x

def polar_bec_reliability(n, erasure):
    """Synthetic-channel erasure probabilities for a binary erasure channel."""
    if n<1 or n&(n-1) or not 0<=erasure<=1:
        raise ValueError("invalid block length or erasure probability")
    z=np.array([erasure])
    while z.size<n:
        z=np.stack((2*z-z*z,z*z),axis=-1).ravel()
    return z

def adaptive_goodput(sinr_db, thresholds_db, efficiencies):
    """Illustrative threshold-based MCS selection, not standardized CQI mapping."""
    t=np.asarray(thresholds_db,dtype=float)
    e=np.asarray(efficiencies,dtype=float)
    if t.ndim!=1 or t.size==0 or t.shape!=e.shape or np.any(np.diff(t)<=0) or np.any(e<0):
        raise ValueError("ordered thresholds and matching nonnegative efficiencies required")
    i=np.searchsorted(t,sinr_db,side="right")
    return np.concatenate(([0.],e))[i]
