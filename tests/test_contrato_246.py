"""Validação offline do contrato exportado. Só biblioteca padrão."""
import ast
import csv
import hashlib
import json
import math
from pathlib import Path


def validate(root):
    c = json.loads((root / 'configs/pre_mcmc.json').read_bytes())
    for name, digest in c['arquivos'].items():
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest

    def records(path):
        with (root / path).open() as stream:
            return list(csv.DictReader(stream))

    a = records('configs/holdouts/holdout_geo_distribuido.csv')
    b = records('configs/holdouts/holdout_semanas_comuns.csv')
    panel = records('data/processed/geo_time_panel.csv')
    dates = c['calendario']
    assert [r['time'] for r in b] == dates and len(set(dates)) == 156
    assert all(r[k] in ('True','False') for r in b for k in ('holdout','development'))
    dev = {r['time'] for r in b if r['development']=='True'}
    test = {r['time'] for r in b if r['holdout']=='True'}
    train = [t for t in dates if t not in test | dev]
    assert (len(train),len(dev),len(test)) == (110,15,31) and not test & dev
    digest = hashlib.sha256('|'.join(train).encode()).hexdigest()
    assert digest == c['assinatura'] == '98e87fd4aa76e7891e26998ac2605275a0c1f81c25d4c17376eeef288d3c0d07'
    geo, nat = (c['modelos'][k] for k in ('GEO-K13','NAT-K13'))
    assert geo['mercados'] == [f'Geo{i}' for i in range(40)]
    grid = [(g,t) for g in geo['mercados'] for t in dates]

    def align(data):
        by_key = {(r['geo'],r['time']):r for r in data}
        assert len(by_key)==len(data)==6240
        return [by_key[key] for key in grid]

    for data in (panel,a):
        assert align(data) == align(data[::-1])
    assert all(sum(row['holdout']=='True' for row in a if row['time']==t)==8 for t in dates)
    for row in panel:
        assert 'revenue_per_conversion' not in row
        if row['time'] in test | dev:
            assert float(row['conversions']) == (123456 if row['time'] in test else 654321)
    assert c['knots'] == [155*i//12 for i in range(13)]
    for suffix in ('m','om'):
        beta = 'beta_'+suffix
        assert geo['parametros'][beta]['family']=='Normal'
        assert nat['parametros'][beta]['family']=='LogNormal'
        assert geo['parametros']['eta_'+suffix]['scale']==.25
        for mu,s,mean,sd in zip(nat['parametros'][beta]['loc'],nat['parametros'][beta]['scale'],
                                nat['efetivos'][beta]['media'],nat['efetivos'][beta]['dp'],strict=True):
            assert math.isclose(math.exp(mu+s*s/2),mean,rel_tol=1e-12)
            assert math.isclose(mean*math.sqrt(math.expm1(s*s)),sd,rel_tol=1e-12)
    for path in [*root.glob('src/*.py'),*root.glob('tests/*.py')]:
        tree = ast.parse(path.read_bytes())
        for call in (n for n in ast.walk(tree) if isinstance(n,ast.Call)):
            assert getattr(call.func,'attr','') not in ('sample_posterior','sample_chain','nuts','windowed_adaptive_nuts')
    assert not (root/'configs/temporal_specifications.yaml').exists()
    return dict(assinatura=digest, A_por_semana=8, treino=110, DEV=15, B=31,
                chaves=len(grid), sentinelas=True, momentos_log_normal=True)


def test_pacote():
    import tempfile
    from zipfile import ZipFile
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory() as tmp:
        with ZipFile(root/'ETAPA_02_4_6_DEPENDENCIAS.zip') as archive:
            for name, digest in json.loads(archive.read('MANIFESTO_ARQUIVOS.json')).items():
                assert hashlib.sha256(archive.read(name)).hexdigest()==digest
                if name.startswith(('src/', 'tests/','configs/pre_mcmc')):
                    assert (root/name).read_bytes().replace(b'\r\n',b'\n')==archive.read(name).replace(b'\r\n',b'\n')
                archive.extract(name,tmp)
        validate(Path(tmp))


if __name__ == '__main__':
    print(json.dumps(validate(Path.cwd())))
