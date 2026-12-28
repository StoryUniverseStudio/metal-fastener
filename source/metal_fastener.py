"""Builds the parametric Metal fastener node group: a shaft with two ends you choose. Imported by the other scripts."""
import bpy,math
ENDS=('Rose','Flat','Domed','T-head','Countersunk','Point','None')
def build():
    g=bpy.data.node_groups.new('Metal fastener','GeometryNodeTree'); g.is_modifier=True; I=g.interface
    I.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); I.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
    def S(p,n,t,d=None,lo=None,hi=None,sub=None,tip=''):
        s=I.new_socket(n,in_out='INPUT',socket_type='NodeSocket'+t,parent=p); s.description=tip
        if sub: s.subtype=sub
        if d is not None: s.default_value=d
        if lo is not None: s.min_value=lo
        if hi is not None: s.max_value=hi
        return s
    p=I.new_panel('Shaft'); S(p,'Length','Float',.05,.0005,1,'DISTANCE','From under End 1 to under End 2, or to the tip of a point. For a rivet, the thickness of what it holds'); S(p,'Shaft width','Float',.004,.0004,.1,'DISTANCE'); shape=S(p,'Shaft shape','Menu'); S(p,'Taper','Float',.35,0,.9,'FACTOR','How much thinner it gets towards End 2'); S(p,'Bend','Float',0.,0,1,'FACTOR','For old, pulled nails')
    p=I.new_panel('End 1'); e1=S(p,'End 1','Menu'); S(p,'Size 1','Float',.012,.0005,.3,'DISTANCE','Head diameter'); S(p,'Height 1','Float',.004,.0002,.1,'DISTANCE','Head height, or the length of a point'); S(p,'Washer 1','Bool',False)
    p=I.new_panel('End 2'); e2=S(p,'End 2','Menu'); S(p,'Size 2','Float',.012,.0005,.3,'DISTANCE','Head diameter, or the length of a clenched tail'); S(p,'Height 2','Float',.012,.0002,.1,'DISTANCE','Head height, or the length of a point'); S(p,'Washer 2','Bool',False)
    p=I.new_panel('Washers'); S(p,'Washer size','Float',.018,.001,.5,'DISTANCE','Diameter'); S(p,'Washer thickness','Float',.0015,.0002,.03,'DISTANCE')
    p=I.new_panel('Condition'); S(p,'Seed','Int',1,0,100000,tip='A different fastener for each number')
    for n,d,tip in(('Unevenness',.5,'Heads slightly out of round, from being made by hand'),('Hammer marks',.5,'Small, shallow dents'),('Edge wear',.4,'Brighter, rubbed edges'),('Pitting',.3,'Small rust pits. Hero only')): S(p,n,'Float',d,0,1,'FACTOR',tip)
    p=I.new_panel('Materials'); S(p,'Metal','Material')
    menu=S(None,'Detail','Menu',tip='Hero for close-ups, Standard for a few metres away, Background for filling a scene')
    X=0
    def N(t,**k):
        nonlocal X
        n=g.nodes.new(t); X+=1; n.location=((X%40)*190,-(X//40)*320)
        for a,b in k.items(): setattr(n,a,b)
        return n
    L=g.links.new; gi=N('NodeGroupInput').outputs
    def put(v,s):
        if isinstance(v,(int,float,tuple)): s.default_value=v
        else: L(v,s)
    def m(op,*a):
        n=N('ShaderNodeMath',operation=op)
        for i,v in enumerate(a): put(v,n.inputs[i])
        return n.outputs[0]
    add=lambda *a:a[0] if len(a)==1 else m('ADD',a[0],add(*a[1:]))
    mul=lambda *a:a[0] if len(a)==1 else m('MULTIPLY',a[0],mul(*a[1:]))
    sub=lambda a,b:m('SUBTRACT',a,b); div=lambda a,b:m('DIVIDE',a,b); ab=lambda a:m('ABSOLUTE',a); mn=lambda a,b:m('MINIMUM',a,b); mx=lambda a,b:m('MAXIMUM',a,b); gt=lambda a,b:m('GREATER_THAN',a,b)
    gauss=lambda t:m('EXPONENT',mul(t,t,-1.)); cl=lambda v,a,b:mn(mx(v,a),b); sw=lambda f,a,b:add(mul(sub(1.,f),a),mul(f,b))
    def xyz(a,b,c):
        n=N('ShaderNodeCombineXYZ'); [put(v,n.inputs[i]) for i,v in enumerate((a,b,c))]; return n.outputs[0]
    def sep(v): n=N('ShaderNodeSeparateXYZ'); L(v,n.inputs[0]); return n.outputs[:3]
    def vadd(a,b): n=N('ShaderNodeVectorMath',operation='ADD'); put(a,n.inputs[0]); put(b,n.inputs[1]); return n.outputs[0]
    def rnd(i,a=0.,b=1.):
        c=N('FunctionNodeInputInt'); c.integer=i; n=N('FunctionNodeRandomValue',data_type='FLOAT'); f=[s for s in n.inputs if s.type=='VALUE']; f[0].default_value=a; f[1].default_value=b; L(c.outputs[0],n.inputs['ID']); L(gi['Seed'],n.inputs['Seed']); return [o for o in n.outputs if o.type=='VALUE'][0]
    def choose(sock,names):
        n=N('GeometryNodeMenuSwitch',data_type='INT'); n.enum_items.clear()
        for i,q in enumerate(names): n.enum_items.new(q); n.inputs[q].default_value=i
        L(gi[sock],n.inputs[0]); return n.outputs[0]
    def pick(idx,*v):
        n=N('GeometryNodeIndexSwitch',data_type='FLOAT'); [n.index_switch_items.new() for _ in v[2:]]; L(idx,n.inputs[0]); [put(q,n.inputs[i+1]) for i,q in enumerate(v)]; return n.outputs[0]
    lvl=choose('Detail',('Hero','Standard','Background')); menu.default_value='Hero'; sq=choose('Shaft shape',('Square','Round')); shape.default_value='Square'
    ty=[choose('End 1',ENDS),choose('End 2',ENDS+('Clenched',))]; e1.default_value='Rose'; e2.default_value='Point'
    hero=pick(lvl,1.,0.,0.); mid=pick(lvl,1.,1.,0.); eq=lambda a,b:m('COMPARE',a,b,.1); sin=lambda a:m('SINE',a); cos=lambda a:m('COSINE',a); sqrt=lambda a:m('SQRT',mx(a,0.)); H=math.pi/2
    Ln,un=gi['Length'],gi['Unevenness']; rs0=mul(gi['Shaft width'],.5); clench=eq(ty[1],7.); R=[mul(gi['Size 1'],.5),mul(gi['Size 2'],.5)]; Hh=[gi['Height 1'],gi['Height 2']]
    cs=[eq(q,4.) for q in ty]; plain=[gt(q,4.5) for q in ty]; pt=[eq(ty[0],5.),add(eq(ty[1],5.),clench)]
    # the shaft: s is the distance along it, starting under End 1
    rb=mul(rs0,1.25); th=mul(clench,1.72); d0c=mx(add(Ln,sub(mul(rs0,.8),rb)),mul(Ln,.3)); arc=mul(rb,th)
    sa=mul(cs[0],Hh[0]); sb=sw(clench,sub(Ln,mul(cs[1],Hh[1])),add(d0c,arc,gi['Size 2'])); span=sub(sb,sa)
    tip1=mul(pt[0],mn(Hh[0],mul(span,.45))); tip2=mul(pt[1],mn(Hh[1],sw(clench,mul(span,.9),mul(gi['Size 2'],.85))))
    k1=add(sa,tip1); k4=mx(sub(sb,tip2),k1); k2=sw(clench,k4,d0c); k3=sw(clench,k4,add(d0c,arc))
    def rs(s): return mul(rs0,sub(1.,mul(gi['Taper'],cl(div(s,sb),0.,1.))),sw(pt[0],1.,mx(m('POWER',cl(div(sub(s,sa),mx(tip1,1e-6)),0.,1.),.85),.05)),sw(pt[1],1.,mx(m('POWER',cl(div(sub(sb,s),mx(tip2,1e-6)),0.,1.),.85),.05)))
    # rows run from the middle of End 1, over its edge, down the shaft and round End 2
    nA,nB,nC,nD,nU=pick(lvl,26.,5.,2.),pick(lvl,9.,2.,1.),pick(lvl,6.,1.,1.),pick(lvl,6.,1.,1.),pick(lvl,8.,1.,1.); nE=add(nA,nB,nC,nD,nU)
    nt=pick(lvl,14.,3.,1.); ns=mx(m('ROUND',div(sub(k2,k1),pick(lvl,.0008,.012,1.))),pick(lvl,4.,add(1.,mul(gt(gi['Bend'],0.),4.)),add(1.,mul(gt(gi['Bend'],0.),2.)))); nb=pick(lvl,16.,4.,2.); nr=pick(lvl,14.,2.,1.)
    nrow=add(mul(nE,2.),mul(nt,2.),ns,nb,nr); ncol=pick(lvl,72.,14.,6.)
    gr=N('GeometryNodeMeshGrid'); gr.inputs[0].default_value=1.; gr.inputs[1].default_value=1.; L(add(nrow,1.),gr.inputs[2]); L(add(ncol,1.),gr.inputs[3])
    px,py,_=sep(N('GeometryNodeInputPosition').outputs[0]); i=m('ROUND',mul(add(px,.5),nrow)); j=m('ROUND',mul(add(py,.5),ncol)); raw=mul(div(j,ncol),4*H); ph=mul(div(m('MODULO',j,ncol),ncol),4*H); c,s_=cos(ph),sin(ph)
    off=[rnd(q,0.,60.) for q in(1,2,3)]
    def noise3(v,sc,det,o=0.):
        n=N('ShaderNodeTexNoise'); n.inputs['Detail'].default_value=det; put(sc,n.inputs['Scale']); L(vadd(v,xyz(add(off[0],o),off[1],off[2])),n.inputs['Vector']); return mul(sub(n.outputs[0],.5),2.4)
    def end(q,jj):
        t,Hq=ty[q],Hh[q]; hd=sub(1.,plain[q]); nhead=mul(hd,sub(1.,cs[q])); base=sw(plain[q],(0. if q==0 else Ln),(sa if q==0 else sb)); surf=rs((sa if q==0 else sb)); isT=eq(t,3.); w=mul(gi[f'Washer {q+1}'],nhead); wt=mul(gi['Washer thickness'],w)
        T=[]; at=jj
        for n in(nA,nB,nC,nD,nU): T.append(cl(div(at,n),0.,1.)); at=sub(at,n)
        tA,tB,tC,tD,tU=T; wob=add(1.,mul(noise3(xyz(mul(c,1.),mul(s_,1.),7.*q),1.1,1.,20.),un,.10,hd,sub(1.,mx(tU,mul(tC,w))),sub(1.,isT)))
        Re=sw(plain[q],mx(R[q],mul(surf,1.02)),surf); e=mul(mn(mul(Re,.09),mul(Hq,.14)),nhead,pick(t,.25,1.,.25,1.,0.,0.,0.,0.)); fr=sw(eq(t,2.),tA,sin(mul(tA,H))); r=mul(sub(Re,e),fr); f=div(r,Re)
        F=5.; st=4*H/F; f0=rnd(11+q,0.,st); kk=m('ROUND',div(sub(ph,f0),st)); jn=N('FunctionNodeRandomValue',data_type='FLOAT'); vs=[z for z in jn.inputs if z.type=='VALUE']; vs[0].default_value=-1.; vs[1].default_value=1.; L(add(m('FLOORED_MODULO',kk,F),50.+10*q),jn.inputs['ID']); L(gi['Seed'],jn.inputs['Seed']); jit=[z for z in jn.outputs if z.type=='VALUE'][0]
        d=mul(f,cos(sub(ph,add(f0,mul(kk,st))))); rose=mx(mn(sub(1.,mul(f,f,.12)),mul(sub(1.,div(d,1.12)),add(1.3,mul(jit,.12)))),.12)
        z=mul(Hq,nhead,pick(t,rose,sub(1.,mul(f,f,.06)),add(.14,mul(.86,sqrt(sub(1.,mul(fr,fr))))),sub(1.,mul(f,f,c,c,.35)),0.,0.,0.,0.))
        a=mul(cl(div(tB,.7),0.,1.),H); z=sub(z,mul(e,sub(1.,cos(a)))); r=add(r,mul(e,sin(a))); z=mul(z,sub(1.,cl(div(sub(tB,.7),.3),0.,1.)))
        Rw=mx(mul(gi['Washer size'],.5),mul(Re,1.12)); r=add(r,mul(sub(Rw,r),tC,w)); z=add(z,mul(wt,sub(1.,tD)),mul(Hq,tU,cs[q],-1.)); r=sw(tU,mul(r,wob),rs(sa if q==0 else sb))
        back=mx(mul(tC,w),tU); ky=sw(isT,1.,sw(back,div(mul(surf,1.15),Re),1.)); sp=pick(sq,9.,2.); pw=sw(mul(tU,tU),sw(plain[q],sw(mul(isT,sub(1.,mul(tC,w))),2.,8.),sp),sp)
        s=sub(base,z) if q==0 else add(base,z); near=mul(gauss(div(sub(f,1.),.055)),hd,sub(1.,tU)); near=mx(near,mul(gauss(div(sub(tB,.4),.5)),gt(tB,0.),hd,sub(1.,mx(tC,tU)))); return s,r,ky,pw,near
    E1=end(0,mn(i,nE)); E2=end(1,mn(sub(nrow,i),nE)); u=cl(sub(i,nE),0.,sub(nrow,mul(nE,2.))); s=k0=sa
    for n,a,b in((nt,sa,k1),(ns,k1,k2),(nb,k2,k3),(nr,k3,k4),(nt,k4,sb)): s=add(s,mul(cl(div(u,n),0.,1.),sub(b,a))); u=sub(u,n)
    on1=m('LESS_THAN',i,add(nE,-.5)); on2=gt(i,add(sub(nrow,nE),.5)); ch=lambda a,b,c_:sw(on2,sw(on1,c_,a),b)
    s,r,ky,pw,near=(ch(a,b,c_) for a,b,c_ in zip(E1,E2,(s,rs(s),1.,pick(sq,9.,2.),0.)))
    rad=m('POWER',add(m('POWER',mx(ab(c),1e-6),pw),m('POWER',mx(ab(s_),1e-6),pw)),div(-1.,pw)); lx,ly=mul(r,rad,c),mul(r,ky,rad,s_)
    # clenched tail and bent nails
    fb=cl(div(sub(s,d0c),rb),0.,th); run=mul(mx(sub(s,add(d0c,arc)),0.),clench); bn=cl(div(sub(s,mul(sb,.25)),mul(sb,.75)),0.,1.2)
    cx=add(mul(rb,sub(1.,cos(fb))),mul(run,sin(fb)),mul(gi['Bend'],sb,.28,bn,bn)); dep=add(sw(clench,s,mn(s,d0c)),mul(rb,sin(fb)),mul(run,cos(fb)))
    top=gt(add(m('LESS_THAN',i,add(nA,-.0)),gt(i,sub(nrow,nA))),.5); pos=xyz(add(cx,mul(lx,cos(fb))),ly,sub(mul(lx,sin(fb)),dep))
    cap=N('GeometryNodeCaptureAttribute',domain='POINT'); [cap.capture_items.new('FLOAT',q) for q in('near','u1','v1','u2','v2')]; L(gr.outputs[0],cap.inputs[0]); big=mx(R[0],rs0)
    for q,k in zip((near,lx,ly,s,mul(raw,rs0)),('near','u1','v1','u2','v2')): L(q,cap.inputs[k])
    ft=N('GeometryNodeCaptureAttribute',domain='FACE'); ft.capture_items.new('FLOAT','top'); L(cap.outputs[0],ft.inputs[0]); L(gt(add(m('LESS_THAN',i,nA),gt(i,sub(nrow,nA))),.4),ft.inputs['top']); C=cap.outputs
    geo=ft.outputs[0]
    def store(n,val,dt,dom):
        nonlocal geo
        q=N('GeometryNodeStoreNamedAttribute',data_type=dt,domain=dom); q.inputs['Name'].default_value=n; L(geo,q.inputs['Geometry']); L(val,q.inputs['Value']); geo=q.outputs[0]
    tp=gt(ft.outputs['top'],.4); store('UVMap',xyz(add(sw(tp,C['u2'],C['u1']),rnd(21,0.,3.)),add(sw(tp,C['v2'],C['v1']),rnd(22,0.,3.)),0.),'FLOAT2','CORNER')
    sp=N('GeometryNodeSetPosition'); L(geo,sp.inputs['Geometry']); L(pos,sp.inputs['Position']); md=N('GeometryNodeMergeByDistance'); L(sp.outputs[0],md.inputs[0]); md.inputs['Distance'].default_value=1e-6
    P=N('GeometryNodeInputPosition').outputs[0]; nor=N('GeometryNodeInputNormal').outputs[0]; cell=mul(big,.42)
    v=N('ShaderNodeTexVoronoi',voronoi_dimensions='3D',feature='SMOOTH_F1'); v.inputs['Smoothness'].default_value=.2; L(div(1.,cell),v.inputs['Scale']); L(vadd(P,xyz(off[0],off[1],off[2])),v.inputs['Vector']); vd=v.outputs['Distance']
    ham=mul(sub(mul(vd,vd),.25),cell,.16,gi['Hammer marks'],mid); wav=mul(noise3(P,div(.55,big),1.,5.),big,.03,un,mid)
    pn=N('ShaderNodeTexNoise'); pn.inputs['Scale'].default_value=620.; pn.inputs['Detail'].default_value=2.; L(vadd(P,xyz(off[2],off[0],off[1])),pn.inputs['Vector']); area=cl(add(.35,noise3(P,70.,2.,31.)),0.,1.); pit=mul(cl(mul(sub(pn.outputs[0],sub(.66,mul(area,.12))),9.),0.,1.),gi['Pitting'],hero,sub(1.,C['near']))
    cw=N('GeometryNodeCaptureAttribute',domain='POINT'); [cw.capture_items.new('FLOAT',q) for q in('wear','cav')]; L(md.outputs[0],cw.inputs[0]); L(mul(C['near'],cl(add(.7,mul(noise3(P,160.,2.,9.),.7)),0.,1.3),gi['Edge wear'],1.5,mid),cw.inputs['wear']); L(pit,cw.inputs['cav'])
    slim=cl(div(gi['Shaft width'],.003),.2,1.); dsp=N('ShaderNodeVectorMath',operation='SCALE'); L(nor,dsp.inputs[0]); L(add(ham,wav,mul(pit,slim,-.00018)),dsp.inputs['Scale'])
    fin=N('GeometryNodeSetPosition'); L(cw.outputs[0],fin.inputs['Geometry']); L(dsp.outputs[0],fin.inputs['Offset']); geo=fin.outputs[0]
    store('wear',cl(cw.outputs['wear'],0.,1.),'FLOAT','POINT'); store('cavity',cl(cw.outputs['cav'],0.,1.),'FLOAT','POINT')
    n=N('GeometryNodeSetMaterial'); L(geo,n.inputs['Geometry']); L(gi['Metal'],n.inputs['Material']); geo=n.outputs[0]
    n=N('GeometryNodeSetShadeSmooth'); L(geo,n.inputs[0]); L(gt(mid,.5),n.inputs['Shade Smooth'] if 'Shade Smooth' in n.inputs else n.inputs[2]); geo=n.outputs[0]
    n=N('GeometryNodeSetShadeSmooth',domain='EDGE'); L(geo,n.inputs[0]); L(m('LESS_THAN',N('GeometryNodeInputMeshEdgeAngle').outputs[0],.75),n.inputs['Shade Smooth'] if 'Shade Smooth' in n.inputs else n.inputs[2]); L(n.outputs[0],N('NodeGroupOutput').inputs[0]); return g
def new(name,g,col,**k):
    o=bpy.data.objects.new(name,bpy.data.meshes.new(name)); col.objects.link(o); md=o.modifiers.new('Metal fastener','NODES'); md.node_group=g; setin(md,**k); return o
def setin(md,**k):
    ids={s.name:s.identifier for s in md.node_group.interface.items_tree if s.item_type=='SOCKET' and s.in_out=='INPUT'}
    for n,v in k.items(): getattr(md.properties.inputs,ids[n.replace('_',' ')]).value=v
