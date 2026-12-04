import json, struct
import numpy as np
class Glb:
    def __init__(self,path):
        data=path.read_bytes();n=struct.unpack_from('<I',data,12)[0]
        self.j=json.loads(data[20:20+n]);self.buf=bytearray(data[28+n:])
    def attr(self,values,size,kind=5126):
        dtype={5126:'<f4',5123:'<u2',5125:'<u4'}[kind]
        arr=np.array(values,dtype=dtype).reshape(-1,size)
        j=self.j;self.buf.extend(b'\0'*(-len(self.buf)%4))
        j['bufferViews'].append(dict(buffer=0,byteOffset=len(self.buf),byteLength=arr.nbytes))
        self.buf.extend(arr.tobytes())
        j['accessors'].append(dict(bufferView=len(j['bufferViews'])-1,componentType=kind,count=len(arr),type=['SCALAR','VEC2','VEC3','VEC4'][size-1],min=arr.min(axis=0).tolist(),max=arr.max(axis=0).tolist()))
        return len(j['accessors'])-1
    def read(self,idx):
        a=self.j['accessors'][idx];v=self.j['bufferViews'][a['bufferView']]
        dim={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]
        assert a['componentType']==5126 and not v.get('byteStride')
        return np.frombuffer(self.buf,'<f4',count=a['count']*dim,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,dim).copy()
    def save(self,path):
        self.buf.extend(b'\0'*(-len(self.buf)%4));self.j['buffers'][0]['byteLength']=len(self.buf)
        jb=json.dumps(self.j,separators=(',',':')).encode();jb+=b' '*(-len(jb)%4)
        path.write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(jb)+len(self.buf),len(jb),0x4e4f534a)+jb+struct.pack('<II',len(self.buf),0x004e4942)+self.buf)

