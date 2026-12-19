"""Wallet balances and holds for Tradewind, a fictional NGN wallet. SQLite, standard library only."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS wallet (id TEXT PRIMARY KEY, owner TEXT, balance REAL);
CREATE TABLE IF NOT EXISTS hold (ref TEXT PRIMARY KEY, wallet_id TEXT, amount REAL, state TEXT);
CREATE TABLE IF NOT EXISTS entry (id INTEGER PRIMARY KEY, wallet_id TEXT, amount REAL, ref TEXT);
"""


def connect(path=":memory:"):
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    return db


def balance(db, wallet_id):
    row = db.execute("SELECT balance FROM wallet WHERE id = ?", (wallet_id,)).fetchone()
    return row[0] if row else 0.0


def available(db, wallet_id):
    held = db.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM hold WHERE wallet_id = ? AND state = 'held'", (wallet_id,)
    ).fetchone()[0]
    return balance(db, wallet_id) - held


def internal_transfer(db, source, destination, amount, ref):
    """Move money between two Tradewind wallets."""
    db.execute("UPDATE wallet SET balance = balance - ? WHERE id = ?", (amount, source))
    db.execute("INSERT INTO entry (wallet_id, amount, ref) VALUES (?, ?, ?)", (source, -amount, ref))
    db.commit()
    db.execute("UPDATE wallet SET balance = balance + ? WHERE id = ?", (amount, destination))
    db.execute("INSERT INTO entry (wallet_id, amount, ref) VALUES (?, ?, ?)", (destination, amount, ref))
    db.commit()


def place_hold(db, wallet_id, amount, ref):
    db.execute("INSERT INTO hold VALUES (?, ?, ?, 'held')", (ref, wallet_id, amount))
    db.commit()


def release_hold(db, ref):
    db.execute("UPDATE hold SET state = 'released' WHERE ref = ?", (ref,))
    db.commit()


def settle_hold(db, ref):
    wallet_id, amount = db.execute("SELECT wallet_id, amount FROM hold WHERE ref = ?", (ref,)).fetchone()
    db.execute("UPDATE hold SET state = 'settled' WHERE ref = ?", (ref,))
    db.execute("UPDATE wallet SET balance = balance - ? WHERE id = ?", (amount, wallet_id))
    db.execute("INSERT INTO entry (wallet_id, amount, ref) VALUES (?, ?, ?)", (wallet_id, -amount, ref))
    db.commit()
