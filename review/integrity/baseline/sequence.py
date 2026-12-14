"""Check the synthetic sequence against the original snapshot controls."""
from verify_design import examples, s, cross, json, Path

first, final, separate = examples
middle = json.loads(Path('review/information/rev2.json').read_text())
s.validate(middle)
cross(middle)
chain = [first, middle, final]
assert [(x['caseId'], x['revision'], x['review']['decision']) for x in chain] == [
    ('exit-signs', 1, 'DISCOVER'), ('exit-signs', 2, 'FORWARD'), ('exit-signs', 3, 'RELEASE')]
assert separate['caseId'] == 'riverside' and separate['review']['decision'] == 'ASK'
assert first['lookups'] == middle['lookups'][:2]
assert [x['budget']['returnsUsed'] for x in chain] == [0, 1, 1]
for k in ['input', 'catalog', 'needs', 'lookups', 'allowedSources', 'budget']:
    assert middle[k] == final[k], k
print('Synthetic exit-signs 1 -> reconstructed 2 -> 3 matched. Riverside ASK isolated.')
