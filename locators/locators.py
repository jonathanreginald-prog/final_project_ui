class locator:
    btnSignupLogin = ("link", "Signup / Login")
    loginEmail = ("login-email")
    loginPassword = ("login-password")
    btnLogin = ("link","login-button")
    btnLogout = ("link", "Logout")


    # page.get_by_role("link", name="Signup / Login", exact=True)
    # page.get_by_test_id("login-email")  # requires use: { testIdAttribute: "data-qa" } in playwright.config
    # page.get_by_test_id("login-password")  # requires use: { testIdAttribute: "data-qa" } in playwright.config
    # page.get_by_test_id("login-button")  # requires use: { testIdAttribute: "data-qa" } in playwright.config
    # page.get_by_role("link", name="Logout", exact=True)

    # page.get_by_text("Jonathan Reginald", exact=True)