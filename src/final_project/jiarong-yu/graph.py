import country_converter as cc
import matplotlib.pyplot as plt
import seaborn as sns

def geodistribution_visualization(boundaries_adm1_origin, afro_godad_boundary_aggregate_FINAL):
    # Create a list of ISOA3 code for all African countries
    africa_iso3 = cc.CountryConverter().data.query("continent == 'Africa'").ISO3.to_list()
    # Retain only ADM1 boundaries and project count in Africa
    boundaries_adm1_origin_africa = boundaries_adm1_origin.query("shapeGroup in @africa_iso3")
    afro_godad_boundary_aggregate_AFRICA = afro_godad_boundary_aggregate_FINAL.query("shapeGroup in @africa_iso3")
    # Initiate plotting
    fig, ax = plt.subplots(nrows=2, ncols=1, figsize=(10,10))
    # Subplot 1: Geographical distribution of average attitude towards Chinese aid (aggregated to ADM1) in Africa
    boundaries_adm1_origin_africa.plot(ax=ax[0], color='white', edgecolor='black', linewidth=0.3)
    afro_godad_boundary_aggregate_FINAL.plot(ax=ax[0], column='q81e', cmap='Reds', edgecolor='black', linewidth=0.1,
                                             legend=True, legend_kwds={'shrink':0.5, 'label':'Avg. Scoring of Q81E'}, 
                                             vmin=3, vmax=5)
    ax[0].axis(False)
    ax[0].set_title("(a) Resident Attitude Towards Chinese Aid", y=-0.05, fontsize=10)
    # Subplot 2: Geographical distribution of Chinese aid projects (count by ADM1) in Africa
    boundaries_adm1_origin_africa.plot(ax=ax[1], color='white', edgecolor='black', linewidth=0.3)
    afro_godad_boundary_aggregate_AFRICA.plot(ax=ax[1], column='CHN_num', cmap='Blues', edgecolor='black', linewidth=0.1,
                                              legend=True, legend_kwds={'shrink':0.5, 'label':'Num. of Projects'}, 
                                              vmin=0, vmax=10)
    ax[1].axis(False)
    ax[1].set_title("(b) Chinese Aid Projects", y=-0.05, fontsize=10)
    fig.suptitle("Fig 1: Geographical Distribution of Chinese Aid and Local Perception", y=0.05, fontsize=12)
    # Show plot
    plt.show()

def alternative_dv_visualization(afro_godad_boundary_aggregate_FINAL):
    # To illustrate that Q81E and Q81B are interchangeable dependent variable proxies.
    jointplot = sns.jointplot(x=afro_godad_boundary_aggregate_FINAL.q81e, 
                              y=afro_godad_boundary_aggregate_FINAL.q81b,
                              kind='hex', joint_kws={'gridsize':20}, 
                              marginal_kws={'kde':False, 'color':"#84D2FF", 'bins':20, 'linewidth':0.5})
    jointplot.set_axis_labels(xlabel="Q81E: China's assistance does a good job at meeting country's needs",
                              ylabel="Q81B: China's influence: positive or negative")
    jointplot.figure.suptitle("Fig 2: Joint Distribution of Two Alternative Dependent Variable", y=0)
    plt.show()

def run(boundaries_adm1_origin, afro_godad_boundary_aggregate_FINAL):
    geodistribution_visualization(boundaries_adm1_origin, afro_godad_boundary_aggregate_FINAL)
    alternative_dv_visualization(afro_godad_boundary_aggregate_FINAL)