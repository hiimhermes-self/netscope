from netscope.__main__ import format_bytes, get_interfaces, __version__


def test_version():
    assert __version__ == "0.1.0"


def test_format_bytes():
    assert "B/s" in format_bytes(100)
    assert "KB/s" in format_bytes(1500)
    assert "MB/s" in format_bytes(2 * 1024 * 1024)


def test_get_interfaces_returns_list():
    ifaces = get_interfaces()
    assert isinstance(ifaces, list)
