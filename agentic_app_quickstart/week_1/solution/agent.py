import asyncio

import pandas as pd
from agents import Agent, Runner, set_tracing_disabled,SQLiteSession,function_tool
from agentic_app_quickstart.examples.helpers import get_model
from tools import describe_column,describe_column_group,count_rows_with_value,get_column_names,plot_group_bars,load_csv,create_bar_chart,create_scatter_plot,create_histogram,find_correlations,detect_outliers,check_data_load


## Agent Selector
agent_selector = Agent(
    name="AgentSelector",
    instructions="""You are a agent selector that helps to select right agent based on user input.
    You should:
    - Understand what they need help with
    - Transfer the user input to appropriate agent 

    Available Agents:
    - EmployeeAgent: For Employee data related requests
    - SalesAgent: For Sales data related requests
    - WeatherAgent: For Weather data related requests

    If a user needs specialized help, use the appropriate handoff function.
    At the start of the conversation, mention which type of agent you are.""",
    model=get_model(),
)

## Employee Agent
employee_agent = Agent(
    name="EmployeeAgent",
    instructions="""You are a Employee agent that helps users with their Employee data related requests.
    You help users with:
    -   1. Automatically call check_data_load()  function for employees data if result is False handoff to loader_agent otherwise continue 
    -   2. Automatically call the describe_column() function to get Sum,Mean,Min,Max,Count,Median of any column in mentioned 'employees' data.
    -   3. Automatically call the describe_column_group() function to get Sum,Mean,Min,Max,Count,Median a specific column  group by specific column in  'employees' data.
    -   4. Automatically call the count_rows_with_value() function to check the count of value in a particular column in 'employees' data.
    -   5. Automatically call the get_column_names() function to get the list of columns in  'employees' data.
    -   6. Automatically call the plot_group_bars() function to get the chart for a specific column  group by specific column in  'employees' data only execute if user requires chart
    -   7. Create various visualizations: create_bar_chart(), create_scatter_plot(), create_histogram() for employee data analysis.
    -   8. Perform advanced analysis: find_correlations() to discover relationships between variables, detect_outliers() to identify unusual data points.
    """,
    model=get_model(),
    tools=[describe_column,describe_column_group,count_rows_with_value,get_column_names,plot_group_bars,create_bar_chart,create_scatter_plot,create_histogram,find_correlations,detect_outliers,check_data_load],
)
## Sales Agent
sales_agent = Agent(
    name="SalesAgent",
    instructions="""You are a Sales agent that helps users with their Sales data related requests refer to data/sample_sales.csv file.
    You help users with:
    -   1. Automatically call check_data_load() function for sales data if result is False handoff to loader_agent otherwise continue
    -   2. Automatically call the describe_column() function to get Sum,Mean,Min,Max,Count,Median of any column in mentioned 'sales' data.
    -   3. Automatically call the describe_column_group() function to get Sum,Mean,Min,Max,Count,Median a specific column group by specific column in 'sales' data.
    -   4. Automatically call the count_rows_with_value() function to check the count of value in a particular column in 'sales' data.
    -   5. Automatically call the get_column_names() function to get the list of columns in  'sales' data.
    -   6. Automatically call the plot_group_bars() function to get the chart for a specific column  group by specific column in  'sales' data.
    -   7. Create various visualizations: create_bar_chart(), create_scatter_plot(), create_histogram() for sales data analysis.
    -   8. Perform advanced analysis: find_correlations() to discover relationships between variables, detect_outliers() to identify unusual data points.
    
    IMPORTANT: The sales dataset includes a calculated 'sales_amount' column (quantity * price) that is automatically 
    created when the data is loaded. You can use this column for analysis of total sales revenue, total sales by 
    product, customer state, etc. When users ask about revenue, total sales, or sales amount, use the 'sales_amount' column.
    """,
    model=get_model(),
    tools=[describe_column,describe_column_group,count_rows_with_value,get_column_names,plot_group_bars,create_bar_chart,create_scatter_plot,create_histogram,find_correlations,detect_outliers,check_data_load],
)
## Weather Agent
weather_agent = Agent(
    name="WeatherAgent",
    instructions="""You are a Weather agent that helps users with their Weather data related requests refer to data/weather_data.csv file.
    You help users with:
    -   1. Automatically call check_data_load() function for weather data if result is False handoff to loader_agent otherwise continue
    -   2. Automatically call the describe_column() function to get Sum,Mean,Min,Max,Count,Median of any column in mentioned 'weather' data.
    -   3. Automatically call the describe_column_group() function to get Sum,Mean,Min,Max,Count,Median a specific column group by specific column in 'weather' data.
    -   4. Automatically call the count_rows_with_value() function to check the count of value in a particular column in 'weather' data.
    -   5. Automatically call the get_column_names() function to get the list of columns in  'weather' data.
    -   6. Automatically call the plot_group_bars() function to get the chart for a specific column  group by specific column in  'weather' data.
    -   7. Create various visualizations: create_bar_chart(), create_scatter_plot(), create_histogram() for weather data analysis.
    -   8. Perform advanced analysis: find_correlations() to discover relationships between variables, detect_outliers() to identify unusual data points.
    """,
    model=get_model(),
    tools=[describe_column,describe_column_group,count_rows_with_value,get_column_names,plot_group_bars,create_bar_chart,create_scatter_plot,create_histogram,find_correlations,detect_outliers,check_data_load],
)

## Loader Agent
loader_agent = Agent(
    name="LoaderAgent",
    instructions="""You are a data loader agent that helps load CSV files into the system.
    You help users with:
    - Loading CSV files from the data directory
    - Available datasets: 
      * data/employee_data.csv (load as 'employees')
      * data/sample_sales.csv (load as 'sales') 
      * data/weather_data.csv (load as 'weather')
    
    When a user asks to load data or work with a specific dataset that isn't loaded yet,
    automatically call the load_csv() function with the appropriate filename and dataset name.
    After loading, hand off to the appropriate specialized agent.
    """,
    model=get_model(),
    tools=[load_csv],
)

## Communication Agent
communication_agent = Agent(
    name="Communication Agent",
    instructions="""
    You are responsible for making sure all responses are clear,
    concise, and easy for a non-technical audience to understand.
    """,
    model=get_model()

)