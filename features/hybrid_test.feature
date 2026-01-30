Feature: Hybrid API and Web Verification
    As a new user
    I want to be registered via API
    So I can log in successfully through the web interface

    @hybrid 
    Scenario: Create user via API and verify login on Web
        Given the API endpoint is "https://api.demoblaze.com"
        When I register a new user with random credentials via API
        And I navigate to the Demoblaze login page
        And I log in with the new credentials
        Then I should see "Welcome [username]" in the navigation bar