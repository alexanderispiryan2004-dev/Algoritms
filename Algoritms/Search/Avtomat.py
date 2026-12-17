def stugel_bary(bar, ancumner, skzb_vichak, verjn_vichakner):
    ntacik = skzb_vichak

    for nshan in bar:
        qayl = (ntacik, nshan)
        if qayl not in ancumner:
            return False
        ntacik = ancumner.get(qayl)

    return ntacik in verjn_vichakner
