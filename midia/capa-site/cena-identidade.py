import numpy as np,cv2
W,H=1760,1640
def load(n,poly=None,wb=1.0,gain=1.5):
    im=cv2.imread(n+'.png',-1).astype('float32')/255
    a=im[...,3];a=np.clip((a-.45)/.45,0,1);a=a*a*(3-2*a)
    if poly:
        m=np.zeros(a.shape,'uint8');s=im.shape[1]/480;cv2.fillPoly(m,[np.array([[(x)*s,(y)*s] for x,y in poly],'int32')],255,cv2.LINE_AA);a=a*m/255
    k,l,st,_=cv2.connectedComponentsWithStats((a>.2).astype('uint8'))
    big=np.isin(l,[i for i in range(1,k) if st[i,4]>a.size*.0006]);a=a*cv2.GaussianBlur(big.astype('float32'),(5,5),0)
    c=im[...,:3]
    # tira o amarelado da iluminação (BGR), sem mexer nas cores fortes dos tubos
    sat=(c.max(2)-c.min(2))/(c.max(2)+1e-3);B,G,R=c[...,0],c[...,1],c[...,2]
    w=np.clip(1-(sat-.25)/.25,0,1);am=(R>=G)&(G>B)&((R-G)<.45*(G-B)+.01);w=np.maximum(w,am*np.clip(1-(sat-.62)/.1,0,1));w=cv2.GaussianBlur(w.astype('float32'),(0,0),1.5)[...,None]
    g=c.mean(2,keepdims=True);c=c*(1-.9*w)+g*np.array([1.03,1.0,.97],'float32')*.9*w
    c=c*gain;c=np.where(c>.75,.75+.25*np.tanh((c-.75)/.25),c)
    c=np.clip(c+.16*(c-.45)*(1-np.abs(2*np.clip(c,0,1)-1)),0,1)
    ys,xs=np.where(a>.3);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    return c[y0:y1,x0:x1].astype('float32'),a[y0:y1,x0:x1].astype('float32')
p,pa=load('parede1',[(118,80),(178,40),(378,72),(372,400),(357,800),(338,806),(214,853),(200,853),(158,798)],gain=1.45)
ph=pa.shape[0];ty=(np.arange(ph)/ph)[:,None,None];t=np.clip((.215-ty)/.012,0,1)
g=p.mean(2,keepdims=True);g=.30+.62*np.clip((g-.25)/.75,0,1)**1.25
p=(p*(1-t)+g*np.array([1.03,1,.97])*t).astype('float32')
k,ka=load('ppr',gain=1.5)
# perfil direito do quadro: a foto corta a borda, entao espelha o perfil esquerdo
hh,ww=ka.shape;rw=int(ww*.075)
k[:, ww-rw:]=k[:, :rw][:, ::-1];ka[:, ww-rw:]=ka[:, :rw][:, ::-1]
a0,a1,b0=int(ww*.80),ww-rw,int(ww*.62);n=a1-a0;hb=int(hh*.075)
k[:hb,a0:a1]=k[:hb,b0:b0+n];ka[:hb,a0:a1]=ka[:hb,b0:b0+n]
hs=cv2.cvtColor(np.clip(k,0,1),cv2.COLOR_BGR2HSV);gr=(hs[...,0]>70)&(hs[...,0]<180);hs[...,1]=np.where(gr,np.clip(hs[...,1]*1.15,0,1),hs[...,1]);hs[...,2]=np.where(gr,np.clip(hs[...,2]*1.25,0,1),hs[...,2]);k=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR)
yy,xx=np.mgrid[0:H,0:W].astype('float32')
navy=np.array([24,17,11],'float32')/255
fl=1330
gl=np.exp(-(((xx-1010)/640)**2+((yy-650)/620)**2))[...,None]
bg=navy*(1)+gl*np.array([.27,.19,.12],'float32')
floor=np.clip((yy-fl)/260,0,1)[...,None]
fg=np.exp(-(((xx-1010)/700)**2+((yy-fl-60)/210)**2))[...,None]
hor=np.clip((yy-(fl-190))/190,0,1)[...,None]
bg=bg*(1-.35*hor)+hor*fg*np.array([.17,.13,.09],'float32')
# corte de prédio, bem discreto, ao fundo
ln=np.zeros((H,W),'float32')
for y in range(60,1140,118): cv2.line(ln,(440,y),(1720,y),1,2,cv2.LINE_AA)
for x in range(440,1721,160): cv2.line(ln,(x,60),(x,1122),1,2 if (x-440)%320==0 else 1,cv2.LINE_AA)
ln*=np.clip((xx-480)/450,0,1)*np.clip((1120-yy)/500,0,1)*np.clip(yy/200,0,1)
bg=bg+ln[...,None]*np.array([.11,.085,.06],'float32')
d=np.minimum(np.minimum(xx,W-1-xx)/560,np.minimum(yy,H-1-yy)/420);d=np.clip(d,0,1);d=(d*d*(3-2*d))[...,None]
bg=navy+(bg-navy)*d
out=bg.copy()
def put(c,a,h,cx,base,dim=1,blur=0,refl=.28,sh=.55):
    global out
    s=h/c.shape[0];w=int(c.shape[1]*s);h=int(h)
    c=cv2.resize(c*a[...,None],(w,h),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    x=int(cx-w/2);y=int(base-h)
    L=np.zeros((H,W,3),'float32');A=np.zeros((H,W),'float32')
    if refl==0: pass
    def blit(dst,src,X,Y):
        x0,y0=max(X,0),max(Y,0);x1,y1=min(X+src.shape[1],W),min(Y+src.shape[0],H)
        if x1>x0 and y1>y0: dst[y0:y1,x0:x1]=src[y0-Y:y1-Y,x0-X:x1-X]
    # reflexo
    blit(L,c[::-1],x,int(base)-6);blit(A,a[::-1],x,int(base)-6)
    f=np.clip(1-(yy-base)/(h*.22),0,1)**1.6*refl*(yy>base-6)
    L=cv2.GaussianBlur(L,(0,0),5);A=cv2.GaussianBlur(A,(0,0),5);out=out*(1-(A*f)[...,None])+L*f[...,None]*dim
    # sombra no piso
    S=np.exp(-(((xx-cx)/(w*.62))**2+((yy-base+8)/(h*.028))**2)*1.6)*sh;out=out*(1-S[...,None])
    L[:]=0;A[:]=0;blit(L,c,x,y);blit(A,a,x,y)
    if blur: L=cv2.GaussianBlur(L,(0,0),blur);A=cv2.GaussianBlur(A,(0,0),blur)
    haze=navy+np.array([.16,.12,.08],'float32')
    out=out*(1-A[...,None])+(L*dim+haze*A[...,None]*(1-dim))
for (h,cx,b,dm,bl) in [(650,1618,1160,.45,2.0),(775,1490,1200,.58,1.4),(930,1325,1255,.75,.8),(1150,1085,1340,.95,0)]: put(p,pa,h,cx,b,dm,bl,0,.5)
put(k,ka,1000,480,1430,1.0,0,.16,.4)
cv2.imwrite('cena2.png',(np.clip(out,0,1)*255+.5).astype('uint8'))
