# Name: Akash
# USN: 1BM24CS026
# Date: 24-11-2026

def variable(x):
    return isinstance(x, str) and x.islower()

def substitute(x, subs):
    if variable(x) and x in subs:
        return substitute(subs[x], subs)
    if isinstance(x, tuple):
        return (x[0],) + tuple(substitute(t, subs) for t in x[1:])
    return x

def occurs(x, term):
    if x == term:
        return True
    return isinstance(term, tuple) and any(occurs(x, t) for t in term[1:])

def unify(x, y, subs):
    x, y = substitute(x, subs), substitute(y, subs)
    if x == y:
        return subs
    if variable(x):
        if occurs(x, y):
            return None
        subs[x] = y
        return subs
    if variable(y):
        return unify(y, x, subs)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None
        for a, b in zip(x[1:], y[1:]):
            subs = unify(a, b, subs)
            if subs is None:
                return None
        return subs
    return None

e1 = ('Knows', 'x', ('Father', 'x'))
e2 = ('Knows', 'John', ('Father', 'John'))
print('Expression 1:', e1)
print('Expression 2:', e2)
result = unify(e1, e2, {})
if result is not None:
    print('Unification Successful!')
    print('MGU:', {k: substitute(v, result) for k,v in result.items()})
else:
    print('Unification Failed!')
