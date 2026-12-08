"""Synthetic Unreal pak version 7 footer and version 6/7 entry-layout regressions.

The fixtures contain no game data or production keys. Version 7 adds the key-GUID
footer to the version 6 per-file entry format; the entry parser validates both the
standard and compact record forms before selecting one.
"""
from pathlib import Path
import hashlib
import struct
import sys
import tempfile
import unittest
import zlib

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / 'dm/gfx/tools'))
import uepak


def fstr(value):
    data = value.encode('utf-8') + b'\0'
    return struct.pack('<i', len(data)) + data


def fixture(path, version=7, compact=False, deleted=False, shader_archive=False):
    raw = b'LSLG' + bytes(range(64))
    compressed = zlib.compress(raw)
    body = bytearray()
    records = []
    names = ['Content/Test.uexp']
    if shader_archive:
        names.append('Content/ShaderArchive-Test.ushaderbytecode')

    for name in names:
        offset = len(body)
        if compact:
            header = 18 + 4 + 16
            entry = struct.pack('<qIIB', offset, len(compressed), len(raw), 1)
            entry += struct.pack('<iqq', 1, header, header + len(compressed))
            entry += b'\0'  # flags; compact layout fixes block size at 64 KiB
            assert len(entry) == header
        else:
            header = 53 + 4 + 16
            entry = struct.pack('<qqqI', offset, len(compressed), len(raw), 1)
            entry += bytes(20) + struct.pack('<iqqBI', 1, header, header + len(compressed), 0, 65536)
            assert len(entry) == header
        body.extend(entry)
        body.extend(compressed)
        records.append(fstr(name) + entry)

    if deleted:
        if compact:
            gone = struct.pack('<qIIBB', -1, 0, 0, 0, 2)
        else:
            gone = struct.pack('<qqqI', -1, 0, 0, 0) + bytes(20) + struct.pack('<Bi', 2, 0)
        records.append(fstr('Content/Deleted.uexp') + gone)

    index = fstr('../../../') + struct.pack('<i', len(records)) + b''.join(records)
    index_offset = len(body)
    body.extend(index)
    tail = struct.pack('<IIQQ', uepak.PAK_MAGIC, version, index_offset, len(index)) + hashlib.sha1(index).digest()
    body.extend((bytes(range(16)) + b'\0' + tail) if version == 7 else (b'\0' + tail))
    path.write_bytes(body)
    return raw

class Version7PakTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'sample.pak'

    def open_pak(self):
        pak = uepak.Pak(str(self.path))
        self.addCleanup(pak.f.close)
        return pak

    def test_v7_guid_footer_and_standard_entries(self):
        raw = fixture(self.path)
        with open(self.path, 'rb') as f:
            encrypted, offset, size, methods, version = uepak.footer(f)
        self.assertEqual((encrypted, methods[0], version), (0, 'Zlib', 7))
        self.assertGreater(offset, 0)
        self.assertGreater(size, 0)
        pak = self.open_pak()
        self.assertEqual(pak.version, 7)
        self.assertEqual(pak.stored_header, 53)
        self.assertEqual(pak.read('Content/Test.uexp'), raw)
        self.assertTrue(uepak.inline_shaders(str(self.path)))

    def test_v7_selects_both_shader_archives_and_inline_packages(self):
        fixture(self.path, shader_archive=True)
        self.assertEqual(uepak.pak_shader_sources(str(self.path)), (True, True))

    def test_v7_compact_records(self):
        raw = fixture(self.path, compact=True)
        pak = self.open_pak()
        self.assertEqual(pak.stored_header, 18)
        self.assertEqual(pak.read('Content/Test.uexp'), raw)

    def test_v7_deleted_record_flag_is_preserved(self):
        fixture(self.path, deleted=True)
        pak = self.open_pak()
        self.assertTrue(pak.entry('Content/Deleted.uexp')['deleted'])
        with self.assertRaisesRegex(ValueError, 'deleted'):
            pak.read('Content/Deleted.uexp')

    def test_v6_footer_and_entry_reader_remain_supported(self):
        raw = fixture(self.path, version=6)
        with open(self.path, 'rb') as f:
            self.assertEqual(uepak.footer(f)[-1], 6)
        self.assertEqual(self.open_pak().read('Content/Test.uexp'), raw)

    def test_bad_v7_index_range_is_rejected(self):
        fixture(self.path)
        data = bytearray(self.path.read_bytes())
        struct.pack_into('<Q', data, len(data) - 61 + 25, len(data) + 1)
        self.path.write_bytes(data)
        with open(self.path, 'rb') as f:
            with self.assertRaisesRegex(ValueError, 'runs past the end'):
                uepak.footer(f)


if __name__ == '__main__':
    unittest.main()
