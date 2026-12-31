from centers import targets,bound,sigma
import csv,sys
bits=int(sys.argv[1]) if len(sys.argv)>1 else 17
for line in csv.DictReader(open('grid.csv')):
 key=line['choices']
 if key in ['discarded','tested']:continue
 ns=list(map(int,key.split('-')))
 z=sorted(set().union(*(targets(n) for n in ns)))
 print(key,bits,len(z),sum(sigma(n) for n in ns))
 for a,b in z:print('%d %d %d'%bound(a,b))
