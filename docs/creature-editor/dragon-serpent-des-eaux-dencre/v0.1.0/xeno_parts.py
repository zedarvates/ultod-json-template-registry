"""Rebuild separately editable Xéno parts from each animated export in its bind pose."""
from pathlib import Path
import hashlib,json
import numpy as np
import trimesh

root=Path(__file__).resolve().parent
def write(path,record):
    path.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding="utf8")
for skin in ("encre","porcelaine"):
    file=root/(skin+".glb")
    scene=trimesh.load(file,force="scene")
    roles={}
    for node in sorted(scene.graph.nodes_geometry):
        transform,geometry=scene.graph[node]
        mesh=scene.geometry[geometry].copy()
        mesh.apply_transform(transform)
        role="corps" if node.startswith("S0_") else ("Crete" if node.startswith("Crete_") else node)
        roles.setdefault(role,[]).append(mesh)
    parts=[];assets=[];design={};pieces=[]
    folder=root/"parts";folder.mkdir(exist_ok=True)
    spine=[dict(pos=[0,.06,z],radius=.018,flexibility=.25) for z in [1.2,.7,.2,-.3,-.8,-1.4]]
    for role,meshes in roles.items():
        group=trimesh.Scene(meshes)
        pivot=group.bounds.mean(axis=0)
        group.apply_translation(-pivot)
        canonical=role.lower().replace("onglons_horse","sabot_").replace("_-1","_g").replace("_1","_d")
        key="dra_"+skin[:3]+"_"+canonical
        path=folder/(key+".glb")
        data=group.export(file_type="glb",include_normals=True)
        path.write_bytes(data)
        ix=min(range(len(spine)),key=lambda i:abs(pivot[2]-spine[i]["pos"][2]))
        pieces.append(dict(part_id=key,attach_point=f"spine:{ix}",position=(pivot-spine[ix]["pos"]).round(6).tolist(),rotation=[0,0,0],scale=[1,1,1]))
        category="head" if role=="Bois_de_jade" else "armor"
        parts.append(dict(part_id=key,name=role,category=category,review_only=True,server_authoritative=False,human_reviewed=False,implementation_status="real_mesh_review",stats={k:0 for k in ("hp_bonus","attack_bonus","defense_bonus","speed_bonus","intelligence_bonus","energy_cost")}))
        assets.append(dict(id=key,kind="xeno_part",relative_path=f"XenoParts/{key}.glb",status="ready",review_only=True,human_reviewed=False,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),triangles=sum(len(m.faces) for m in meshes),metadata=dict(category=category,part_role="primitive",source="Ultimate Odycer · Dragon-serpent des eaux d’encre")))
        design[key]=dict(role="primitive",status="ready",cardinality=dict(default=1,max=1,source_max=1),mirror=dict(allowed=False),mount=dict(anatomy="head" if category=="head" else "armor",rotation=[0,0,0]),render=dict(replaces_body=role=="corps"),audit=role)
    genome_path=root/(skin+".genome.json")
    g=json.loads(genome_path.read_bytes())
    g.pop("soft_layers",None)
    g["spine"]=spine;g["parts"]=pieces
    write(genome_path,g)
    write(root/(skin+".registration.json"),dict(schema="uo.creature-editor-review-parts-fragment/v1",delivery="review_only",parts=parts,assets=assets,design=dict(parts=design)))
