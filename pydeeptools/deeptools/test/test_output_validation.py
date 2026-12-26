from deeptools.parserCommon import writableFile


def test_validation_preserves_existing_output(tmp_path):
    output = tmp_path / "counts.tsv"
    output.write_text("previous results")
    assert writableFile(str(output)) == str(output)
    assert output.read_text() == "previous results"


def test_validation_leaves_no_new_file(tmp_path):
    output = tmp_path / "new.tsv"
    assert writableFile(str(output)) == str(output)
    assert not output.exists()


def test_validation_preserves_output_symlink(tmp_path):
    output = tmp_path / "output.tsv"
    target = tmp_path / "counts.tsv"
    output.symlink_to(target.name)
    assert writableFile(str(output)) == str(output)
    assert output.is_symlink()
    assert not target.exists()

    target.write_text("previous results")
    assert writableFile(str(output)) == str(output)
    assert output.read_text() == "previous results"


def test_missing_intermediate_directory(tmp_path):
    import argparse
    from unittest import TestCase

    output = tmp_path / "output.tsv"
    output.symlink_to("missing/../counts.tsv")
    with TestCase().assertRaises(argparse.ArgumentTypeError):
        writableFile(str(output))
    assert output.is_symlink()


def test_new_output_is_not_created_during_validation(tmp_path):
    from unittest.mock import patch

    output = tmp_path / "counts.tsv"
    with patch("builtins.open", side_effect=AssertionError):
        assert writableFile(str(output)) == str(output)
