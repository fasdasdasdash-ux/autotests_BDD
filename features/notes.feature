Feature: Notes API

  Background:
    Given the API is available

  Scenario: Create note successfully
    Given a valid note with title "Test" and content "Hello"
    When I create a note
    Then response status is 200
    And note has correct title and content

  Scenario: Create note with empty title
    Given an invalid note with empty title
    When I create a note
    Then response status is 422

  Scenario: Get all notes when empty
    When I get all notes
    Then response status is 200
    And notes list is empty

  Scenario: Get note by valid id
    Given there is a note with title "My Note"
    When I get note by its id
    Then response status is 200
    And note title is "My Note"

  Scenario: Get note by invalid id
    When I get note by id 99999
    Then response status is 404

  Scenario: Update note by valid id
    Given there is a note with title "Old Title"
    When I update this note with title "New Title"
    Then response status is 200
    And note title becomes "New Title"

  Scenario: Update note by invalid id
    When I update note with id 99999 to title "New"
    Then response status is 404

  Scenario: Delete note by valid id
    Given there is a note with title "To Delete"
    When I delete this note
    Then response status is 200
    And note no longer exists

  Scenario: Delete note by invalid id
    When I delete note with id 99999
    Then response status is 404