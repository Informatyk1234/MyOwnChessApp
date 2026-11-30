START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

EMPTY = "."
FILES = "abcdefgh"


def square_to_index(square: str) -> int:
    """'a1' -> 0, 'h1' -> 7, 'a8' -> 56, 'h8' -> 63."""
    if len(square) != 2 or square[0] not in FILES or square[1] not in "12345678":
        raise ValueError(f"Nieprawidłowe pole: {square!r}")
    file = FILES.index(square[0])
    rank = int(square[1]) - 1
    return rank * 8 + file


def index_to_square(index: int) -> str:
    """0 -> 'a1', 63 -> 'h8'."""
    if not 0 <= index < 64:
        raise ValueError(f"Nieprawidłowy indeks: {index}")
    return FILES[index % 8] + str(index // 8 + 1)


class Board:
    def __init__(self):
        # 64 pól, indeks 0 = a1, 63 = h8. Białe: PNBRQK, czarne: pnbrqk
        self.squares = [EMPTY] * 64
        self.white_to_move = True
        # prawa do roszady
        self.castle_wk = False
        self.castle_wq = False
        self.castle_bk = False
        self.castle_bq = False
        self.en_passant = None  # indeks pola bicia w przelocie albo None
        self.halfmove_clock = 0
        self.fullmove_number = 1

    @classmethod
    def from_fen(cls, fen: str) -> "Board":
        parts = fen.split()
        if len(parts) != 6:
            raise ValueError("FEN musi mieć 6 pól")
        placement, turn, castling, ep, half, full = parts

        board = cls()

        rows = placement.split("/")
        if len(rows) != 8:
            raise ValueError("FEN musi mieć 8 rzędów")
        for i, row in enumerate(rows):
            rank = 7 - i  # FEN zaczyna od 8. rzędu
            file = 0
            for ch in row:
                if ch.isdigit():
                    file += int(ch)
                elif ch in "PNBRQKpnbrqk":
                    if file > 7:
                        raise ValueError(f"Za długi rząd: {row!r}")
                    board.squares[rank * 8 + file] = ch
                    file += 1
                else:
                    raise ValueError(f"Nieznany znak w FEN: {ch!r}")
            if file != 8:
                raise ValueError(f"Rząd nie ma 8 pól: {row!r}")

        if turn not in ("w", "b"):
            raise ValueError("Pole 'czyj ruch' musi być w albo b")
        board.white_to_move = turn == "w"

        board.castle_wk = "K" in castling
        board.castle_wq = "Q" in castling
        board.castle_bk = "k" in castling
        board.castle_bq = "q" in castling

        board.en_passant = None if ep == "-" else square_to_index(ep)
        board.halfmove_clock = int(half)
        board.fullmove_number = int(full)
        return board

    def to_fen(self) -> str:
        rows = []
        for rank in range(7, -1, -1):
            row = ""
            empty = 0
            for file in range(8):
                piece = self.squares[rank * 8 + file]
                if piece == EMPTY:
                    empty += 1
                else:
                    if empty:
                        row += str(empty)
                        empty = 0
                    row += piece
            if empty:
                row += str(empty)
            rows.append(row)
        placement = "/".join(rows)

        turn = "w" if self.white_to_move else "b"

        castling = ""
        if self.castle_wk:
            castling += "K"
        if self.castle_wq:
            castling += "Q"
        if self.castle_bk:
            castling += "k"
        if self.castle_bq:
            castling += "q"
        if not castling:
            castling = "-"

        ep = "-" if self.en_passant is None else index_to_square(self.en_passant)

        return f"{placement} {turn} {castling} {ep} {self.halfmove_clock} {self.fullmove_number}"

    def __str__(self) -> str:
        lines = []
        for rank in range(7, -1, -1):
            row = " ".join(self.squares[rank * 8 + file] for file in range(8))
            lines.append(f"{rank + 1}  {row}")
        lines.append("")
        lines.append("   " + " ".join(FILES))
        lines.append(f"\nRuch: {'białe' if self.white_to_move else 'czarne'}")
        return "\n".join(lines)


if __name__ == "__main__":
    print(Board.from_fen(START_FEN))