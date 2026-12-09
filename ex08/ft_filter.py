
def ft_filter(function, iterable):
    for x in iterable:
        if function is None:
            if x:
                yield x
        elif function(x) :
            yield x

ft_filter.__doc__ = filter.__doc__
