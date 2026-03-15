# Can you change the values inside a list which is contained in set S? 
s = {8, 7, 12, "Harry", [1,2]} 
# No — you cannot change the values inside a list contained in a set, because a list cannot be in a set in the first place.
# TypeError: unhashable type: 'list'
