import pandapower as pp
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Creating IEEE 69 Bus Radial Distribution Network

def create_grid():
    n_buses=69
    j=1
    grid=pp.create_empty_network(name="Grid",sn_mva=100,f_hz=50)
    
    # Creating Buses
    
    for i in range(n_buses):
        pp.create_bus(grid,vn_kv=12.66,name=f"Bus_{j}")
        j=j+1
    pp.create_ext_grid(grid,0,vm_pu=1.04,name="Slack_Gen")
    
    # Creating loads
    
    loads = [
    (6, 2.6, 2.2),
    (7, 30, 40.4),
    (8, 54, 75),
    (9, 30, 22),
    (10, 19, 28),
    (11, 145, 104),
    (12, 104, 145),
    (13, 5, 8),
    (14, 5.5, 8),
    (16, 45.5, 30),
    (17, 35, 60),
    (18, 35, 60),
    (20, 0.6, 1),
    (21, 114, 81),
    (22, 3.5, 5),
    (24, 20, 28),
    (26, 14, 10),
    (27, 10, 14),
    (28, 18.6, 26),
    (29, 18.6, 26),
    (33, 10, 14),
    (34, 14, 9.5),
    (35, 4, 6),
    (36, 26, 18.55),
    (37, 18.55, 26),
    (39, 17, 24),
    (40, 17, 24),
    (41, 1.2, 1),
    (43, 4.3, 6),
    (45, 26.3, 39.22),
    (46, 26.3, 39.22),
    (48, 56.4, 79),
    (49, 384.7, 274.5),
    (50, 384.7, 274.5),
    (51, 28.3, 40.5),
    (52, 2.7, 3.6),
    (53, 4.35, 3.5),
    (54, 19, 26.4),
    (55, 17.2, 24),
    (59, 100, 72),
    (61, 888, 1244),
    (62, 23, 32),
    (64, 162, 227),
    (65, 59, 42),
    (66, 18, 13),
    (67, 13, 18),
    (68, 28, 20),
    (69, 20, 28)
]
    j=1
    for b,p,q in loads:
        pp.create_load(grid,b-1,p_mw=p/1000,q_mvar=q/1000,name=f"Load_{j}")
        j=j+1
    
# Creating lines
 
    lines = [
    (1, 2, 0.0005, 0.0012, 0.4),
    (2, 3, 0.0005, 0.0012, 0.4),
    (3, 4, 0.0015, 0.0036, 0.4),
    (4, 5, 0.0251, 0.0294, 0.4),
    (5, 6, 0.3660, 0.1864, 0.4),
    (6, 7, 0.3811, 0.1941, 0.4),
    (7, 8, 0.0922, 0.0470, 0.4),
    (8, 9, 0.0493, 0.0251, 0.4),
    (9, 10, 0.8190, 0.2707, 0.4),
    (10, 11, 0.1872, 0.0619, 0.2),
    (11, 12, 0.7114, 0.2351, 0.2),
    (12, 13, 1.0300, 0.3400, 0.2),
    (13, 14, 1.0440, 0.3450, 0.2),
    (14, 15, 1.0580, 0.3496, 0.2),
    (15, 16, 0.1966, 0.0650, 0.2),
    (16, 17, 0.3744, 0.1238, 0.2),
    (17, 18, 0.0047, 0.0016, 0.2),
    (18, 19, 0.3276, 0.1083, 0.2),
    (19, 20, 0.2106, 0.0690, 0.2),
    (20, 21, 0.3416, 0.1129, 0.2),
    (21, 22, 0.0140, 0.0046, 0.2),
    (22, 23, 0.1591, 0.0526, 0.2),
    (23, 24, 0.3463, 0.1145, 0.2),
    (24, 25, 0.7488, 0.2475, 0.2),
    (25, 26, 0.3089, 0.1021, 0.2),
    (26, 27, 0.1732, 0.0572, 0.2),
    (3, 28, 0.0044, 0.0108, 0.2),
    (28, 29, 0.0640, 0.1565, 0.2),
    (29, 30, 0.3978, 0.1315, 0.2),
    (30, 31, 0.0702, 0.0232, 0.2),
    (31, 32, 0.3510, 0.1160, 0.2),
    (32, 33, 0.8390, 0.2816, 0.2),
    (33, 34, 1.7080, 0.5646, 0.2),
    (34, 35, 1.4740, 0.4873, 0.2),
    (3, 36, 0.0044, 0.0108, 0.2),
    (36, 37, 0.0640, 0.1565, 0.2),
    (37, 38, 0.1053, 0.1230, 0.2),
    (38, 39, 0.0304, 0.0355, 0.2),
    (39, 40, 0.0018, 0.0021, 0.2),
    (40, 41, 0.7283, 0.8509, 0.2),
    (41, 42, 0.3100, 0.3623, 0.2),
    (42, 43, 0.0410, 0.0478, 0.2),
    (43, 44, 0.0092, 0.0116, 0.2),
    (44, 45, 0.1089, 0.1373, 0.2),
    (45, 46, 0.0009, 0.0012, 0.2),
    (4, 47, 0.0034, 0.0084, 0.2),
    (47, 48, 0.0851, 0.2083, 0.2),
    (48, 49, 0.2898, 0.7091, 0.2),
    (49, 50, 0.0822, 0.2011, 0.2),
    (8, 51, 0.0928, 0.0473, 0.2),
    (51, 52, 0.3319, 0.1114, 0.2),
    (9, 53, 0.1740, 0.0886, 0.2),
    (53, 54, 0.2030, 0.1034, 0.2),
    (54, 55, 0.2842, 0.1447, 0.2),
    (55, 56, 0.2813, 0.1433, 0.2),
    (56, 57, 1.5900, 0.5337, 0.2),
    (57, 58, 0.7837, 0.2630, 0.2),
    (58, 59, 0.3042, 0.1006, 0.2),
    (59, 60, 0.3861, 0.1172, 0.2),
    (60, 61, 0.5075, 0.2585, 0.2),
    (61, 62, 0.0974, 0.0496, 0.2),
    (62, 63, 0.1450, 0.0738, 0.2),
    (63, 64, 0.7105, 0.3619, 0.2),
    (64, 65, 1.0410, 0.5302, 0.2),
    (11, 66, 0.2012, 0.0611, 0.2),
    (66, 67, 0.0047, 0.0014, 0.2),
    (12, 68, 0.7394, 0.2444, 0.2),
    (68, 69, 0.0047, 0.0016, 0.2)
]
    j=1
    for sb,eb,r,x,ika in lines:
        pp.create_line_from_parameters(grid, sb-1, eb-1, length_km=1, r_ohm_per_km=r, x_ohm_per_km=x, c_nf_per_km=0, max_i_ka=ika,name=f"Line{j}")
        j+=1
    
    return grid

# Running Base Load Flow
def load_flow(grid):
    pp.runpp(grid,algorithm="bfsw")

# Calculate VSI for each bus

def calc_vsi(grid):
    load_flow(grid)
    vsi_list=[]
    for idx,line in grid.line.iterrows():
        fb=int(line.from_bus)
        tb=int(line.to_bus)
        P=grid.res_line.p_to_mw.at[idx]
        Q=grid.res_line.q_to_mvar.at[idx]
        P_pu = -P / grid.sn_mva
        Q_pu = -Q / grid.sn_mva
        R=line.r_ohm_per_km*line.length_km
        X=line.x_ohm_per_km*line.length_km
        V=grid.res_bus.vm_pu.at[fb]
        Z_base=grid.bus.vn_kv.at[fb]**2/grid.sn_mva
        R_pu=R/Z_base
        X_pu=X/Z_base
        VSI=V**4-4*(P_pu*X_pu-Q_pu*R_pu)*V**2-4*(P_pu*R_pu+Q_pu*X_pu)**2
        vsi_list.append({
            "Line":idx+1,
            "From Bus": fb+1,
            "To Bus": tb+1,
            "VSI":VSI
            })
    # print(vsi_list)
    # Write into file
    
    return pd.DataFrame(vsi_list)

# Retrieve Low VSI line and bus

def calc_low_vsi(grid):
    vsi_result=calc_vsi(grid)
    vsi_min=vsi_result.loc[vsi_result["VSI"].idxmin()].to_dict()
    return vsi_min
        
# Add Shunt Capacitors for VSI Low Bus

def add_shunt(grid):
    vsi_list = calc_vsi(grid)
    vsi_min=calc_low_vsi(grid)
    vsi_list["Compensated_MVAr"]=0
    vsi_list.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\ReactivePowerCompProject\VSI_Base_List.csv",index=False)
    
    bus_shunt=vsi_min["To Bus"] 
    print(vsi_min)
    # print(bus_shunt)
    load_flow(grid)
    voltbaselist=grid.res_bus.vm_pu.copy()
    shunt_val=-0.1
    max_shunt=0.0
    vmax=1.05
    vmin=0.95
    lmax=100
    shunt_com=pp.create_shunt(grid,bus_shunt-1,q_mvar=0.1,p_mw=0,name="Shunt Capacitor")
    # print("vsi_min_reactive: ",calc_low_vsi(grid))
   
    while True:
        grid.shunt.at[shunt_com, "q_mvar"] = shunt_val
        load_flow(grid)
        if(grid.res_bus.vm_pu.max()>vmax or grid.res_bus.vm_pu.min()<vmin or grid.res_line.loading_percent.max()>lmax):
            max_shunt=shunt_val+0.1
            print("Alert:Violation")
            break
        else:
            shunt_val-=0.1
            
   
    grid.shunt.at[shunt_com, "q_mvar"] =max_shunt
    load_flow(grid)
    voltcomplist=grid.res_bus.vm_pu.copy()
    vsi_result = calc_vsi(grid)

    max_results = vsi_result.copy()
    max_results["Compensation_MVAr"]=0.0
    max_results.loc[max_results["To Bus"]==bus_shunt,"Compensation_MVAr"]=-max_shunt
    print("------BASE RESULTS------")
    print(vsi_list)
    print("\n------MAX COMPENSATION RESULTS------")
    print(max_results)
    max_results.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\ReactivePowerCompProject\VSI_Compensated_List.csv",index=False)
    line_list=grid.line.index.copy()
    bus_list=grid.bus.index.copy()
    return vsi_list,max_results,line_list,bus_list,voltbaselist,voltcomplist

def plot_graph():
    grid=create_grid()
    base_vsi,max_vsi,lines,buses,voltbase,voltcomp=add_shunt(grid)
    fig,ax=plt.subplots(2,1)
    
    # VSI Plot
    ax[0].plot(lines+1,base_vsi["VSI"],label="Base_VSI")
    ax[0].plot(lines+1,max_vsi["VSI"],label="Comp_VSI")
    ax[0].set_xlabel("Lines")
    ax[0].set_ylabel("VSI")
    ax[0].set_title("Base VSI vs Compensated VSI")
    ax[0].legend()
    ax[0].grid(True)
    # Voltage profile comparison
    ax[1].plot(buses + 1, voltbase, label="Base Voltage")
    ax[1].plot(buses + 1, voltcomp, label="Compensated Voltage")

    ax[1].set_xlabel("Buses")
    ax[1].set_ylabel("Voltage (p.u.)")
    ax[1].set_title("Base Case vs Compensated Voltage Profile")
    ax[1].legend()
    ax[1].grid(True)

    plt.tight_layout()
    fig.savefig(r"C:\Users\madur\OneDrive\Documents\EEE Projects\ReactivePowerCompProject\Comparision_graph.png",dpi=300,
    bbox_inches="tight")
   
    plt.show()
    
    



plot_graph()

        
        
        
   
    
    
    
    
    

