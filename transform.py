def transform_data(data):
    """
    Transform the data.
    """
    data.columns = data.columns.str.lower()
    data["name"] = data["name"].str.title()
    return data