#!/usr/bin/env python3
"""Large-deflection (von Karman) Ritz estimate: 4 mm polycarbonate window, 500 N on a 100x100 mm patch in the middle.
Edges simply supported out of plane; in plane either free to slide out of the frame (worst for popping out) or held.
fenster.py [thickness mm] [modulus MPa] [free|held] [long side] [short side]; without values: 4 2300 free 590 383"""
import numpy as np, sys
from scipy.optimize import minimize
E,nu,t=2300.,0.37,float(sys.argv[1]) if len(sys.argv)>1 else 4.
if len(sys.argv)>2: E=float(sys.argv[2])
a,b=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (590.,383.)  # free opening, long and short side
F,p=500.,100.
D=E*t**3/12/(1-nu**2); C=E*t/(1-nu**2)
# quarter symmetry: use odd sine terms, quadrature on the quarter plate
M,N=9,7
ms=np.arange(1,2*M,2); ns=np.arange(1,2*N,2)
nx,ny=72,28
gx,wx=np.polynomial.legendre.leggauss(nx); gy,wy=np.polynomial.legendre.leggauss(ny)
x=(gx+1)/2*a/2; y=(gy+1)/2*b/2; W=np.outer(wx*a/4,wy*b/4)
def S(k,L,s): return np.sin(np.outer(s,k)*np.pi/L)
def Cc(k,L,s): return np.cos(np.outer(s,k)*np.pi/L)
kx=ms*np.pi/a; ky=ns*np.pi/b
Sx,Cx,Sy,Cy=S(ms,a,x),Cc(ms,a,x),S(ns,b,y),Cc(ns,b,y)
# in-plane displacements relative to the plate centre: u odd about x=a/2, v odd about y=b/2, even in the other direction
P,Q=8,6
xi=(x-a/2)/(a/2); et=(y-b/2)/(b/2)
def leg(n,s):   # value and derivative of s^(n)
    return s**n, n*s**(n-1) if n else 0*s
Uo=[leg(2*i+1,xi) for i in range(P)]; Ue=[leg(2*i,et) for i in range(Q)]
Vo=[leg(2*i+1,et) for i in range(Q)]; Ve=[leg(2*i,xi) for i in range(P)]
held=len(sys.argv)>3 and sys.argv[3]=='held'
ua=np.array([o[0]*(1-xi**2 if held else 1) for o in Uo]).T; uad=np.array([(o[1]*(1-xi**2)-2*xi*o[0]) if held else o[1] for o in Uo]).T/(a/2)
ub=np.array([e[0] for e in Ue]).T; ubd=np.array([e[1] for e in Ue]).T/(b/2)
va=np.array([o[0]*(1-et**2 if held else 1) for o in Vo]).T; vad=np.array([(o[1]*(1-et**2)-2*et*o[0]) if held else o[1] for o in Vo]).T/(b/2)
vb=np.array([e[0] for e in Ve]).T; vbd=np.array([e[1] for e in Ve]).T/(a/2)
# load: patch mean of the shape functions
def patch(k,L): 
    q=k*np.pi/L; return (np.cos(q*(L/2-p/2))-np.cos(q*(L/2+p/2)))/(q*p)
load=F*np.outer(patch(ms,a),patch(ns,b))
s1,s2,s3=M*N,P*Q,Q*P
def fields(z):
    A=z[:s1].reshape(M,N); U=z[s1:s1+s2].reshape(P,Q); V=z[s1+s2:].reshape(P,Q)
    return A,U,V
def energy(z):
    A,U,V=fields(z)
    wxx=-(Sx*kx**2)@A@Sy.T; wyy=-Sx@A@(Sy*ky**2).T; wxy=(Cx*kx)@A@(Cy*ky).T
    w_x=(Cx*kx)@A@Sy.T; w_y=Sx@A@(Cy*ky).T
    ex=uad@U@ub.T+.5*w_x**2; ey=vb@V@vad.T+.5*w_y**2; g=ua@U@ubd.T+vbd@V@va.T+w_x*w_y
    Nx=C*(ex+nu*ey); Ny=C*(ey+nu*ex); G=C*(1-nu)/2; Nxy=G*g
    Mx=D*(wxx+nu*wyy); My=D*(wyy+nu*wxx); Mxy=D*(1-nu)*wxy
    en=4*np.sum(W*(.5*(Nx*ex+Ny*ey+Nxy*g)+.5*(Mx*wxx+My*wyy+2*Mxy*wxy)))-np.sum(load*A)
    # gradient
    gA=4*(-(Sx*kx**2).T@(W*Mx)@Sy-Sx.T@(W*My)@(Sy*ky**2)+2*(Cx*kx).T@(W*Mxy)@(Cy*ky)
        +(Cx*kx).T@(W*(Nx*w_x+Nxy*w_y))@Sy+Sx.T@(W*(Ny*w_y+Nxy*w_x))@(Cy*ky))-load
    gU=4*(uad.T@(W*Nx)@ub+ua.T@(W*Nxy)@ubd); gV=4*(vb.T@(W*Ny)@vad+vbd.T@(W*Nxy)@va)
    return en,np.concatenate([gA.ravel(),gU.ravel(),gV.ravel()])
sc=np.concatenate([1/np.sqrt(4*((D*((kx[:,None]**2+ky[None]**2)**2))*a*b/16)).ravel(),np.full(s2+s3,1/np.sqrt(C*2))])
f=lambda q:(lambda r:(r[0],r[1]*sc))(energy(q*sc))
z=np.zeros(s1+s2+s3)
r=minimize(f,z,jac=True,method='L-BFGS-B',options=dict(maxiter=2500,maxfun=4000,maxcor=60,ftol=1e-13,gtol=1e-8))
A,U,V=fields(r.x*sc)
c=lambda L,k:np.sin(k*np.pi/2)
w0=c(a,ms)@A@c(b,ns)
# edge pull-in along the long edge (y=0) : v at et=-1
xs=np.linspace(0,a/2,60); xs_=(xs-a/2)/(a/2)
v_edge=np.array([sum(V[i,j]*xx**(2*i)*(-1)**(2*j+1)*(0 if held else 1) for i in range(P) for j in range(Q)) for xx in xs_])
# stresses in the middle (outer fibre) + membrane, just outside the patch centre
def pt(X,Y):
    sx,cx=np.sin(kx*X),np.cos(kx*X); sy,cy=np.sin(ky*Y),np.cos(ky*Y)
    wxx=-(sx*kx**2)@A@sy; wyy=-sx@A@(sy*ky**2); w_x=(cx*kx)@A@sy; w_y=sx@A@(cy*ky)
    X_=(X-a/2)/(a/2); Y_=(Y-b/2)/(b/2)
    fu=(1-X_**2) if held else 1; fv=(1-Y_**2) if held else 1
    ux=sum(U[i,j]*(((2*i+1)*X_**(2*i))*fu-(2*X_*X_**(2*i+1) if held else 0))*Y_**(2*j) for i in range(P) for j in range(Q))/(a/2)
    vy=sum(V[i,j]*(((2*j+1)*Y_**(2*j))*fv-(2*Y_*Y_**(2*j+1) if held else 0))*X_**(2*i) for i in range(P) for j in range(Q))/(b/2)
    ex=ux+.5*w_x**2; ey=vy+.5*w_y**2
    m=(E/(1-nu**2)*(ex+nu*ey),E/(1-nu**2)*(ey+nu*ex)); bnd=(6*D*(wxx+nu*wyy)/t**2,6*D*(wyy+nu*wxx)/t**2)
    out=[]
    for s in(1,-1):
        p1,p2=m[0]+s*bnd[0],m[1]+s*bnd[1]; out.append(np.sqrt(p1*p1+p2*p2-p1*p2))
    return max(out),m
sg=max(pt(a/2+dx,b/2+dy)[0] for dx in(0,25,50) for dy in(0,25,50))
print(f't={t} E={E:.0f} {"edges held" if held else "edges free to slide"}: middle bends in {w0:.1f} mm, edge pull-in per side {np.max(np.abs(v_edge)):.2f} mm, stress about {sg:.0f} MPa, {r.nit} steps, {r.message}')
