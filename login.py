class LoginSystem:

    def login(self, username, password):

        if username == "admin" and password == "1234":
            return "success"

        return "failed"