from pathlib import Path
import sys
p=Path(sys.argv[1]);t=p.read_text();p.write_text(t.replace('pick ','edit ',1))
