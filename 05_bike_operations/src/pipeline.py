"""Build the weekday planning panel, estimates and dashboard inputs."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.inspection import permutation_importance
from sklearn.metrics import r2_score
from statsmodels.stats.multitest import multipletests
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
DATA,OUT=ROOT/'data',ROOT/'reports'
OUT.mkdir(exist_ok=True)

def panel():
    hr=pd.read_csv(DATA/'hour.csv',parse_dates=['dteday']).rename(columns={'dteday':'date'})
    day=pd.read_csv(DATA/'day.csv',parse_dates=['dteday']).rename(columns={'dteday':'date'})
    cal=pd.read_csv(DATA/'opm.csv',parse_dates=['date'])
    assert not hr.duplicated(['date','hr']).any() and day.date.is_unique and cal.date.is_unique
    assert hr.cnt.eq(hr.casual+hr.registered).all() and hr.hr.between(0,23).all()
    assert day.date.nunique()==731 and cal.date.isin(day.date).all()
    assert hr.groupby('date').cnt.sum().eq(day.set_index('date').cnt).all()
    d=day[['date','cnt','workingday','holiday','casual','registered']].merge(
        cal,on='date',how='left',validate='one_to_one')
    d['federal']=d.holiday_name.notna().astype(int)
    d.holiday_name=d.holiday_name.fillna('None')
    d['weekday']=d.date.dt.dayofweek
    d['month']=d.date.dt.month
    d['year']=d.date.dt.year
    d['week']=d.date.dt.to_period('W-SUN').dt.start_time
    d['local_only']=((d.holiday==1)&(d.federal==0)).astype(int)
    d['work']=((d.weekday<5)&(d.federal==0)&(d.holiday==0)).astype(int)
    d['day_type']=np.where(d.work.eq(1),'Workday','Day off')
    wide=hr.pivot(index='date',columns='hr',values='cnt')[[6,8,13,17]]
    wide.columns=['six','morning','midday','evening']
    early=hr.loc[hr.hr.eq(6),['date','temp','hum','windspeed','weathersit']].set_index('date')
    d=d.join(wide, on='date',validate='one_to_one').join(early,on='date',validate='one_to_one')
    d['hours_recorded']=hr.groupby('date').size().reindex(d.date).values
    d['elapsed']=(d.date-d.date.min()).dt.days
    d['gap']=d.morning-d.midday
    assert len(d)==731 and d.work.eq(d.workingday).all()
    assert d.federal.sum()==19
    d.to_csv(DATA/'daily_panel.csv',index=False)
    return d

def compare(d):
    # First average the paired 08:00 and 13:00 differences within each
    # week and day type. Each week receives equal weight.
    valid=d.dropna(subset=['gap'])
    g=valid.groupby(['week','day_type']).gap.mean().unstack()
    g=g.dropna()
    g.to_csv(OUT/'weekly_differences.csv')
    rows=[]
    for name in ['Workday','Day off']:
        v=g[name].to_numpy()
        t,p=stats.ttest_1samp(v,0)
        # A second check uses a 4-week HAC covariance for serial correlation.
        robust=sm.OLS(v,np.ones((len(v),1))).fit(cov_type='HAC',cov_kwds={'maxlags':4},use_t=True)
        lo,hi=robust.conf_int()[0]
        rows.append([name,len(v),v.mean(),v.mean()/v.std(ddof=1),t,p,lo,hi,robust.pvalues[0]])
    result=pd.DataFrame(rows,columns=['day_type','weeks','difference','cohen_dz','t','p','low95','high95','hac_p'])
    result['holm_p']=multipletests(result.hac_p,method='holm')[1]
    result.to_csv(OUT/'tests.csv',index=False)
    return result

def predict(d):
    # The decision is made at 07:00, after the 06:00 hour is complete.
    # No later totals, rider counts or same-day outcomes enter the predictors.
    features=['six','temp','hum','windspeed','weathersit','work','weekday','month','elapsed','federal']
    v=d.dropna(subset=features+['midday']).copy()
    before=v.date.lt('2012-10-01')
    train,test=v[before],v[~before].copy()
    assert train.date.max()<test.date.min()
    tree=DecisionTreeRegressor(max_depth=5,min_samples_leaf=12,random_state=7)
    tree.fit(train[features],train.midday)
    test['tree']=tree.predict(test[features])
    test['baseline']=test.work.map(train.groupby('work').midday.mean())
    scores=[]
    for col in ['baseline','tree']:
        scores.append([col,len(train),len(test),mean_absolute_error(test.midday,test[col]),
                       np.sqrt(mean_squared_error(test.midday,test[col])),r2_score(test.midday,test[col])])
    scores=pd.DataFrame(scores,columns=['model','training_days','test_days','MAE','RMSE','R2'])
    scores.to_csv(OUT/'performance.csv',index=False)
    perm=permutation_importance(tree,test[features],test.midday,scoring='neg_mean_absolute_error',
                                n_repeats=30,random_state=7)
    imp=pd.DataFrame({'feature':features,'importance':perm.importances_mean,'sd':perm.importances_std,
                      'split_gain':tree.feature_importances_}).sort_values('importance',ascending=False)
    imp.to_csv(OUT/'importance.csv',index=False)
    test[['date','day_type','midday','tree','baseline']].to_csv(OUT/'predictions.csv',index=False)
    return scores,imp,test

def run():
    d=panel()
    tests=compare(d)
    scores,imp,test=predict(d)
    print('Days / federal dates / extra local dates',len(d),d.federal.sum(),d.local_only.sum())
    print('Recorded hours',d.hours_recorded.sum(),'matched 8 and 13',d.gap.count())
    print(d.groupby('day_type')[['morning','midday','evening']].mean().round(1))
    print(tests.to_string(index=False));print(scores.to_string(index=False));print(imp.round(2))
    return d,tests,scores,imp,test

if __name__=='__main__':
    run()

