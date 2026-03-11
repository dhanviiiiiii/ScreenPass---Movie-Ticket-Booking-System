import os
import secrets

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'  # or change to your real DB connection string
    SQLALCHEMY_TRACK_MODIFICATIONS = False
