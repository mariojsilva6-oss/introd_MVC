class LivroController:
    def __init__(self, db_config):
        self.db = Database(
            dbname=db_config["database"],
            user=db_config["user"],
            password=db_config["password"],
            host=db_config["host"],
            port=db_config["port"]
        )
       