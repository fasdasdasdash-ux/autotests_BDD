from behave import given, when, then
from factories.note_factory import NoteFactory


@given('the API is available')
def step_api_available(context):
    pass

@given('a valid note with title "{title}" and content "{content}"')
def step_valid_note(context, title, content):
    context.payload = NoteFactory.valid_note(title, content)

@given('an invalid note with empty title')
def step_invalid_note(context):
    context.payload = NoteFactory.invalid_note()

@given('there is a note with title "{title}"')
def step_create_note_for_test(context, title):
    context.payload = NoteFactory.valid_note(title, "Some content")
    resp = context.api.create_note(context.payload)
    context.note_id = resp.json()["id"]

@when('I create a note')
def step_create_note(context):
    context.response = context.api.create_note(context.payload)

@when('I get all notes')
def step_get_all_notes(context):
    context.response = context.api.get_all_notes()

@when('I get note by id {note_id:d}')
def step_get_note_by_id(context, note_id):
    context.response = context.api.get_note(note_id)

@when('I get note by its id')
def step_get_created_note(context):
    context.response = context.api.get_note(context.note_id)

@when('I update this note with title "{title}"')
def step_update_created_note(context, title):
    payload = {"title": title, "content": "Updated"}
    context.response = context.api.update_note(context.note_id, payload)

@when('I update note with id {note_id:d} to title "{title}"')
def step_update_note_by_id(context, note_id, title):
    payload = {"title": title, "content": "Test"}
    context.response = context.api.update_note(note_id, payload)

@when('I delete this note')
def step_delete_created_note(context):
    context.response = context.api.delete_note(context.note_id)

@when('I delete note with id {note_id:d}')
def step_delete_note_by_id(context, note_id):
    context.response = context.api.delete_note(note_id)

@then('response status is {status_code:d}')
def step_check_status(context, status_code):
    assert context.response.status_code == status_code, \
        f"Expected {status_code}, got {context.response.status_code}"

@then('note has correct title and content')
def step_check_note_content(context):
    data = context.response.json()
    assert data["title"] == context.payload["title"]
    assert data["content"] == context.payload["content"]

@then('notes list is empty')
def step_notes_list_empty(context):
    assert context.response.json() == []

@then('note title is "{title}"')
def step_note_title(context, title):
    assert context.response.json()["title"] == title

@then('note title becomes "{title}"')
def step_updated_title(context, title):
    assert context.response.json()["title"] == title

@then('note no longer exists')
def step_check_deleted(context):
    resp = context.api.get_note(context.note_id)
    assert resp.status_code == 404