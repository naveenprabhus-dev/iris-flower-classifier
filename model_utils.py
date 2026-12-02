
import numpy as np

def create_new_features(data):
    data = np.asarray(data)

    sepal_area = data[:, 0] * data[:, 1]
    petal_area = data[:, 2] * data[:, 3]

    return np.column_stack([
        data,
        sepal_area,
        petal_area
    ])
