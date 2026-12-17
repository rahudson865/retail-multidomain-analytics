import pandas as pd
import pytest
from analysis.common import load

def test_numeric(tmp_path):
    pd.DataFrame({'x':[1,2]}).to_csv(tmp_path/'a.csv',index=False)
    assert load(tmp_path,'a',['x'],['x']).x.sum()==3
@pytest.mark.parametrize('values',[[None],['bad'],[float('inf')]])
def test_invalid(tmp_path,values):
    pd.DataFrame({'x':values}).to_csv(tmp_path/'a.csv',index=False)
    with pytest.raises(ValueError): load(tmp_path,'a',['x'],['x'])
def test_schema(tmp_path):
    pd.DataFrame({'y':[1]}).to_csv(tmp_path/'a.csv',index=False)
    with pytest.raises(ValueError): load(tmp_path,'a',['x'],['x'])
def test_dates(tmp_path):
    pd.DataFrame({'date':['2025-01-01']*2}).to_csv(tmp_path/'a.csv',index=False)
    with pytest.raises(ValueError): load(tmp_path,'a',['date'],[],'date')
