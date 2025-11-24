import numpy as np

def generate_random_sales(min_val,max_val,size):
    return np.random.randint(min_val,max_val+1,size)

def assign_quarter(month):
    
    if month <= 3:
        return "Q1"
    elif month <= 6:
        return "Q2"
    elif month <= 9:
        return "Q3"
    else:
        return "Q4"   
        
def max_column(row, columns):
    max_value = row[columns[0]]  
    max_col = columns[0]        
  
    for col in columns[1:]:
        if row[col] > max_value:
            max_value = row[col]
            max_col = col
    
    return max_col

def min_column(row, columns):
    min_value = row[columns[0]]  
    min_col = columns[0]        
  
    for col in columns[1:]:
        if row[col] < min_value:
            min_value = row[col]
            min_col = col
    
    return min_col

def num_month(month):
    if month == 1:
        return "January"
    elif month == 2:
        return "February"
    elif month == 3:
        return "March"
    elif month == 4:
        return "April"
    elif month == 5:
        return "May"
    elif month == 6:
        return "June"
    elif month == 7:
        return "July"
    elif month == 8:
        return "August"
    elif month == 9:
        return "September"
    elif month == 10:
        return "October"
    elif month == 11:
        return "November"
    elif month == 12:
        return "December"
    else:
        return "Invalid month number"
