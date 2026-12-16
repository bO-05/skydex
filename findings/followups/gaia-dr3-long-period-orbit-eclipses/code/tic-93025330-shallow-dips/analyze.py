"""Offline check from 30-minute bins. Time is BTJD, BJD TDB minus 2457000."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
HERE=Path(__file__).resolve().parent
# Wallner v2, lp_keeps and lp_second_eclipse, Gaia 2963493353677882112
E=2458887.4964544848-2457000
P=73.06418659459585
phase=0.7516238968782928
def predicted(s):
 return E+P*({5:-6,32:4,108:33,107:32,110:33}[s]+(phase if s in (107,110) else 0))
def series(s):
 with open(HERE/'photometry.csv') as f:
  return np.array([(float(a['btjd']),float(a['flux'])) for a in csv.DictReader(f) if int(a['sector'])==s]).T
def solve(s):
 t,y=series(s)
 x=t-predicted(s)
 shallow=s in (107,110)
 def residual(b):
  mid,flat,ramp,depth,zero,slope=b
  return zero+slope*x-depth*np.clip(1-(abs(x-mid)-flat/2)/ramp,0,1)-y
 init=[0,.1,.37,.01,1,0] if shallow else [0,.6,.18,.09,1,0]
 m,f,r,d,z,l=least_squares(residual,init,bounds=([-.45,0,.01,0,.95,-.04],[.45,1,.7,.25,1.05,.04]),loss='soft_l1',f_scale=.002).x
 return m+predicted(s),100*d/(z+l*m),24*m
if __name__=='__main__':
 for s in [5,32,108,107,110]:
  mid,depth,offset=solve(s)
  print(s,'BTJD %.5f, loss %.3f%%, phase %.6f, hours from Wallner prediction %+.2f'%(mid,depth,((mid-E)/P)%1,offset))
 deep=np.array([solve(s)[0] for s in [5,32,108]])
 cycles=np.array([0,10,39])
 period,epoch=np.polyfit(cycles,deep,1)
 print('Deep fit',epoch,period,'seasonal alias drift (h)',np.ptp(deep-73.05*cycles)*24)
 print('Shallow central losses and baseline scatter:')
 for s in (107,110):
  t,y=series(s);x=t-solve(s)[0];core=abs(x)<.20
  print(s,'core median loss (%)',100*(1-np.median(y[core])),'flank scatter (%)',100*np.std(y[abs(x)>.65]))
