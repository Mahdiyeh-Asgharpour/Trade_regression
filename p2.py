import pandas as pd

def get_xtx(X):
    """
    Calculates the matrix product of the transpose of X and X itself (X^T * X).
    """
    rows = len(X)
    
    # Handle edge case: if the matrix is empty, return an empty list
    if rows == 0: return []
    
    # Get the number of columns (features)
    cols = len(X[0])
    
    # Initialize a new matrix (x_t) with dimensions [cols x rows]
    x_t = [[0 for _ in range(rows)] for _ in range(cols)]
    
    # Iterate through the original matrix to swap rows and columns
    for i in range(rows):
        for j in range(cols):
            x_t[j][i] = X[i][j]
    
    # Initialize the result matrix with dimensions [cols x cols]
    result = [[0 for _ in range(cols)] for _ in range(cols)]
    
    # Perform standard dot product multiplication
    for i in range(cols):        # Iterate over rows of x_t
        for j in range(cols):    # Iterate over columns of X
            val = 0
            # Calculate the dot product of the i-th row of x_t and j-th column of X
            for k in range(rows): 
                val += x_t[i][k] * X[k][j]
            
            # Assign the computed value to the result matrix
            result[i][j] = val
            
    return result