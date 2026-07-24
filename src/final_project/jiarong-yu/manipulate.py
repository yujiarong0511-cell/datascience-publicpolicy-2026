import pandas as pd
import geopandas as gpd
import numpy as np

def cleanse_godad(godad_original, boundaries_adm1_origin):
    # Keep only Chinese and WB projects with geo-resolution higher than ADM1
    godad_chnwb = godad_original.query("donor in ['China', 'World Bank']")
    godad_chnwb_adm1 = godad_chnwb.query("precision_code <= 4")
    print(f"Projects with AT LEAST ADM1 geographical precision: {len(godad_chnwb_adm1)}")
    excluded_project_count = len(godad_chnwb.query("precision_code > 4"))
    print(f"Projects with WORSE THAN ADM1 geographical precision: {excluded_project_count}")
    # [Data persistence]
    # godad_chnwb_adm1.to_csv("../../../data/final_project/jiarong-yu/clean/GODAD_projectlevel_CHNWB_PREC4.csv",index=False)

    # Convert project coordinates to geometry objects
    godad_chnwb_adm1_geo = gpd.GeoDataFrame(data=godad_chnwb_adm1, 
                                            geometry=gpd.points_from_xy(x=godad_chnwb_adm1.longitude, y=godad_chnwb_adm1.latitude),
                                            crs='EPSG:4326')
    # Match ADM1 affiliation of each remaining project
    godad_boundary_match = gpd.sjoin(boundaries_adm1_origin, godad_chnwb_adm1_geo, 
                                     how='left', predicate='contains')
    # Count respective number and aggregate total commitment value of China and WB projects in each ADM1 jurisdiction
    # Count project number (filtering condition: projects under-construction in 2014 when Afrobarometer survey started)
    godad_boundary_count = godad_boundary_match.query("startyear <= 2014 and closingyear >= 2014").groupby(['shapeID','donor'])['project_id'].count().unstack('donor')
    godad_boundary_count = godad_boundary_count.rename(columns={'China':'CHN_num', 'World Bank':'WB_num'})
    godad_boundary_count['WB_num_binary'] = godad_boundary_count['WB_num'] > 0  # Create a dummy
    # Aggregate commitment amount (filtering condition: projects under-construction in 2014 when Afrobarometer survey started)
    godad_boundary_amount = godad_boundary_match.query("startyear <= 2014 and closingyear >= 2014").groupby(['shapeID','donor'])['comm'].sum().unstack('donor')
    godad_boundary_amount = godad_boundary_amount.rename(columns={'China':'CHN_amount', 'World Bank':'WB_amount'})
    # Merge two collapsed data with georeferenced ADM1 
    godad_boundary_aggregate = pd.merge(boundaries_adm1_origin, godad_boundary_count, how='left', on='shapeID')
    godad_boundary_aggregate = pd.merge(godad_boundary_aggregate, godad_boundary_amount, how='left', on='shapeID')
    return godad_boundary_aggregate

def cleanse_afrobarometer(afrobarometer_r6, boundaries_adm1_origin):
    # Keep only respondents with "exact" geo-resolution
    afrobarometer_r6_exact = afrobarometer_r6.query("geographic_exactness == 1")
    # Convert coordinates into geometry objects
    afrobarometer_r6_exact_geo = gpd.GeoDataFrame(data=afrobarometer_r6_exact, 
                                                  geometry=gpd.points_from_xy(x=afrobarometer_r6_exact.longitude, y=afrobarometer_r6_exact.latitude),
                                                  crs='EPSG:4326')
    # Match ADM1 affiliation of each survey respondent
    afro_boundary_match = gpd.sjoin(boundaries_adm1_origin, afrobarometer_r6_exact_geo,
                                    how='left', predicate='contains')
    # Question 81E: In your opinion, does China’s economic development assistance to [ENTER COUNTRY] do a good job or a bad job of meeting the country’s needs, or haven’t you heard enough to say?
    # Question 81B: In general, do you think that China’s economic and political influence on [ENTER COUNTRY] is mostly positive, or mostly negative, or haven’t you heard enough to say?
    # Replace values other than between 1-5 with NaN before calculate average of the rest responses.
    afro_boundary_match['q81e'] = np.where((afro_boundary_match['q81e']<1) | (afro_boundary_match['q81e']>5), np.nan, afro_boundary_match['q81e'])
    afro_boundary_match['q81b'] = np.where((afro_boundary_match['q81b']<1) | (afro_boundary_match['q81b']>5), np.nan, afro_boundary_match['q81b'])
    afro_boundary_mean = afro_boundary_match.groupby(['shapeID'])[['q81b','q81e']].mean()
    return afro_boundary_mean

def merge_godad_afrobarometer(godad_boundary_aggregate, afro_boundary_mean):
    # Merge cleansed GODAD (counting Chinese and WB projects in each ADM1) with cleansed Afrobarometer responses (collapsed to ADM1 level by calculating average of responses other than outliers)
    afro_godad_boundary_aggregate_FINAL = pd.merge(godad_boundary_aggregate, afro_boundary_mean, 
                                                   how='left', on='shapeID')
    # [Data persistence]
    # afro_godad_boundary_aggregate_FINAL.to_file("../../../data/final_project/jiarong-yu/clean/afro_godad_boundary.shz", driver="ESRI Shapefile", encoding="utf-8")
    return afro_godad_boundary_aggregate_FINAL

def run(godad_original, afrobarometer_r6, boundaries_adm1_origin):
    godad_boundary_aggregate = cleanse_godad(godad_original, boundaries_adm1_origin)
    afro_boundary_mean = cleanse_afrobarometer(afrobarometer_r6, boundaries_adm1_origin)
    afro_godad_boundary_aggregate_FINAL = merge_godad_afrobarometer(godad_boundary_aggregate, afro_boundary_mean)
    return afro_godad_boundary_aggregate_FINAL