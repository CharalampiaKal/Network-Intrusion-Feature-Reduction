"""Small offline checks only. Run beside the trusted notebook with Python."""
import ast, json, tempfile
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
nb=json.loads(Path(__file__).with_name('Kalyva_Feature_Reduction_Reproduction.ipynb').read_text())
src={x['id'][4:]:''.join(x['source']) for x in nb['cells'] if x['cell_type']=='code'}
for k,t in src.items():
    compile(t,k,'exec')
    for old in ['session.joblib','functions.py','environment.json','executed_cells.json','Thesis_resume']:
        assert old not in t
print(len(src),'code cells compiled. No legacy session dependencies.')
ctx=dict(np=np,pd=pd,train_test_split=train_test_split,THESIS_CONFIG=dict(test_fraction=.15,validation_fraction=.15),SPLIT_SEED=42)
for k in ['54','56','57','58','189','193','compare']:
    for f in ast.parse(src[k]).body:
        if isinstance(f,ast.FunctionDef):
            exec(compile(ast.Module(body=[f],type_ignores=[]),k,'exec'),ctx)
ids=pd.Series(np.repeat(np.arange(200),2))
labels=ids%2
groups=ctx['split_group_table'](ctx['make_group_table'](ids,labels))
idx=ctx['groups_to_row_indices'](ids,groups)
ctx['verify_split'](ids,groups,idx,labels)
print("Row sizes",list(map(len,idx.values())))
assert max(abs(len(idx[k])-v) for k,v in zip(["Train","Validation","Test"],[280,60,60]))<=2
assert ctx['make_feature_budgets'](82,[i/10 for i in range(1,11)])==[9,17,25,33,41,50,58,66,74,82]
x=np.c_[labels,ids%3,ids%5]
for name,m in [('Logistic Regression',LogisticRegression()),('Random Forest',RandomForestClassifier(n_estimators=5,random_state=42))]:
    train=idx['Train']
    m.fit(x[train],labels.iloc[train])
    ranked=ctx['rank_original_features'](m,name,['signal','noise','noise'])
    assert ranked.Feature.tolist()==['signal','noise']
print('Grouped split, feature budgets and two ranking methods passed on synthetic inputs.')
keys=ast.literal_eval(ast.parse(src['315']).body[0].value)
with tempfile.TemporaryDirectory() as folder:
    data={key:{} for key in keys}
    data['feature_rankings']=dict.fromkeys(range(6))
    data.update(RUN_DIR=Path(folder),THESIS_CONFIG={'results_folder':'main'},reduction_rows=list(range(60)),random_feature_runs=list(range(30)),gc=__import__('gc'))
    for i in ['234','293','315']:exec(src[i],data)
    assert set(data['revision_audit_state'])==keys
    assert data['RESULTS_DIR'].is_dir()
test=next(f for f in ast.parse(src['compare']).body if isinstance(f,ast.FunctionDef))
table=pd.DataFrame(ast.literal_eval(test.body[1].value.args[0]),columns=ast.literal_eval(test.body[0].value))
cases=pd.DataFrame([['CICIDS2017','Logistic Regression','DoS Slowhttptest',261,189,167]],columns=['Dataset','Model','Category','Support','Full detected','Reduced detected'])
diff,match=ctx['compare_run'](table,cases)
assert diff.empty and match
table.loc[0,'Reduced FN']+=1
cases.loc[0,'Reduced detected']-=1
diff,match=ctx['compare_run'](table,cases)
assert not diff.empty and not match
print('Audit handoff and comparison checks passed on fixtures. No benchmark was run.')
