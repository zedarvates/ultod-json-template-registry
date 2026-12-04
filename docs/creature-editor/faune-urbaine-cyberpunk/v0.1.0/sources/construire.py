import json,struct,math
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
import trimesh
ROOT=Path(__file__).resolve().parents[1]
V=np.array
def rx(a):return Rotation.from_rotvec([a,0,0])
def qx(a):return rx(a).as_quat().tolist()
def toward(a,b):
    v=np.asarray(b)-a;v=v/np.linalg.norm(v)
    q=np.r_[np.cross([0,1,0],v),1+v[1]]
    return (q/np.linalg.norm(q)).tolist() if np.linalg.norm(q)>1e-8 else [1,0,0,0]
def linear(hexcol):
    p=[int(hexcol[i:i+2],16)/255 for i in [0,2,4]]
    return [v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in p]
palettes={'graphite':['343c47','545c67','30282a','f09a40','55e7ef'],'ceramique':['887364','ebe7d8','483e44','317a91','ef8751'],'neon':['256654','203d48','354254','cb4991','83f66c'],'patine':['66826b','8e6650','493e32','64aaa1','ffbc55']}
channels=['Peau','Plaques','Equipement','Peinture','Signaux']
class Asset:
    def __init__(self,skin):
        self.skin=skin;self.b=bytearray();self.cache={}
        self.g=dict(asset={'version':'2.0','generator':'Ultimate Odycer · atelier urbain 0.1.0'},scene=0,scenes=[{'nodes':[]}],nodes=[],meshes=[],materials=[],bufferViews=[],accessors=[],animations=[])
        for i,col in enumerate(palettes[skin]):
            m={'name':channels[i]+'_'+col,'pbrMetallicRoughness':{'baseColorFactor':linear(col)+[1],'metallicFactor':[0,.52,.24,.25,0][i],'roughnessFactor':[.84,.35,.64,.48,.28][i]}}
            if i==4:m['emissiveFactor']=linear(col)
            self.g['materials'].append(m)
    def acc(self,data,dtype,kind,ctype):
        a=np.array(data,dtype=dtype);off=len(self.b);raw=a.tobytes();self.b+=raw+b'\0'*(-len(raw)%4)
        ix=len(self.g['bufferViews']);self.g['bufferViews'].append(dict(buffer=0,byteOffset=off,byteLength=len(raw)))
        b=dict(bufferView=ix,componentType=ctype,count=len(a),type=kind)
        if kind!='VEC4':b.update(min=np.atleast_1d(a.min(axis=0)).astype(float).tolist(),max=np.atleast_1d(a.max(axis=0)).astype(float).tolist())
        self.g['accessors'].append(b);return len(self.g['accessors'])-1
    def shape(self,form,mat):
        key=(form,mat)
        if key in self.cache:return self.cache[key]
        if form=='oval':m=trimesh.creation.icosphere(subdivisions=2)
        elif form=='box':m=trimesh.creation.box(extents=[2,2,2])
        elif form=='ear':
            m=trimesh.creation.cone(radius=1,height=1,sections=3);m.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2,[1,0,0]))
        else:
            m=trimesh.creation.cylinder(radius=1,height=2,sections=12);m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2,[1,0,0]))
        pos=self.acc(m.vertices,'<f4','VEC3',5126);norm=self.acc(m.vertex_normals,'<f4','VEC3',5126);ind=self.acc(m.faces.flatten(),'<u2','SCALAR',5123)
        idx=len(self.g['meshes']);self.g['meshes'].append({'name':form+'_'+channels[mat],'primitives':[dict(attributes={'POSITION':pos,'NORMAL':norm},indices=ind,material=mat)]})
        self.cache[key]=idx;return idx
    def node(self,name,parent=None,pos=(0,0,0),size=None,mat=0,form='oval',rot=None):
        n={'name':name,'translation':list(pos)}
        if size is not None:n.update(scale=list(size),mesh=self.shape(form,mat))
        if rot is not None:n['rotation']=rot
        i=len(self.g['nodes']);self.g['nodes'].append(n)
        if parent is None:self.g['scenes'][0]['nodes'].append(i)
        else:self.g['nodes'][parent].setdefault('children',[]).append(i)
        return i
    def sweep(self,name,parent,controls,radii,mat=0):
        from scipy.interpolate import PchipInterpolator
        t=np.arange(len(controls));u=np.linspace(0,t[-1],len(t)*4)
        centers=PchipInterpolator(t,controls)(u);width=PchipInterpolator(t,radii)(u)
        tangent=np.gradient(centers,axis=0);tangent/=np.linalg.norm(tangent,axis=1)[:,None]
        side=np.cross(tangent,[0,1,0]);side/=np.linalg.norm(side,axis=1)[:,None]
        up=np.cross(tangent,side);verts=[];faces=[];N=14
        for j,c in enumerate(centers):
            for k in range(N):
                angle=2*np.pi*k/N
                verts.append(c+width[j]*(math.cos(angle)*side[j]+math.sin(angle)*up[j]))
                if j:
                    v=(j-1)*N+k;w=(j-1)*N+(k+1)%N
                    faces.extend([[v,w,v+N],[w,w+N,v+N]])
        mesh=trimesh.Trimesh(verts,faces,process=False);mesh.fix_normals()
        item=self.node(name,parent)
        attr={'POSITION':self.acc(mesh.vertices,'<f4','VEC3',5126),'NORMAL':self.acc(mesh.vertex_normals,'<f4','VEC3',5126)}
        prim={'attributes':attr,'indices':self.acc(mesh.faces.flatten(),'<u2','SCALAR',5123),'material':mat}
        self.g['nodes'][item]['mesh']=len(self.g['meshes'])
        self.g['meshes'].append({'name':name,'primitives':[prim]})
        return item
    def rod(self,name,parent,a,b,r,mat,form='oval'):
        a,b=V(a),V(b);return self.node(name,parent,(a+b)/2,(r,np.linalg.norm(b-a)/2,r),mat,form,toward(a,b))
    def clip(self,name,times,tracks):
        t=self.acc(times,'<f4','SCALAR',5126);s=[];c=[]
        for (i,key),vals in tracks.items():
            vals=np.array(vals)
            if key=='rotation':
                for j in range(1,len(vals)):
                    if vals[j]@vals[j-1]<0:vals[j]*=-1
            a=self.acc(vals,'<f4','VEC4' if key=='rotation' else 'VEC3',5126)
            c.append(dict(sampler=len(s),target=dict(node=i,path=key)));s.append(dict(input=t,output=a,interpolation='LINEAR'))
        self.g['animations'].append(dict(name=name,channels=c,samplers=s))
    def save(self,name):
        self.g['buffers']=[dict(byteLength=len(self.b))];j=json.dumps(self.g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*(-len(j)%4)
        raw=struct.pack('<4sII','glTF'.encode(),2,28+len(j)+len(self.b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(self.b),b'BIN\0')+self.b
        (ROOT/'modeles'/name).write_bytes(raw)
def cat(skin):
    a=Asset(skin);n=a.node
    root=n('Coursier');hip=n('Bassin',root,(0,1.02,.58));mid=n('Vertebres_lombaires',hip,(0,.01,-.53));ch=n('Thorax',mid,(0,.03,-.52))
    n('Hanches',hip,(0,.02,0),(.31,.36,.48));n('Flanc',mid,(0,.035,.01),(.255,.285,.50));n('Poitrine',ch,(0,.045,-.02),(.31,.40,.48))
    neck=a.rod('Cou',ch,(0,.12,-.16),(0,.48,-.62),.225,0)
    head=n('Tete',ch,(0,.45,-.58));n('Crane',head,(0,.025,-.03),(.225,.225,.245))
    n('Mufle',head,(0,-.045,-.22),(.157,.11,.14));n('Truffe',head,(0,-.018,-.328),(.072,.045,.045),2)
    for k in [-1,1]:
        n('Oreille'+str(k),head,(k*.143,.17,.018),(.112,.205,.087),0,'ear')
        n('Oeil'+str(k),head,(k*.153,.062,-.199),(.056,.026,.046),4)
        n('Joue'+str(k),head,(k*.166,-.035,-.106),(.091,.10,.135),0)
        n('Spaliere'+str(k),ch,(k*.27,.07,-.065),(.066,.255,.28),1)
        n('Filet'+str(k),ch,(k*.326,.115,-.09),(.014,.032,.17),3)
    tail=n('Racine_queue',hip,(0,.09,.28))
    a.sweep('Queue_du_coursier',tail,[(0,0,0),(.01,.02,.22),(.055,-.01,.44),(.095,.03,.69),(.12,.17,.90),(.12,.34,1.05),(.09,.43,1.19),(.06,.41,1.28)],[.108,.095,.086,.073,.064,.053,.039,.005])
    legs=[]
    for side in [-1,1]:
        for rear in [False,True]:
            pref=('AR' if rear else 'AV')+('G' if side<0 else 'D')
            limb=n(pref,hip if rear else ch,(side*.215,0,.09 if rear else -.10))
            knee=n(pref+'Genou',limb,(0,-.39,-.14 if rear else .07))
            hock=n(pref+'Jarret',knee,(0,-.31,.24 if rear else .02))
            foot=n(pref+'Pied',hock,(0,-.20,-.085))
            for parent,child,r in [(limb,knee,.144),(knee,hock,.094),(hock,foot,.062)]:
                a.rod(pref+str(parent),parent,(0,0,0),a.g['nodes'][child]['translation'],r,0)
            n(pref+'Articulation_coude',knee,(0,0,0),(.074,.10,.079))
            n(pref+'Articulation_jarret',hock,(0,0,0),(.052,.073,.053))
            n(pref+'Coussinet',foot,(0,-.05,-.055),(.11,.075,.164))
            for j in [-1,0,1]:n(pref+'Doigt'+str(j),foot,(j*.046,-.06,-.148),(.043,.047,.068),0)
            legs.append((limb,knee,hock,side,rear))
    piv=n('Pivot_selle',mid,(0,.302,.00));seat=n('Assise',piv,(0,.096,0));n('Siege_central',seat,(0,0,0),(.26,.061,.28),2)
    lids=[];bolts=[]
    for side in [-1,1]:
        for j,host in enumerate([hip,ch]):
            z=-.21 if j==0 else .19
            n('Patin'+str(side)+str(j),host,(side*.15,.305,z),(.105,.057,.185),2)
        n('Poignee'+str(side),seat,(side*.135,.074,-.20),(.027,.10,.035),3)
        a.rod('Etriviere'+str(side),seat,(side*.24,.01,0),(side*.32,-.37,-.04),.024,2,'tube')
        n('Etrier'+str(side),seat,(side*.32,-.37,-.04),(.082,.023,.10),1,'box')
        bag=n('Sacoche'+str(side),hip,(side*.305,.09,.015));n('Coffre'+str(side),bag,(0,0,0),(.115,.145,.219),2,'box')
        lid=n('Couvercle'+('G' if side<0 else 'D'),bag,(0,.15,.204));lids.append(lid)
        n('Capot'+str(side),lid,(0,0,-.2),(.12,.026,.215),1,'box')
        bolt=n('Verrou'+str(side),bag,(side*.12,.137,-.17),(.016,.039,.045),3,'box');bolts.append((bolt,side))
        n('Temoin'+str(side),lid,(side*.139,.007,-.20),(.008,.015,.022),4,'box')
    damps=[]
    for side in [-1,1]:
        for index,z in enumerate([-.19,.19]):
            support=n('Amortisseur'+str(side)+str(index),mid,(side*.19,.235,z))
            n('Fourreau'+str(support),support,(0,.043,0),(.037,.045,.037),1,'tube')
            rod=n('Tige'+str(support),support,(0,.116,0),(.021,.055,.021),3,'tube');damps.append(rod)
    for label,seconds,amp in [('Marche',1.18,.12),('Course',.72,.26),('Freinage',.95,.22)]:
        ts=np.linspace(0,seconds,33);u=ts/seconds;ph=2*np.pi*u
        wave=np.sin(ph) if label!='Freinage' else np.sin(np.pi*u)**2
        tr={}
        for i,mul in [(mid,1),(ch,-.82),(piv,-.54)]:
            tr[i,'rotation']=[qx(float(v*amp*mul)) for v in wave]
        tr[tail,'rotation']=[Rotation.from_rotvec([.08*w,.16*w,0]).as_quat().tolist() for w in wave]
        tr[hip,'translation']=[[0,1.02+.047*float(w),.58] for w in wave]
        tr[seat,'translation']=[[0,.096+.024*float(w),0] for w in wave]
        for j in damps:
            tr[j,'translation']=[[0,.116+.024*float(w),0] for w in wave]
        for limb,knee,hock,side,rear in legs:
            off=(0 if side==-1 else np.pi)+(np.pi*.67 if rear else 0)
            w=np.sin(ph+off) if label!='Freinage' else wave*(-1 if rear else 1)
            for i,factor in [(limb,2.1),(knee,-1.7),(hock,.8)]:tr[i,'rotation']=[qx(float(t*amp*factor)) for t in w]
        a.clip(label,ts,tr)
    for name,start,end in [('Ouverture',0,-1.3),('Fermeture',-1.3,0)]:
        opened=name=='Ouverture'
        times=[0,.18,.72,.90]
        values=[start,start,end,end] if opened else [start,start,end,end]
        tracks={(i,'rotation'):[qx(v) for v in values] for i in lids}
        for bolt,side in bolts:
            ys=[.137,.077,.077,.077] if opened else [.077,.077,.077,.137]
            tracks[bolt,'translation']=[[side*.12,y,-.17] for y in ys]
        a.clip(name,times,tracks)
    a.save('felin-'+skin+'.glb')
def gecko(skin):
    a=Asset(skin);n=a.node
    root=n('Gecko');back=n('Dos',root,(0,.082,.11))
    n('Ventre',back,(0,0,0),(.084,.045,.176));n('Thorax',back,(0,.003,-.115),(.094,.049,.10))
    n('Tete',back,(0,.006,-.232),(.097,.058,.103))
    n('Museau',back,(0,-.002,-.298),(.076,.037,.057))
    for side in [-1,1]:
        n('Orbite'+str(side),back,(side*.076,.039,-.251),(.036,.038,.039),3)
        n('Pupille'+str(side),back,(side*.096,.045,-.264),(.009,.026,.017),2)
        for j in range(5):n('Ecaille'+str(side)+'_'+str(j),back,(side*(.064-.003*j),.032,.12-j*.048),(.024,.012,.030),1)
    a.sweep('Queue_du_gecko',back,[(0,0,.115),(.007,-.009,.177),(.015,-.018,.243),(.031,-.032,.31),(.054,-.043,.37),(.067,-.051,.419),(.061,-.053,.46),(.044,-.054,.488)],[.054,.048,.039,.03,.023,.016,.009,.002])
    n('Module_diagnostic',back,(0,.057,-.020),(.045,.018,.064),2,'box')
    n('Coque',back,(0,.075,-.020),(.042,.005,.060),1,'box')
    for j in range(4):n('Signal'+str(j),back,(-.017+j*.011,.082,-.043),(.003,.002,.013),4,'box')
    cable=[(.026,.062,.042),(.038,.062,.065),(.039,.045,.091),(.029,.040,.113),(.018,.038,.116)]
    for j in range(len(cable)-1):a.rod('Cable'+str(j),back,cable[j],cable[j+1],.004,2,'tube')
    n('Prise_sonde',back,cable[-1],(.010,.008,.015),3,'box')
    legs=[]
    for side in [-1,1]:
        for rear in [False,True]:
            pref=('AR' if rear else 'AV')+('G' if side<0 else 'D')
            hip=V([side*.068,0,.112 if rear else -.127])
            foot=n(pref+'Paume',root)
            n(pref+'Metacarpe',foot,(0,.007,0),(.025,.009,.025))
            for j in range(5):
                alpha=(j-2)*.34+side*.64
                end=V([math.sin(alpha)*.045,0,-math.cos(alpha)*.045])
                a.rod(pref+'Doigt'+str(j),foot,(0,.006,0),end+[0,.003,0],.0048,0)
                n(pref+'Lamelle'+str(j),foot,end+[0,.003,0],(.009,.003,.012),3)
            segments=[n(pref+'Bras',root,(0,0,0),(.015,.05,.015)),n(pref+'Avantbras',root,(0,0,0),(.010,.05,.010))]
            legs.append((side,rear,hip,foot,segments))
    ts=np.linspace(0,3.2,81);tr={}
    def add(i,path,v):tr.setdefault((i,path),[]).append(list(v))
    measures=[]
    for t in ts:
        u=t/ts[-1];smooth=u*u*(3-2*u);angle=smooth*np.pi/2
        center=V([0,.082+.33*smooth,.11-.395*smooth])
        rot=rx(angle)
        add(back,'translation',center);add(back,'rotation',rot.as_quat())
        active=0
        for side,rear,hip,foot,segments in legs:
            order={(False,-1):0,(False,1):1,(True,-1):2,(True,1):3}[rear,side]
            start=[.01,.22,.46,.70][order];end=start+.22
            f=max(0,min(1,(u-start)/(end-start)));w=f*f*(3-2*f)
            p0=V([side*.14,0,.11+hip[2]-.01]);p1=V([side*.14,.412-hip[2]-.015,-.367])
            p=p0*(1-w)+p1*w+V([side*.009,.046,.032])*math.sin(math.pi*f)
            add(foot,'translation',p);add(foot,'rotation',qx(w*np.pi/2))
            if f in (0,1):active+=5
            shoulder=center+rot.apply(hip)
            elbow=(shoulder+p)/2+rot.apply([side*.041,.021,.024])
            for i,(l,r),rad in zip(segments,[(shoulder,elbow),(elbow,p)],[.016,.011]):
                add(i,'translation',(l+r)/2);add(i,'rotation',toward(l,r));add(i,'scale',[rad,np.linalg.norm(r-l)/2,rad])
        measures.append(active)
    for (node_id,property_name),values in tr.items():a.g['nodes'][node_id][property_name]=values[0]
    a.clip('Sol_au_mur',ts,tr);a.save('gecko-'+skin+'.glb')
    return min(measures)
if __name__=='__main__':
    for s in ['graphite','ceramique']:cat(s)
    for s in ['neon','patine']:print(s,gecko(s),'lamelles en appui minimum aux clés')



