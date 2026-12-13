
def run(data):
    old, new = data["previous_rules"], data["current_rules"]
    if not isinstance(old,list) or not isinstance(new,list) or max(len(old),len(new))>10000:
        raise ValueError("rule sets")
    for group in (old,new):
        if any(not isinstance(key,str) or not key for key in group) or len(set(group)) != len(group):
            raise ValueError("rule ids")
    old, new = set(old), set(new)
    equivalence = data["equivalent_controls"]
    if not isinstance(equivalence,dict) or not set(equivalence).issubset(old) or any(not isinstance(x,str) or not x for x in equivalence.values()):
        raise ValueError("equivalence")
    removed = old - new
    return {
        "new_rules":sorted(new-old),
        "retained_checks":[{"retired":key,"current":equivalence[key]} for key in sorted(removed) if equivalence.get(key) in new],
        "needs_review":[key for key in sorted(removed) if equivalence.get(key) not in new],
    }
