


# %% function


def hi ( fn , ln ) :
    var=12
    print( 'my name is {} {}'.format( fn , ln ) )
    var=24
    sum_1 = var = 250
    print( sum_1 )

# %% call


hi( 'Krish' , 'Naik' )

    # my name is Krish Naik
    # 250

# %%'
# %%'

#%%  nested functions

# Step 1: Define the functions
# (Run this cell once with Shift+Enter to put functions into memory)

def function_1(x):
    # We want to check the value of 'final_calc' here
    factor = 10
    final_calc = x + factor 
    return final_calc

def function_2(y):
    # This function adds a buffer and calls function_1
    intermediate_val = y * 2
    return function_1(intermediate_val)

def function_3(z):
    # This is the entry point
    initial_val = z - 5
    return function_2(initial_val)

#%%% call

# Step 2: The Execution Cell
# (This is where you will initiate the debugging)

input_data = 20
# We are calling the 3rd function here
output = function_3(input_data)
print(f"The result is: {output}")

# %%'


