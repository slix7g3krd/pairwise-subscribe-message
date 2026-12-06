import pytest
import web.submsg as mod

CASES = [
    ("sub_once_trigger", (1,)),
    ("sub_real_switch", (1,)),
    ("sub_retry_send", (1,)),
    ("sub_multi_save", (1,)),
    ("sub_template_map", (1,)),
    ("sub_guide_renew", (1,)),
    ("load_submsg", (1,)),
    ("build_submsg", (1,)),
    ("render_submsg", (1,)),
    ("validate_submsg", (1,)),
    ("metrics_submsg", (1,)),
    ("audit_submsg", (1,)),
    ("fallback_submsg", (1,)),
    ("determinism_submsg", (1,)),
    ("replay_submsg", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
