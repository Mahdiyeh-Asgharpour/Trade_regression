def get_determinant(matrix):
    """
    Recursively calculates the determinant of a square matrix.
    This function uses the Laplace expansion method to break down the matrix.
    """
    n = len(matrix)
    
    # Edge case: Handle empty matrices by returning 0
    if n == 0:
        return 0
    
    # Validation: Ensure the matrix is square (number of rows equals number of columns)
    if any(len(row) != n for row in matrix):
        raise ValueError()
    
    # If the matrix is 1x1, the determinant is the single element itself.
    if n == 1:
        return matrix[0][0]
    
    # If the matrix is 2x2, use the standard formula (ad - bc).
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    
    # For larger matrices, perform Laplace expansion along the first row.
    det = 0
    for col in range(n):
        # Create the 'minor' matrix by removing the first row and the current column.
        # This slicing effectively reduces the problem size to (n-1) x (n-1).
        minor = [row[:col] + row[col+1:] for row in matrix[1:]]
        
        # Determine the sign based on the column position (+, -, +, ...)
        sign = (-1) ** col
        
        # Add the contribution of this element to the total determinant.
        det += sign * matrix[0][col] * get_determinant(minor)
        
    return det