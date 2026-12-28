import pytest

from pyfds.io.fds_parser import FdsParser
from pyfds.io.fds_writer import FdsWriter
from pyfds.io.serializer import Serializer


@pytest.mark.parametrize("value", [".FALSE.", ".TRUE."])
def test_time_averaged_is_written_back(value):
    text = f"&HEAD CHID='t'/\n&DEVC ID='d', XYZ=0,0,0, QUANTITY='TEMPERATURE', TIME_AVERAGED={value}/\n&TAIL/\n"
    assert f"TIME_AVERAGED={value}" in FdsWriter().to_string(FdsParser().parse_string(text))


def test_time_averaged_is_not_invented():
    text = "&HEAD CHID='t'/\n&DEVC ID='d', XYZ=0,0,0, QUANTITY='TEMPERATURE'/\n&TAIL/\n"
    assert "TIME_AVERAGED" not in FdsWriter().to_string(FdsParser().parse_string(text))


def test_project_files_keep_false_but_ignore_the_old_default():
    text = "&HEAD CHID='t'/\n&DEVC ID='d', XYZ=0,0,0, QUANTITY='TEMPERATURE', TIME_AVERAGED=.FALSE./\n&TAIL/\n"
    saver = Serializer()
    saved = saver.save_string(FdsParser().parse_string(text))
    assert saver.load_string(saved).devices[0].time_averaged is False
    old = saved.replace('"version": "2.1"', '"version": "2.0"')
    assert saver.load_string(old).devices[0].time_averaged is None
