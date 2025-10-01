# test_silver.py
import pytest
import pandas as pd
from src.transform.silver import delete_duplicated, delete_negative, delete_empty

def test_delete_duplicated():
    df = pd.DataFrame({
        'currency': ['USD', 'EUR', 'USD'],
        'conversion_rate': [1.0, 0.85, 1.0]
    })
    result = delete_duplicated(df)
    assert len(result) == 2
    assert result['currency'].tolist() == ['USD', 'EUR']

def test_delete_negative():
    df = pd.DataFrame({
        'currency': ['USD', 'EUR'],
        'conversion_rate': [1.0, -0.5]
    })
    result = delete_negative(df)
    assert len(result) == 1
    assert result['currency'].iloc[0] == 'USD'

def test_delete_empty():
    df = pd.DataFrame({
        'currency': ['USD', '', None, 'EUR', ' '],
        'conversion_rate': [1.0, 0.85, 1.2, 0.9, 0.4]
    })
    result = delete_empty(df)
    assert len(result) == 2
    assert result['currency'].tolist() == ['USD', 'EUR']
