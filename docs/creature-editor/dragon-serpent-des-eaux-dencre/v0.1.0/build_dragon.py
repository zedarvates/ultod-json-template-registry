import argparse, colorsys, hashlib, json, math
from pathlib import Path
import numpy as np
import trimesh as tm
from scipy.spatial.transform import Rotation
from glb_io import Glb

here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("xeno",type=Path)
args=parser.parse_args()
r=json.loads((here/"recipe.json").read_bytes())
src=args.xeno/r["source"]
assert hashlib.sha256(src.read_bytes()).hexdigest()==r["source_sha256"]
def stroke(pts,radii):
    pts=np.array(pts,float)
    rings=[];faces=[];sides=10
    for i,p in enumerate(pts):
        tangent=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]
        tangent/=np.linalg.norm(tangent)
        ref=[0,1,0] if abs(tangent[1])<.88 else [0,0,1]
        u=np.cross(tangent,ref);u/=np.linalg.norm(u);v=np.cross(tangent,u)
        for a in np.arange(sides)*2*math.pi/sides:rings.append(p+radii[i]*(u*np.cos(a)+v*np.sin(a)))
        if i:
            for a in range(sides):
                v0=(i-1)*sides+a;v1=(i-1)*sides+(a+1)%sides
                faces.extend([[v0,v1,v0+sides],[v1,v1+sides,v0+sides]])
    mesh=tm.Trimesh(rings,faces,process=False);mesh.fix_normals();return mesh
def ellipse(center,radii):
    mesh=tm.creation.uv_sphere(count=[7,12]);mesh.vertices=mesh.vertices*radii+center
    return mesh
def build(skin,p):
    g=Glb(src);j=g.j;nodes=j["nodes"]
    for lod in (48,62):
        for i in nodes[lod]["children"]:
            nodes[i].pop("skin",None);nodes[i].pop("mesh",None)
    xyz={0:np.zeros(3)}
    def locate(i):
        for c in nodes[i].get("children",[]):
            xyz[c]=xyz[i]+nodes[c].get("translation",[0,0,0]);locate(c)
    locate(0)
    mats={}
    def factor(value):
        if isinstance(value,dict):
            rr,gg,bb=[i/255 for i in bytes.fromhex(value["base"][1:])]
            h,s,v=colorsys.rgb_to_hsv(rr,gg,bb)
            rgb=np.array(colorsys.hsv_to_rgb((h+value["hue_degrees"]/360)%1,s,v))
        else:rgb=np.array(list(bytes.fromhex(value[1:])))/255
        return np.where(rgb<.04045,rgb/12.92,((rgb+.055)/1.055)**2.4).tolist()+[1]
    for k in ["peau","criniere","barbillons","cornes","collier","charniere","pendentif","oeil"]:
        mats[k]=len(j["materials"])
        j["materials"].append(dict(name=k,doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=factor(p[k]),roughnessFactor=.28 if k in ["pendentif","peau"] else .43,metallicFactor=.55 if k in ["collier","charniere"] else .08)))
    for n in nodes[35:48]:
        for prim in j["meshes"][n["mesh"]]["primitives"]:
            ix=prim["material"]
            if ix in (0,5,1):
                prim["material"]=mats["oeil" if ix==1 else "peau"];prim["attributes"].pop("COLOR_0",None)
    def attach(name,parent,meshes,material):
        m=tm.util.concatenate(meshes); mesh=len(j["meshes"])
        prim=dict(attributes=dict(POSITION=g.attr(m.vertices-xyz[parent],3),NORMAL=g.attr(m.vertex_normals,3)),indices=g.attr(m.faces.flatten(),1,5125),material=mats[material])
        j["meshes"].append(dict(name=name,primitives=[prim]))
        idx=len(nodes);nodes.append(dict(name=name,mesh=mesh));nodes[parent].setdefault("children",[]).append(idx);xyz[idx]=xyz[parent];return idx
    for side in (-1,1):
        attach("Moustache_"+str(side),1,[stroke([[side*.076,.067,-1.757],[side*.14,.065,-1.85],[side*.21,.09,-1.93],[side*.31,.13,-1.89],[side*.38,.12,-1.75],[side*.40,.095,-1.64],[side*.42,.10,-1.59]],[.015,.014,.013,.012,.008,.005,.0015])],"barbillons")
        attach("Bois_"+str(side),1,[stroke([[side*.071,.112,-1.60],[side*.11,.18,-1.51],[side*.14,.24,-1.42],[side*.16,.28,-1.32]],[.027,.023,.014,.002]),stroke([[side*.115,.19,-1.49],[side*.17,.215,-1.52],[side*.20,.245,-1.54]],[.016,.01,.001])],"cornes")
        attach("Sourcil_"+str(side),1,[stroke([[side*.08,.1,-1.695],[side*.107,.115,-1.65],[side*.14,.13,-1.58],[side*.17,.15,-1.55]],[.012,.021,.015,.001])],"criniere")
        attach("Fanons_"+str(side),1,[stroke([[side*.08,.07,-1.53],[side*.14,.05,-1.46],[side*.24,.08,-1.37]],[.022,.03,.001]),stroke([[side*.075,.06,-1.51],[side*.15,.028,-1.42],[side*.22,.035,-1.32]],[.021,.02,.001])],"criniere")
    for bone in range(5,32,2):
        x,y,z=xyz[bone];h=.085*max(.35,1-(bone-10)/29)
        attach("Crete_"+str(bone),bone,[stroke([[0,y+.045,z],[0,y+h,z+.020],[0,y+h+.083,z+.10]],[.028,.034,.002])],"criniere")
    # Three independently articulated collar bands attached to consecutive cervical joints.
    for i in (2,3,4):
        x,y,z=xyz[i]
        rad=.108 if i<4 else .099
        for side in [-1,1]:
            angles=np.linspace(0,math.pi,19)
            arc=[[side*rad*math.sin(a),y+.081*math.cos(a),z] for a in angles]
            attach("Demi_collier_"+str(i)+"_"+str(side),i,[stroke(arc,[.011]*len(arc))],"collier")
        attach("Charniere_"+str(i),i,[ellipse([0,y+.079,z],[.021,.014,.041]),ellipse([0,y-.08,z],[.018,.012,.041])],"charniere")
    c=xyz[3]+[0,-.078,0]
    idx=len(nodes);nodes.append(dict(name="Pivot_pendentif",translation=[0,-.078,0]));nodes[3]["children"].append(idx);xyz[idx]=c
    plaque=tm.creation.icosphere(subdivisions=1);plaque.vertices=plaque.vertices*[.039,.056,.013]+c+[0,-.088,0]
    attach("Pendentif",idx,[stroke([c,c+[0,-.038,0]],[.009,.008]),plaque],"pendentif")
    j["animations"]=[]
    t=np.linspace(0,2.4,49);tick=g.attr(t,1)
    for clip,turn in [("Nage",0),("Meandre_gauche",1),("Meandre_droit",-1)]:
        samplers=[];channels=[]
        def track(ix,path,a):
            channels.append(dict(sampler=len(samplers),target=dict(node=ix,path=path)))
            samplers.append(dict(input=tick,output=g.attr(a,len(a[0])),interpolation="LINEAR"))
        old=t*0
        for i in range(33):
            wave=.51*np.sin(t/2.4*math.tau-i*.276)
            fold=turn*1.35*np.exp(-i/5.5)*(.5-.5*np.cos(t/2.4*math.tau))
            heading=wave+fold
            yaw=heading-old
            track(i+1,"rotation",Rotation.from_euler("y",yaw[:,None]).as_quat())
            old=heading
        track(1,"translation",xyz[1]+np.column_stack([.10*np.sin(t/2.4*math.tau),.021*np.sin(t/2.4*math.tau+.6),t*0]))
        track(idx,"rotation",Rotation.from_euler("z",(.16*np.sin(t/2.4*math.tau-.5)+turn*.10*np.sin(t/2.4*math.pi)**2)[:,None]).as_quat())
        j["animations"].append(dict(name=clip,channels=channels,samplers=samplers))
    j["asset"]["generator"]="Ultimate Odycer · Dragon-serpent des eaux d’encre 0.1.0"
    g.save(here/(skin+".glb"))
    genome=json.loads((args.xeno/r["genome_base"]).read_bytes())
    genome.pop("bestiary_provenance",None)
    genome["species_id"]="dragon_eaux_encre_"+skin;genome["species_name"]="Dragon-serpent des eaux d’encre · "+p["label"]
    genome["appearance_recipe"]={"file":"recipe.json","variant":skin,"model":skin+".glb"}
    (here/(skin+".genome.json")).write_text(json.dumps(genome,ensure_ascii=False,indent=2),encoding="utf8")
for k,p in r["skins"].items():build(k,p)
