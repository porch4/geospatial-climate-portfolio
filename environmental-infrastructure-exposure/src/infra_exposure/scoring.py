"""Exposure scoring utilities."""

from __future__ import annotations


def merge_flood_and_canopy_features(flood_features, canopy_features):
    """Merge flood and canopy features into a single dataframe."""
    
    return flood_features.merge(
        canopy_features,
        on='OBJECTID',
        how='left',
        suffixes=('_flood', '_canopy')
    ).set_geometry('geometry_flood').rename_geometry('geometry')


def score_exposure(feature_frame):
    """Score exposure from engineered features.
    """
    
    return (feature_frame.proportion_in_sfha * 0.5 + feature_frame.high_canopy_share_30pct * 0.5)
    
    