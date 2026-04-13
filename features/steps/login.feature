Feature: Login functionality

  Scenario: Valid Login
    Given user is on login page
    When user enters username "student" and password "Password123"
    Then user should see dashboard