import sys
from pathlib import Path
import pcbnew as k
src=next(Path('references/olimex/HARDWARE').glob('*Rev_B/*.kicad_pcb'))
b=k.LoadBoard(str(src.resolve()))
folder=Path(sys.argv[1]).resolve()
for ref,fp in [('USB-UART1','A40-00119-A52-12'),('USB-OTG1','A40-00119-A52-12'),('L1','CD32'),('BUT1','YTS-A016-X'),('RST1','YTS-A016-X')]:
 old=next(f for f in b.GetFootprints() if f.GetReference()==ref)
 new=k.FootprintLoad(str(folder),fp)
 new.SetOrientation(old.GetOrientation());new.SetPosition(old.GetPosition())
 def pads(f):
  def geom(p):
   num=p.GetNumber()
   if ref.startswith('USB') and num=='0':num='SH'
   return (num,tuple(p.GetPosition()),tuple(p.GetSize()),tuple(p.GetDrillSize()),int(p.GetShape()),round(p.GetOrientationDegrees()%180,3)%180)
  return sorted(map(geom,f.Pads()))
 assert pads(old)==pads(new),(ref,pads(old),pads(new))
 print(ref,len(pads(new)))
