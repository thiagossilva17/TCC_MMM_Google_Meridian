"""Contribuição incremental de mídia no contrafactual validado de exposição zero."""
import numpy as np

def gamma(n):
    u = np.finfo(np.float64).eps / 2
    return (n * u) / (1 - n * u)

def direct_effect(factual, zero, coefficient, scale):
    for name, value in (("adstock/Hill factual", factual), ("adstock/Hill zero", zero),
                        ("beta GEO", coefficient), ("fator de KPI", scale)):
        if value.dtype != np.dtype("float64") or not np.isfinite(value).all():
            raise RuntimeError(f"{name} deve ser float64 e finito.")
    if not (factual >= 0).all() or not (zero == 0).all():
        raise RuntimeError("Transformação de mídia negativa ou contrafactual zero não nulo.")
    if not (coefficient > 0).all() or not (scale > 0).all():
        raise RuntimeError("Coeficiente GEO ou escala de KPI fora do suporte positivo.")
    increment = (factual - zero) * coefficient * scale
    if not np.isfinite(increment).all() or not (increment >= 0).all():
        raise RuntimeError("Incremento direto fora do suporte finito e não negativo.")
    if not np.array_equal(increment > 0, np.broadcast_to(factual > 0, increment.shape)):
        raise RuntimeError("Incremento positivo perdido no produto direto.")
    return increment

def audit_difference(actual, target, magnitude, label):
    # Duas avaliações e seu residual. 64 é um orçamento conservador de operações
    # afins por célula, posterior às transformações compartilhadas.
    residual = actual - target
    limit = gamma(64) * magnitude
    allowed = np.isfinite(residual) & np.isfinite(limit) & (np.abs(residual) <= limit)
    if not allowed.all():
        bad = tuple(np.argwhere(~allowed)[0])
        raise RuntimeError(f"Reconciliação {label}: {int((~allowed).sum())} divergências; "
                           f"primeiro índice {bad}, original={actual[bad]:.17g}, "
                           f"direto={target[bad]:.17g}, resíduo={residual[bad]:.17g}, "
                           f"limite={limit[bad]:.17g}.")
    idx = np.unravel_index(np.abs(residual).argmax(), residual.shape)
    return dict(residuo_min=float(residual.min()), residuo_max=float(residual.max()),
                residuo_abs_max=float(np.abs(residual[idx])), indice_pior=list(map(int, idx)),
                original_no_pior=float(actual[idx]), referencia_no_pior=float(target[idx]),
                limite_no_pior=float(limit[idx]), limite_max=float(limit.max()),
                original_negativos=int((actual < 0).sum()),
                original_negativo_direto_zero=int(((actual < 0) & (target == 0)).sum()),
                original_negativo_direto_positivo=int(((actual < 0) & (target > 0)).sum()),
                original_min=float(actual.min()),
                menor_positivo_direto=float(np.min(target[target > 0])) if (target > 0).any() else None)

def test_direct():
    x = np.array([0., 1e-20, .5])
    zero = np.zeros_like(x)
    beta = np.array([2.])
    scale = np.array([4.])
    target = direct_effect(x, zero, beta, scale)
    np.testing.assert_array_equal(target, [0., 8e-20, 4.])
    near = np.array([-1e-10, -1e-10, 4.])
    magnitude = np.full_like(x, 1e7)
    assert audit_difference(near, target, magnitude, "unit")["original_negativos"] == 2
    try:
        audit_difference(np.array([-.02, 0., 4.]), target, magnitude, "unit")
    except RuntimeError:
        pass
    else:
        raise AssertionError("Falha em rejeitar discrepância estrutural.")
    for args in ((-x, zero, beta, scale), (x, x, beta, scale),
                 (x, zero, -beta, scale), (x, zero, beta, np.array([np.inf]))):
        try:
            direct_effect(*args)
        except RuntimeError:
            continue
        raise AssertionError("Falha em rejeitar entrada inválida.")
    return {"produto_direto_zero_e_positivo_pequeno": True, "rejeita_entrada_invalida": True,
            "reconciliacao_sem_piso_e_rejeicao_de_desvio_estrutural": True}
