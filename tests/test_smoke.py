from visual_data import main


def test_smoke(capsys):
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello from visual-data!\n"