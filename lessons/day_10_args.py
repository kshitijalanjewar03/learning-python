# args and kwargs
def test_args(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)
test_args(1, 2, 3, a=4, b=5)
