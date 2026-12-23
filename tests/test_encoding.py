import os
import sys

from pathlib import Path
from types import SimpleNamespace

import pytest

from lasio import read, reader


@pytest.mark.parametrize("auto", [True, "chardetng", "CHARDETNG"])
@pytest.mark.parametrize(
    "detected, expected", [("utf-8", "utf-8"), ("ascii", "windows-1252")]
)
def test_chardetng_selection(monkeypatch, auto, detected, expected):
    calls = []

    def detect(raw):
        calls.append(raw)
        return detected

    def unexpected_detector(raw):
        pytest.fail("chardetng should be preferred over chardet")

    monkeypatch.setitem(sys.modules, "chardetng", SimpleNamespace(detect=detect))
    monkeypatch.setitem(
        sys.modules, "chardet", SimpleNamespace(detect=unexpected_detector)
    )

    assert reader.get_encoding(auto, b"example") == expected
    assert calls == [b"example"]


def test_chardet_is_used_without_chardetng(monkeypatch):
    monkeypatch.setitem(sys.modules, "chardetng", None)
    raw = Path(egfn("encodings_utf8.las")).read_bytes()
    assert reader.get_encoding(True, raw) == "utf-8"


def egfn(fn):
    # egfn = lambda fn: os.path.join(os.path.dirname(__file__), "examples", fn)
    return os.path.join(os.path.dirname(__file__), "examples", fn)


def stegfn(vers, fn):
    # stegfn = lambda vers, fn: os.path.join(os.path.dirname(__file__), "examples", vers, fn)
    return os.path.join(os.path.dirname(__file__), "examples", vers, fn)


def test_encoding_attr():
    las = read(egfn("encodings_utf8.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-8"


def test_utf8_chardet():
    las = read(egfn("encodings_utf8.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-8"


def test_utf8wbom_chardet():
    las = read(egfn("encodings_utf8wbom.las"), autodetect_encoding="chardet")
    # "SIG" is short for signature. This means it will use the BOM metadata
    # instead of the file contents to identify the encoding
    assert las.encoding.upper() == "UTF-8-SIG"


def test_utf16lebom_chardet():
    # BE = Big Endian. Big Endian is the default endian.
    las = read(egfn("encodings_utf16lebom.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-16"


def test_utf16le_specified_ok():
    # LE = Little Endian
    las = read(egfn("encodings_utf16le.las"), encoding="UTF-16-LE")
    assert las.encoding.upper() == "UTF-16-LE"


def test_utf16le_chardet():
    # 02-15-2023: chardet is correctly identifying this file now, chardet: 5.1.0.
    las = read(egfn("encodings_utf16le.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-16LE"


def test_utf16bebom_chardet():
    las = read(egfn("encodings_utf16bebom.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-16"


def test_iso88591_chardet():
    las = read(egfn("encodings_iso88591.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "ISO-8859-1"


def test_cp1252_chardet():
    #  Chardet read the file as ISO-8859-1
    las = read(egfn("encodings_cp1252.las"), autodetect_encoding="chardet")
    assert las.encoding.upper() == "ISO-8859-1"


"""
Verify encodings for pathlib.Path objects
"""


def test_pathlib_utf8_chardet():
    las = read(Path(egfn("encodings_utf8.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-8"


def test_pathlib_utf8wbom_chardet():
    las = read(Path(egfn("encodings_utf8wbom.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-8-SIG"


def test_pathlib_utf16lebom_chardet():
    las = read(Path(egfn("encodings_utf16lebom.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-16"


def test_pathlib_utf16le_specified_ok():
    las = read(Path(egfn("encodings_utf16le.las")), encoding="UTF-16-LE")
    assert las.encoding.upper() == "UTF-16-LE"


def test_pathlib_utf16le_chardet():
    # 02-15-2023: chardet is correctly identifying this file now, chardet: 5.1.0.
    las = read(Path(egfn("encodings_utf16le.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-16LE"


def test_pathlib_utf16bebom_chardet():
    las = read(Path(egfn("encodings_utf16bebom.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "UTF-16"


def test_pathlib_iso88591_chardet():
    las = read(Path(egfn("encodings_iso88591.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "ISO-8859-1"


def test_pathlib_cp1252_chardet():
    las = read(Path(egfn("encodings_cp1252.las")), autodetect_encoding="chardet")
    assert las.encoding.upper() == "ISO-8859-1"


def test_adhoc_test_encoding():
    filename = stegfn("1.2", "sample.las")
    encoding = reader.adhoc_test_encoding(filename)
    assert encoding.upper() == "ASCII"


def test_open_with_codecs_no_autodetect():
    filename = stegfn("1.2", "sample.las")
    obj, encoding = reader.open_with_codecs(filename, autodetect_encoding=False)
    assert encoding.upper() == "ASCII"


def test_open_with_codecs_no_autodetect_chars():
    filename = stegfn("1.2", "sample.las")
    obj, encoding = reader.open_with_codecs(filename, autodetect_encoding_chars=0)
    # chardetng results are widened from ASCII to its superset windows-1252
    assert encoding.upper() in ("ASCII", "WINDOWS-1252")
