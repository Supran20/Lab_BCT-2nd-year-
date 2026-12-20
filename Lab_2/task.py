import matplotlib.pyplot as plt


# 1. Function to get user input
def get_input():
    x1 = int(input("Enter x1: "))
    y1 = int(input("Enter y1: "))
    x2 = int(input("Enter x2: "))
    y2 = int(input("Enter y2: "))

    return x1, y1, x2, y2


# 2. Function to calculate DDA steps and increments
def calculate_dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        x_inc, y_inc = 0, 0
    else:
        x_inc = dx / steps
        y_inc = dy / steps

    return steps, x_inc, y_inc


# 3. Function to generate points and create the table
def generate_points(x1, y1, steps, x_inc, y_inc):
    x = float(x1)
    y = float(y1)

    x_points = []
    y_points = []
    table_rows = []

    print("\nStep\tX\tY\tPlotted (X, Y)")
    print("-" * 35)

    for step in range(steps + 1):
        rx = round(x)
        ry = round(y)

        x_points.append(rx)
        y_points.append(ry)

        print(f"{step}\t{x:.2f}\t{y:.2f}\t({rx}, {ry})")

        table_rows.append([
            step,
            f"{x:.2f}",
            f"{y:.2f}",
            f"({rx}, {ry})"
        ])

        x += x_inc
        y += y_inc

    return x_points, y_points, table_rows


# 4. Function to display the graph
def plot_line(x_points, y_points):
    fig, ax = plt.subplots(figsize=(6, 4))

    ax.plot(x_points, y_points, marker="o", color="blue")
    ax.set_title("DDA Line Plot")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.grid(True)


# 5. Function to display the table
def display_table(table_rows):
    fig, ax = plt.subplots(figsize=(5, 4))

    ax.axis("off")

    ax.table(
        cellText=table_rows,
        colLabels=["Step", "X", "Y", "Point"],
        loc="center",
        cellLoc="center"
    )

    ax.set_title("Plot Table")


# 6. Main function to execute the program
def main():
    # Get coordinates
    x1, y1, x2, y2 = get_input()

    # Calculate DDA values
    steps, x_inc, y_inc = calculate_dda(x1, y1, x2, y2)

    # Generate plotting points
    x_points, y_points, table_rows = generate_points(
        x1, y1, steps, x_inc, y_inc
    )

    # Display graph and table
    plt.figure(figsize=(10, 4))
    plot_line(x_points, y_points)
    display_table(table_rows)

    plt.show()


# Execute the main function
if __name__ == "__main__":
    main()

