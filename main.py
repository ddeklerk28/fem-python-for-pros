def slugify(name: str, delimiter: str = "-") -> str:
    return name.strip().lower().replace(" ", delimiter)

print(slugify("dirk de Klerk"))
print(slugify.__annotations__)

def split_tags(raw: str) -> list[str]:
    return [
        tag.strip()
        for tag in raw.split(",")
    ]

print(split_tags("blue,apple,tree,   erer "))
print(type(split_tags))