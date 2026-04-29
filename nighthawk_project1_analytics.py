"""
Nighthawk Transport Canada -- Project 1
HS Classification & Duty Analysis: Pet Supplies & Accessories
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1726; rng=np.random.default_rng(SEED)
chapters=["Ch.39","Ch.42","Ch.63","Ch.95","Ch.73","Ch.76","Ch.44","Ch.29"]
labels=["Plastic\nProd(Ch.39)","Leather\nAcc(Ch.42)","Textile\nToys(Ch.63)",
        "Pet Toys\n(Ch.95)","Metal\nCages(Ch.73)","Alum\nFeed(Ch.76)",
        "Wood\nFurnt(Ch.44)","Flea\nTreat(Ch.29)"]
base_vols=np.array([1550,1050,850,650,400,300,220,150],dtype=float)
mfn=np.array([6.5,0.0,12.5,0.0,6.5,6.5,0.0,0.0])
vols=(base_vols+rng.normal(0,40,8)).clip(80)
total=int(vols.sum()); top=int(np.argmax(vols))
print(f"Total: {total} | Top: {chapters[top]}:{int(vols[top])}")
colors=[TEAL if m==0 else (RED if m>10 else AMBER) for m in mfn]
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY)
bars=ax1.bar(labels,vols,color=colors,edgecolor=NAVY,linewidth=0.6)
ax1.set_facecolor(LGREY); ax1.set_title("Shipment Volume by HS Chapter",color=NAVY,fontweight="bold",fontsize=10)
ax1.set_ylabel("Shipments",color=SLATE); ax1.tick_params(axis="x",labelsize=7.5)
for b,v in zip(bars,vols): ax1.text(b.get_x()+b.get_width()/2,b.get_height()+15,f"{int(v):,}",ha="center",va="bottom",fontsize=7,color=NAVY)
ax1.legend(handles=[Patch(color=TEAL,label="0% MFN"),Patch(color=AMBER,label="6.5% MFN"),Patch(color=RED,label="12.5% MFN")],fontsize=8,loc="upper right")
duty=vols*mfn/100*850
ax2.bar(labels,duty,color=[RED if d>0 else SLATE for d in duty],edgecolor=NAVY,linewidth=0.6)
ax2.set_facecolor(LGREY); ax2.set_title("Estimated Duty Exposure (CAD)",color=NAVY,fontweight="bold",fontsize=10)
ax2.set_ylabel("Duty (CAD)",color=SLATE); ax2.tick_params(axis="x",labelsize=7.5)
plt.suptitle("Nighthawk Transport Canada -- HS Classification & Duty: Pet Supplies",color=NAVY,fontweight="bold",fontsize=11,y=1.01)
plt.tight_layout(); plt.savefig("chart_p1.png",dpi=150,bbox_inches="tight"); plt.close(); print("chart_p1.png saved.")
