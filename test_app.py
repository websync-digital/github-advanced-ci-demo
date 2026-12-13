from app import add

#Two pytest funtion for validation testing
def test_add():
  assert add(2, 3) == 5

def test_negative_numbers():
  assert add(-2, -3) == -5
  
