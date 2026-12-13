def display_note(note):
    # BUG 3 (MEDIUM - PZ-PY-EMPTY-NOTE): Whitespace-only notes are not stripped
    return note or "No note"
