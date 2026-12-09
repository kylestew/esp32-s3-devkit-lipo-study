import re,sys,xml.etree.ElementTree as ET
from pathlib import Path
xml=ET.parse(sys.argv[1])
boardref=next(Path('references/olimex/HARDWARE').glob('*Rev_B/*.net'))
actual={c.get('ref'):c for c in xml.findall('.//components/comp')}
expected=set(re.findall(r'\(comp \(ref ([^)]*)\)',boardref.read_text()))
assert set(actual)==expected and len(expected)==58
for ref,comp in actual.items():
    lib,fp=comp.findtext('footprint').split(':')
    root=Path('design') if lib.startswith(('OLIMEX','Olimex')) else Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints')
    pads=set(re.findall(r'\(pad "([^"]*)" ',(root/(lib+'.pretty')/(fp+'.kicad_mod')).read_text()))-{''}
    pins={node.get('pin') for node in xml.findall('.//nets/net/node') if node.get('ref')==ref}
    assert pads==pins,(ref,pads-pins,pins-pads)
print('All 58 Rev B references are present. All assigned footprints resolve and all numbered pad sets match the exported symbol pins.')
