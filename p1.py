import pandas as pd
import numpy as np

def read_file():
    """
    Reads input data from an Excel file and prepares it for processing.
    Specifically, this function extracts the feature and target variables,
    adds a bias term (intercept) to the features, and converts them to lists.
    """
    file_name = 'Input data.xlsx'
    
    # Load the Excel file 
    df = pd.read_excel(file_name, engine='openpyxl')
    
    # Extract the feature column (3rd column, index 2) and reshape it into a 2D array
    X = df.iloc[:, 2].values.reshape(-1, 1)
    
    # Create a column of '1's. This acts as the bias term (intercept) for the model
    ones_column = np.ones((len(df), 1))
    
    # Horizontally stack the bias column with the feature column X
    # This transforms X from [x] to [[1, x], [1, x], ...]
    X = np.hstack((ones_column, X))
    
    # Convert the numpy array X into a standard Python list for easier use later
    X = X.tolist()
    
    # Extract the target variable (4th column, index 3), reshape it, and convert to a list
    Y = df.iloc[:, 3].values.reshape(-1, 1).tolist()
    
    return X, Y