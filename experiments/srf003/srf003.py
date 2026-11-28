"""SRF-003 graph geometry and spectral diagnostics; exploratory only."""
from __future__ import annotations
import argparse
import json
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.csgraph import shortest_path


def cycle_adjacency(n: int) -> np.ndarray:
    if n < 4: raise ValueError("n must be >= 4")
    a = np.zeros((n, n))
    for i in range(n): a[i, (i+1)%n] = a[(i+1)%n, i] = 1
    return a


def grid2d_adjacency(side: int) -> np.ndarray:
    if side < 2: raise ValueError("side must be >= 2")
    a = np.zeros((side*side, side*side))
    for y in range(side):
        for x in range(side):
            i = y*side+x
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+dx,y+dy
                if 0<=xx<side and 0<=yy<side: a[i,yy*side+xx]=1
    return np.maximum(a,a.T)


def random_geometric_adjacency(n: int, radius: float, seed: int) -> np.ndarray:
    if n < 4 or radius <= 0: raise ValueError("n >= 4 and radius > 0 required")
    p=np.random.default_rng(seed).random((n,2))
    delta=p[:,None,:]-p[None,:,:]
    a=(np.sum(delta*delta,axis=2)<=radius*radius).astype(float)
    np.fill_diagonal(a,0)
    return a


def laplacian(a: np.ndarray) -> np.ndarray:
    if a.ndim!=2 or a.shape[0]!=a.shape[1]: raise ValueError("adjacency must be square")
    if not np.allclose(a,a.T): raise ValueError("adjacency must be symmetric")
    if np.any(a<0): raise ValueError("weights must be nonnegative")
    return np.diag(a.sum(axis=1))-a


def diffusion_distances(L: np.ndarray, sigma: float) -> np.ndarray:
    if sigma<=0: raise ValueError("sigma must be positive")
    vals,vecs=eigh(L)
    z=vecs*np.exp(-sigma*np.maximum(vals,0))[None,:]
    norms=np.sum(z*z,axis=1); gram=z@z.T
    distances=np.sqrt(np.maximum(norms[:,None]+norms[None,:]-2*gram,0))
    # Self-distance is analytically zero; suppress floating-point cancellation.
    np.fill_diagonal(distances,0.0)
    return distances


def return_probability(eigenvalues: np.ndarray, sigmas: np.ndarray) -> np.ndarray:
    return np.array([np.mean(np.exp(-s*np.maximum(eigenvalues,0))) for s in sigmas])


def estimate_spectral_dimension(eigenvalues: np.ndarray, sigma_min=.2, sigma_max=5., points=40) -> dict:
    sigmas=np.geomspace(sigma_min,sigma_max,points)
    p=return_probability(eigenvalues,sigmas)
    ds=-2*np.gradient(np.log(np.maximum(p,1e-300)),np.log(sigmas))
    return {"sigma":sigmas.tolist(),"return_probability":p.tolist(),
            "spectral_dimension_curve":ds.tolist(),
            "spectral_dimension_median":float(np.median(ds)),
            "warning":"Exploratory finite-size estimator; inspect scaling window."}


def analyze_graph(name: str, a: np.ndarray, sigma: float) -> dict:
    L=laplacian(a); vals=eigh(L,eigvals_only=True)
    dist=shortest_path(a,directed=False,unweighted=True)
    finite=dist[np.isfinite(dist)]
    D=diffusion_distances(L,sigma); upper=D[np.triu_indices_from(D,k=1)]
    return {"name":name,"nodes":int(a.shape[0]),
            "connected_components":int(np.sum(np.isclose(vals,0,atol=1e-9))),
            "laplacian_min_eigenvalue":float(vals[0]),
            "laplacian_first_positive_eigenvalue":float(vals[1]) if len(vals)>1 else None,
            "shortest_path_mean":float(np.mean(finite)),
            "diffusion_distance_mean":float(np.mean(upper)),
            "spectral_dimension":estimate_spectral_dimension(vals)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--sizes",nargs="+",type=int,default=[32,64,128])
    parser.add_argument("--sigma",type=float,default=.8)
    parser.add_argument("--radius",type=float,default=.22)
    parser.add_argument("--seed",type=int,default=19)
    parser.add_argument("--output",default="srf003_results.json")
    args=parser.parse_args(); reports=[]
    for n in args.sizes:
        side=max(2,int(round(np.sqrt(n))))
        for name,a in [("cycle",cycle_adjacency(n)),
                       ("2d_grid",grid2d_adjacency(side)),
                       ("random_geometric",random_geometric_adjacency(n,args.radius,args.seed))]:
            reports.append(analyze_graph(name,a,args.sigma))
    with open(args.output,"w",encoding="utf-8") as f:
        json.dump({"status":"exploratory; no physical geometry claim","reports":reports},f,indent=2)


if __name__=="__main__": main()
