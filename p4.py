from p3 import get_determinant

def get_inverse(matrix):
    """
    Calculates the inverse of a square matrix using the Adjugate method.
    """
    n = len(matrix)
    
    # Calculate the determinant of the matrix
    det = get_determinant(matrix)
    
    # If the determinant is zero, the matrix is singular and has no inverse.
    if det == 0:
        raise ValueError()
    
    # The inverse of [a] is simply [1/a]
    if n == 1:
        return [[1 / matrix[0][0]]]
    
    # Calculate the Matrix of Cofactors
    cofactors = [[0 for _ in range(n)] for _ in range(n)]
    
    for r in range(n):
        for c in range(n):
            # Create the 'minor' matrix by excluding the current row (r) and column (c)
            minor = [row[:c] + row[c+1:] for row in (matrix[:r] + matrix[r+1:])]
            
            # Calculate the determinant of this minor matrix
            minor_det = get_determinant(minor)
            
            # Apply the checkerboard sign pattern (+/-) based on position
            cofactors[r][c] = ((-1) ** (r + c)) * minor_det
            
    # Calculate the Adjugate (also called Adjoint) matrix
    adjugate = [[cofactors[j][i] for j in range(n)] for i in range(n)]
    
    # Compute the final inverse by multiplying the Adjugate by 1/det
    inverse = [[adjugate[i][j] / det for j in range(n)] for i in range(n)]
    
    return inverse