from app import add
#Right here we import the mutiply function also
from app import multiply

#Two pytest funtion for validation testing
def test_add():
  assert add(2, 3) == 5

def test_negative_numbers():
  assert add(-2, -3) == -5


def test_multiply():
  #reversing the effect and 
  assert multiply(3, 4) == 12
  
