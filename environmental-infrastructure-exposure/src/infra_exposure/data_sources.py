"""Data source registry and helpers."""


def list_data_sources() -> dict:
    """Return the known project data source names.
    - Add a registry of source names, file paths, and acquisition notes.
    """
    data_sources = {
            'montco_electric' : {
                'file_path': 'data/raw/Montgomery_County_Electric_Transmission_Lines/Montgomery_County_Electric_Transmission_Lines.shp',
                'url': 'https://data-montcopa.opendata.arcgis.com/datasets/montcopa::montgomery-county-electric-transmission-lines',
                'download_data' : '06-02-2026'
            },
            
            'montco_boundary' : {
                'file_path': 'data/raw/Montgomery_County_Boundary/Montgomery_CountyBoundary.shp',
                'url': 'https://data-montcopa.opendata.arcgis.com/datasets/montcopa::montgomery-county-boundary',
                'download_data' : '06-04-2026'
            },
            
            'montco_flood_hazard_areas' : {
                'file_path': 'data/raw/42091C_20251106/S_FLD_HAZ_AR.shp',
                'url': 'https://msc.fema.gov/portal/advanceSearch#searchresultsanchor',
                'download_data' : '06-06-2026'
            },
            
            'montco_flood_hazard_lines' : {
                'file_path': 'data/raw/42091C_20251106/S_FLD_HAZ_LN.shp',
                'url': 'https://msc.fema.gov/portal/advanceSearch#searchresultsanchor',
                'download_data' : '06-06-2026'
            },
            
            
            'tree_cover_tif' : {
                'file_path': 'data/raw/nlcd_tcc_CONUS_2023_v2023-5_wgs84/nlcd_tcc_conus_wgs84_v2023-5_20230101_20231231.tif',
                'url': 'https://data.fs.usda.gov/geodata/rastergateway/treecanopycover/docs/v2023-5/nlcd_tcc_CONUS_2023_v2023-5_wgs84.zip',
                'download_data' : '06-16-2026'
            }
            
        }
    
    return data_sources


def list_processed_data() -> dict:
    """Return the known project processed data names.
    - Add a registry of source names, file paths, and acquisition notes.
    """
    processed_data = {
            'montco_flood_features' : {
                'file_path': 'data/processed/montco_electric_with_flood_features.gpkg',
                'description': 'Montgomery County flood hazard features.',
                'created_data' : '06-06-2026'
            },
            
            'montco_tree_canopy_stats' : {
                'file_path': 'data/processed/transmission_lines_with_canopy_features.gpkg',
                'description': 'Montgomery County electric transmission lines tree canopy statistics.',
                'created_data' : '06-16-2026'
            }
        }
    
    return processed_data


def summarize_data_quality(gdf):
    """
    Summarized the data quality of the data in this notebook.
    Looks at the shape, column names, crs, geometry types,
    missing values, and duplicates of each dataset.
    """
    summary = {
        'shape': gdf.shape,
        'columns': gdf.columns.tolist(),
        'crs': gdf.crs,
        'geometry_types': gdf.geom_type.value_counts().to_dict(),
        'missing_values': gdf.isnull().sum().to_dict(),
        'duplicates': gdf.duplicated().sum(),
        'total_bounds': gdf.total_bounds
    }

    return summary
    
