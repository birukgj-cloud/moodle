"""
Configuration Reader - Reads from config file
"""

import configparser
import os


class ReadConfig:
    """Read configuration from config.ini file"""

    config = configparser.RawConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.ini')

    @classmethod
    def get_base_url(cls):
        """Get base URL"""
        cls.config.read(cls.config_path)
        return cls.config.get('URLs', 'base_url')

    @classmethod
    def get_sandbox_url(cls):
        """Get sandbox URL"""
        cls.config.read(cls.config_path)
        return cls.config.get('URLs', 'sandbox_url')

    @classmethod
    def get_browser(cls):
        """Get browser name"""
        cls.config.read(cls.config_path)
        return cls.config.get('Browser', 'browser')

    @classmethod
    def get_headless(cls):
        """Get headless mode setting"""
        cls.config.read(cls.config_path)
        return cls.config.getboolean('Browser', 'headless')

    @classmethod
    def get_implicit_wait(cls):
        """Get implicit wait time"""
        cls.config.read(cls.config_path)
        return cls.config.getint('Browser', 'implicit_wait')

    @classmethod
    def get_credentials(cls, role):
        """Get credentials for a specific role"""
        cls.config.read(cls.config_path)
        username = cls.config.get('Credentials', f'{role}_username')
        password = cls.config.get('Credentials', f'{role}_password')
        return username, password