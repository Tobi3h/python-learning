def transform(legacy_data):
    transform_data = {}
    for index,value in legacy_data.items():
        for val in value:
            transform_data[val.lower()]=index
    return transform_data
