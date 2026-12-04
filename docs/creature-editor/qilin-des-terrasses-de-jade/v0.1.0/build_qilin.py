import argparse, colorsys, hashlib, math
from pathlib import Path
import numpy as np
import trimesh as tm
from scipy.spatial.transform import Rotation
from glb_io import Glb
import json

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("xeno", type=Path, help="creature-editor directory")
params = parser.parse_args()
recipe = json.loads((root / "recipe.json").read_text(encoding="utf8"))
base = params.xeno / recipe["source"]
assert hashlib.sha256(base.read_bytes()).hexdigest() == recipe["source_sha256"]
sphere = tm.creation.uv_sphere(count=[8, 12])

def oval(center, size):
    mesh = sphere.copy()
    mesh.vertices = mesh.vertices * size + center
    return mesh

def sweep(points, radii, sides=10):
    pts = np.array(points, float)
    rings = []
    for i, p in enumerate(pts):
        tangent = pts[min(i+1,len(pts)-1)] - pts[max(i-1,0)]
        tangent /= np.linalg.norm(tangent)
        ref = [1,0,0] if abs(tangent[0]) < .85 else [0,1,0]
        u = np.cross(tangent, ref)
        u /= np.linalg.norm(u)
        v = np.cross(tangent,u)
        for a in np.arange(sides)*2*math.pi/sides:
            rings.append(p+radii[i]*(u*math.cos(a)+v*math.sin(a)))
    faces = []
    for i in range(len(pts)-1):
        for k in range(sides):
            a=i*sides+k; b=i*sides+(k+1)%sides
            faces.extend([[a,b,a+sides],[b,b+sides,a+sides]])
    mesh=tm.Trimesh(rings,faces,process=False)
    mesh.fix_normals()
    return mesh

def make(skin, palette):
    g=Glb(base); j=g.j; nodes=j["nodes"]
    names={n["name"]:i for i,n in enumerate(nodes)}
    pos={0:np.zeros(3)}
    def locate(i):
        for c in nodes[i].get("children",[]):
            pos[c]=pos[i]+nodes[c].get("translation",[0,0,0])
            locate(c)
    locate(0)
    for lod in (44,50):
        for i in nodes[lod]["children"]:
            nodes[i].pop("skin",None); nodes[i].pop("mesh",None)
    def rgb(h):
        c=np.array(list(bytes.fromhex(h.lstrip("#"))))/255
        return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4).tolist()
    for mesh in j["meshes"][:4]:
        for p in mesh["primitives"]:
            p["attributes"].pop("COLOR_0",None)
    for ix,key in [(0,"robe"),(2,"sabots"),(3,"criniere")]:
        p=j["materials"][ix]["pbrMetallicRoughness"]
        p.pop("baseColorTexture",None); p["baseColorFactor"]=rgb(palette[key])+[1]
    materials={}
    for key in ["ecailles","corne","tapis","broderie","selle","poitrail","clochettes"]:
        color=palette[key]
        if isinstance(color,dict):
            h,s,v=colorsys.rgb_to_hsv(*[u/255 for u in bytes.fromhex(color["base"][1:])])
            color="#"+"".join(f"{round(u*255):02x}" for u in colorsys.hsv_to_rgb((h+color["hue_degrees"]/360)%1,s,v))
        materials[key]=len(j["materials"])
        j["materials"].append(dict(name=key,doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=rgb(color)+[1],metallicFactor=.62 if key in ["clochettes","broderie"] else .13,roughnessFactor=.36)))
    def attach(name,parent,meshes,material):
        m=tm.util.concatenate(meshes)
        bone=names[parent]
        prim=dict(attributes=dict(POSITION=g.attr(m.vertices-pos[bone],3),NORMAL=g.attr(m.vertex_normals,3)),indices=g.attr(m.faces.flatten(),1,5125),material=materials[material])
        mesh=len(j["meshes"]); j["meshes"].append(dict(name=name,primitives=[prim]))
        idx=len(nodes);nodes.append(dict(name=name,mesh=mesh));nodes[bone].setdefault("children",[]).append(idx)
        return idx
    materials["sabot"]=2
    nodes[41].pop("mesh",None)
    nodes[41].pop("skin",None)
    for name in ("HorseFrontLFoot","HorseFrontRFoot","HorseHindLFoot","HorseHindRFoot"):
        center=pos[names[name]]
        toes=[oval([center[0]+s*.038,.061,center[2]-.034],[.037,.061,.092]) for s in (-1,1)]
        attach("Onglons_"+name,name,toes,"sabot")
    horn=[]
    for s in [-1,1]:
        horn.append(sweep([[s*.075,2.045,-1.34],[s*.12,2.20,-1.29],[s*.19,2.34,-1.16],[s*.23,2.45,-1.09],[s*.20,2.54,-1.12]],[.053,.046,.032,.019,.001]))
        horn.append(sweep([[s*.148,2.26,-1.23],[s*.19,2.32,-1.32],[s*.21,2.41,-1.34]],[.03,.018,.001]))
    attach("Bois_de_jade","HorseHead",horn,"corne")
    verts=g.read(1)
    for location, zs, bone in [("croupe",np.arange(.56,1.04,.105),"HorsePelvis"),("epaules",np.arange(-.74,-.30,.096),"HorseChest")]:
        scales=[]
        for s in [-1,1]:
            for row,y in enumerate([1.13,1.22,1.31,1.40,1.48]):
                for z in zs+row%2*.043:
                    near=verts[(abs(verts[:,2]-z)<.072)&(abs(verts[:,1]-y)<.046)]
                    if not len(near):continue
                    x=np.max(abs(near[:,0]))+.008
                    scales.append(oval([s*x,y,z],[.033,.065,.09]))
        attach("Ecailles_"+location,bone,scales,"ecailles")
    pad=[]; thread=[]
    for side in [-1,1]:
        ring=[]
        for z in np.linspace(-.30,.48,10):
            ring.extend([[0,1.58+.04*z,z],[side*.22,1.52+.04*z,z],[side*.313,1.38,z],[side*.329,1.17+.045*math.cos(z*7),z]])
        faces=[]
        for a in range(9):
            for b in range(3):
                n=4*a+b
                faces.extend([[n,n+4,n+1],[n+1,n+4,n+5]])
        pad.append(tm.Trimesh(ring,faces,process=False))
        thread.append(sweep([[side*.334,1.19+.045*math.cos(z*7),z] for z in np.linspace(-.30,.48,22)],[.009]*22))
        for z in np.arange(-.22,.44,.145):
            thread.append(sweep([[side*.328,1.28,z-.049],[side*.329,1.33,z],[side*.329,1.28,z+.049],[side*.331,1.24,z],[side*.328,1.28,z-.049]],[.008]*5))
    attach("Tapis_brode","HorseSpine",pad,"tapis"); attach("Fil_motif_rizieres","HorseSpine",thread,"broderie")
    attach("Selle","HorseSpine",[oval([0,1.59,.07],[.215,.068,.30]),oval([0,1.65,-.18],[.19,.079,.072]),oval([0,1.65,.32],[.205,.09,.076])],"selle")
    strap=[]; bells=[]
    for s in [-1,1]:
        strap.append(sweep([[s*.25,1.48,-.22],[s*.33,1.36,-.48],[s*.30,1.31,-.67],[s*.20,1.30,-.85],[0,1.30,-.90]],[.027]*5))
        for x,z in [(.20,-.865),(.07,-.90)]:
            bells.append(oval([s*x,1.264,z],[.035,.042,.034]))
            bells.append(oval([s*x,1.226,z],[.014,.016,.014]))
    attach("Poitrail","HorseChest",strap,"poitrail")
    attach("Clochettes","HorseChest",bells,"clochettes")
    seat=len(nodes);nodes.append(dict(name="RiderSocket",translation=([0,1.665,.07]-pos[3]).tolist()));nodes[3]["children"].append(seat)
    # Opposite fore and hind limbs support the body on each half-cycle.
    j["animations"]=[]
    times=np.linspace(0,.72,25); ticks=g.attr(times,1)
    for clip,turn in [("Trot",0),("Virage_gauche",1),("Virage_droit",-1)]:
        channels=[];samplers=[]
        def track(bone,path,val):
            channels.append(dict(sampler=len(samplers),target=dict(node=names[bone],path=path)))
            samplers.append(dict(input=ticks,output=g.attr(val,len(val[0])),interpolation="LINEAR"))
        t=times/.72*2*math.pi
        for front in [True,False]:
            for left in [True,False]:
                name="Horse"+("Front" if front else "Hind")+("L" if left else "R")
                phase=t+(0 if front==left else math.pi)
                amp=.25*(1+turn*(.18 if left else -.18))
                for suffix,ang in [("Upper",amp*np.sin(phase)),("Lower",(-1 if front else 1)*.34*np.maximum(0,np.cos(phase))),("Foot",-.09*np.sin(phase))]:
                    track(name+suffix,"rotation",Rotation.from_rotvec(np.column_stack([ang,t*0,t*0])).as_quat())
        for bone,y,z in [("HorseChest",.055,.035),("HorseNeck",.22,.05),("HorseHead",.12,0),("HorseTail0",-.14,0),("HorseMane0",0,.032)]:
            track(bone,"rotation",Rotation.from_euler("xyz",np.column_stack([.022*np.sin(2*t),turn*y+.017*np.sin(t),turn*z+.022*np.cos(t)])).as_quat())
        track("HorsePelvis","translation",pos[2]+np.column_stack([t*0,.025*(1-np.cos(2*t)),t*0]))
        j["animations"].append(dict(name=clip,channels=channels,samplers=samplers))
    j["asset"]["generator"]="Ultimate Odycer · Qilin des terrasses de jade 0.1.0"
    g.save(root/(skin+".glb"))
    genome=json.loads((params.xeno/recipe["genome_base"]).read_bytes())
    genome.pop("bestiary_provenance",None)
    genome["species_id"]="qilin_terrasses_jade_"+skin; genome["species_name"]="Qilin des terrasses de jade · "+palette["label"]
    for part in genome["parts"]:
        mat=part.setdefault("material",{});mat["tint"]=palette["criniere" if any(k in part["part_id"] for k in ["tail","mane"]) else "robe"]
    genome["appearance_recipe"]={"file":"recipe.json","variant":skin,"model":skin+".glb"}
    (root/(skin+".genome.json")).write_text(json.dumps(genome,ensure_ascii=False,indent=2),encoding="utf8")
for skin,palette in recipe["skins"].items():
    make(skin,palette)
