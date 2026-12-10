"""Standalone entry point. Also import render_lab() from an existing Streamlit page."""
from dataclasses import asdict, replace
from pathlib import Path
import os, time, threading, json
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
import torch
if __package__:
    from .engine import Config, Simulation, load_eurosat, subset_data, CLASSES, contact_probabilities
else:
    from engine import Config, Simulation, load_eurosat, subset_data, CLASSES, contact_probabilities

HERE=Path(__file__).resolve().parent
NAMES=['A','B','C']
COLORS={'A':'#2563eb','B':'#ea580c','C':'#16a34a'}
# Full-participation training image presentations per launch.
WORKLOAD_CAP=600_000
WORKLOAD_WARNING=300_000

@st.cache_resource
def runtime():
    # One job per server process, not one per browser. Prevent CPU oversubscription
    # and concurrent use of torch.random.fork_rng by independent sessions.
    torch.set_num_threads(max(1,min(2,int(os.getenv('SATFL_THREADS','2')),os.cpu_count() or 1)))
    return threading.Lock()

@st.cache_resource(show_spinner=False,max_entries=2)
def shared_data(path, stamp, size, test_size, seed):
    # Cached tensors are treated as read-only by all simulations.
    return load_eurosat(path,size,test_size,seed,32)

def settings(name, shared):
    with st.expander(f'Experiment {name}',expanded=True):
        preset=st.selectbox('Preset',['Ideal','Non-IID','Limited contact','Custom'],index=NAMES.index(name),key=f'v3_preset_{name}')
        key=lambda s:f'v3_{name}_{preset}_{s}'
        clients=st.slider('Satellites',2,8,4,key=key('clients'))
        n=st.slider('Training images',500,3000,1500,100,key=key('size'))
        epochs=st.slider('Local epochs',1,4,1,key=key('epochs'))
        steps=st.slider('Communication steps',5,50,20,5,key=key('steps'))
        dist=st.radio('Distribution',['IID','Non-IID'],index=int(preset=='Non-IID'),horizontal=True,key=key('dist'))
        alpha=st.select_slider('Dirichlet alpha',[.05,.1,.2,.5,1.,2.,5.,10.],value=.2,disabled=dist=='IID',key=key('alpha'))
        part=st.slider('Participation cap',25,100,100,25,key=key('part'))/100
        contact=st.slider('Contact probability (%)',0,100,50 if preset=='Limited contact' else 100,5,key=key('contact'))/100
        imbalance=st.selectbox('Contact imbalance',['Equal','Moderate','Strong'],index=2 if preset=='Limited contact' else 0,key=key('imb'))
        mode=st.radio('Aggregation',['Synchronous','Asynchronous'],index=int(preset=='Limited contact'),key=key('mode'))
        delay=st.slider('Maximum delivery delay (steps)',0,6,2 if preset=='Limited contact' else 0,disabled=mode=='Synchronous',key=key('delay'))
        policy=st.selectbox('Staleness policy',['Inverse staleness','Constant mixing','Reject old'],disabled=mode=='Synchronous',key=key('policy'))
        mix=st.slider('Server mixing coefficient',.1,1.,.5,.1,disabled=mode=='Synchronous',key=key('mix'))
        limit=st.slider('Maximum accepted staleness',0,8,2,disabled=mode=='Synchronous' or policy!='Reject old',key=key('limit'))
        return replace(shared,clients=clients,train_size=n,epochs=epochs,steps=steps,distribution=dist,alpha=alpha,participation=part,contact=contact,imbalance=imbalance,mode=mode,delay=delay if mode=='Asynchronous' else 0,stale_policy=policy,mix=mix,stale_limit=limit)

def summarize(s,seconds):
    pred=s.predict_logits().argmax(1).numpy(); cm=np.zeros((10,10),dtype=int); np.add.at(cm,(s.vy.numpy(),pred),1)
    return dict(cfg=asdict(s.cfg),history=s.history.copy(),events=s.events.copy(),hist=s.histogram(),cm=cm,uploads=s.uploads.copy(),accepts=s.accepts.copy(),probs=s.probs.copy(),seconds=seconds)

def chart(results,y,axis='step'):
    parts=[]
    for name,r in results.items():
        df=pd.DataFrame(r['history']).dropna(subset=[y]); df['experiment']=name; parts.append(df)
    df=pd.concat(parts,ignore_index=True)
    fig=px.line(df,x=axis,y=y,color='experiment',markers=True,color_discrete_map=COLORS,labels={'experiment':'Experiment','step':'Communication step','accuracy':'Held-out accuracy (%)','loss':'Cross-entropy loss','accepted':'Accepted uploads','communication_kib':'Model payload (KiB)','training_examples':'Local images processed','mean_staleness':'Mean staleness (versions)'})
    if y=='accuracy': fig.update_yaxes(range=[0,100])
    fig.update_layout(height=310,margin=dict(l=10,r=10,t=15,b=10),legend=dict(orientation='h'))
    return fig

def site_result(name, result):
    """Adapt evaluated points to the host learning and tutor schema."""
    c=result['cfg']; h=[v for v in result['history'] if v['accuracy'] is not None]
    steps=[int(v['step']) for v in h]
    return {'result_source':'live_eurosat', 'experiment':name,
        'config':{**c,'num_clients':c['clients'],'partition':c['distribution'],
                  'local_epochs':c['epochs'],'rounds':c['steps'],'participation_rate':c['participation']},
        'metrics':{'global_accuracy':[float(v['accuracy'])/100 for v in h],
                   'global_loss':[float(v['loss']) for v in h], 'steps':steps},
        'class_names':list(CLASSES),
        'client_class_counts':[dict(zip(CLASSES,map(int,row))) for row in result['hist']],
        'runtime_seconds':result['seconds']}

def render_lab(embedded=False):
    st.title('Live Satellite FL Laboratory')
    st.caption('Real PyTorch training from scratch • 10 EuroSAT classes • 32 × 32 RGB • up to three independent experiments')
    with st.expander('Shared settings',expanded=True):
        default=os.getenv('EUROSAT_ROOT',str(HERE/'data'/'eurosat_mini.npz'))
        if Path(default).is_file():
            root=default; st.caption('Portable EuroSAT dataset loaded from the server bundle.')
        elif embedded:
            root=default
            if not Path(root).is_dir():
                st.warning('Live training needs the portable EuroSAT data pack. See README_LIVE_LAB.md for setup. The saved studies remain available.')
                return
        else:
            root=st.text_input('EuroSAT pack (.npz) or local dataset folder',default,key='v3_path')
        c1,c2,c3=st.columns(3)
        arch=c1.selectbox('Shared CNN',['Compact','Balanced'],key='v3_arch',help='Compact: 26,538 parameters. Balanced: V2 architecture, 90,058 parameters.')
        seed=int(c2.number_input('Shared seed',0,100000,42,key='v3_seed'))
        test_size=c3.select_slider('Held-out images',[100,200,300,400,500],value=500,key='v3_test')
        c1,c2,c3=st.columns(3)
        batch=c1.select_slider('Batch size',[16,32,64],value=32,key='v3_batch')
        eval_every=c2.select_slider('Evaluate every N steps',[1,2,3,5],value=2,key='v3_eval')
        augment=c3.checkbox('Light augmentation',True,key='v3_aug')
        st.caption('AdamW (0.001), identical initial weights, shared holdout and nested training subsets across experiments. Settings are fixed for each run.')
    shared=Config(seed=seed,test_size=test_size,architecture=arch,batch=batch,eval_every=eval_every,augment=augment)
    count=st.radio('Number of experiments',[1,2,3],index=1,horizontal=True,key='v3_count')
    names=NAMES[:count]; configs={}
    cols=st.columns(count)
    for name,col in zip(names,cols):
        with col: configs[name]=settings(name,shared)
    path=Path(root).expanduser().resolve(); stamp=path.stat().st_mtime_ns if path.exists() else 0
    signature=(str(path),stamp,seed,test_size,arch,batch,eval_every,augment)
    if st.session_state.get('v3_signature')!=signature:
        st.session_state['v3_results']={}; st.session_state['v3_signature']=signature
    results=st.session_state.setdefault('v3_results',{})
    method=st.radio('Run method',['Run together (interleaved)','Run one experiment'],horizontal=True,key='v3_method')
    selected=names if method.startswith('Run together') else [st.selectbox('Experiment to run',names,key='v3_selected')]
    workload=sum(configs[n].train_size*configs[n].epochs*configs[n].steps for n in selected)
    st.caption(f'Full-participation upper bound for selected experiments: {workload:,} / {WORKLOAD_CAP:,} training image presentations. Actual work depends on contacts and participation. Cloud runtimes vary.')
    if workload>WORKLOAD_CAP:
        st.warning(f'Selected runs exceed the {WORKLOAD_CAP:,} image-presentation safety cap. Reduce steps, images, epochs or run experiments separately.')
    elif workload>WORKLOAD_WARNING:
        st.warning(f'Large workload (over {WORKLOAD_WARNING:,} image presentations). Training may take longer than a minute, particularly on Streamlit Cloud.')
    if embedded:
        hypothesis=st.selectbox('Prediction: non-IID data will…', ['May change convergence/performance','Always improve accuracy','Always reduce accuracy','Have no effect'],key='v3_hypothesis')
    b1,b2=st.columns(2)
    run=b1.button('Run selected experiment(s)',type='primary',key='v3_run')
    if b2.button('Clear all results',key='v3_clear'): results.clear()
    if run and workload>WORKLOAD_CAP:
        run=False
    if run:
        lock=runtime()
        if not lock.acquire(blocking=False): st.warning('The server is training another visitor’s experiment. Try again after it finishes.')
        else:
            try:
                start=time.perf_counter()
                with st.spinner('Loading shared EuroSAT data…'):
                    # Same 3,000-image pool across separate and interleaved runs.
                    data=shared_data(str(path),stamp,3000,test_size,seed)
                    sims={n:Simulation(configs[n],subset_data(data,configs[n].train_size)) for n in selected}
                live=st.empty(); status=st.empty(); progress=st.progress(0)
                total=sum(s.cfg.steps for s in sims.values()); done=0; elapsed={n:0. for n in sims}
                last_refresh=0.
                for t in range(1,max(s.cfg.steps for s in sims.values())+1):
                    for n,s in sims.items():
                        if s.t>=s.cfg.steps: continue
                        t0=time.perf_counter(); s.step(); elapsed[n]+=time.perf_counter()-t0; done+=1
                    now=time.perf_counter()
                    if now-last_refresh>=1.0 or done==total:
                        live_data={**{n:r for n,r in results.items() if n in names},**{n:{'history':s.history} for n,s in sims.items()}}
                        live.plotly_chart(chart(live_data,'accuracy'),use_container_width=True,key=f'v3_live_{t}')
                        status.write(' · '.join(f'{n}: step {s.t}/{s.cfg.steps}' for n,s in sims.items())+f' · {now-start:.1f} s')
                        progress.progress(done/total); last_refresh=now
                for n,s in sims.items(): results[n]=summarize(s,elapsed[n])
                if embedded: st.session_state['last_hypothesis']=hypothesis
                live.empty(); status.empty(); progress.empty()
                st.success(f'Completed {len(sims)} experiment(s) in {time.perf_counter()-start:.1f} seconds (including setup and display).')
            except (FileNotFoundError,ValueError,OSError,RuntimeError) as e:
                st.error(str(e)); st.info('Use prepare_pack.py to create a portable pack containing at least 350 images per class, or select the original EuroSAT folder.')
            finally: lock.release()
    visible={n:r for n,r in results.items() if n in names}
    if not visible:
        if embedded:
            st.session_state['last_result']=None
            st.session_state.pop('last_hypothesis',None)
        st.info('Configure experiments and click Run. No prerecorded curves are used.'); return
    st.subheader('Comparison results')
    for n,r in visible.items():
        if r['cfg']!=asdict(configs[n]): st.warning(f'Experiment {n}: displayed results use the previous settings. Run again to update.')
    rows=[]
    for n,r in visible.items():
        e=r['history'][-1]; rows.append({'Experiment':n,'Accuracy (%)':round(e['accuracy'],1),'Peak measured (%)':round(max(h['accuracy'] for h in r['history'] if h['accuracy'] is not None),1),'Uploads accepted':e['accepted'],'Payload (MiB)':round(e['communication_kib']/1024,2),'Images processed':e['training_examples'],'Training + eval (s)':round(r['seconds'],1)})
    st.dataframe(pd.DataFrame(rows),hide_index=True,use_container_width=True)
    axis=st.selectbox('Compare by',['step','accepted','communication_kib','training_examples'],format_func=lambda v:{'step':'Communication step','accepted':'Accepted uploads','communication_kib':'Model payload (KiB)','training_examples':'Local images processed'}[v],key='v3_axis')
    l,r=st.columns(2); l.plotly_chart(chart(visible,'accuracy',axis),use_container_width=True,key='v3_acc'); r.plotly_chart(chart(visible,'loss',axis),use_container_width=True,key='v3_loss')
    l,r=st.columns(2); l.plotly_chart(chart(visible,'accepted'),use_container_width=True,key='v3_up'); r.plotly_chart(chart(visible,'communication_kib'),use_container_width=True,key='v3_bytes')
    st.caption('Accuracy and loss are measured at step zero, evaluation intervals and the final step. Lines connect measured points only. Communication counts full model downloads and received uploads, not protocol overhead. Steps are abstract opportunities, not orbital time.')
    detail=st.selectbox('Inspect experiment',list(visible),key='v3_detail'); d=visible[detail]
    if embedded:
        st.session_state['last_result']=site_result(detail,d)
        st.caption('The inspected experiment is used by the Overview and Knowledge Check pages.')
    hist=pd.DataFrame(d['hist'],columns=CLASSES,index=[f'Sat {i+1}' for i in range(len(d['hist']))]).rename_axis('Satellite').reset_index().melt(id_vars='Satellite',var_name='Class',value_name='Images')
    st.plotly_chart(px.bar(hist,x='Satellite',y='Images',color='Class',title='Private data distribution'),use_container_width=True,key='v3_hist')
    st.plotly_chart(px.imshow(d['cm'],x=list(CLASSES),y=list(CLASSES),text_auto=True,labels={'x':'Predicted','y':'Actual','color':'Images'},title='Final confusion matrix'),use_container_width=True,key='v3_cm')
    st.dataframe(pd.DataFrame({'Class':CLASSES,'Accuracy (%)':100*d['cm'].diagonal()/d['cm'].sum(1)}),hide_index=True)
    sat=pd.DataFrame({'Satellite':range(1,len(d['uploads'])+1),'Received':d['uploads'],'Accepted':d['accepts'],'Contact probability':d['probs']}); st.dataframe(sat,hide_index=True)
    metrics=pd.concat([pd.DataFrame(v['history']).assign(experiment=n) for n,v in visible.items()],ignore_index=True)
    events=pd.concat([pd.DataFrame(v['events']).assign(experiment=n) for n,v in visible.items()],ignore_index=True)
    st.download_button('Download metrics CSV',metrics.to_csv(index=False),'satfl_metrics.csv','text/csv',key='v3_csv')
    st.download_button('Download delivery events CSV',events.to_csv(index=False),'satfl_events.csv','text/csv',key='v3_events')
    st.download_button('Download configurations',json.dumps({n:v['cfg'] for n,v in visible.items()},indent=2),'satfl_configs.json','application/json',key='v3_json')

if __name__=='__main__':
    st.set_page_config(page_title='Live Satellite FL Laboratory',layout='wide',page_icon='🛰️')
    render_lab()
