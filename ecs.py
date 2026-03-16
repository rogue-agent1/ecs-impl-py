class World:
    def __init__(self): self._next_id=0; self._components={}; self._entities=set(); self._systems=[]
    def create_entity(self):
        eid=self._next_id; self._next_id+=1; self._entities.add(eid); return eid
    def add_component(self,entity,comp_type,data):
        self._components.setdefault(comp_type,{})[entity]=data
    def get_component(self,entity,comp_type):
        return self._components.get(comp_type,{}).get(entity)
    def query(self,*comp_types):
        if not comp_types: return []
        sets=[set(self._components.get(ct,{}).keys()) for ct in comp_types]
        entities=sets[0]
        for s in sets[1:]: entities&=s
        return [(e,tuple(self._components[ct][e] for ct in comp_types)) for e in entities]
    def add_system(self,fn): self._systems.append(fn)
    def update(self,dt):
        for sys in self._systems: sys(self,dt)
if __name__=="__main__":
    w=World()
    e1=w.create_entity(); w.add_component(e1,'pos',{'x':0,'y':0}); w.add_component(e1,'vel',{'x':1,'y':2})
    e2=w.create_entity(); w.add_component(e2,'pos',{'x':5,'y':5})
    def move_system(world,dt):
        for e,(pos,vel) in world.query('pos','vel'):
            pos['x']+=vel['x']*dt; pos['y']+=vel['y']*dt
    w.add_system(move_system)
    w.update(1.0)
    assert w.get_component(e1,'pos')=={'x':1,'y':2}
    assert w.get_component(e2,'pos')=={'x':5,'y':5}  # no vel, unchanged
    w.update(1.0)
    assert w.get_component(e1,'pos')=={'x':2,'y':4}
    print(f"ECS: entity {e1} at {w.get_component(e1,'pos')}")
    print("All tests passed!")
