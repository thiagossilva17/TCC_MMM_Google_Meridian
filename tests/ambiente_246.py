# 03a · Ambiente e assinaturas da API
"""Verificação do processo científico em um interpretador novo."""
from importlib.metadata import distribution, version
from inspect import signature
import json
from pathlib import Path
import platform
import sys
import jax
import numpy as np
from meridian import backend
from meridian.backend.config import get_backend
from meridian.model.model import Meridian
from meridian.model.context import ModelContext
from meridian.model.prior_sampler import PriorDistributionSampler
from meridian.model.equations import ModelEquations
from meridian.model.spec import ModelSpec
from meridian.model.prior_distribution import PriorDistribution
from meridian.model.transformers import KpiTransformer
from meridian.analysis.analyzer import Analyzer
from meridian.analysis.tensors import DataTensors

import hashlib


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def save(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False))
    assert not data['differences_vs_history']
    assert data['jax_prng_impl'] == expected['jax_prng_impl']


expected = json.loads(Path('configs/pre_mcmc.json').read_bytes())['ambiente']
MERIDIAN_URL = expected['origin']['url']
MERIDIAN_SHA = expected['origin']['vcs_info']['commit_id']


def audit(source, report):
    dist = distribution("google-meridian")
    origin = json.loads(dist.read_text("direct_url.json") or "{}")
    require((dist.version, origin.get("url"),origin.get("vcs_info",{}).get("commit_id"))
            == ("2.1.0",MERIDIAN_URL,MERIDIAN_SHA), "Versão ou origem do Meridian incompatível.")
    manifest = {"meridian_source":expected["pinned_source_sha256"]}
    files = {path:sha(dist.locate_file(path)) for path in manifest["meridian_source"]}
    require(files == manifest["meridian_source"], "Os módulos instalados divergem da fonte auditada.")
    backend_name = getattr(get_backend(),"name","").lower()
    device = backend.to_tensor([1.],dtype=backend.float_dtype)
    assert backend_name=="jax" and jax.default_backend()=="cpu" and jax.config.jax_enable_x64
    assert isinstance(device,jax.Array) and device.dtype==np.dtype("float64")
    np.testing.assert_array_equal(np.asarray(jax.jit(lambda x:x*2+1)(device).block_until_ready()),[3.])
    signatures = {f.__qualname__:str(signature(f)) for f in [
        ModelContext,ModelSpec,PriorDistribution,PriorDistributionSampler.__call__, Meridian.sample_prior,
        Analyzer.expected_outcome,Analyzer.incremental_outcome,ModelEquations.adstock_hill_media,
        KpiTransformer.forward,KpiTransformer.inverse,DataTensors]}
    v = {p:version(p) for p in ("google-meridian","jax","jaxlib","tfp-nightly","numpy","pandas",
             "scipy","matplotlib","natsort","PyYAML","arviz","xarray","ml-dtypes","tensorflow","tf-keras")}
    old = expected["versions"]
    differences = {p:{"historical":s,"active":v[p]} for p,s in old.items() if v[p]!=s}
    save(report,dict(versions=v,origin=origin,pinned_source_sha256=files,api_signatures=signatures,
                     differences_vs_history=differences,python=platform.python_version(),
                     platform=platform.platform(),cpu_backend=backend_name,float_dtype=str(device.dtype),
                     jax_prng_impl=jax.config.jax_default_prng_impl))



if __name__ == '__main__':
    audit(Path.cwd(), Path(sys.argv[1]))
