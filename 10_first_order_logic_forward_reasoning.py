# Name: Akash
# USN: 1BM24CS026
# Date: 

from itertools import product

facts = {('Owns','A','T1'), ('Missile','T1'),
         ('American','Robert'), ('Enemy','A','America')}
rules = [
    ([('Missile','?x')], ('Weapon','?x')),
    ([('Enemy','?x','America')], ('Hostile','?x')),
    ([('Missile','?x'), ('Owns','A','?x')],
     ('Sells','Robert','?x','A')),
    ([('American','?x'), ('Weapon','?y'),
      ('Sells','?x','?y','?z'), ('Hostile','?z')],
     ('Criminal','?x'))
]

def match(pattern, fact, subs):
    if len(pattern) != len(fact):
        return None
    subs = subs.copy()
    for p, f in zip(pattern, fact):
        if p.startswith('?'):
            if p in subs and subs[p] != f:
                return None
            subs[p] = f
        elif p != f:
            return None
    return subs

def forward(facts, query):
    while query not in facts:
        new_facts = set()
        for premises, conclusion in rules:
            for combo in product(facts, repeat=len(premises)):
                subs = {}
                for p, f in zip(premises, combo):
                    subs = match(p, f, subs)
                    if subs is None:
                        break
                if subs is not None:
                    new = tuple(subs.get(x,x) for x in conclusion)
                    if new not in facts:
                        new_facts.add(new)
        if not new_facts:
            return False
        for f in sorted(new_facts):
            print('Derived:', f)
        facts.update(new_facts)
    return True

query = ('Criminal','Robert')
print('Initial Knowledge Base:')
for f in sorted(facts):
    print(f)
print('Query:', query)
print('Query proved!' if forward(facts, query) else 'Query not proved')
