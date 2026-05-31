def test_instance_dir_exists():
    import config

    assert config.INSTANCE_DIR.is_dir()
    assert config.INSTANCE_DIR.name == "instance"


def test_instance_path_helper():
    import config
    from storage import instance_path

    path = instance_path("_pytest", "sample.txt")
    assert path.parent == config.INSTANCE_DIR / "_pytest"
    path.write_text("ok", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == "ok"
    path.unlink()
    path.parent.rmdir()
