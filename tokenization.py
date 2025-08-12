OPERATIONS = {"+": 0, "-": 0, "*": 1, "/": 1, "^": 2}
def character_level_tokenization(equation):
  equation = [char for char in equation]
  parsed_equation = []
  left = 0

  while left < len(equation):
    right = left
    if equation[left] in OPERATIONS:
      parsed_equation.append(equation[left])
      print(equation[left:right+1])
      left += 1
    else:
      number = ""
      while right < len(equation) and equation[right].isnumeric():
        number += f"{equation[right]}"
        right += 1
      while right < len(equation) and equation[right].isalpha():
        number += f"{equation[right]}"
        right += 1
      parsed_equation.append(number)
      print(equation[left:right])
      left = right
  return parsed_equation

class Node:
  def __init__(self, val):
    self.val = val
    self.left = None
    self.right = None
  
  def __str__(self):
    return f"{self.val}"
  
  def set_left(self, value):
    self.left = value
  
  def set_right(self, value):
    self.right = value

class Tree:
  def __init__(self):
    self.root = Node(None)
  
  def __str__(self):
    lines = []
    self._print_tree(self.root, lines)
    return "\n".join(lines)

  def _print_tree(self, node, lines, prefix="", is_left=True):
    if node is None:
      return
    if node.right:
      self._print_tree(node.right, lines, prefix + ("│   " if is_left else "    "), False)
    lines.append(prefix + ("└── " if is_left else "┌── ") + str(node.val))
    if node.left:
      self._print_tree(node.left, lines, prefix + ("    " if is_left else "│   "), True)


  def find_parent(self, current:Node, target:Node):
    if not current:
      return None
    if current.left == target or current.right == target:
      return current
    return self.find_parent(current.left, target) or self.find_parent(current.right, target)
  
  def swap_nodes(self, new_node:Node, target_node:Node, direction):
    if direction == "l" or direction == "L":
      new_node.left = target_node
    if direction == "r" or direction == "R":
      new_node.right = target_node
    
    if self.root == target_node:
      self.root = new_node
      return

    parent = self.find_parent(self.root, target_node)
    if parent:
      if parent.left == target_node:
        parent.left = new_node
      if parent.right == target_node:
        parent.right = new_node
    
  def swap_root(self, new_node:Node, direction):
    dummy_node = self.root
    self.root = new_node
    if direction == "l" or direction == "L":
      self.root.left = dummy_node
    if direction == "r" or direction == "R":
      self.root.right = dummy_node


  def left_child(self, parent:Node, child):
    parent.left = Node(child)
  
  def right_child(self, parent:Node, child):
    parent.right = Node(child)


def ast(equation):
  equation = list(equation)
  ast = Tree()
  current_node = ast.root
  previous_op = None
  i = 0

  while i < len(equation):
    char = equation[i]

    if char in OPERATIONS:
      operation = char
      i += 1
      new_node = Node(operation)

      if operation == "^":
        if previous_op is None or OPERATIONS[operation] >= OPERATIONS[previous_op]:
          ast.swap_nodes(new_node, current_node, "L")
        else:
          ast.swap_root(new_node, "L")
      else:
        if previous_op is None or OPERATIONS[operation] > OPERATIONS[previous_op]:
          ast.swap_nodes(new_node, current_node, "L")
        else:
          ast.swap_root(new_node, "L")

      current_node = new_node
      current_node.set_right(Node(None))
      current_node = current_node.right
      previous_op = operation

    else:
      token = ""

      while i < len(equation) and equation[i].isalnum():
        token += equation[i]
        i += 1
      current_node.val = token
  return ast

