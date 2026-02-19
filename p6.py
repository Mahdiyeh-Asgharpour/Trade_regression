from p4 import get_inverse
from p5 import multiply, transpose

def get_beta_hat(X, Y):
    """
    Calculates the regression coefficients (beta_hat) using the Normal Equation.
    """
    # Calculate the Transpose of the feature matrix X (X^T)
    X_T = transpose(X)
    
    # Calculate the product of X^T and X (X^T * X)
    XTX = multiply(X_T, X)
    
    # Calculate the Inverse of (X^T * X)
    Inv_XTX = get_inverse(XTX)
    
    # Calculate the product of X^T and the target vector Y (X^T * Y)
    XTY = multiply(X_T, Y)
    
    # Calculate the final coefficients by multiplying the Inverse and XTY
    beta_hat = multiply(Inv_XTX, XTY)
    
    return beta_hat