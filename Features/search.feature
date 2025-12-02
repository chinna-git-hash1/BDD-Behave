Feature:Search Functionality

    @Search
    Scenario:Search for a valid product
        Given I got navigate to home page
        When I enter valid product into the search box field
        And I click on Search button
        Then Valid product should be get displayed in search result

    @Search
    Scenario: Search for invalid product
        Given I got navigate to home page
        When I enter invalid product into the search box field
        And I click on Search button
        Then Proper message should be displayed in search result

