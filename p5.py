def transpose(M):
    """
    Computes the transpose of a matrix (swapping rows and columns).
    """
    # if the matrix is empty, return an empty list
    if not M: return []
    
    rows = len(M)
    cols = len(M[0])
    
    # Create a new matrix where the element at [i][j] becomes [j][i]
    return [[M[j][i] for j in range(rows)] for i in range(cols)]

def multiply(A, B):
    """
    Performs standard matrix multiplication between two matrices.
    """
    rows_A = len(A)
    cols_A = len(A[0])
    rows_B = len(B)
    cols_B = len(B[0])
    
    # For multiplication to be defined, columns of A must equal rows of B
    if cols_A != rows_B:
        raise ValueError()
    
    # Initialize the result matrix with zeros (dimensions: rows_A x cols_B)
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]
    
    # Perform the dot product of rows from A and columns from B
    for i in range(rows_A):        # Iterate over rows of A
        for j in range(cols_B):    # Iterate over columns of B
            val = 0
            # Calculate the sum of products for the current cell
            for k in range(cols_A): 
                val += A[i][k] * B[k][j]
            result[i][j] = val
            
    return result

def get_xty(X, Y):
    """
    Calculates the product of the transpose of X and the vector Y (X^T * Y).
    """
    # First, calculate the transpose of matrix X
    X_T = transpose(X)
    
    # Then, multiply the transposed matrix (X_T) by the target vector Y
    result = multiply(X_T, Y)
    
    return result