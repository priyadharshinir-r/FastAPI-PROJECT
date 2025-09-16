class Settings:

    DATABASE_URL = "mysql+pymysql://root:Vrdella%40123@localhost:3306/test_db"

    
    SECRET_KEY = "secretkey123"      
    ALGORITHM = "HS256"
    TOKEN_EXPIRE_MINUTES = 30        


settings = Settings()
