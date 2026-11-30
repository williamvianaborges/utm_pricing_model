from pathlib import Path
import numpy as np
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from statistics import NormalDist
import math
p=Path(__file__).resolve().parent
N=120000; F0=900000; I=1000000; life=5; F=F0+I/life; m=.2
counts=np.array([84000,18000,7200,4800,3600,2400]); minutes=np.array([0,3,6,12,15,18]); cr=minutes*80/60
rates=np.array([3*.05,2*.02,20*.5]); D=np.array([N*45,N*100,N*.2]); pools=rates*D; proc=counts*cr
cv=pools.sum()+proc.sum(); c=cv/N; alpha=(1+m)*F/N; b=(1+m)*rates; bj=(1+m)*cr; P=(1+m)*(F/N+c); L=N*(P-c)-F; be=F/(P-c)
assert np.isclose(P,29.66) and np.isclose(cv,1866000) and np.isclose(L,593200)
def table(file,caption,label,cols,headers,rows,wide=False):
    env='table*' if wide else 'table'; width='\\textwidth' if wide else '\\columnwidth'; s=[f'\\begin{{{env}}}[t]',f'\\caption{{{caption}}}\\label{{{label}}}',r'\centering\small',r'\setlength{\tabcolsep}{3pt}',f'\\begin{{tabularx}}{{{width}}}{{@{{}}{cols}@{{}}}}',r'\toprule',' & '.join(headers)+r' \\',r'\midrule']
    s+=[' & '.join(map(str,row))+r' \\' for row in rows]; s += [r'\bottomrule',r'\end{tabularx}',f'\\end{{{env}}}']; (p/file).write_text('\n'.join(s)+'\n')
def money(x): return f'{x:,.0f}'
def csvwrite(name,head,rows):
    with (p/name).open('w',newline='') as f: w=csv.writer(f); w.writerow(head); w.writerows(rows)
res=[('Monitoring','$T$','3 units/min at 0.05/unit','0.15'),('Geospatial','$A$','2 units/ha at 0.02/unit','0.04'),('Peak support','$H$','20 units at 0.50/unit','10.00')]+[(f'Procedure {j}',f'$V_{j}$',f'{minutes[j]} min at 80/hour',f'{cr[j]:.2f}') for j in range(1,6)]
table('generated_resources.tex','Synthetic resource consumption and incremental unit costs (BRL).','tab:resources','l l X r',['Activity','Driver','Resource assumption','Unit cost'],res)
names=['Automatic','Regional analysis','AIS','NOTAM','FPL validation','Coordination']; table('generated_demand.tex','Forecast procedural composition.','tab:demand','l X r r',['Class','Procedure','Share','Requests'],[(f'$V_{j}$',names[j],f'{counts[j]/N:.0%}'.replace('%',r'\%'),money(counts[j])) for j in range(6)])
table('generated_rates.tex','Cost-derived tariff parameters (BRL).','tab:rates','l X r r',['Parameter','Basis','Cost rate','Tariff rate'],[(r'$\alpha$','Common cost per request',f'{F/N:.4f}',f'{alpha:.2f}'),(r'$\beta_1$','Per minute','0.15','0.18'),(r'$\beta_2$','Per hectare','0.04','0.048'),(r'$\beta_3$','Per peak request','10.00','12.00')]+[(f'$\\beta_4^{j}$',names[j],f'{cr[j]:.2f}',f'{bj[j]:.2f}') for j in range(1,6)])
sc=[('Simple',0,30,100,0,0),('Medium',0,60,300,0,2),('Medium',.25,60,300,0,2),('Medium',.5,60,300,0,2),('Peak',0,90,300,1,2),('Complex',0,120,500,0,4),('Complex',.25,120,500,0,4),('Complex',.5,120,500,0,4),('Complex peak',0,120,500,1,5),('Complex peak',.5,120,500,1,5)]
rows=[(s,f'{d:.2f}',f'{t*(1+d):.0f}',a,h,f'$V_{j}$',f'{alpha+b@np.array([t*(1+d),a,h])+bj[j]:.2f}') for s,d,t,a,h,j in sc]
table('generated_scenarios.tex','Operational and weather stress scenarios (tariffs in BRL).','tab:scenarios','Xrrrrlr',['Profile',r'$\delta_w$',r'$T_w$','$A$','$H$','Class','Tariff'],rows)
ledger=[('Fixed costs',F0),('Investment recovery',I/life),('Monitoring',pools[0]),('Geospatial',pools[1]),('Peak support',pools[2])]+[(f'Procedure {j}',proc[j]) for j in range(1,6)]
table('generated_ledger.tex','Annual cost and revenue reconciliation (BRL).','tab:ledger','Xrr',['Cost pool','Cost','Tariff revenue'],[(name,money(val),money(val*(1+m))) for name,val in ledger]+[(r'\textbf{Total}',money(F+cv),money(P*N))]); csvwrite('cost_ledger.csv',['pool','cost','allocated_revenue'],[(n,v,v*(1+m)) for n,v in ledger])
volume=[]
for f in [.4,.6,.8,1,1.2,1.4,1.6]:
    q=round(N*f); r=q*P; cost=F+q*c; volume.append((f,q,r,cost,r-cost,r/cost))
table('generated_volume.tex','Demand scenarios at fixed tariffs (BRL).','tab:volume','rrrrr',['Share','Requests','Revenue','Cost','Result'],[(f'{f:.0%}'.replace('%',r'\%'),money(q),money(r),money(cost),money(l)) for f,q,r,cost,l,k in volume]); csvwrite('demand_scenarios.csv',['share','requests','revenue','cost','result','recovery_ratio'],volume)
pert=[('Volume',.4*N*(P-c)),('Fixed expenditure',.3*F0),('Monitoring rate',.3*pools[0]),('Geospatial rate',.3*pools[1]),('Procedural labor',.3*proc.sum()),('Investment recovery',.3*I/life)]
recal=[('Common cost -30%',alpha*.7),('Reference',alpha),('Common cost +30%',alpha*1.3),('Forecast volume -40%',alpha/.6),('Forecast volume +40%',alpha/1.4),('Investment life 3 years',(1+m)*(F0+I/3)/N),('Investment life 10 years',(1+m)*(F0+I/10)/N)]
table('generated_sensitivity.tex','Prospective base-tariff recalibration (BRL).','tab:recal','Xr',['Changed assumption',r'$\alpha$'],[(n.replace('%',r'\%'),f'{v:.2f}') for n,v in recal]); csvwrite('economic_sensitivity.csv',['input','low_result','high_result'],[(n,L-d,L+d) for n,d in pert])
rng=np.random.default_rng(123); q=np.rint(rng.normal(N,18000,10000)).astype(int)
while np.any(q<0): q[q<0]=np.rint(rng.normal(N,18000,np.sum(q<0))).astype(int)
profits=q*(P-c)-F; target=q>=N; recover=profits>=0
mc=[('Mean economic result (BRL)',money(profits.mean())),('5th percentile (BRL)',money(np.quantile(profits,.05))),('95th percentile (BRL)',money(np.quantile(profits,.95))),('Probability of loss',f'{(~recover).mean():.2%}'.replace('%',r'\%')),('Probability of cost recovery',f'{recover.mean():.2%}'.replace('%',r'\%')),('Probability of target markup',f'{target.mean():.2%}'.replace('%',r'\%'))]
table('generated_mc.tex','Monte Carlo results (10,000 draws; seed 123).','tab:mc','Xr',['Indicator','Estimate'],mc); csvwrite('monte_carlo_draws.csv',['requests','revenue','cost','result','target_achieved'],zip(q,q*P,F+q*c,profits,target))

# Markup recalibration and analytical checks (V5.1).
markup_rows=[]
for mm in [0,.1,.2,.3,.4,.5]:
    pp=(1+mm)*(F/N+c); rr=pp*N; ll=mm*(F+cv); threshold=math.ceil(F/(pp-c)-1e-9)
    markup_rows.append((mm,pp,rr,ll,threshold))
table('generated_markup.tex','Target cost markup and cost-recovery threshold.','tab:markup','rrrrr',['Markup','Mean tariff','Revenue','Result','Requests'],[(f'{mm:.0%}'.replace('%',r'\%'),f'{pp:.2f}',money(rr),money(ll),money(th)) for mm,pp,rr,ll,th in markup_rows]); csvwrite('markup_sensitivity.csv',['markup','mean_tariff_brl','revenue_brl','result_brl','break_even_requests'],markup_rows)
normal=NormalDist(L,18000*(P-c)); pct=lambda v:f'{v:.2%}'.replace('%',r'\%')
analytical=[('Mean result (BRL)',money(L),money(profits.mean())),('Probability of loss',pct(normal.cdf(0)),pct((~recover).mean())),('Cost recovery',pct(1-normal.cdf(0)),pct(recover.mean())),('Target markup',pct(.5),pct(target.mean()))]
table('generated_analytic.tex','Continuous normal benchmark versus simulation.','tab:analytic','Xrr',['Indicator','Analytical','Monte Carlo'],analytical)
cvrows=[]
for vv in [.05,.10,.15,.20,.30]:
    sd=N*vv; rg=np.random.default_rng(123); qq=np.rint(rg.normal(N,sd,10000)).astype(int)
    while np.any(qq<0): qq[qq<0]=np.rint(rg.normal(N,sd,np.sum(qq<0))).astype(int)
    loss=NormalDist(N,sd).cdf(be); simloss=(qq*(P-c)-F<0).mean(); simtarget=(qq>=N).mean()
    cvrows.append((vv,sd,loss,simloss,simtarget))
table('generated_cv.tex','Demand dispersion and downside risk.','tab:cv','rrrrr',['CV','SD','Loss (anal.)','Loss (MC)','Target (MC)'],[(pct(v),money(sd),pct(a),pct(b),pct(t)) for v,sd,a,b,t in cvrows]); csvwrite('demand_uncertainty.csv',['cv','sd','analytical_loss_probability','simulated_loss_probability','simulated_target_probability'],cvrows)

plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'figure.dpi':150})
def save(fig,name): fig.tight_layout(); fig.savefig(p/name,bbox_inches='tight'); plt.close(fig)
fig,ax=plt.subplots(figsize=(5.1,2.8)); x=np.arange(6); bottom=np.zeros(6)
for label,values,col in [('Base',np.repeat(alpha,6),'#4c566a'),('Time',np.repeat(b[0]*45,6),'#91a4b7'),('Area',np.repeat(b[1]*100,6),'#d5dce3'),('Peak',np.repeat(b[2]*.2,6),'#d9a45b'),('Procedure',bj,'#426f74')]:
 ax.bar(x,values,bottom=bottom,label=label,color=col,edgecolor='white',linewidth=.4); bottom+=values
ax.set_xticks(x,[f'$V_{j}$' for j in x]); ax.set_ylabel('Mean tariff (BRL)'); ax.legend(ncol=3,fontsize=7,frameon=False,loc='upper left'); save(fig,'tariff_composition.pdf')
fig,ax=plt.subplots(figsize=(5.2,2.8)); labels=[n for n,d in pert]; delta=np.array([d for n,d in pert])/1e6; ax.barh(labels,delta,left=L/1e6,color='#426f74'); ax.barh(labels,-delta,left=L/1e6,color='#ad7957'); ax.axvline(L/1e6,color='black',lw=.8); ax.invert_yaxis(); ax.set_xlabel('Annual economic result (million BRL)'); save(fig,'economic_tornado.pdf')
fig,ax=plt.subplots(figsize=(5,3.2)); x=np.linspace(0,192000,300); y=x*P/1e6; z=(F+x*c)/1e6
ax.axvspan(0,be/1000,color='#b76e63',alpha=.16); ax.axvspan(be/1000,N/1000,color='#c9a153',alpha=.20); ax.axvspan(N/1000,192,color='#51836d',alpha=.15)
ax.plot(x/1000,y,label='Revenue',color='#315d81'); ax.plot(x/1000,z,label='Total cost',color='#97613c'); ax.axvline(be/1000,ls='--',color='gray',lw=.8); ax.axvline(N/1000,ls=':',color='gray',lw=.8)
for xx,txt in [(be/2000,'Cost recovery\nfailure'),((be/1000+120)/2,'Below target\nmarkup'),(156,'Target\nattained')]: ax.text(xx, .97,txt,transform=ax.get_xaxis_transform(),ha='center',va='top',fontsize=7)
ax.set(xlabel='Annual requests (thousands)',ylabel='Million BRL',xlim=(0,192),ylim=(0,6.7)); ax.legend(frameon=False,loc='lower right'); save(fig,'break_even.pdf')
fig,ax=plt.subplots(figsize=(5,2.8)); x=np.linspace(.4,1.6,121); y=np.linspace(.7,1.3,101); X,Y=np.meshgrid(x,y); Z=(N*X*(P-c)-F0*Y-I/life)/1e6; im=ax.contourf(X*100,Y*100,Z,levels=18,cmap='RdBu'); ax.contour(X*100,Y*100,Z,levels=[0],colors='black',linewidths=1); ax.plot(100,100,'ko',ms=3); ax.set(xlabel='Realized demand (% of forecast)',ylabel='Fixed expenditure (% of baseline)'); fig.colorbar(im,ax=ax,label='Result (million BRL)'); save(fig,'demand_fixed_heatmap.pdf')
fig,ax=plt.subplots(figsize=(5,2.8)); ax.hist(profits/1e6,bins=40,color='#6d8a9e',edgecolor='white',linewidth=.3); ax.axvline(0,color='#97613c',ls='--',label='Cost recovery'); ax.axvline(L/1e6,color='black',ls=':',label='Reference result'); ax.set(xlabel='Annual economic result (million BRL)',ylabel='Frequency'); ax.legend(frameon=False,fontsize=8); save(fig,'monte_carlo.pdf')
print('break-even',be,math.ceil(be),'MC',mc)
