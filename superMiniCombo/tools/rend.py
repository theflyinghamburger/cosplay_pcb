import trimesh,numpy as np,sys
from PIL import Image
# small software renderer: orthographic z-buffer
def render(ms,az,el,W=1100,H=800):
    a,b=np.radians([az,el]); f=np.array([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)]); r=np.array([-np.sin(a),np.cos(a),0]); u=np.cross(f,r)
    R=np.stack([r,u,f]); V=[(m.vertices@R.T,m,c) for m,c in ms]; lo=np.min([v.min(0) for v,_,_ in V],0); hi=np.max([v.max(0) for v,_,_ in V],0); s=min(W/(hi[0]-lo[0]),H/(hi[1]-lo[1]))*.94
    Z=np.full((H,W),-1e9); I=np.full((H,W,3),255.); L=np.array([.35,.5,.8]); L/=np.linalg.norm(L)
    for v,m,c in V:
        p=np.c_[(v[:,0]-(lo[0]+hi[0])/2)*s+W/2,H/2-(v[:,1]-(lo[1]+hi[1])/2)*s,v[:,2]]; n=m.face_normals@R.T
        for F,nn in zip(m.faces,n):
            if nn[2]<=0: continue
            A,B,C=p[F]; x0,x1=int(max(0,min(A[0],B[0],C[0]))),int(min(W-1,max(A[0],B[0],C[0])+1)); y0,y1=int(max(0,min(A[1],B[1],C[1]))),int(min(H-1,max(A[1],B[1],C[1])+1))
            d=(B[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(B[1]-A[1])
            if abs(d)<1e-9 or x1<x0 or y1<y0: continue
            X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); w1=((X-A[0])*(C[1]-A[1])-(C[0]-A[0])*(Y-A[1]))/d; w2=((B[0]-A[0])*(Y-A[1])-(X-A[0])*(B[1]-A[1]))/d
            z=A[2]+w1*(B[2]-A[2])+w2*(C[2]-A[2]); k=(w1>=-1e-6)&(w2>=-1e-6)&(w1+w2<=1+1e-6)&(z>Z[y0:y1+1,x0:x1+1])
            Z[y0:y1+1,x0:x1+1][k]=z[k]; I[y0:y1+1,x0:x1+1][k]=np.array(c)*(.35+.65*max(0,nn@L))
    return Image.fromarray(I.astype('uint8'))
