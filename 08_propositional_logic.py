# Name: Akash
# USN: 1BM24CS026
# Date: 24-11-2026

def pl_true(sentence, model):
    if isinstance(sentence, str):
        return model[sentence]
    op = sentence[0]
    if op == 'NOT':
        return not pl_true(sentence[1], model)
    if op == 'AND':
        return all(pl_true(s, model) for s in sentence[1:])
    if op == 'OR':
        return any(pl_true(s, model) for s in sentence[1:])
    if op == 'IMPLIES':
        return not pl_true(sentence[1], model) or pl_true(sentence[2], model)
    raise ValueError('Unknown operator')

def symbols(sentence):
    if isinstance(sentence, str):
        return {sentence}
    return set().union(*(symbols(s) for s in sentence[1:]))

def tt_check_all(kb, alpha, remaining, model):
    if not remaining:
        k, q = pl_true(kb, model), pl_true(alpha, model)
        print(*(int(model[s]) for s in sorted(model)), int(k), int(q))
        return not k or q
    p, rest = remaining[0], remaining[1:]
    t = tt_check_all(kb, alpha, rest, {**model, p: True})
    f = tt_check_all(kb, alpha, rest, {**model, p: False})
    return t and f

kb = ('AND', ('IMPLIES', 'P', 'Q'), 'P')
query = 'Q'
print('KB: (P -> Q) AND P')
print('Query: Q')
print('P Q KB Q')
result = tt_check_all(kb, query, sorted(symbols(kb)|symbols(query)), {})
print('KB entails query' if result else 'KB does not entail query')
