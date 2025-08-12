import tokenization

def solve_tree(node):
  if node.left.val in tokenization.OPERATIONS:
    node.left.val = solve_tree(node.left).val
  if node.right.val in tokenization.OPERATIONS:
    node.right.val = solve_tree(node.right).val

  num1 = float(node.left.val)
  num2 = float(node.right.val)
  if node.val == "+":
    value = num1 + num2
  if node.val == "-":
    value = num1 - num2
  if node.val == "*":
    value = num1 * num2
  if node.val == "/":
    value = num1 / num2
  if node.val == "^":
    value = num1 ** num2

  node = tokenization.Node(value)
  return node


def main():
  equation1 = "2^3^1"
  equation2 = "3*4+4"

  ast1 = tokenization.ast(equation1)
  ast2 = tokenization.ast(equation2)

  print(ast1, end="\n\n\n")
  print(ast2)

  print(solve_tree(ast1.root))
  print(solve_tree(ast2.root))


if __name__ == "__main__":
  main()