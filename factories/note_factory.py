class NoteFactory:
    @staticmethod
    def valid_note(title="Note", content="Content"):
        return {"title": title, "content": content}

    @staticmethod
    def invalid_note():
        return {"title": "", "content": "No title"}