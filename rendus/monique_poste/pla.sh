# pla.sh sortie plan:image ... : planche des essais (nt/)
o=$1; shift; i=(); for a in "$@"; do i+=(nt/${a%%:*}/$(printf %04d ${a##*:}).png); done
../v/bin/python - $o "${i[@]}" <<'P'
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[2:]]; w=960; h=540; P=Image.new('RGB',(2*w,(len(I)+1)//2*h))
for k,m in enumerate(I): P.paste(m.resize((w,h),Image.LANCZOS),(k%2*w,k//2*h))
P.save(sys.argv[1])
P
