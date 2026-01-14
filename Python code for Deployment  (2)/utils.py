# -*- coding: utf-8 -*-
"""
Created on Thu Apr 25 09:17:38 2024

@author: gayal
"""

# utils.py

import numpy as np
from scipy.stats.mstats import winsorize

import pandas as pd

def remove_columns(X):
    columns_to_remove = ['Time', 'Vf', 'If']
    columns_to_drop = [col for col in columns_to_remove if col in X.columns]
    if columns_to_drop:
        X = X.drop(columns=columns_to_drop)
    return X

def apply_winsorization(X):
    columns_to_winsorize = ['Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'Vabc']
    for col in columns_to_winsorize:
        X[col] = winsorize(X[col], limits=(0.025, 0.975))
    return X
