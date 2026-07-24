import os
import sys; sys.path.append("./")
import data, manipulate, graph, model
import requests
import pandas as pd
import geopandas as gpd
import country_converter as cc
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.formula.api as smf

def run():
    godad_original, afrobarometer_r6, boundaries_adm1_origin = data.run()
    afro_godad_boundary_aggregate_FINAL = manipulate.run(godad_original, afrobarometer_r6, boundaries_adm1_origin)
    graph.run(boundaries_adm1_origin, afro_godad_boundary_aggregate_FINAL)
    model.run(afro_godad_boundary_aggregate_FINAL)