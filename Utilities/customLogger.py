'''''
import logging

class LogGen:

    @staticmethod
    def loggen():
        logging.basicConfig(filename='.\\Logs\\automation.log',
            format='%(asctime)s: %(levelname)s: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S')
        logger=logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger
'''''
import logging
import os

class LogGen:

    @staticmethod
    def loggen():
        logger = logging.getLogger("AutomationLogger")

        # Avoid duplicate logs
        if logger.hasHandlers():
            return logger

        logger.setLevel(logging.DEBUG)

        # Create Logs folder
        log_dir = os.path.join(os.getcwd(), "Logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        log_file = os.path.join(log_dir, "automation.log")

        # File Handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.INFO)

        # Console Handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)

        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        # Add handlers
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger