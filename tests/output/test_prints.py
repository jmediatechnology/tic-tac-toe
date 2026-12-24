import pytest

from src.output.Prints import error, warning, notice, success, info, header, underline


@pytest.mark.parametrize('print_function, expected_output', [
    (error,     '\033[91mHello\033[0m\n'),
    (warning,   '\033[93mHello\033[0m\n'),
    (notice,    '\033[1mHello\033[0m\n'),
    (success,   '\033[92mHello\033[0m\n'),
    (info,      '\033[94mHello\033[0m\n'),
    (header,    '\033[95mHello\033[0m\n'),
    (underline, '\033[4mHello\033[0m\n'),
])
def test_print_function_wraps_message_in_style_codes(print_function, expected_output, capsys):
    print_function('Hello')
    assert capsys.readouterr().out == expected_output
