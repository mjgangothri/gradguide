def snake_to_camel(name):
    parts = name.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])


def camelize(value):
    if isinstance(value, dict):
        return {snake_to_camel(key): camelize(val) for key, val in value.items()}
    if isinstance(value, list):
        return [camelize(item) for item in value]
    return value
