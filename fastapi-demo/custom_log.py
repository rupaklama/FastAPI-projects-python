def log(tag="", message=""):
    with open("log.txt", "a") as log_file:
        log_file.write(f"[{tag}] {message}\n")
