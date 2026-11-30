import chess
import pytest

from engine.board import Board, START_FEN, square_to_index, index_to_square

FENS = [
    START_FEN,
    # po 1.e4 (bicie w przelocie)
    "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1",
    # "kiwipete": dużo roszad i taktyki
    "r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1",
    # końcówka
    "8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1",
    # promocje, częściowe roszady
    "r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1",
    "rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8",
]


@pytest.mark.parametrize("fen", FENS)
def test_fen_round_trip(fen):
    assert Board.from_fen(fen).to_fen() == fen


@pytest.mark.parametrize("fen", FENS)
def test_zgodnosc_z_python_chess(fen):
    # en_passant="fen" -> python-chess zawsze wypisuje pole bicia w przelocie
    assert Board.from_fen(fen).to_fen() == chess.Board(fen).fen(en_passant="fen")


def test_indeksy():
    assert square_to_index("a1") == 0
    assert square_to_index("h1") == 7
    assert square_to_index("e4") == 28
    assert square_to_index("h8") == 63


def test_indeksy_w_obie_strony():
    for i in range(64):
        assert square_to_index(index_to_square(i)) == i


def test_zle_pole():
    with pytest.raises(ValueError):
        square_to_index("i9")


def test_pozycja_startowa():
    b = Board.from_fen(START_FEN)
    assert b.squares[square_to_index("e1")] == "K"
    assert b.squares[square_to_index("e8")] == "k"
    assert b.squares[square_to_index("d1")] == "Q"
    assert b.white_to_move
    assert b.castle_wk and b.castle_wq and b.castle_bk and b.castle_bq