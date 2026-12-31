from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock

from MAVProxy.modules.mavproxy_fence import FenceModule


def make_module():
    return FenceModule.__new__(FenceModule)


def test_fence_commands_expose_circle_and_polygon_point_removal():
    module = make_module()
    module.commands = FenceModule.commands.__get__(module)

    commands = module.commands()

    assert commands["removecircle"][1] == ["INDEX"]
    assert commands["removepolygon_point"][1] == ["POLY_FIRSTPOINT", "POINT_OFFSET"]


def test_fence_commands_validate_missing_arguments():
    module = make_module()
    module.removecircle = Mock()
    module.removepolygon_point = Mock()
    module.movecircle = Mock()

    output = StringIO()
    with redirect_stdout(output):
        module.cmd_removecircle([])
        module.cmd_removepolygon_point(["1"])
        module.cmd_movecircle([])

    assert output.getvalue().splitlines() == [
        "usage: fence removecircle INDEX",
        "usage: fence removepolygon_point POLY_FIRSTPOINT POINT_OFFSET",
        "usage: fence movecircle INDEX",
    ]
    module.removecircle.assert_not_called()
    module.removepolygon_point.assert_not_called()
    module.movecircle.assert_not_called()


def test_fence_commands_forward_valid_arguments():
    module = make_module()
    module.removecircle = Mock()
    module.removepolygon_point = Mock()
    module.movecircle = Mock()

    module.cmd_removecircle(["3"])
    module.cmd_removepolygon_point(["4", "2"])
    module.cmd_movecircle(["5"])

    module.removecircle.assert_called_once_with(3)
    module.removepolygon_point.assert_called_once_with(4, 2)
    module.movecircle.assert_called_once_with(5)
