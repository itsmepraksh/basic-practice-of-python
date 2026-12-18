# Practice: make your file tool handle a missing file, invalid JSON, and permission errors.


# 1) Create a file tool

# 2) Handle missing file error (FileNotFoundError)

# 3) Handle invalid JSON error (json.JSONDecodeError)

# 4) Handle permission error (PermissionError)

from pathlib import Path

import json

import sys

import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app_dir = Path(__file__).resolve().parent  # Directory of the current script


file_path = input("Enter your file path = ") # /day-45/example.txt

custom_path = app_dir.parent/file_path


def read_json_file(file_path):
#   print(file_path,"check now ..")

  try:
      logger.debug("Checking the file path")#1 correct

      with open(file_path,"r",encoding="utf-8") as file:
          logger.info("File loaded successfully")#2 correct
          text = file.read()

          data = json.loads(text)

          print("valid json data :",data)

      with open(file_path, "a",encoding="utf-8") as file:
                 logger.info("file loaded successfully")
                 new_data = {"name": "krsn", "age": 30, "city": "New York"}
                 json.dump(new_data,file,indent=2)

  except FileNotFoundError as error:
      logger.error("File path error",FileNotFoundError)#3

  except json.JSONDecodeError as error:
      logger.error("The file exists, but its JSON is invalid: %s",error)#4
  else :
      logger.warning("No error happened, so this runs too")#5
  finally:
      print("task completed")


read_json_file(custom_path)