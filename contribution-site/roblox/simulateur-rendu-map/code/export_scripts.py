"""Exporte les scripts du .rbxl (apres parse.py) vers scripts.json, avec leur chemin dans l'arbre."""
import pickle, json
names, props, par = pickle.load(open('./m.pkl', 'rb'))
def path(r):
    s = []
    while r in names and r != -1:
        s.append(props[r].get('Name', names[r])); r = par.get(r, -1)
    return '/'.join(reversed(s))
out = {path(r): (c, props[r].get('Source', '')) for r, c in names.items() if 'Script' in c}
json.dump(out, open('./scripts.json', 'w'))
print(len(out), 'scripts exportes')
