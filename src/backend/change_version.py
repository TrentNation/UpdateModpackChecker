import tomlkit
import toml

def DataFromFile(path : str) -> dict:
    path = path.strip('"')
    with open(path, 'r') as f:
        config = toml.load(f)
    print(config)
    return config

def DataToFile(new_info,path) -> None:
    path = path.strip('"')
    with open(path, 'w', encoding = "utf-8") as f:
        tomlkit.dump(new_info, f)