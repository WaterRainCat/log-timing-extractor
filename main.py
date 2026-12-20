from os import getenv as g,listdir as l
import re
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=l(i)[0]
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+f).read())))))
