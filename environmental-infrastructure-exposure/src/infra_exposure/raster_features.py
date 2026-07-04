from __future__ import annotations

import geopandas as gpd  # type: ignore[import]
import numpy as np  # type: ignore[import]
import pandas as pd  # type: ignore[import]
import rasterio  # type: ignore[import]
import rasterio.mask  # type: ignore[import]
import rasterstats  # type: ignore[import]


def boundary_raster_crop(
    src_tree_canopy: rasterio.io.DatasetReader,
    boundary: gpd.GeoDataFrame,
) -> tuple[np.ndarray, dict]:
    """Crop raster to Montgomery County boundary."""
    # ensure boundary CRS matches raster CRS
    boundary = boundary.to_crs(src_tree_canopy.crs)

    # get bounding geometry for masking
    try:
        bb = boundary.union_all('unary').envelope
    except Exception:
        bb = boundary.geometry.union_all('unary').envelope

    return rasterio.mask.mask(
        src_tree_canopy,
        [bb],
        crop=True,
        all_touched=True,
        nodata=255,
    )
    

def create_buffer(
    transmission_lines: gpd.GeoDataFrame,
    src_tree_canopy: rasterio.io.DatasetReader,   
    ) -> gpd.GeoDataFrame:
    
    transmission_lines_buffer_100m = transmission_lines.buffer(100)

    return transmission_lines_buffer_100m.to_crs(src_tree_canopy.crs)


def high_canopy_share(x, threshold=50, nodata=255):
    x = np.asarray(x)
    valid = x[(x != nodata) & np.isfinite(x)]
    if valid.size == 0:
        return np.nan
    return np.count_nonzero(valid > threshold) / valid.size * 100


def valid_pixel_count(x, nodata=255):
    x = np.asarray(x)
    valid = x[(x != nodata) & np.isfinite(x)]
    return valid.size

def nodata_pixel_count(x, nodata=255):
    x = np.asarray(x)
    no_data = x[(x == nodata)]
    return no_data.size


def valid_pixel_flag(x, nodata=255):
    x = np.asarray(x)
    valid = x[(x != nodata) & np.isfinite(x)]
    return valid.size > 0


def compute_tree_canopy_stats(
    src_tree_canopy: rasterio.io.DatasetReader,
    transmission_lines: gpd.GeoDataFrame,
) -> pd.DataFrame:
    """Compute tree canopy statistics for Montgomery County electric infrastructure.

    Args:
        src_tree_canopy: Rasterio dataset reader for tree canopy raster.
        transmission_lines: GeoDataFrame of transmission lines.
    """
    
    montco_electric_buffer_100m = create_buffer(transmission_lines, src_tree_canopy)

    montco_transmission_line_tree_canopy_stats = rasterstats.zonal_stats(
        montco_electric_buffer_100m, 
        src_tree_canopy.read(1), 
        nodata = src_tree_canopy.nodata, 
        affine = src_tree_canopy.transform, 
        stats = ['mean', 'median', 'min', 'max'],
        add_stats = {
            'high_canopy_share_30pct': lambda x: high_canopy_share(
                x, threshold=30, nodata=src_tree_canopy.nodata
                ),
            'high_canopy_share_50pct': lambda x: high_canopy_share(
                x, threshold=50, nodata=src_tree_canopy.nodata
                ),
            'valid_pixel_count': lambda x: valid_pixel_count(
                x, nodata=src_tree_canopy.nodata
                ),
            'nodata_pixel_count': lambda x: nodata_pixel_count(
                x, nodata=src_tree_canopy.nodata
                ),
            'canopy_available': lambda x: valid_pixel_flag(
                x, nodata=src_tree_canopy.nodata
                )
        }
    )

    return pd.DataFrame(montco_transmission_line_tree_canopy_stats)