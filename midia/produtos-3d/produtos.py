"""Ilustrações 3D dos produtos principais (Blender/Cycles): python3 produtos.py steel|tampa|carenagem [amostras] [escala%]
Forma do Steel Wall pelas vistas do catálogo técnico; tampas e carenagens pelo catálogo geral e pelas fotos. Medidas do Steel Wall são ilustrativas."""
import bpy,sys,math
from mathutils import Vector
q=sys.argv[1];sam=int(sys.argv[2]) if len(sys.argv)>2 else 64;esc=int(sys.argv[3]) if len(sys.argv)>3 else 100
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,metal,rough,span=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=metal;b.inputs['Roughness'].default_value=rough
    if span:
        g=t.nodes.new('ShaderNodeNewGeometry');v=t.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=62;t.links.new(g.outputs['Position'],v.inputs['Vector'])
        bw=t.nodes.new('ShaderNodeRGBToBW');t.links.new(v.outputs['Color'],bw.inputs[0])
        for i,(a,z) in(('Base Color',(.50,.80)),('Roughness',(.30,.50))):
            r=t.nodes.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=a;r.inputs['To Max'].default_value=z;t.links.new(bw.outputs[0],r.inputs['Value']);t.links.new(r.outputs[0],b.inputs[i])
    return m
G=mat('galv',(.7,.72,.74),1,.4,True);W=mat('pvc',(.86,.87,.88),0,.32);WE=mat('esg',(.80,.80,.78),0,.35);R=mat('q',(.62,.02,.02),0,.35);B=mat('f',(.01,.13,.55),0,.35);L=mat('lat',(.72,.42,.13),1,.24);K=mat('esc',(.03,.03,.035),0,.6)
def fin(o,m,bev=.0012):
    o.data.materials.clear();o.data.materials.append(m)
    if bev:
        x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=2;x.limit_method='ANGLE'
    return o
def box(x0,x1,y0,y1,z0,z1,m,bev=.0012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,rotation=False);return fin(o,m,bev)
def cyl(a,b,r,m):
    a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,location=(a+b)/2,vertices=48);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();fin(o,m,.001)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def rr(w,h,r,t,loc,m):  # placa arredondada no plano XZ
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=t/2;c.bevel_depth=min(.0015,t*.25);c.bevel_resolution=2
    s=c.splines.new('POLY');P=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(11):
            a=math.radians(a0+9*k);P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    s.points.add(len(P)-1)
    for p,(x,z) in zip(s.points,P):p.co=(x,z,0,1)
    s.use_cyclic_u=True;o=bpy.data.objects.new('p',c);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=loc
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.convert(target='MESH');o=bpy.context.object;bpy.ops.object.transform_apply();o.data.materials.clear();o.data.materials.append(m);return o
def cut(o,c):
    x=o.modifiers.new('x','BOOLEAN');x.object=c;x.operation='DIFFERENCE';x.solver='EXACT';o.modifiers.move(len(o.modifiers)-1,0);c.hide_render=True;c.hide_viewport=False;c.display_type='WIRE'
if q=='steel':
    w,d,e,pf,sp=.62,.30,.004,.042,1.02;H=2.6
    def poste(x,y,z0,z1,fx,fy):  # perfil em C
        X=(x,x+fx*pf);Y=(y,y+fy*pf);x0,x1=sorted(X);y0,y1=sorted(Y)
        box(x0,x1,*sorted((y,y+fy*e)),z0,z1,G);box(*sorted((x,x+fx*e)),y0,y1,z0,z1,G);box(*sorted((x+fx*(pf-e),x+fx*pf)),y0,y1,z0,z1,G)
    for x,fx in((-w/2,1),(w/2,-1)):
        for y,fy in((-d/2,1),(d/2,-1)):
            poste(x,y,0,sp-.007,fx,fy);poste(x,y,sp+.007,H,fx,fy)
            x0,x1=sorted((x+fx*.007,x+fx*(pf-.007)));y0,y1=sorted((y+fy*.006,y+fy*(pf-.006)));box(x0,x1,y0,y1,sp-.05,sp+.05,G)
    def tr(z0,z1,y=-d/2-.003): return box(-w/2+.002,w/2-.002,y,y+.003,z0,z1,G,.0008)
    paineis=[(.17,.42),(.66,.92),(1.36,1.62)]
    for a,b in paineis:tr(a,b)
    for a in(.02,1.09,1.92,2.50):tr(a,a+.055)
    for a in(.02,.66,1.09,1.60,2.05,2.50):tr(a,a+.05,d/2)
    for x in(-w/2-.003,w/2):
        for a in(.02,.52,1.09,1.55,2.02,2.50):box(x,x+.003,-d/2+.002,d/2-.002,a,a+.05,G,.0008)
    for z0,z1 in paineis:  # parafusos
        for x in(-w/2+.021,w/2-.021):
            for z in(z0+.03,z1-.03):cyl((x,-d/2-.002,z),(x,-d/2-.007,z),.006,G)
    cyl((.06,.07,0),(.06,.07,2.6),.05,WE);cyl((.185,.07,0),(.185,.07,2.6),.0375,WE)
    for z in(.55,1.28,2.2):cyl((.06,.07,z),(.06,.07,z+.07),.057,WE);cyl((.185,.07,z),(.185,.07,z+.06),.044,WE)
    yp=-d/2+.055
    for x,m in((-.18,R),(-.085,B)):
        cyl((x,yp,.10),(x,yp,1.93),.0135,m)
        for z in(1.93,.045):
            cyl((x,yp,z),(x,yp,z+.06),.019,L);cyl((x,yp,z+.03),(x,-d/2-.05,z+.03),.0135,L);cyl((x,-d/2-.05,z+.03),(x,-d/2-.075,z+.03),.02,L)
        for z in(1.2,1.8):cyl((x,yp,z),(x,yp,z+.02),.021,K)
    alvo=(0,0,1.3);az,el,alt,res=-33,9,2.86,(900,2300)
elif q=='tampa':
    def tampa(W_,H_,loc,vent):
        x,y,z=loc;f=rr(W_,H_,.022,.012,(x,y,z),W);iw,ih=W_*.84,H_*.8
        cut(f,rr(iw+.005,ih+.005,.014,.05,(x,y,z),W));rr(iw,ih,.012,.010,(x,y-.0015,z),W) if not vent else None
        bk=rr(iw+.02,ih+.02,.014,.003,(x,y+.0085,z),K if vent else W)
        if vent:
            t=rr(iw,ih,.012,.008,(x,y-.0015,z),W);n=11
            for k in range(n):
                zz=z+(k-(n-1)/2)*ih*.062;l=iw*.66*(1-max(0,abs(k-(n-1)/2)-2.4)*.17);cut(t,rr(l,ih*.026,ih*.0125,.04,(x,y,zz),W))
    tampa(.5,.3,(0,.06,.37),False);tampa(.3,.2,(.10,-.10,.115),True)
    alvo=(.0,0,.27);az,el,alt,res=-24,10,.60,(1300,1300)
else:
    a,p,h,e,fl=.30,.16,.76,.004,.035
    f=box(-a/2,a/2,-p,-p+e,0,h,W,.002);sx=.02
    cut(f,box(sx-.032,sx+.032,-p-.05,-p+.05,h-.18,h+.1,W,0));cc=cyl((sx,-p-.05,h-.18),(sx,-p+.05,h-.18),.032,W);cut(f,cc)
    for s in(-1,1):
        x0,x1=sorted((s*a/2,s*(a/2-e)));box(x0,x1,-p,0,0,h,W,.0015);x0,x1=sorted((s*(a/2-e),s*(a/2+fl)));box(x0,x1,-e,0,0,h,W,.0015)
    alvo=(0,-p/2,h/2);az,el,alt,res=-32,16,.90,(900,1500)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;bg=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.75,.82,.9,1);bg.inputs[1].default_value=.32 if q=='steel' else .2
A=Vector(alvo);S=alt
def luz(dx,dy,dz,sz,p):
    l=bpy.data.lights.new('l','AREA');l.size=sz*S;l.energy=p*S*S;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=A+Vector((dx,dy,dz))*S;o.rotation_euler=(A-o.location).to_track_quat('-Z','Y').to_euler()
k=1.0 if q=='steel' else .62
luz(-1.1,-1.5,1.0,1.1,46*k);luz(1.6,-.7,.2,.7,16*k if q=='steel' else 5*k);luz(.6,1.5,1.1,.9,26*k)
c=bpy.data.cameras.new('c');c.type='PERSP';c.sensor_fit='VERTICAL';c.angle=math.radians(16);co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
D=alt/2/math.tan(math.radians(8))*1.06;ar,er=math.radians(az),math.radians(el);co.location=A+Vector((math.sin(ar)*math.cos(er),-math.cos(ar)*math.cos(er),math.sin(er)))*D;co.rotation_euler=(A-co.location).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';sc.cycles.samples=sam;sc.cycles.use_denoising=True;r.film_transparent=True;r.resolution_x,r.resolution_y=res;r.resolution_percentage=esc;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35 if q=='steel' else .95
r.filepath=f'/home/claude/work/r3/{q}.png';bpy.ops.render.render(write_still=True)
