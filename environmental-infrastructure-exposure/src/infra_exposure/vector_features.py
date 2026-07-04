from __future__ import annotations

import geopandas as gpd  # type: ignore[import-untyped]


def reproject_to_crs(gdf: gpd.GeoDataFrame, target_crs: str) -> gpd.GeoDataFrame:
    """Reproject a GeoDataFrame to a target CRS.

    Args:
        gdf (gpd.GeoDataFrame): Input GeoDataFrame.
        target_crs (str): Target coordinate reference system.

    Returns:
        gpd.GeoDataFrame: Reprojected GeoDataFrame.
    """
    return gdf.to_crs(target_crs)


def intersects_transmission_lines(
    transmission_lines:   gpd.GeoDataFrame, 
    flood_hazard_areas: gpd.GeoDataFrame,
    flood_field: str,
    flood_value: str) -> gpd.Series:
    """Find transmission lines that intersect with flood hazard areas.

    Args:
        transmission_lines (gpd.GeoDataFrame): Transmission lines GeoDataFrame.
        flood_hazard_areas (gpd.GeoDataFrame): Flood hazard areas GeoDataFrame.

    Returns:
        gpd.Series: Boolean series indicating intersection.
    """
    # Use a spatial join to find which electric lines intersect with SFHA areas
    hits = gpd.sjoin(
        transmission_lines[['OBJECTID', 'geometry']],
        flood_hazard_areas.loc[
            flood_hazard_areas[flood_field] == flood_value,
            ['geometry']
        ],
        how='left',
        predicate='intersects'
    )

    # Aggregte the hits to create a boolean flag for each electric line 
    # indicating whether it intersects with any SFHA area
    line_flags = (
        hits.groupby('OBJECTID')
        .size()
        .reindex(transmission_lines['OBJECTID'], fill_value=0)
        .gt(0)
        )
    
    return transmission_lines['OBJECTID'].map(line_flags)


def flood_zone_subtype_intersection(
    transmission_lines: gpd.GeoDataFrame, 
    flood_hazard_areas: gpd.GeoDataFrame) -> gpd.Series:
    """Build vector features for exposure analysis.

    TODO:
    - Define the feature set and inputs.
    - Leave the first working implementation for manual learning.
    """
    flood_hazard_areas_reprojected = reproject_to_crs(
        flood_hazard_areas, 
        transmission_lines.crs
        )
    
    return intersects_transmission_lines(
        transmission_lines=transmission_lines,
        flood_hazard_areas=flood_hazard_areas_reprojected,
        flood_field='ZONE_SUBTY',  flood_value='FLOODWAY')
    
    
def flood_zone_intersection(
    transmission_lines: gpd.GeoDataFrame, 
    flood_hazard_areas: gpd.GeoDataFrame) -> gpd.Series:
    """Build vector features for exposure analysis.

    TODO:
    - Define the feature set and inputs.
    - Leave the first working implementation for manual learning.
    """
    flood_hazard_areas_reprojected = reproject_to_crs(
        flood_hazard_areas, 
        transmission_lines.crs
        )
    
    return intersects_transmission_lines(
        transmission_lines=transmission_lines,
        flood_hazard_areas=flood_hazard_areas_reprojected,
        flood_field='SFHA_TF',  flood_value='T')
    
    
def length_in_sfha(geom, flood_areas_union) -> float:
    intersection = geom.intersection(flood_areas_union)
    return intersection.length


def flood_zone_length(
    transmission_lines: gpd.GeoDataFrame, 
    flood_hazard_areas: gpd.GeoDataFrame) -> gpd.Series:
    """Build vector features for exposure analysis."""  
    flood_hazard_areas_reprojected = reproject_to_crs(
        flood_hazard_areas, 
        transmission_lines.crs
        )
    
    flood_hazard_areas_reprojected = flood_hazard_areas_reprojected.loc[
        flood_hazard_areas_reprojected['SFHA_TF'] == 'T',
        :
    ]

    flood_areas_union = flood_hazard_areas_reprojected.geometry.union_all(
        method='unary'
        )
    
    return transmission_lines.geometry.apply(
        length_in_sfha, flood_areas_union=flood_areas_union
        )


def flood_zone_proportion(transmission_lines: gpd.GeoDataFrame) -> gpd.Series:
    """Build vector features for exposure analysis."""  
    
    return (
        transmission_lines['length_in_sfha'] / transmission_lines.length
        )