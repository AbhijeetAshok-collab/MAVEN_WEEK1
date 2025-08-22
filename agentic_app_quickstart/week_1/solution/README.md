# Multi-Agent Data Analysis System

A sophisticated multi-agent system built with the `agents` framework for comprehensive data analysis. This system uses specialized AI agents to provide dynamic data loading, statistical analysis, visualization, and advanced analytics capabilities.

## 🏗️ System Architecture

### Agent Ecosystem
- **Agent Selector**: Intelligent routing agent that directs users to appropriate specialists
- **Loader Agent**: Handles dynamic CSV data loading with automatic preprocessing
- **Employee Agent**: Specialized in HR and employee data analysis
- **Sales Agent**: Focused on sales, revenue, and customer analytics
- **Weather Agent**: Dedicated to meteorological data analysis
- **Communication Agent**: Ensures user-friendly response formatting

### Multi-Agent Handoff System
The system implements seamless agent handoffs, allowing users to be transferred between specialists as needed while maintaining conversation context.

## 📊 Supported Datasets

### Employee Data (`data/employee_data.csv`)
- **Columns**: name, department, salary, hire_date, performance_score
- **Use Cases**: HR analytics, salary analysis, department performance, hiring trends

### Sales Data (`data/sample_sales.csv`)
- **Columns**: date, product, price, quantity, customer_state
- **Computed**: sales_amount (automatically calculated as price × quantity)
- **Use Cases**: Revenue analysis, product performance, geographic sales patterns

### Weather Data (`data/weather_data.csv`)
- **Columns**: date, temperature, humidity, precipitation, city
- **Use Cases**: Climate analysis, weather pattern detection, environmental correlations

## 🔧 Analysis Capabilities

### Statistical Analysis
- **Descriptive Statistics**: sum, mean, min, max, count, median for any numeric column
- **Data Exploration**: column listing, value counting, data filtering
- **Percentage Calculations**: Ratio analysis using multiple function combinations

### Visualization Tools
- **Bar Charts**: Categorical data visualization with optional grouping
- **Scatter Plots**: Relationship analysis with optional color coding
- **Histograms**: Distribution analysis with configurable bins
- **Grouped Bar Charts**: Advanced aggregation visualizations

### Advanced Analytics
- **Correlation Analysis**: 
  - Multiple methods: Pearson, Spearman, Kendall
  - Automatic strong correlation detection (|r| > 0.7)
  - Visual correlation matrix heatmaps
- **Outlier Detection**:
  - IQR method (Interquartile Range)
  - Z-score method
  - Modified Z-score method
  - Dual visualizations (box plots + scatter plots)

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas matplotlib seaborn numpy agents
```

### Running the System
```bash
python main.py
```

### Example Interactions

#### Basic Data Loading
```
User: "Load the employee data"
System: → Routes to Loader Agent → Loads employee_data.csv → Hands off to Employee Agent
```

#### Statistical Analysis
```
User: "What's the average salary by department?"
System: → Employee Agent calculates statistics → Generates grouped bar chart
```

#### Advanced Analytics
```
User: "Find correlations in the sales data"
System: → Sales Agent performs correlation analysis → Generates heatmap visualization
```

#### Outlier Detection
```
User: "Are there any salary outliers in the employee data?"
System: → Employee Agent detects outliers using IQR method → Creates visualization
```

## 🛠️ Function Tools Reference

### Data Management
- `load_csv(filename, dataset_name)`: Dynamic data loading with preprocessing
- `get_column_names(df_name)`: List available columns
- `count_rows_with_value(df_name, column, value)`: Count specific values

### Statistical Analysis
- `describe_column(fn_name, df_name, column)`: Statistical summaries
  - Functions: sum, mean, min, max, count, median

### Visualization
- `create_bar_chart(df_name, x_column, y_column, output_file)`: Bar chart generation
- `create_scatter_plot(df_name, x_column, y_column, color_column, output_file)`: Scatter plots
- `create_histogram(df_name, column, bins, output_file)`: Distribution analysis
- `plot_group_bars(fn_name, df_name, group_column, value_column, output_file)`: Grouped charts

### Advanced Analytics
- `find_correlations(df_name, method, output_file)`: Correlation analysis
- `detect_outliers(df_name, column, method, output_file)`: Outlier detection

## 📝 Usage Examples

### Revenue Analysis
```
"Load sales data and show me total revenue by customer state"
```

### Employee Performance
```
"Create a scatter plot of salary vs performance score for employees"
```

### Weather Patterns
```
"Find correlations between temperature, humidity, and precipitation"
```

### Data Quality
```
"Detect outliers in employee salaries using the IQR method"
```

## 🔄 Agent Workflow

1. **User Input** → Agent Selector
2. **Route Decision** → Appropriate Specialist Agent
3. **Data Loading** (if needed) → Loader Agent
4. **Analysis Execution** → Domain Expert Agent
5. **Response Formatting** → Communication Agent
6. **Result Delivery** → User

## 📈 Output Files

The system automatically generates various output files:
- **Visualizations**: PNG files for all charts and plots
- **Analysis Reports**: Detailed statistical summaries
- **Correlation Matrices**: Heatmap visualizations
- **Outlier Reports**: Comprehensive outlier analysis

## 🎯 Key Features

- **Dynamic Data Loading**: Load data on-demand rather than at startup
- **Intelligent Agent Routing**: Automatic selection of appropriate specialists
- **Comprehensive Analytics**: From basic statistics to advanced correlation analysis
- **Professional Visualizations**: Publication-ready charts and plots
- **Error Handling**: Robust validation and meaningful error messages
- **Extensible Architecture**: Easy to add new agents and capabilities

## 🔧 Technical Implementation

- **Framework**: Built on the `agents` framework
- **Data Processing**: Pandas for data manipulation
- **Visualization**: Matplotlib and Seaborn for charts
- **Statistics**: NumPy for advanced mathematical operations
- **Session Management**: SQLite for conversation persistence

## 📋 System Requirements

- Python 3.8+
- pandas
- matplotlib
- seaborn
- numpy
- agents framework

---

*This multi-agent system demonstrates advanced AI orchestration for data analysis, providing a scalable and intelligent approach to business intelligence and data science workflows.*