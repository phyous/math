"""Rank exact worst losses, verify every minimum, output compact witnesses."""
import csv
from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal,localcontext
def read(name):return list(csv.DictReader(open(name)))
def v(x,k):
    return F(int(x[k+'_n']),int(x[k+'_p']))
def decimal(x,n=12):
    with localcontext() as c:
        c.prec=28
        return f'{Decimal(x.numerator)/Decimal(x.denominator):.{n}f}'
def band(s,scale=10**10):
    return decimal(F(int(s*scale//1),scale)),decimal(F(int(s*scale//1)+1,scale))
def main():
    vertices=read('extreme-boxes.csv')
    cross=read('cross-boxes.csv')
    archive=read('ps-errors.csv')
    boxes=[list(map(int,r.split())) for r in open('rectangles.dat')]
    check={int(r['line']):r for r in read('checked.csv') if int(r['days'])==365}
    grid={(int(r['line']),r['mode']):r for r in read('ranges.csv')}
    assert len(vertices)==len(boxes)==len(cross)==3477
    u=10**11;records=0
    tags=['period','duration','joint']
    for r,t,(i,pl,p,ph,dl,d,dh,mask) in zip(vertices,cross,boxes):
        assert i==int(r['line'])==int(t['line'])
        assert int(r['complete'])==(mask==3)
        assert p==int(r['nominal_p'])==int(check[i]['period_units'])
        assert int(r['nominal_n'])==int(t['nominal_n'])==int(check[i]['even_3'])-int(check[i]['shift_3'])
        for tag in tags:
            g=grid[i,tag];b=v(r,tag+'_min');a=v(r,tag+'_max')
            assert int(g['lo'])<=10**9*b<=int(g['min_witness'])+1
            assert int(g['max_witness'])<=10**9*a<=int(g['hi'])
            assert b<=v(r,'nominal')<=a
            for pole in ('min','max'):
                key=tag+'_'+pole
                assert v(r,key)==v(t,key)
                h=int(r[key+'_scale'])
                assert 1<=h<=732
                period=F(int(r[key+'_p']),h)
                duration=F(int(r[key+'_d']),h)
                assert pl<=period<=ph and dl<=duration<=dh
                assert tag!='period' or duration==d
                assert tag!='duration' or period==p
                records+=1
    print('Per-row extrema verified',records,'primary points',sum(int(r['sites']) for r in vertices),
          'cross-check points',sum(int(t['vertices']) for t in cross),
          'zero bounds',sum(int(t['zero_certificate']) for t in cross))
    table=[]
    with open('reversal.csv','w') as f:
        w=csv.writer(f)
        w.writerow('rank line planet catalogue_period_days catalogue_duration_hours new_period_days new_duration_hours exact_period_units exact_duration_units unit_denominator nominal_delta adjusted_delta remaining_mean_pp'.split())
        for group in ['all','complete','adjust_complete_only']:
            rows=[r for r in vertices if group!='complete' or r['complete']=='1']
            n=len(rows)
            for tag in tags:
                def val(r,side):
                    return v(r,tag+'_'+side) if r['complete']=='1' or group!='adjust_complete_only' else v(r,'nominal')
                def penalty(r):return v(r,'nominal')-val(r,'min')
                nominal=sum(v(r,'nominal') for r in rows)
                amin=sum(val(r,'min') for r in rows)
                amax=sum(val(r,'max') for r in rows)
                left=nominal;count='none';before=after=''
                for rank,r in enumerate(sorted(rows,key=penalty,reverse=True),1):
                    prev=left
                    left-=penalty(r)
                    if group=='all' and tag=='joint':
                        i=int(r['line']);src=archive[i-1]
                        h=int(r['joint_min_scale']);p=int(r['joint_min_p']);d=int(r['joint_min_d'])
                        assert d>0 and penalty(r)>0
                        w.writerow([rank,i,src['pl_name'],src['pl_orbper'],src['pl_trandur'],
                           decimal(F(p,h*24*u),13),decimal(F(d,h*u),13),p,d,h,decimal(v(r,'nominal')),decimal(val(r,'min')),decimal(100*left/n)])
                    if left<0:
                        count=rank;before=decimal(100*prev/n);after=decimal(100*left/n)
                        assert prev>0
                        break
                if count=='none':assert left==amin and left>0
                low=100*amin/n;high=100*amax/n
                print(group,n,tag,decimal(low,7),decimal(100*nominal/n,7),decimal(high,7),count,before,after)
                table.append([group,n,tag,*band(low),decimal(100*nominal/n),*band(high),count,before,after])
    assert len(read("reversal.csv"))==33
    with open('certified.csv','w') as f:
        w=csv.writer(f)
        w.writerow('group rows inputs min_lo min_hi nominal max_lo max_hi min_rows_to_reverse previous_pp reversed_pp'.split())
        w.writerows(table)
if __name__=='__main__':main()
