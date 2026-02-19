import matplotlib.pyplot as plt

def plot_comparison(y_actual, y_pred):
    """
    Visualizes the difference between actual and predicted values using a line plot.
    """
    # Extract the scalar values from the nested lists (e.g., [[10], [20]] -> [10, 20])
    y_real_vals = [val[0] for val in y_actual]
    y_pred_vals = [val[0] for val in y_pred]
    
    # Create a new figure with a specified size (10 inches wide by 6 inches tall)
    plt.figure(figsize=(10, 6))
    
    # Plot the actual values with blue circles and a solid line
    plt.plot(y_real_vals, marker='o', label='Y Actual', color='blue', linestyle='-')
    
    # Plot the predicted values with red 'x' markers and a dashed line
    plt.plot(y_pred_vals, marker='x', label='Y Predicted', color='red', linestyle='--')
    
    # Set the title of the chart
    plt.title('difference between real Y and predicted Y', fontsize=14)
    
    # Label the x-axis as 'Index'
    plt.xlabel('Index', fontsize=12)
    
    # Label the y-axis as 'price(toman)' 
    plt.ylabel('price(toman)', fontsize=12)
    
    # Display the legend to identify which line is which
    plt.legend() 
    
    # Enable the grid for better readability of the plot
    plt.grid(True)
    
    # Render the plot to the screen
    plt.show()