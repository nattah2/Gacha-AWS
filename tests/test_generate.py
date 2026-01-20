#!/usr/bin/env python3

# TODO Fix this?

import content.generate

CONTENT = u"content"

def test_create_file(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "hello.txt"
    p.write_text(CONTENT)
    assert p.read_text() == CONTENT
    assert len(list(tmp_path.iterdir())) == 1
    assert 0

def test_compression_contains_files(tmp_path):
    pass

def test_root_substitution(tmp_path):
    pass

def test_generate_manifests(tmp_path):
    root = tmp_path / "content"
    root.mkdir()

def test_read_manifest(tmp_path):
    pass
    
