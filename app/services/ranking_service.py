def rank_hotels(hotels):
    return sorted(hotels, key=lambda x: x["rating"], reverse=True)
