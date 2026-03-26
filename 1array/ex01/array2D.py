def slice_me(family: list, start: int, end: int) -> list:
    try:
        if not isinstance(family, list):
            raise ValueError("datatype has to be a list")
        if not isinstance(family[0], list):
            raise ValueError("datatype has to be a list")
        if not isinstance(start, int):
            raise ValueError("starting number has to be a list")
        if not isinstance(end, int):
            raise ValueError("ending number has to be a list")
        ret = family[start:end]
        family_len = len(family)
        familymem_len = len(family[0]) if family else 0
        print(f"My shape is : ({family_len}, {familymem_len})")
        ret_len = len(ret)
        retmem_len = len(ret[0]) if ret else 0
        print(f"My new shape is : ({ret_len}, {retmem_len})")
        return ret
    except ValueError as v:
        print(v)
        return []
