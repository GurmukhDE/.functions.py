from loguru import logger

#waf for sum of two numbers:

def sum(x,y):
    sum=  x+y
    return sum
sum_of_two_numbers = sum(2,3)
logger.info(f'sum of two numbers is {sum_of_two_numbers}')
print(sum_of_two_numbers)

