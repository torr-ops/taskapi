import pytest

from app import cli



@pytest.fixture
def data_file(tmp_path, monkeypatch):
    path = tmp_path / "tareas.json"
    monkeypatch.setattr(cli, "DATA_FILE", path)
    return path


def test_add_then_list_shows_task(data_file, capsys):
    assert cli.main(["add", "Estudiar Git"]) == 0
    capsys.readouterr() #se descarta la salida del add

    assert cli.main(["list"]) == 0

    assert "[ ] 1: Estudiar Git" in capsys.readouterr().out


def test_done_marks_task_as_completed(data_file, capsys):
    cli.main(["add", "Practicar React"])


    assert cli.main(["done", "1"]) == 0
    cli.main(["list"])


    assert "[x] 1: Practicar React" in capsys.readouterr().out



def test_done_missing_id_returns_error_and_does_not_save(data_file, capsys):
    assert cli.main(["done", "99"]) == 1


    assert "Error" in capsys.readouterr().out
    assert not data_file.exists()


def test_invalid_id_is_rejected_by_argparse(data_file):
    with pytest.raises(SystemExit):
        cli.main(["done", "abc"])
