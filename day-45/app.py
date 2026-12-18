# with open("example.txt", "w", encoding="utf-8") as file:
#     file.write("Hello, Kanhaji!")


# with open("example.txt", "r", encoding="utf-8") as file:
#     text = file.read()
#     print(text)



from pathlib import Path

# Get common starting points
current_dir = Path.cwd()       # Current working directory
print(current_dir)
# home_dir = Path.home()         # User's home directory
# print(home_dir)

# Join paths cleanly using the / operator
config_file = current_dir / "projects" / "app" / "config.json"

print(config_file)

