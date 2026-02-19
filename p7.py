from p5 import multiply

def predict_y(X, beta_hat):
    """
    Generates predictions using the trained model coefficients.
    """
    # Calculate the predicted values by multiplying the input matrix (X) by the coefficient vector (beta_hat)
    y_pred = multiply(X, beta_hat)
    
    return y_pred