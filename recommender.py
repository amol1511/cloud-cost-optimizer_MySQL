import pandas as pd

def summarize_costs(df):
    total_cost = df['cost_usd'].sum()
    by_service = df.groupby('service', as_index=False)['cost_usd'].sum().rename(columns={'cost_usd':'cost_usd_total'})
    return {'total_cost': total_cost, 'by_service': by_service}

def detect_compute_recommendations(df):
    recs = df[df['cpu_avg'] < 20].copy()
    recs['recommendation'] = "Rightsize or stop instance"
    return recs[['provider', 'service', 'resource_id', 'region', 'cost_usd', 'cpu_avg', 'recommendation']]

def detect_storage_recommendations(df):
    recs = df[df['hours_running'] > 700].copy()
    recs['recommendation'] = "Consider cheaper storage class or cleanup"
    return recs[['provider', 'service', 'resource_id', 'region', 'cost_usd', 'hours_running', 'recommendation']]
