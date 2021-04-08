class CardDoesNotBelongToClient(Exception):
    """ raise when client try to check invoice from other DM client """
