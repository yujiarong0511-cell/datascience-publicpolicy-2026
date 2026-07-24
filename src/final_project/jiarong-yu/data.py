import requests
import os
import pandas as pd
import geopandas as gpd

def download_godad_projectlevel():
    file_name = "GODAD_projectlevel.csv"
    data_dir = "../../../data/hw/hw_4_jiarong_yu/"
    file_path = os.path.join(data_dir, file_name)
    godad_url = "https://zenodo.org/records/16310140/files/GODAD_projectlevel.csv?download=1&preview=1"
    try:
        response = requests.get(godad_url, 
                                headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0'})
        response.raise_for_status()
        with open(file=file_path, mode='wb') as file:
            file.write(response.content)
        print("Saved to local directory!")
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

def load_datasets():
    # Load GODAD and filter out projects other than financed by China and WB
    godad_original = pd.read_csv("../../../data/final_project/jiarong-yu/raw/godad/GODAD_projectlevel.csv")
    # Load Afrobarometer
    afrobarometer_r6 = pd.read_csv("../../../data/final_project/jiarong-yu/raw/afrobarometer/Afrobarometer_full_r6.csv")
    # Load ADM1-level boundary shapefile
    boundaries_adm1_origin = gpd.read_file("zip://../../../data/final_project/jiarong-yu/raw/shapefile/geoBoundariesCGAZ_ADM1.zip")
    return godad_original, afrobarometer_r6, boundaries_adm1_origin

def run():
    godad_original, afrobarometer_r6, boundaries_adm1_origin = load_datasets()
    return godad_original, afrobarometer_r6, boundaries_adm1_origin