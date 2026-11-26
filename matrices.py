matrix = [[1, 11, 111, 1111], [11111, 111111, 1111111, 11111111], [111111111, 1111111111, 11111111111, 11]]

def is_matrix(matrix):

  is_number = True
  equal_columns = True
  is_a_matrix = True
  length = len(matrix[0])

  for row in matrix:

    current_length = len(row)
    
    if length != current_length:

      equal_columns = False
      break

  for index in range(len(matrix)):

    row = matrix[index]

    for column in row:

      if type(column) != int and type(column) != float:

        is_number = False
        break

  if equal_columns == False or is_number == False:

    is_a_matrix = False

  return is_a_matrix

def store_spacing(matrix):
  
  for index in range(len(matrix)):

    length = len(matrix[index])
    prev_length = len(matrix[index - 1])
    
    if length != prev_length:
      
      max_lengths = []
      return max_lengths

  max_lengths = []
  row1 = matrix[0]

  for item in row1:

    max_lengths.append(0)

  for row in matrix:
    
    for index in range(len(row)):
  
      max_value = max_lengths[index]
      column = row[index]

      if len(str(column)) > max_value:

        max_value = len(str(column))
        max_lengths[index] = max_value

  return max_lengths

def matrix_representation(table):
  
  max_lengths = store_spacing(table)

  is_a_matrix = is_matrix(table)

  if is_a_matrix == False:
  
    matrix = ""
    print("This isn't a correct matrix")
    
    return matrix

  matrix = ""
  spacing = 4

  for index in range(len(table)):

    row = table[index]

    for second_index in range(len(row)):

      value = str(table[index][second_index])
      value_length = len(str(value))
      max_length = max_lengths[second_index]

      if max_length > value_length:

        matrix += value + (" " * (spacing + (max_length - value_length)))

      else:

        matrix += value + (" " * spacing)

    if index != len(table) - 1:
      
      matrix += "\n\n"

  return matrix

a_matrix = matrix_representation(matrix)

def matrix_initialization(numbers, rows, columns):

  matrix = []

  for index in range(rows):

    row_list = []

    for second_index in range(columns):

      if len(numbers) > 0:
        
        value = numbers[0]
        row_list.append(value)
        numbers.pop(0)

      elif len(numbers) < columns:

        row_list.append(0)
    
    matrix.append(row_list)

  return matrix

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
row = 4
column = 3

matrix_initially = matrix_initialization(numbers, row, column)
print(matrix_initially)

def scalar_addition(matrix, add):

  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    new_matrix = []
    print("This isn't a correct matrix")
    
    return new_matrix

  new_matrix = []

  for row in matrix:

    a_row = []

    for column in row:

      addition = column + add
      a_row.append(addition)

    new_matrix.append(a_row)

  return new_matrix

matrix = [[1, 5, 6], [3, 8, 9], [1, 10, 30]]
addition = 3
scalar_addition_matrix = scalar_addition(matrix, addition)
print(scalar_addition_matrix)

def scalar_subtraction(matrix, minus):

  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    new_matrix = []
    print("This isn't a correct matrix")
    
    return new_matrix

  new_matrix = []

  for row in matrix:

    a_row = []

    for column in row:

      subtraction = column - minus
      a_row.append(subtraction)

    new_matrix.append(a_row)

  return new_matrix

matrix = [[1, 5, 6], [3, 8, 9], [1, 10, 30]]
subtraction = 3
scalar_subtraction_matrix = scalar_subtraction(matrix, subtraction)
print(scalar_subtraction_matrix)

def scalar_multiplication(matrix, product):
  
  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    new_matrix = []
    print("This isn't a correct matrix")
    
    return new_matrix
  
  new_matrix = []

  for row in matrix:

    a_row = []

    for column in row:

      multiplication = column * multiply
      a_row.append(multiplication)

    new_matrix.append(a_row)

  return new_matrix

matrix = [[1, 5, 4], [3, 8, 9], [1, 10, 30]]
multiply = 3
scalar_multiplication_matrix = scalar_multiplication(matrix, multiply)
print(scalar_multiplication_matrix)

def matrix_addition(matrix1, matrix2):

  is_a_matrix = is_matrix(matrix1)

  if is_a_matrix == False:
    
    sum_of_matrices = []
    print("This isn't a correct matrix")
    
    return sum_of_matrices

  is_a_matrix = is_matrix(matrix2)

  if is_a_matrix == False:
    
    sum_of_matrices = []
    print("This isn't a correct matrix")
    
    return sum_of_matrices

  sum_of_matrices = []

  for index in range(len(matrix1)):

    single_row = []
    row = matrix1[index]

    for second_index in range(len(row)):

      value1 = matrix1[index][second_index]
      value2 = matrix2[index][second_index]
      addition = value1 + value2
      single_row.append(addition)

    sum_of_matrices.append(single_row)

  return sum_of_matrices

matrix1 = [[1, 5, 6], [3, 8, 9], [1, 10, 30]]
matrix2 = [[1, 10, 30], [1, 5, 6], [3, 8, 9]]
sum_of_lists = matrix_addition(matrix1, matrix2)
print(sum_of_lists)

def matrix_subtraction(matrix1, matrix2):

  is_a_matrix = is_matrix(matrix1)

  if is_a_matrix == False:
    
    sub_of_matrices = []
    print("This isn't a correct matrix")
    
    return sub_of_matrices

  is_a_matrix = is_matrix(matrix2)

  if is_a_matrix == False:
    
    sub_of_matrices = []
    print("This isn't a correct matrix")
    
    return sub_of_matrices

  sub_of_matrices = []

  for index in range(len(matrix1)):

    row_vector = []
    row = matrix1[index]

    for second_index in range(len(row)):

      value1 = matrix1[index][second_index]
      value2 = matrix2[index][second_index]
      addition = value1 - value2
      row_vector.append(addition)

    sub_of_matrices.append(row_vector)

  return sub_of_matrices

matrix1 = [[1, 5, 6], [3, 8, 9], [1, 10, 30]]
matrix2 = [[1, 10, 30], [1, 5, 6], [3, 8, 9]]
sub_of_lists = matrix_subtraction(matrix1, matrix2)
print(sub_of_lists)

def trace(matrix):

  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    trace = 0
    print("This isn't a correct matrix")
    
    return trace

  trace = 0

  for index in range(len(matrix)):

    if index != len(matrix) - 1:
      
      diagonal_value = matrix[index][index]
      trace += diagonal_value

  return trace

matrix = [[1, 3 , 5], [3, 8, 9], [1, 10, 30], [1, 2, 3]]
trace_of_matrix = trace(matrix)
print(trace_of_matrix)

def determinant(matrix):

  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    the_determinant = 0
    print("This isn't a correct matrix")
    
    return the_determinant

  if len(matrix) > 2 and len(matrix[0]) > 2:

    the_determinant = 0
    return the_determinant

  value1 = matrix[0][0]
  value2 = matrix[1][1]
  value3 = matrix[0][1]
  value4 = matrix[1][0]

  the_determinant = (value1 * value2) - (value3 * value4)

  return the_determinant

matrix = [[1, 2], [3, 4]]
the_determinant = determinant(matrix)
print(the_determinant)

def matrix_multiplication(matrix1, matrix2):

  is_a_matrix = is_matrix(matrix1)

  if is_a_matrix == False:
    
    multiplied = []
    print("This isn't a correct matrix")
    
    return multiplied

  is_a_matrix = is_matrix(matrix2)

  if is_a_matrix == False:
    
    multiplied = []
    print("This isn't a correct matrix")
    
    return multiplied

  multiplied = []
  row1 = len(matrix1)
  column1 = len(matrix1[0])
  row2 = len(matrix2)
  column2 = len(matrix2[0])

  if column1 != row2:

    return multiplied

  for index in range(row1):

    row = []
    
    for second_index in range(column2):

      result = 0

      for third_index in range(column1):

        result += matrix1[index][third_index] * matrix2[third_index][second_index]

      row.append(result)

    multiplied.append(row)

  return multiplied

matrix1 = [[1, 4, 6], [3, 8, 7], [2, 5, 6]]
matrix2 = [[1, 10, 4], [1, 5, 2], [3, 8, 6]]
multiplication = matrix_multiplication(matrix1, matrix2)
print(multiplication)

def transpose(matrix):

  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    transposed = []
    print("This isn't a correct matrix")
    
    return transposed

  transposed = []
  columns = len(matrix[0])
  rows = len(matrix)

  for index in range(columns):

    row = []

    for second_index in range(rows):

      value = matrix[second_index][index]
      row.append(value)

    transposed.append(row)

  return transposed

matrix = [[1, 2, 3, 4], [5, 6, 7, 8]]
transposed = transpose(matrix)
print(transposed)

def inverse(matrix):
  
  is_a_matrix = is_matrix(matrix)

  if is_a_matrix == False:
    
    inverse = []
    print("This isn't a correct matrix")
    
    return inverse

  if len(matrix[0]) > 2 and len(matrix) > 2:

    inverse = []
    return inverse

  the_determinant = determinant(matrix)
  value1 = matrix[0][0]
  value2 = matrix[0][1]
  value3 = matrix[1][0]
  value4 = matrix[1][1]
  matrix[0][0] = value4
  matrix[0][1] = -value3
  matrix[1][0] = -value2
  matrix[1][1] = value1

  inverse_determinant = (1 / the_determinant)
  inverse = []
  
  for row in matrix:

    for integer in row:

      result = 0
      result = inverse_determinant * integer
      inverse.append(result)

  return inverse