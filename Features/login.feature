
Feature:Login Functionality
    @completed
    Scenario: Login with valid credentials
        Given I navigate to Login page
        When I enter valid email address and valid password into the field
        And I click on Login Button
        Then I should get logged in


    Scenario: Login with invalid credential
        Given I navigate to Login page
        When I enter invalid email and password into the field
        And I click on Login button
        Then I should get proper warning massage

