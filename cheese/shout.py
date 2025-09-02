
def shout(s):
    return s.upper() + "!"

# We will save this code as a comment for posterity, but under normal circumstances
# we should always remove debugging code.
#print(f"In this module the __name__ is {__name__}")

if __name__ == "__main__":
    assert "HELLO!" == shout("hello")
    print("It worked!")
