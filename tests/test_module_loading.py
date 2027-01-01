from types import SimpleNamespace
from unittest import mock

from MAVProxy import mavproxy


def test_load_module_reports_initialization_exception(capsys):
    state = SimpleNamespace(
        modules=[],
        multi_instance={},
        settings=SimpleNamespace(moddebug=0),
    )
    broken_module = SimpleNamespace(
        init=mock.Mock(side_effect=RuntimeError("optional GUI is unavailable")),
    )

    with mock.patch.object(mavproxy, "mpstate", state), \\
            mock.patch.object(mavproxy, "import_package", return_value=broken_module), \\
            mock.patch.object(mavproxy, "reload", return_value=broken_module):
        assert mavproxy.MPState.load_module(state, "broken") is False

    assert capsys.readouterr().out == (
        "Failed to load module: optional GUI is unavailable."
        " Use 'set moddebug 3' in the MAVProxy console to enable traceback\\n"
    )
