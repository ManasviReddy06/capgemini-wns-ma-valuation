import numpy as np
from src.valuation import grids,cases,value
from validation.reconciliation import equal

def test_all_grid_directions():
    a=dict(cases.loc['Base'])
    rows=list(grids(a))
    for key in ['discount','operations']:
        grid=np.array([row[-1] for row in rows if row[0]==key]).reshape(5,5)
        assert np.all(np.diff(grid,axis=1)>0)
        assert np.all(np.diff(grid,axis=0)*(-1 if key=='discount' else 1)>0)
        equal(grid[2,2],value(a)[0]['price'])
