from pages.notes_api import NotesAPI

def before_scenario(context, scenario):
    context.api = NotesAPI()
    response = context.api.get_all_notes()
    if response.status_code == 200:
        for note in response.json():
            context.api.delete_note(note["id"])