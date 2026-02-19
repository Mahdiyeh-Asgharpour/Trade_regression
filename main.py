# Import all necessary functions from the project modules
from p1 import read_file
from p2 import get_xtx
from p3 import get_determinant
from p4 import get_inverse
from p5 import get_xty
from p6 import get_beta_hat
from p7 import predict_y
from p8 import plot_comparison

# Main execution block
if __name__ == "__main__":
    # Read the input data from the Excel file to get the feature matrix X and target vector Y
    X, Y = read_file()
    
    # Display the raw X and Y data for verification
    print(X, "\n", "*" * 100, "\n", Y)
    print("\n", "*" * 100, "\n")

    # Compute the product of the transpose of X and X itself
    xtx_result = get_xtx(X)
    print(xtx_result)
    print("\n", "*" * 100, "\n")

    # Find the determinant of the X^T * X matrix to check for invertibility
    det_xtx_result = get_determinant(xtx_result)
    print(det_xtx_result)
    print("\n", "*" * 100, "\n")

    # Compute the inverse of the X^T * X matrix
    inverse_matrix = get_inverse(xtx_result)
    print(inverse_matrix)
    print("\n", "*" * 100, "\n")

    # Compute the product of the transpose of X and the target vector Y
    xty_result = get_xty(X, Y)
    print(xty_result)
    print("\n", "*" * 100, "\n")

    # Calculate the regression coefficients using the Normal Equation
    beta_result = get_beta_hat(X, Y)
    print(beta_result)
    print("\n", "*" * 100, "\n")

    # Use the calculated coefficients to predict Y values based on X
    y_predict = predict_y(X, beta_result)
    
    # Print a comparison table showing Index, X (feature), Real Y, Predicted Y, and the Difference
    for i in range(len(X)):
        real = Y[i][0]
        pred = y_predict[i][0]
        diff = real - pred
        print(f"{i+1:<5} | {X[i][0]:<15} | {real:<15} | {pred:<15.2f} | {diff:<10.2f}")
    
    print("\n", "*" * 100, "\n")

    # Plot the actual vs. predicted values to visually assess the model's performance
    plot_comparison(Y, y_predict)