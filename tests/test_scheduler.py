import pytest
import desktop.scheduler as mod

CASES = [
    ("schd_server_time", (1,)),
    ("schd_same_entry", (1,)),
    ("schd_retry_alert", (1,)),
    ("schd_cancel_before_update", (1,)),
    ("schd_unique_task", (1,)),
    ("schd_idempotent_run", (1,)),
    ("load_scheduler", (1,)),
    ("build_scheduler", (1,)),
    ("render_scheduler", (1,)),
    ("validate_scheduler", (1,)),
    ("metrics_scheduler", (1,)),
    ("audit_scheduler", (1,)),
    ("fallback_scheduler", (1,)),
    ("determinism_scheduler", (1,)),
    ("replay_scheduler", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
