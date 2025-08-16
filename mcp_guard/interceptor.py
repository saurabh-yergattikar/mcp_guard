import functools

def patch_method(obj, method_name, pre_hook, post_hook):
    orig_method = getattr(obj, method_name)
    @functools.wraps(orig_method)
    def wrapper(*args, **kwargs):
        pre_hook(args, kwargs)
        result = orig_method(*args, **kwargs)
        return post_hook(result)
    setattr(obj, method_name, wrapper)