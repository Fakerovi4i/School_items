from functools import reduce

sentences = [
    "Nory was a Catholic", "because her mother was a Catholic", "and Nory’s mother was a Catholic",
    "because her father was a Catholic", "and her father was a Catholic",
    "because his mother was a Catholic", "or had been"
]

def was_count(count, sent):
    # result = len([i for i in sent.split() if i == 'was'])
    result = sent.split().count('was')
    return result + count


print(reduce(was_count, sentences, 0))