import datetime


class DataBase:
    def __init__(self, filename):
        self.filename = filename
        self.users = {}
        self.load()

    def load(self):
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue

                    data = line.split(";")
                    if len(data) != 4:
                        continue

                    email, password, name, created = data
                    self.users[email] = (password, name, created)
        except FileNotFoundError:
            open(self.filename, "w").close()

    def get_user(self, email):
        return self.users.get(email, -1)

    def add_user(self, email, password, name):
        email = email.strip()

        if email not in self.users:
            self.users[email] = (
                password.strip(),
                name.strip(),
                DataBase.get_date()
            )
            self.save()
            return 1
        else:
            return -1

    def validate(self, email, password):
        user = self.get_user(email)
        if user != -1:
            return user[0] == password
        return False

    def save(self):
        with open(self.filename, "w") as f:
            for email, data in self.users.items():
                password, name, created = data
                f.write(f"{email};{password};{name};{created}\n")

    @staticmethod
    def get_date():
        return str(datetime.datetime.now()).split(" ")[0]

