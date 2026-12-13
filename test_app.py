from app import add
#Right here we import the mutiply function also
from app import multiply

#Two pytest funtion for validation testing
def test_add():
  assert add(2, 3) == 5

def test_negative_numbers():
  assert add(-2, -3) == -5


def test_multiply():
  #To intentionally break the validation to confirm, i would put in a wrong valude here in the multiplication validation
  assert multiply(3, 4) == 15  #this should come out false
  
