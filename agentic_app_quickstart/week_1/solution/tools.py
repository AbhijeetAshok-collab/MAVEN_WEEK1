import pandas as pd
from agents import function_tool;
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

data={}

@function_tool
def load_csv(filename: str, dataset_name: str) -> str:
    """
    Load a CSV file into the data dictionary.
    
    filename: Path to the CSV file to load
    dataset_name: Name to store the dataset as in the data dictionary
    """
    print("Loading data from CSV file...",filename,dataset_name)
    df = pd.read_csv(filename)
    try:
        df = pd.read_csv(filename)
        # Add sales_amount calculation for sales data
        if dataset_name == "sales":
            df["sales_amount"] = df["price"] * df["quantity"]
        data[dataset_name] = df
        return f"Successfully loaded {filename} as '{dataset_name}' with {len(df)} rows and {len(df.columns)} columns"
    except Exception as e:
        return f"Error loading {filename}: {str(e)}"


@function_tool
def describe_column(fn_name: str, df_name: str, column_name: str) -> float:
    """
    Returns the sum ,min,max,mean,median,count of a column in the specified DataFrame.

    fn_name: sum,min,max,mean,median,count based on requested operation
    df_name: The name of the DataFrame stored in the `data` dictionary.
    column_name: The column whose values will be summed.
    """
    print("in describe_column", fn_name,df_name, column_name)
    if df_name not in data.keys():
        return -1  # Or raise an error

    df = data[df_name]
    if column_name not in df.columns:
        return -1
    if fn_name == "sum" :
        colsum = df[column_name].sum()
    elif fn_name == "mean" :
        colsum = df[column_name].mean()
    elif fn_name == "min" :
        colsum = df[column_name].min()
    elif fn_name == "max" :
        colsum = df[column_name].max()
    elif fn_name == "count" :
        colsum = df[column_name].count()
    elif fn_name == "median" :
        colsum = df[column_name].median()
    else:
        return -1
    return colsum

@function_tool
def describe_column_group(fn_name: str, df_name: str, group_column: str, value_column: str) -> dict:
    """
    Returns the sum, min, max, mean, median, count of a column grouped by another column in the specified DataFrame.

    fn_name: sum, min, max, mean, median, count based on requested operation
    df_name: The name of the DataFrame stored in the `data` dictionary.
    group_column: The column to group by.
    value_column: The column whose values will be aggregated.
    """
    print("in describe_column_group", fn_name, df_name, group_column, value_column)
    if df_name not in data.keys():
        return {}

    df = data[df_name]
    if group_column not in df.columns or value_column not in df.columns:
        return {}
    
    try:
        if fn_name == "sum":
            result = df.groupby(group_column)[value_column].sum()
        elif fn_name == "mean":
            result = df.groupby(group_column)[value_column].mean()
        elif fn_name == "min":
            result = df.groupby(group_column)[value_column].min()
        elif fn_name == "max":
            result = df.groupby(group_column)[value_column].max()
        elif fn_name == "count":
            result = df.groupby(group_column)[value_column].count()
        elif fn_name == "median":
            result = df.groupby(group_column)[value_column].median()
        else:
            return {}
        
        return result.to_dict()
    except Exception:
        return {}


@function_tool
def count_rows_with_value(df_name: str, column_name: str, value) -> int:
    """
    Count how many rows in a given DataFrame column contain the specified value.

    df_name: Name of the DataFrame in the `data` dictionary
    column_name: Column to check
    value: Value to check and count
    """
    print("in count_rows_with_value",  df_name, column_name,value)
    if df_name not in data:
        return -1
    df = data[df_name]
    if column_name not in df.columns:
        return -1
    return df[column_name].apply(lambda x: 1 if x == value else 0).sum()

@function_tool
def get_column_names(df_name: str) -> list:
    """
    List all available columns in the specified DataFrame.

    df_name: Name of the DataFrame in the `data` dictionary
    """
    print("in get_column_names", df_name)
    if df_name not in data:
        return []
    return list(data[df_name].columns)


@function_tool
def get_sale_amount(df_name: str) :
    """
    df_name: Name of the DataFrame in the `data` dictionary
    """
    #   print("in get_sale_amount", df_name)
    if df_name not in data:
        return []
    data[df_name]["sales"]=data[df_name]["product"]*data[df_name]["quantity"]
    return data[df_name];

#### Function for calculating percentage and ratios can be achieved by using 2 of the above Function tools
## EXAMPLE:
# You: percentage of HR department in count of all employees
# in count_rows_with_value employees department HR
# in describe_column count employees department
# Agent: There are 3 employees in the HR department out of a total of 15 employees. To calculate the percentage: (3/15) × 100 = 20%.

@function_tool
def plot_group_bars(fn_name: str, df_name: str, group_column: str, value_column: str,
                       output_file: str = None) -> str:
    """
    Create a summary bar plot showing fn_value value per group.

    fn_name: sum,min,max,mean,median,count based on requested operation
    df_name: Name of DataFrame
    group_column: Column to group by (e.g., 'department', 'region')
    value_column: Numeric column to aggregate
    output_file: File path to save plot
    """
    print("in plot_group_bars", fn_name, df_name, group_column, value_column)
    if df_name not in data:
        return ""
    df = data[df_name]
    if group_column not in df.columns or value_column not in df.columns:
        return ""


    if fn_name == "sum":
        summary = df.groupby(group_column)[value_column].sum().reset_index()
    elif fn_name == "mean":
        summary = df.groupby(group_column)[value_column].mean().reset_index()
    elif fn_name == "min":
        summary = df.groupby(group_column)[value_column].min().reset_index()
    elif fn_name == "max":
        summary = df.groupby(group_column)[value_column].max().reset_index()
    elif fn_name == "count":
        summary = df.groupby(group_column)[value_column].count().reset_index()
    elif fn_name == "median":
        summary = df.groupby(group_column)[value_column].median().reset_index()

    plt.figure(figsize=(6, 4))
    sns.barplot(x=group_column, y=value_column, data=summary)
    plt.title(f"{fn_name} {value_column} per {group_column}")
    plt.tight_layout()
    plt.show()
    
    if output_file:
        plt.savefig(output_file)
        result = f"Plot saved as {output_file}"
    else:
        result = "Plot displayed"
    
    plt.close()
    return result

@function_tool
def create_bar_chart(df_name: str, x_column: str, y_column: str = None, 
                     output_file: str = None) -> str:
    """
    Create a bar chart for the specified dataset and columns.
    
    df_name: Name of DataFrame in data dictionary
    x_column: Column for x-axis (categorical data)
    y_column: Column for y-axis (numeric data). If None, shows count of x_column values
    output_file: File path to save the chart
    """
    print("in create_bar_chart", df_name, x_column, y_column)
    if df_name not in data:
        return f"Dataset '{df_name}' not found"
    
    df = data[df_name]
    if x_column not in df.columns:
        return f"Column '{x_column}' not found in dataset '{df_name}'"
    
    plt.figure(figsize=(10, 6))
    
    if y_column is None:
        # Count plot
        value_counts = df[x_column].value_counts()
        plt.bar(value_counts.index, value_counts.values)
        plt.ylabel('Count')
        plt.title(f'Count of {x_column} in {df_name}')
    else:
        if y_column not in df.columns:
            return f"Column '{y_column}' not found in dataset '{df_name}'"
        # Regular bar chart
        plt.bar(df[x_column], df[y_column])
        plt.ylabel(y_column)
        plt.title(f'{y_column} by {x_column} in {df_name}')
    
    plt.xlabel(x_column)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file)
        result = f"Bar chart saved as {output_file}"
    else:
        result = "Bar chart displayed"
    
    plt.close()
    return result

@function_tool
def create_scatter_plot(df_name: str, x_column: str, y_column: str, 
                        color_column: str = None, output_file: str = None) -> str:
    """
    Create a scatter plot for the specified dataset and columns.
    
    df_name: Name of DataFrame in data dictionary
    x_column: Column for x-axis (numeric data)
    y_column: Column for y-axis (numeric data)
    color_column: Optional column to color points by
    output_file: File path to save the chart
    """
    print("in create_scatter_plot", df_name, x_column, y_column, color_column)
    if df_name not in data:
        return f"Dataset '{df_name}' not found"
    
    df = data[df_name]
    if x_column not in df.columns:
        return f"Column '{x_column}' not found in dataset '{df_name}'"
    if y_column not in df.columns:
        return f"Column '{y_column}' not found in dataset '{df_name}'"
    
    plt.figure(figsize=(10, 6))
    
    if color_column and color_column in df.columns:
        # Colored scatter plot
        unique_values = df[color_column].unique()
        colors = plt.cm.Set1(range(len(unique_values)))
        for i, value in enumerate(unique_values):
            mask = df[color_column] == value
            plt.scatter(df[mask][x_column], df[mask][y_column], 
                       c=[colors[i]], label=value, alpha=0.7)
        plt.legend()
    else:
        # Simple scatter plot
        plt.scatter(df[x_column], df[y_column], alpha=0.7)
    
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.title(f'{y_column} vs {x_column} in {df_name}')
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file)
        result = f"Scatter plot saved as {output_file}"
    else:
        result = "Scatter plot displayed"
    
    plt.close()
    return result

@function_tool
def create_histogram(df_name: str, column: str, bins: int = 20, 
                     output_file: str = None) -> str:
    """
    Create a histogram for the specified dataset and column.
    
    df_name: Name of DataFrame in data dictionary
    column: Column to create histogram for (numeric data)
    bins: Number of bins for the histogram
    output_file: File path to save the chart
    """
    print("in create_histogram", df_name, column, bins)
    if df_name not in data:
        return f"Dataset '{df_name}' not found"
    
    df = data[df_name]
    if column not in df.columns:
        return f"Column '{column}' not found in dataset '{df_name}'"
    
    plt.figure(figsize=(10, 6))
    plt.hist(df[column].dropna(), bins=bins, alpha=0.7, edgecolor='black')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    plt.title(f'Distribution of {column} in {df_name}')
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file)
        result = f"Histogram saved as {output_file}"
    else:
        result = "Histogram displayed"
    
    plt.close()
    return result

@function_tool
def find_correlations(df_name: str, method: str = "pearson", 
                      output_file: str = None) -> str:
    """
    Find correlations between numeric columns in the dataset.
    
    df_name: Name of DataFrame in data dictionary
    method: Correlation method ('pearson', 'spearman', 'kendall')
    output_file: File path to save the correlation heatmap
    """
    print("in find_correlations", df_name, method)
    if df_name not in data:
        return f"Dataset '{df_name}' not found"
    
    df = data[df_name]
    
    # Select only numeric columns
    numeric_columns = df.select_dtypes(include=[np.number]).columns
    if len(numeric_columns) < 2:
        return f"Not enough numeric columns in '{df_name}' for correlation analysis"
    
    # Calculate correlation matrix
    corr_matrix = df[numeric_columns].corr(method=method)
    
    # Create heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, fmt='.2f', cbar_kws={"shrink": .8})
    plt.title(f'Correlation Matrix ({method.capitalize()}) - {df_name}')
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file)
        save_msg = f"Heatmap saved as {output_file}\n"
    else:
        save_msg = "Heatmap displayed\n"
    
    plt.close()
    
    # Find strong correlations (absolute value > 0.7, excluding diagonal)
    strong_corr = []
    for i in range(len(corr_matrix.columns)):
        for j in range(i+1, len(corr_matrix.columns)):
            corr_val = corr_matrix.iloc[i, j]
            if abs(corr_val) > 0.7:
                strong_corr.append(f"{corr_matrix.columns[i]} vs {corr_matrix.columns[j]}: {corr_val:.3f}")
    
    result = f"Correlation analysis completed. {save_msg}"
    if strong_corr:
        result += f"Strong correlations found (|r| > 0.7):\n" + "\n".join(strong_corr)
    else:
        result += "No strong correlations (|r| > 0.7) found between variables."
    
    return result

@function_tool
def detect_outliers(df_name: str, column: str, method: str = "iqr", 
                    output_file: str = None) -> str:
    """
    Detect outliers in a numeric column using various methods.
    
    df_name: Name of DataFrame in data dictionary
    column: Column name to analyze for outliers
    method: Detection method ('iqr', 'zscore', 'modified_zscore')
    output_file: File path to save the outlier visualization
    """
    print("in detect_outliers", df_name, column, method)
    if df_name not in data:
        return f"Dataset '{df_name}' not found"
    
    df = data[df_name]
    if column not in df.columns:
        return f"Column '{column}' not found in dataset '{df_name}'"
    
    # Check if column is numeric
    if not pd.api.types.is_numeric_dtype(df[column]):
        return f"Column '{column}' is not numeric. Outlier detection requires numeric data."
    
    col_data = df[column].dropna()
    
    if method == "iqr":
        Q1 = col_data.quantile(0.25)
        Q3 = col_data.quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = col_data[(col_data < lower_bound) | (col_data > upper_bound)]
        
    elif method == "zscore":
        z_scores = np.abs((col_data - col_data.mean()) / col_data.std())
        outliers = col_data[z_scores > 3]
        
    elif method == "modified_zscore":
        median = col_data.median()
        mad = np.median(np.abs(col_data - median))
        modified_z_scores = 0.6745 * (col_data - median) / mad
        outliers = col_data[np.abs(modified_z_scores) > 3.5]
        
    else:
        return f"Unknown method '{method}'. Use 'iqr', 'zscore', or 'modified_zscore'"
    
    # Create visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Box plot
    ax1.boxplot(col_data, vert=True)
    ax1.set_title(f'Box Plot - {column}')
    ax1.set_ylabel(column)
    
    # Scatter plot with outliers highlighted
    normal_data = col_data[~col_data.isin(outliers)]
    ax2.scatter(range(len(normal_data)), normal_data, alpha=0.6, label='Normal')
    if len(outliers) > 0:
        outlier_indices = [i for i, val in enumerate(col_data) if val in outliers.values]
        ax2.scatter(outlier_indices, outliers, color='red', alpha=0.8, label='Outliers')
    ax2.set_title(f'Outliers Detection ({method.upper()}) - {column}')
    ax2.set_xlabel('Index')
    ax2.set_ylabel(column)
    ax2.legend()
    
    plt.tight_layout()
    
    if output_file:
        plt.savefig(output_file)
        save_msg = f"Visualization saved as {output_file}\n"
    else:
        save_msg = "Visualization displayed\n"
    
    plt.close()
    
    result = f"Outlier detection completed using {method.upper()} method.\n"
    result += save_msg
    result += f"Found {len(outliers)} outliers out of {len(col_data)} data points ({len(outliers)/len(col_data)*100:.1f}%)\n"
    
    if len(outliers) > 0:
        result += f"Outlier values: {sorted(outliers.values)}"
    else:
        result += "No outliers detected."
    
    return result


@function_tool
def check_data_load(df_name: str) -> bool:
    """
    Check if a dataset is loaded in the data dictionary and not empty.
    
    df_name: Name of the DataFrame in the `data` dictionary
    """
    print("in check_data_load", df_name)
    if df_name not in data:
        return False
    return not data[df_name].empty