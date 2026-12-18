def expression_type(node):
    if node["kind"] == "INTEGER":
        return "INTEGER"
    elif node["kind"] == "FLOAT":
        return "FLOAT"
    elif node["kind"] in ["ADD", "SUBTRACT", "MULTIPLY"]:
        left, right = expression_type(node["left"]), expression_type(node["right"])
        if left == "FLOAT" or right == "FLOAT":
            return "FLOAT"
        return "INTEGER"
    else:
        raise ValueError("Type is not recognised")


