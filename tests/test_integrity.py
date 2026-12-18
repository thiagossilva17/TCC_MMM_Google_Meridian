from pathlib import Path
import ast,gzip,hashlib,json,re,csv
ROOT=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def notebook():return json.loads((ROOT/'notebooks/01_EDA_COMPLETA.ipynb').read_text())
def original():return json.loads(gzip.decompress((ROOT/'docs/proveniencia/notebook_original.json.gz').read_bytes()))

def test_original_cells_and_scientific_functions():
    old=original();new=notebook();changes=json.loads((ROOT/'docs/proveniencia/alteracoes_portabilidade.json').read_text());indices={r['index'] for r in changes}
    assert len(old['cells'])==122 and len(new['cells'])==136
    for i,a in enumerate(old['cells']):
        b=new['cells'][i]
        assert {k:v for k,v in a.items() if k!='source'}=={k:v for k,v in b.items() if k!='source'}
        if i not in indices:assert a==b
        if a['cell_type']=='code' and i not in [4,9]:assert a==b
    def functions(n):
        tree=ast.parse('\n'.join(''.join(c['source']) for c in n['cells'][:122] if c['cell_type']=='code'))
        return {x.name:ast.dump(x,include_attributes=False) for x in tree.body if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) and x.name!='code_state'}
    assert functions(old)==functions(new)
    import nbformat
    nbformat.validate(nbformat.read(ROOT/'notebooks/01_EDA_COMPLETA.ipynb',as_version=4))

def academic_update():
    return json.loads((ROOT/'docs/pre_mcmc/preservacao_academica_2_6_1.json').read_text())

def historical_digest(path):
    data=path.read_bytes()
    # Admit only uniform CRLF checkout of LF text. Binary files retain byte hashes.
    if b'\x00' not in data and b'\n' not in data.replace(b'\r\n',b''):
        data=data.replace(b'\r\n',b'\n')
    if path==ROOT/'tcc/01_introducao.md':
        # 007f487 removed this dash before the reference branch. Check the original too.
        phrase='painel GEO pode ser útil e em quais'.encode()
        assert data.count(phrase)==1
        data=data.replace(phrase,'painel GEO pode ser útil — e em quais'.encode())
    return hashlib.sha256(data).hexdigest()

def test_migrated_hashes():
    for row in json.loads((ROOT/'docs/proveniencia/manifesto_migracao.json').read_text()):
        if row['destination'] in {'tcc/03_material_e_metodos.md','tcc/04_resultados_eda.md'}:
            # Authorized scientific edits now checked section-by-section below.
            continue
        assert historical_digest(ROOT/row['destination'])==row['sha256_final'],row['destination']
    historical=json.loads((ROOT/'outputs/logs/run_manifest.json').read_text())
    for stage in historical['stages'].values():
        for path,h in stage.get('files',{}).items():
            if (ROOT/path).exists():assert historical_digest(ROOT/path)==h,path

def test_academic_preservation():
    inv=json.loads((ROOT/'docs/proveniencia/inventario_inicial.json').read_text())
    hashes={r['name']:r['sha256'] for r in inv['attachments']}
    mapping={'01_Introducao_Revisada_ABNT(4).md':'tcc/01_introducao.md','02_Referencial_Teorico_Revisado_ABNT(4).md':'tcc/02_referencial_teorico.md','03_Referencias_Bibliograficas_Revisadas_ABNT(4).md':'tcc/referencias.md'}
    for name,path in mapping.items():assert historical_digest(ROOT/path)==hashes[name]
    update=academic_update()['capitulos']
    for path,entry in update.items():
        data=(ROOT/path).read_text()
        assert hashlib.sha256(data.encode()).hexdigest()==entry['etapa_2_6_1']
        chunks=re.split(r'(?=^## \d+\.\d+ )',data,flags=re.M)
        assert len(chunks)==len(entry['secoes'])
        for chunk in chunks:
            key=chunk.split()[1] if chunk.startswith('## ') else 'header'
            assert hashlib.sha256(chunk.encode()).hexdigest()==entry['secoes'][key]
    manifest=json.loads((ROOT/'docs/planejamento/preservation_manifest.json').read_text())
    for path,record in manifest['academic'].items():
        chunks=re.split(r'(?=^## \d+\.\d+ )',(ROOT/path).read_text(),flags=re.M)
        parts={re.match(r'## (\d+\.\d+)',v)[1] if v.startswith('## ') else 'header':hashlib.sha256(v.encode()).hexdigest() for v in chunks}
        if path in update:
            base=update[path]['secoes_base']
            assert parts.keys()==base.keys()
            for key in ('header','3.3'):
                assert parts[key]==base[key]
            # Apply the initial restrictions to the pre-2.6 sections, not their successors.
            parts=base
        assert parts.keys()==record['initial_sections'].keys()
        for key,value in record['initial_sections'].items():
            if key not in record['allowed_sections']:assert parts[key]==value,(path,key)
        # First-task text must survive the second-task revision exactly.
        for key in (['3.3'] if '/03_' in path else parts.keys()):
            assert parts[key]==record['after_task1_sections'][key],(path,key)


def test_data_contract_and_transformations():
    import numpy as np
    import pandas as pd
    assert digest(ROOT/'data/raw/geo_all_channels.csv')=='d9ee016f7cd21f5c90b50da10a794af91a372b69f881d3caa266edd41fdafbf6'
    raw=pd.read_csv(ROOT/'data/raw/geo_all_channels.csv');p=pd.read_csv(ROOT/'data/processed/geo_time_panel.csv',parse_dates=['time'])
    assert raw.shape==(6240,20) and p.shape==(6240,19)
    assert np.array_equal(raw['Unnamed: 0'],np.arange(6240))
    raw=raw.drop(columns='Unnamed: 0');raw.time=pd.to_datetime(raw.time)
    pd.testing.assert_frame_equal(p,raw.sort_values(['geo','time']).reset_index(drop=True),rtol=1e-12,atol=1e-9)
    assert p.geo.nunique()==40 and p.time.nunique()==156
    assert not p.duplicated(['geo','time']).any() and not p.isna().any().any()
    assert (p.groupby('geo').time.diff().dropna()==pd.Timedelta(days=7)).all()

def test_editorial_figures_and_tables():
    elements=list(csv.DictReader((ROOT/'tcc/controle_de_elementos.csv').open()))
    update=academic_update()
    assert digest(ROOT/'tcc/controle_de_elementos.csv')==update['catalogo_final']
    assert len(elements)==14 and len({r['element_id'] for r in elements})==14
    for kind in ('figura','tabela'):
        assert sorted(int(r['numero_atual']) for r in elements if r['tipo']==kind)==list(range(1,8))
    for row in elements:
        assert (ROOT/row['caminho_editorial']).exists()
        if row['caminho_editorial'] in {'tcc/03_material_e_metodos.md','tcc/04_resultados_eda.md'}:
            record=json.loads((ROOT/'docs/planejamento/preservation_manifest.json').read_text())['academic'][row['caminho_editorial']]
            expected=update['capitulos'].get(row['caminho_editorial'],{}).get('etapa_2_6_1',record['initial_sha256'])
            assert row['hash_destino']==expected
            tables=re.findall(r'^\|.*(?:\n\|.*)*',(ROOT/row['caminho_editorial']).read_text(),flags=re.M)
            assert [hashlib.sha256(t.encode()).hexdigest() for t in tables]==record['initial_table_hashes']
        else:
            assert digest(ROOT/row['caminho_editorial'])==row['hash_destino']
        if row['tipo']=='figura':assert historical_digest(ROOT/row['origem_tecnica'])==row['hash_origem']
    check_pre_mcmc_tables(elements)
    def rows(name):
        with (ROOT/'outputs/tables'/(name+'.csv')).open() as f:
            return list(csv.DictReader(f))

    def indexed(name,key):
        return {r[key]:r for r in rows(name)}

    raw=indexed('within_between_variance','variable')
    pc=indexed('geo_time_r2_per_capita','variable')
    summary=indexed('channel_summary','channel')
    activity=indexed('activity_intensity_summary','channel')
    checked=[0,0]
    for line in (ROOT/'tcc/04_resultados_eda.md').read_text().splitlines():
        if not re.match(r'\| `(conversions|Channel[0-4])` \|',line):continue
        parts=[s.strip() for s in line.split('|')[1:-1]]
        ch=parts[0].strip('`')
        if len(parts)==6:
            var=ch if ch=='conversions' else ch+'_impression'
            expected=[100*float(r[var][k]) for r,k in [
                (raw,'between_share'),(raw,'within_share'),(raw,'residual_geo_time_share'),
                (pc,'between_share'),(pc,'residual_geo_time_share')]]
            checked[0]+=1
        elif len(parts)==5:
            expected=[100*float(summary[ch]['spend_share']),100*float(summary[ch]['zero_share']),
                      float(activity[ch]['max_zero_streak']),100*float(activity[ch]['within_variance_activity_share'])]
            checked[1]+=1
        else:continue
        assert all(abs(float(v.replace(',','.'))-e)<=.00501 for v,e in zip(parts[1:],expected,strict=True))
    assert checked==[6,5]
    pair=next(r for r in rows('substantive_pair_comparison') if r['left']=='Channel2_impression'
              and r['right']=='Channel3_impression' and r['method']=='pearson')
    for key,val in zip(('national','overall','within','two_way'),(.700,.524,.504,.451)):
        assert abs(float(pair[key])-val)<=.00051
    kpi={r['level']:float(r['correlation']) for r in rows('predictor_kpi_comparison')
         if r['right']=='Channel3_impression' and r['method']=='pearson'}
    for level,val,tol in [('national',-.12,.005),('overall',.47,.005),('within',-.05,.005),('two_way',-.046,.0005)]:
        assert abs(kpi[level]-val)<=tol

def check_pre_mcmc_tables(elements):
    base='docs/pre_mcmc/'
    spec=base+'ETAPA_02_4_6_ESPECIFICACAO_CIENTIFICA.md'
    chapter='tcc/05_resultados_pre_mcmc.md'
    text=(ROOT/chapter).read_text()
    for number,source in [('6','243_resumo.md'),('7','contribuicoes.csv')]:
        row=next(r for r in elements if r['tipo']=='tabela' and r['numero_atual']==number)
        paths=[base+'evidencias/'+source,spec]
        assert row['capitulo']=='5' and row['caminho_editorial']==chapter
        assert row['origem_tecnica'].split(';')==paths
        assert json.loads(row['hash_origem'])=={p:digest(ROOT/p) for p in paths}
        assert '**Tabela '+number+' –' in text
    summary=(ROOT/base/'evidencias/243_resumo.md').read_text()
    lines=[line for line in text.splitlines() if line.startswith('| H')]
    assert len(lines)==3
    for line,(name,scale) in zip(lines,[('H1','0,10'),('H2','0,25'),('H3','0,40')]):
        scenario,a,ratio,rate,mass=[v.strip() for v in line.split('|')[1:-1]]
        assert (scenario,a)==(name,scale)
        assert name+' '+ratio.replace(',','.') in summary
        block=summary.split('**'+name+'.**')[1].splitlines()[0]
        assert (rate+'% de células negativas e massa de '+mass+'%').replace(',','.') in block
    with (ROOT/base/'evidencias/contribuicoes.csv').open() as f:
        rows=list(csv.DictReader(f))
    lines=[line for line in text.splitlines() if line.startswith('| `')]
    assert len(rows)==len(lines)==6
    for line,r in zip(lines,rows):
        fields=[v.strip().replace('−','-').replace(',','.') for v in line.split('|')[1:-1]]
        assert fields==['`'+r['canal']+'`',format(float(r['media_G_integrada'])*100,'.4f'),
                        format(float(r['cv_G_integrado']),'.5f'),format(float(r['delta_mediana'])*100,'+.2f'),
                        format(float(r['delta_largura'])*100,'+.2f')]

def test_export_guard():
    import runpy, tempfile
    main=runpy.run_path(str(ROOT/'scripts/export_editorial.py'))['main']
    with tempfile.TemporaryDirectory() as tmp:
        main.__globals__['ROOT']=Path(tmp)
        catalog=Path(tmp)/'tcc/controle_de_elementos.csv'
        catalog.parent.mkdir()
        catalog.write_bytes((ROOT/'tcc/controle_de_elementos.csv').read_bytes())
        try:
            main()
        except FileExistsError as exc:
            assert 'pré-MCMC' in str(exc)
        else:
            raise AssertionError('Exportador histórico sem proteção')
        assert digest(catalog)==academic_update()['catalogo_final']

def test_navigation_and_independence():
    for f in list((ROOT/'tcc').glob('*.md'))+list((ROOT/'docs').glob('*.md'))+[ROOT/'README.md']:
        for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
            if target.startswith(('http','#','mailto:')):continue
            assert (f.parent/target.split('#')[0]).exists(),(f,target)
    paths=sorted((ROOT/'notebooks').glob('*.ipynb'))
    assert [p.name for p in paths]==['01_EDA_COMPLETA.ipynb','02_MMM_PRE_MCMC_COMPLETO.ipynb']
    for path in paths:
        check_notebook_links(json.loads(path.read_text()))
    assert not (ROOT/'.gitmodules').exists()

def check_notebook_links(document):
    for c in document['cells']:
        src=''.join(c['source'])
        if c['cell_type']=='code':
            assert 'MMM_Google_Meridian_Project' not in src
            assert not re.search(r'from src|import src|sample_posterior\(',src)
        else:
            for target in re.findall(r'\]\(([^)]+)\)',src):
                if target.startswith('attachment:'):assert target.split(':',1)[1] in c.get('attachments',{}),target
                elif not target.startswith(('http','#','mailto:')):assert (ROOT/'notebooks'/target.split('#')[0]).exists(),target


def test_temporal_completeness_and_manifest():
    import numpy as np
    import pandas as pd
    base=ROOT/'outputs/temporal_complement';manifest=json.loads((base/'logs/tc_execution_manifest.json').read_text())
    for name,h in manifest['files'].items():assert digest(ROOT/name)==h,name
    geo=pd.read_csv(base/'tables/tc_stationarity_geo.csv');nat=pd.read_csv(base/'tables/tc_stationarity_national.csv')
    assert len(geo)==480 and len(nat)==12 and geo.geo.nunique()==40
    assert geo.groupby(['geo','scale','test','regression']).size().eq(1).all()
    assert geo.query("test=='KPSS'").p_bound.isin(['p_ge_0.10','p_le_0.01','interpolated']).all()
    assert geo.p_value.between(0,1).all()
    assert geo.query("test=='ADF'").n_effective.lt(geo.query("test=='ADF'").n_input).all()
    media=pd.read_csv(base/'tables/tc_geo_media_persistence.csv')
    assert len(media)==40*5*3*6 and (media.pairs==media.n-media.lag).all()
    assert media.acf.dropna().between(-1,1).all()
    for ch,streak in [('Channel2',27),('Channel3',2)]:assert media.query('channel==@ch and measure=="impression"').max_zero_streak.max()==streak
    trend=pd.read_csv(base/'tables/tc_geo_trend_profile.csv');assert (trend.direction==trend.pc_direction).all()
    raw=pd.read_csv(ROOT/'data/processed/geo_time_panel.csv')
    delta=raw.groupby('time').conversions.sum().iloc[-26:].mean()-raw.groupby('time').conversions.sum().iloc[:26].mean()
    assert np.isclose(trend.delta_last_first26.sum(),delta)


def test_stable_function_fingerprint_detects_changes():
    import types,inspect
    cell=ast.parse(''.join(notebook()['cells'][9]['source']))
    node=next(x for x in cell.body if isinstance(x,ast.FunctionDef) and x.name=='code_state')
    ns={'__name__':'audit_test','types':types,'inspect':inspect,'hashlib':hashlib,'json':json}
    exec(compile(ast.Module(body=[node],type_ignores=[]),'<audit>','exec'),ns)
    exec('def probe(x):\n    return x * 2 + 1',ns)
    before=ns['code_state']()
    for i in range(10000):ns['probe'](i)
    assert before==ns['code_state']()
    exec('def probe(x):\n    return x * 3 + 1',ns)
    assert before['probe']!=ns['code_state']()['probe']


def test_png_files_decode_completely():
    from PIL import Image
    images=list((ROOT/'tcc/figuras').glob('*.png'))+list((ROOT/'outputs/temporal_complement/figures').glob('*.png'))
    assert len(images)==11
    for path in images:
        with Image.open(path) as image:
            image.load()
            assert image.width>900 and image.height>300
